"""Dos servicios en el mismo namespace satélite no se pisan la configuración.

El 29-11-2026 connectors y analytics quedaron los dos en `student-casolis`
(`k8s/reparto.env`). Cada uno trasladaba al MISMO Secret `ojoalgasto` solo las
claves que lee, y `kubectl apply` del lado del cliente borra de un objeto lo
que su última configuración aplicada declaraba y la nueva no: desplegar
analytics le quitó a connectors su `CLAVES_CIFRADO`. El worker siguió vivo con
su entorno viejo, pero cualquier reinicio lo habría dejado en
`CreateContainerConfigError`. Lo encontró la revisión de #249.

Ahora cada servicio tiene en el satélite su `ojoalgasto-<servicio>` (ConfigMap
y Secret) y sus manifiestos lo referencian a él.

Las pruebas corren el guion REAL con un `kubectl` doble CON ESTADO: guarda los
objetos por namespace y aplica como el apply del lado del cliente, anotación
`last-applied-configuration` incluida. Después de cada secuencia se
comprueba lo que comprobaría un pod recreado: que cada referencia obligatoria
de cada Deployment y CronJob del satélite exista. Ningún cluster se toca: el
doble va primero en el PATH y `KUBECONFIG` apunta a un archivo vacío.
"""
import base64
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[2]
GUION = RAIZ / "k8s/desplegar-satelite.sh"
BASH = shutil.which("bash")
NUCLEO = "student-forellana"
ULTIMA = "kubectl.kubernetes.io/last-applied-configuration"


def _reparto(clave):
    for linea in (RAIZ / "k8s/reparto.env").read_text(encoding="utf-8").splitlines():
        if linea.startswith(f"{clave}="):
            return linea.split("=", 1)[1].strip()
    return None


SATELITE = _reparto("NS_ANALYTICS")

# ── El doble ────────────────────────────────────────────────────────────────

KUBECTL_PY = r'''
import json, os, sys
import yaml

DATOS = os.environ["DOBLE_DATOS"]
ESTADO = os.path.join(DATOS, "estado.json")
ULTIMA = "kubectl.kubernetes.io/last-applied-configuration"
args = sys.argv[1:]
with open(os.environ["DOBLE_REGISTRO"], "a", encoding="utf-8") as r:
    r.write(" ".join(args) + "\n")


# Las tuberías del guion (`kubectl get ... | satelite.py | kubectl apply -f -`)
# corren dos dobles a la vez. Solo las órdenes que cambian algo guardan, y lo
# hacen escribiendo aparte y reemplazando: quien lee ve el estado anterior o
# el nuevo, nunca uno a medio escribir. En Windows, reemplazar un archivo que
# otro proceso tiene abierto falla un instante: se reintenta.
import time


def _reintentar(accion):
    for intento in range(100):
        try:
            return accion()
        except (PermissionError, json.JSONDecodeError):
            if intento == 99:
                raise
            time.sleep(0.05)


def cargar():
    def leer():
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    return _reintentar(leer)


def guardar(estado):
    temporal = f"{ESTADO}.{os.getpid()}"
    with open(temporal, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=1, sort_keys=True)
    _reintentar(lambda: os.replace(temporal, ESTADO))


def opcion(nombre):
    return args[args.index(nombre) + 1] if nombre in args else None


ns = opcion("-n")
salida = opcion("-o") or next((a[3:] for a in args if a.startswith("-o=")), None)


def clave(espacio, tipo, nombre):
    return f"{espacio}/{tipo}/{nombre}"


def aplicar(estado, espacio, objeto):
    """El apply del lado del cliente, para los campos que importan acá.

    En `data` (un mapa): se borran las claves que la última configuración
    aplicada declaraba y la nueva no; las que nunca se declararon con apply
    (un `kubectl patch`, por ejemplo) quedan. Lo demás se reemplaza.
    """
    k = clave(espacio, objeto["kind"], objeto["metadata"]["name"])
    vivo = estado.get(k)
    nuevo = json.loads(json.dumps(objeto))
    nuevo["metadata"].pop("namespace", None)
    if vivo is not None and "data" in nuevo:
        anterior = json.loads((vivo["metadata"].get("annotations") or {}).get(ULTIMA, "{}"))
        datos = dict(vivo.get("data") or {})
        for quitada in set(anterior.get("data") or {}) - set(nuevo["data"]):
            datos.pop(quitada, None)
        datos.update(nuevo["data"])
        nuevo["data"] = datos
    nuevo["metadata"].setdefault("annotations", {})[ULTIMA] = json.dumps(objeto, sort_keys=True)
    estado[k] = nuevo


estado = cargar()
orden = " ".join(args)
if args[:2] == ["auth", "can-i"]:
    print("yes")
elif args[:2] == ["get", "secret"] and args[2] in os.environ.get("DOBLE_PROHIBIDOS", "").split(","):
    # Leer existe pero no se deja: lo que contesta un RBAC sin `get secrets`.
    print(f'Error from server (Forbidden): secrets "{args[2]}" is forbidden', file=sys.stderr)
    sys.exit(1)
elif args[0] == "get" and args[1] in ("secret", "configmap", "cronjob"):
    tipo = {"secret": "Secret", "configmap": "ConfigMap", "cronjob": "CronJob"}[args[1]]
    objeto = estado.get(clave(ns, tipo, args[2]))
    if objeto is None:
        if "--ignore-not-found" in args or salida == "name":
            sys.exit(0)
        print(f'Error from server (NotFound): {args[1]}s "{args[2]}" not found', file=sys.stderr)
        sys.exit(1)
    if salida == "json":
        print(json.dumps({**objeto, "metadata": {**objeto["metadata"], "namespace": ns}}))
    elif salida == "name":
        print(f"{args[1]}/{args[2]}")
    elif salida and "ELIMINACION_DESTINOS" in salida:
        print(objeto.get("data", {}).get("ELIMINACION_DESTINOS", ""), end="")
    elif salida and "spec.suspend" in salida:
        suspendido = objeto["spec"].get("suspend")
        print(f"{args[2]}=" + ("" if suspendido is None else str(suspendido).lower()), end="")
elif args[0] == "apply" and "--dry-run=server" in args:
    pass
elif args[0] == "apply" and args[-1] == "-":
    aplicar(estado, ns, json.load(sys.stdin))
elif args[0] == "apply":
    with open(args[-1], encoding="utf-8") as f:
        for documento in yaml.safe_load_all(f):
            if documento:
                aplicar(estado, ns, documento)
elif args[0] == "patch" and args[1] == "configmap":
    k = clave(ns, "ConfigMap", args[2])
    estado[k].setdefault("data", {}).update(json.loads(opcion("-p"))["data"])
elif args[0] == "logs":
    print({"analytics": "Consumiendo solapamientos v2 de RabbitMQ.",
           "notifications": "Escuchando notifications.dominio.v2"}.get(args[1].split("/")[-1], ""))
elif args[0] in ("rollout", "wait", "delete") or args[:2] == ["get", "pods"]:
    pass
else:
    print(f"orden no prevista por el doble: {orden}", file=sys.stderr)
    sys.exit(2)
if args[0] in ("apply", "patch") and "--dry-run=server" not in args:
    guardar(estado)
'''

KUBECTL_SH = """#!/usr/bin/env bash
exec "$DOBLE_PYTHON" "$DOBLE_DATOS/kubectl.py" "$@"
"""


def _b64(texto):
    return base64.b64encode(texto.encode()).decode()


def _secreto(nombre, **claves):
    return {"apiVersion": "v1", "kind": "Secret", "type": "Opaque", "metadata": {"name": nombre},
            "data": {c: _b64(v) for c, v in claves.items()}}


def _nucleo():
    """Lo que el guion lee del núcleo, con valores ficticios."""
    clave = "0f" * 32
    configmap = next(d for d in yaml.safe_load_all((RAIZ / "k8s/00-configuracion.yaml").read_text(encoding="utf-8"))
                     if d["kind"] == "ConfigMap" and d["metadata"]["name"] == "ojoalgasto")
    configmap = {"apiVersion": "v1", "kind": "ConfigMap", "metadata": {"name": "ojoalgasto"},
                 "data": {**configmap["data"], "ELIMINACION_DESTINOS": "subscriptions,notifications"}}
    objetos = [
        configmap,
        _secreto("ghcr", **{".dockerconfigjson": json.dumps({"auths": {"ghcr.io": {"auth": "eDp5"}}})}),
        _secreto("ojoalgasto", SECRET_KEY="s" * 64, ELIMINACION_INTERNA_SECRET="e" * 64,
                 CLAVES_CIFRADO="c" * 64, JWT_SECRET="j" * 64, POSTGRES_PASSWORD="p" * 64),
        _secreto("ojoalgasto-rabbitmq", RABBITMQ_URL=f"amqp://ojoalgasto:{clave}@rabbitmq:5672/"),
    ]
    for servicio in ("connectors", "analytics"):
        objetos.append(_secreto(f"ojoalgasto-bd-{servicio}",
                                DATABASE_URL=f"postgres://svc_{servicio}:{clave}@postgres:5432/suscripciones"))
    return {f"{NUCLEO}/{o['kind']}/{o['metadata']['name']}": o for o in objetos}


@pytest.fixture
def cluster(tmp_path):
    if BASH is None:
        pytest.skip("Requiere bash")
    assert SATELITE and SATELITE == _reparto("NS_CONNECTORS"), \
        "esta prueba existe porque connectors y analytics comparten namespace"
    binarios, datos = tmp_path / "bin", tmp_path / "datos"
    binarios.mkdir()
    datos.mkdir()
    doble = binarios / "kubectl"
    doble.write_text(KUBECTL_SH, encoding="utf-8", newline="\n")
    doble.chmod(doble.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    (datos / "kubectl.py").write_text(KUBECTL_PY, encoding="utf-8")
    (datos / "estado.json").write_text(json.dumps(_nucleo()), encoding="utf-8")
    sin_cluster = tmp_path / "sin-cluster"
    sin_cluster.write_text("", encoding="utf-8")
    registro = tmp_path / "kubectl.log"
    registro.write_text("", encoding="utf-8")
    entorno = {
        **os.environ,
        "PATH": str(binarios) + os.pathsep + os.environ["PATH"],
        "KUBECONFIG": str(sin_cluster),
        "SOLO_APLICAR": "1",
        "ETIQUETA": "prueba",
        "PAUSA_CONSUMIDOR": "1",
        "PLAZO_CONSUMIDOR": "10",
        "DOBLE_PYTHON": Path(sys.executable).as_posix(),
        "DOBLE_REGISTRO": registro.as_posix(),
        "DOBLE_DATOS": datos.as_posix(),
    }
    entorno.pop("SOLO_ENSAYAR", None)

    class Cluster:
        def intentar(self, servicio, **extra):
            """Corre el guion y devuelve cómo terminó, sin exigir que salga bien."""
            return subprocess.run([BASH, str(GUION), servicio], capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", env={**entorno, **extra}, timeout=180)

        def desplegar(self, servicio):
            resultado = self.intentar(servicio)
            assert resultado.returncode == 0, (servicio, resultado.stdout[-1500:], resultado.stderr[-1500:])
            return resultado

        def llamadas(self):
            return registro.read_text(encoding="utf-8").splitlines()

        def estado(self):
            return json.loads((datos / "estado.json").read_text(encoding="utf-8"))

        def sembrar(self, objeto, espacio=SATELITE):
            estado = self.estado()
            estado[f"{espacio}/{objeto['kind']}/{objeto['metadata']['name']}"] = objeto
            (datos / "estado.json").write_text(json.dumps(estado), encoding="utf-8")

        def kubectl(self, *args, entrada=None):
            return subprocess.run([BASH, str(doble), *args], input=entrada, capture_output=True, text=True,
                                  encoding="utf-8", env=entorno, timeout=60)

    return Cluster()


# ── Lo que vería un pod recreado ────────────────────────────────────────────

def _plantillas(objeto):
    if objeto["kind"] == "Deployment":
        return [objeto["spec"]["template"]["spec"]]
    if objeto["kind"] == "CronJob":
        return [objeto["spec"]["jobTemplate"]["spec"]["template"]["spec"]]
    return []


def _referencias(objeto):
    """(tipo, nombre, clave u None, opcional) de cada referencia del pod."""
    for plantilla in _plantillas(objeto):
        for contenedor in plantilla.get("initContainers", []) + plantilla.get("containers", []):
            for origen in contenedor.get("envFrom", []):
                for campo, tipo in (("configMapRef", "ConfigMap"), ("secretRef", "Secret")):
                    if campo in origen:
                        yield tipo, origen[campo]["name"], None, origen[campo].get("optional", False)
            for variable in contenedor.get("env", []):
                desde = variable.get("valueFrom", {})
                for campo, tipo in (("configMapKeyRef", "ConfigMap"), ("secretKeyRef", "Secret")):
                    if campo in desde:
                        ref = desde[campo]
                        yield tipo, ref["name"], ref["key"], ref.get("optional", False)


def _rotas(estado, espacio=SATELITE):
    """Lo que dejaría un pod recreado en CreateContainerConfigError."""
    rotas = []
    for k, objeto in estado.items():
        if not k.startswith(f"{espacio}/"):
            continue
        for tipo, nombre, llave, opcional in _referencias(objeto):
            destino = estado.get(f"{espacio}/{tipo}/{nombre}")
            falta = destino is None or (llave is not None and llave not in (destino.get("data") or {}))
            if falta and not opcional:
                rotas.append((objeto["metadata"]["name"], tipo, nombre, llave))
    return sorted(rotas)


def _del_servicio(estado, servicio):
    """Los Deployments y CronJobs de un servicio en el satélite."""
    return [o for k, o in estado.items() if k.startswith(f"{SATELITE}/")
            and o["kind"] in ("Deployment", "CronJob") and o["metadata"]["name"].startswith(servicio)]


def _claves_que_recibe(estado, servicio):
    """Las claves de Secret que terminan en el entorno de los pods de un servicio."""
    recibidas = set()
    for objeto in _del_servicio(estado, servicio):
        for tipo, nombre, llave, _ in _referencias(objeto):
            if tipo != "Secret":
                continue
            if llave is not None:
                recibidas.add(llave)
            else:
                recibidas |= set((estado.get(f"{SATELITE}/Secret/{nombre}") or {}).get("data") or {})
    return recibidas


def _datos(estado, tipo, nombre):
    return set((estado.get(f"{SATELITE}/{tipo}/{nombre}") or {}).get("data") or {})


# ── El doble se porta como kubectl apply ────────────────────────────────────

def test_el_doble_reproduce_el_incidente_del_29_11(cluster):
    """Si el doble no borrara lo que deja de declararse, las pruebas de abajo
    pasarían también con el diseño viejo."""
    def aplicar(*claves):
        secreto = _secreto("ojoalgasto", **{c: "x" for c in claves})
        resultado = cluster.kubectl("apply", "-n", SATELITE, "-f", "-", entrada=json.dumps(secreto))
        assert resultado.returncode == 0, resultado.stderr

    aplicar("SECRET_KEY", "ELIMINACION_INTERNA_SECRET", "CLAVES_CIFRADO")   # connectors
    aplicar("SECRET_KEY", "ELIMINACION_INTERNA_SECRET")                     # analytics
    assert _datos(cluster.estado(), "Secret", "ojoalgasto") == {"SECRET_KEY", "ELIMINACION_INTERNA_SECRET"}


def test_lo_que_entro_por_patch_no_lo_borra_un_apply(cluster):
    """Así quedó reparado en el cluster el 30-11: `kubectl patch` devolvió la
    clave sin tocar la última configuración aplicada."""
    def aplicar():
        resultado = cluster.kubectl("apply", "-n", SATELITE, "-f", "-",
                                    entrada=json.dumps(_secreto("ojoalgasto", SECRET_KEY="x")))
        assert resultado.returncode == 0, resultado.stderr

    aplicar()
    # Lo que deja un `kubectl patch`: la clave en `data`, sin pasar por la
    # última configuración aplicada.
    parchado = cluster.estado()[f"{SATELITE}/Secret/ojoalgasto"]
    parchado["data"]["CLAVES_CIFRADO"] = _b64("c")
    cluster.sembrar(parchado)
    aplicar()
    assert _datos(cluster.estado(), "Secret", "ojoalgasto") == {"SECRET_KEY", "CLAVES_CIFRADO"}


# ── El guion real ───────────────────────────────────────────────────────────

def test_connectors_y_despues_analytics_no_rompe_al_worker(cluster):
    cluster.desplegar("connectors")
    assert _rotas(cluster.estado()) == []
    cluster.desplegar("analytics")
    estado = cluster.estado()

    # Un worker recreado ahora encuentra todo lo que pide.
    assert _rotas(estado) == []
    assert {"CLAVES_CIFRADO", "SECRET_KEY"} <= _claves_que_recibe(estado, "connectors-worker")
    # Cada uno con lo suyo, y analytics sin las claves de cifrado.
    assert _datos(estado, "Secret", "ojoalgasto-connectors") == {
        "SECRET_KEY", "ELIMINACION_INTERNA_SECRET", "CLAVES_CIFRADO"}
    assert _datos(estado, "Secret", "ojoalgasto-analytics") == {"SECRET_KEY", "ELIMINACION_INTERNA_SECRET"}
    assert "CLAVES_CIFRADO" not in _claves_que_recibe(estado, "analytics")
    # Lo que se queda en el núcleo no cruza a ninguno.
    for servicio in ("connectors", "analytics"):
        assert not {"JWT_SECRET", "POSTGRES_PASSWORD"} & _datos(estado, "Secret", f"ojoalgasto-{servicio}")
    # Ningún pod del satélite lee ya el ConfigMap o el Secret compartidos.
    for objeto in _del_servicio(estado, "connectors") + _del_servicio(estado, "analytics"):
        assert not [r for r in _referencias(objeto) if r[1] == "ojoalgasto"], objeto["metadata"]["name"]


def test_analytics_connectors_analytics_es_idempotente(cluster):
    cluster.desplegar("analytics")
    assert _rotas(cluster.estado()) == []
    cluster.desplegar("connectors")
    assert _rotas(cluster.estado()) == []
    antes = cluster.estado()
    cluster.desplegar("analytics")
    despues = cluster.estado()

    assert _rotas(despues) == []
    assert "CLAVES_CIFRADO" not in _claves_que_recibe(despues, "analytics")
    assert "CLAVES_CIFRADO" in _claves_que_recibe(despues, "connectors-worker")
    # Volver a desplegar analytics no toca nada de connectors.
    de_connectors = lambda e: {k: v for k, v in e.items()
                               if k.startswith(f"{SATELITE}/") and "connectors" in k}
    assert de_connectors(despues) == de_connectors(antes)
    assert de_connectors(despues)  # que la comparación no sea entre dos vacíos

    # Y repetirlo otra vez no cambia nada del satélite. (Entre el primero y
    # el segundo sí cambian URL_ANALYTICS, URL_CONNECTORS y
    # ELIMINACION_DESTINOS en ojoalgasto-analytics: son copia del núcleo, y
    # el despliegue de connectors parchó el núcleo en medio.)
    cluster.desplegar("analytics")
    satelite = lambda e: {k: v for k, v in e.items() if k.startswith(f"{SATELITE}/")}
    assert satelite(cluster.estado()) == satelite(despues)


def test_cada_servicio_lee_su_propio_configmap(cluster):
    """ALLOWED_HOSTS lleva el nombre calificado del servicio: con un solo
    ConfigMap, el último despliegue dejaba solo el suyo."""
    cluster.desplegar("connectors")
    cluster.desplegar("analytics")
    estado = cluster.estado()
    hosts = lambda nombre: estado[f"{SATELITE}/ConfigMap/{nombre}"]["data"]["ALLOWED_HOSTS"].split(",")
    assert f"connectors.{SATELITE}" in hosts("ojoalgasto-connectors")
    assert f"analytics.{SATELITE}" in hosts("ojoalgasto-analytics")
    assert f"connectors.{SATELITE}" not in hosts("ojoalgasto-analytics")


def test_el_objeto_compartido_de_antes_no_se_toca(cluster):
    """El estado real del 30-11: el `ojoalgasto` compartido sigue en el
    satélite y el worker que corre hoy lo lee. Desplegar con el diseño nuevo
    no lo cambia, así que el worker viejo sigue pudiendo reiniciarse hasta
    que su propio despliegue lo mueva a `ojoalgasto-connectors`."""
    viejo = _secreto("ojoalgasto", SECRET_KEY="s", ELIMINACION_INTERNA_SECRET="e", CLAVES_CIFRADO="c")
    cluster.sembrar(viejo)
    cluster.desplegar("analytics")
    assert cluster.estado()[f"{SATELITE}/Secret/ojoalgasto"] == viejo


def test_el_nucleo_queda_apuntando_a_analytics(cluster):
    cluster.desplegar("analytics")
    datos = cluster.estado()[f"{NUCLEO}/ConfigMap/ojoalgasto"]["data"]
    assert datos["URL_ANALYTICS"] == f"http://analytics.{SATELITE}:8004"
    assert datos["ELIMINACION_DESTINOS"].split(",") == ["subscriptions", "notifications", "analytics"]


# ── La clave de Gemini (ojoalgasto-ia) ──────────────────────────────────────
# Revisión de #250: el guion tomaba un Secret que no se pudo leer por uno que
# no existe y seguía. Sin la clave analytics funciona; con un error, no se sabe.

def _aplico_manifiestos(llamadas):
    """El apply de verdad de los manifiestos (no el ensayo ni los secretos por tubería)."""
    return [l for l in llamadas if l.startswith(f"apply -n {SATELITE} -f ")
            and "--dry-run" not in l and not l.endswith(" -")]


def test_si_no_se_puede_leer_la_clave_de_ia_se_detiene_antes_de_copiar_o_aplicar(cluster):
    resultado = cluster.intentar("analytics", DOBLE_PROHIBIDOS="ojoalgasto-ia")

    assert resultado.returncode != 0
    assert "Forbidden" in resultado.stderr, "el error de kubectl tiene que quedar a la vista"
    assert "No se pudo leer el Secret ojoalgasto-ia" in resultado.stderr
    llamadas = cluster.llamadas()
    assert not _aplico_manifiestos(llamadas)
    assert not any(l.startswith(f"patch configmap ojoalgasto -n {NUCLEO}") for l in llamadas)
    assert not [k for k in cluster.estado() if k.startswith(f"{SATELITE}/")], "se copió algo al satélite"


def test_sin_la_clave_de_ia_analytics_se_despliega_igual(cluster):
    resultado = cluster.desplegar("analytics")

    assert "ojoalgasto-ia: no existe" in resultado.stderr
    assert f"{SATELITE}/Secret/ojoalgasto-ia" not in cluster.estado()
    assert any(l.startswith(f"get secret ojoalgasto-ia -n {NUCLEO}") and "--ignore-not-found" in l
               for l in cluster.llamadas())


def test_con_la_clave_de_ia_se_copia_solo_gemini_api_key(cluster):
    cluster.sembrar(_secreto("ojoalgasto-ia", GEMINI_API_KEY="g" * 39, OTRA_CLAVE="o" * 10), espacio=NUCLEO)

    cluster.desplegar("analytics")

    estado = cluster.estado()
    assert _datos(estado, "Secret", "ojoalgasto-ia") == {"GEMINI_API_KEY"}
    assert "GEMINI_API_KEY" in _claves_que_recibe(estado, "analytics")
    assert _rotas(estado) == []
