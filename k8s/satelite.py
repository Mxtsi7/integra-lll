#!/usr/bin/env python3
"""Adapta un ConfigMap o un Secret del núcleo para un namespace satélite.

El sistema no cabe en la cuota de un solo namespace (12 pods), así que algunos
servicios corren en el namespace de otro integrante. Esos servicios siguen
usando el PostgreSQL, el RabbitMQ y el Redis del núcleo, y para eso necesitan
dos cosas que este módulo resuelve:

1. **Nombres calificados.** Dentro del núcleo los servicios se hablan por el
   nombre corto del Service (`postgres`). Desde otro namespace ese nombre no
   resuelve: hay que escribir `postgres.<namespace del núcleo>`.
2. **Solo lo que el servicio usa.** Un Secret se traslada con una lista
   explícita de claves. Lo que no está en la lista no viaja: el satélite no
   recibe la clave administradora de PostgreSQL ni el secreto de los JWT.

Lee el objeto en JSON por la entrada estándar y escribe el adaptado por la
salida, para encadenarlo entre dos `kubectl` sin que un valor toque el disco,
la línea de comandos ni la pantalla:

    kubectl get secret ojoalgasto-rabbitmq -n NUCLEO -o json \\
      | python k8s/satelite.py secreto --nucleo NUCLEO --claves RABBITMQ_URL \\
      | kubectl apply -n SATELITE -f -

3. **Los CronJobs conservan su estado.** Cada uno llega suspendido la primera
   vez (`suspend: true` en su manifiesto), y alguien lo habilita a mano cuando
   corresponde. Volver a aplicar el manifiesto tal cual lo suspendía de nuevo:
   el 29-11-2026 un despliegue dejó sin correos de alertas y sin purga a dos
   CronJobs que estaban activos. `cronjobs` lista los CronJobs de los
   manifiestos y `suspension` deja en `suspend: false` los que ya estaban
   activos en el satélite. Los dos trabajan sobre el archivo de manifiestos ya
   armado, que no tiene secretos.

4. **Cada servicio tiene su propia configuración en el satélite.** En el
   núcleo todos leen el ConfigMap y el Secret `ojoalgasto`. En un satélite
   pueden convivir dos servicios (connectors y analytics en el mismo
   namespace), y cada uno trasladaba al MISMO `ojoalgasto` solo sus claves:
   `kubectl apply` borra del objeto lo que la vez anterior declaró y ahora no
   declara, así que desplegar analytics le quitaba a connectors su
   `CLAVES_CIFRADO` (pasó el 29-11-2026). Ahora cada uno se traslada como
   `ojoalgasto-<servicio>` (`--nombre`), y `referencias` reescribe hacia ese
   nombre las referencias de los manifiestos ya armados. Los archivos de
   `k8s/tandas/` no cambian: también se aplican en el núcleo.

Solo usa la biblioteca estándar.
"""
import argparse
import base64
import json
import re
import sys

# Lo que vive en el núcleo y un satélite puede necesitar alcanzar.
SERVICIOS_DEL_NUCLEO = frozenset({"postgres", "rabbitmq", "redis", "auth", "subscriptions", "gateway"})

_NAMESPACE = re.compile(r"^[a-z0-9]([-a-z0-9]{0,61}[a-z0-9])?$")
# esquema://[usuario[:clave]@]host[:puerto][resto]
_URL = re.compile(r"^(?P<esquema>[a-z][a-z0-9+.-]*://)(?P<credencial>[^/@]*@)?(?P<host>[^/:@?#]+)(?P<resto>.*)$", re.S)


class Rechazo(ValueError):
    """El objeto no se puede trasladar tal como viene."""


def validar_namespace(nombre):
    if not isinstance(nombre, str) or not _NAMESPACE.match(nombre):
        raise Rechazo(f"Nombre de namespace inválido: {nombre!r}")
    return nombre


def calificar(valor, nucleo):
    """Devuelve `valor` con el host calificado si es una URL hacia el núcleo.

    Solo toca un host que sea EXACTAMENTE el nombre corto de un servicio del
    núcleo. Un host ya calificado, uno externo o un texto que no es URL
    vuelven sin cambios: aplicar esto dos veces da lo mismo que aplicarlo una.
    """
    if not isinstance(valor, str):
        return valor
    partes = _URL.match(valor)
    if not partes or partes["host"] not in SERVICIOS_DEL_NUCLEO:
        return valor
    return f"{partes['esquema']}{partes['credencial'] or ''}{partes['host']}.{nucleo}{partes['resto']}"


def _metadatos(objeto, nombre=None):
    """Nombre y etiquetas; nada del namespace de origen.

    `resourceVersion`, `uid`, `namespace`, `ownerReferences` y las anotaciones
    (incluida la última configuración aplicada, que en un Secret trae los
    valores) pertenecen al objeto del núcleo y no se copian.
    """
    origen = objeto.get("metadata") or {}
    if not origen.get("name"):
        raise Rechazo("El objeto no trae nombre")
    limpio = {"name": nombre or origen["name"]}
    if origen.get("labels"):
        limpio["labels"] = dict(origen["labels"])
    return limpio


def configmap_para_satelite(configmap, nucleo, satelite, servicio, nombre=None):
    """El ConfigMap del núcleo, apuntando al núcleo desde afuera."""
    validar_namespace(nucleo)
    validar_namespace(satelite)
    if configmap.get("kind") != "ConfigMap":
        raise Rechazo(f"Se esperaba un ConfigMap y llegó {configmap.get('kind')!r}")
    if nucleo == satelite:
        raise Rechazo("El satélite no puede ser el mismo namespace que el núcleo")
    datos = {clave: calificar(valor, nucleo) for clave, valor in (configmap.get("data") or {}).items()}
    # El gateway llega al servicio por su nombre calificado, y Django rechaza
    # con 400 un Host que no conoce. El nombre corto ya lo agrega cada
    # servicio en su configuración; acá van las formas con namespace.
    anfitriones = [h for h in datos.get("ALLOWED_HOSTS", "").split(",") if h]
    for forma in (f"{servicio}.{satelite}", f"{servicio}.{satelite}.svc", f"{servicio}.{satelite}.svc.cluster.local"):
        if forma not in anfitriones:
            anfitriones.append(forma)
    datos["ALLOWED_HOSTS"] = ",".join(anfitriones)
    return {"apiVersion": "v1", "kind": "ConfigMap", "metadata": _metadatos(configmap, nombre), "data": datos}


def secreto_para_satelite(secreto, nucleo, claves, nombre=None):
    """Un Secret del núcleo reducido a `claves`, con sus URL calificadas."""
    validar_namespace(nucleo)
    if secreto.get("kind") != "Secret":
        raise Rechazo(f"Se esperaba un Secret y llegó {secreto.get('kind')!r}")
    if not claves:
        raise Rechazo("Hay que nombrar las claves que se trasladan; no se copia un Secret entero")
    origen = secreto.get("data") or {}
    faltan = [clave for clave in claves if clave not in origen]
    if faltan:
        # Se nombran las claves, nunca los valores.
        raise Rechazo(f"El Secret {secreto['metadata']['name']} no tiene: {', '.join(faltan)}")
    datos = {}
    for clave in claves:
        crudo = base64.b64decode(origen[clave])
        try:
            texto = crudo.decode("utf-8")
        except UnicodeDecodeError:
            datos[clave] = origen[clave]  # binario: viaja tal cual
            continue
        datos[clave] = base64.b64encode(calificar(texto, nucleo).encode("utf-8")).decode("ascii")
    return {"apiVersion": "v1", "kind": "Secret", "metadata": _metadatos(secreto, nombre),
            "type": secreto.get("type", "Opaque"), "data": datos}


# ── El estado de los CronJobs ────────────────────────────────────────────────
# Los manifiestos son nuestros y tienen una forma fija: documentos separados
# por `---`, `kind:` y `metadata:` en la columna 0, el nombre con dos espacios
# debajo de `metadata:` y `suspend:` con dos espacios debajo de `spec:`. Se
# leen con expresiones regulares para no depender de PyYAML en el PC que
# despliega. Si un CronJob no tiene exactamente UNA línea `  suspend:`, se
# rechaza: mejor abortar que dejar pasar en silencio el estado equivocado.

_SEPARADOR = re.compile(r"^---[ \t]*\r?$", re.M)
_ES_CRONJOB = re.compile(r"^kind:[ \t]*CronJob[ \t]*\r?$", re.M)
_NOMBRE = re.compile(r"^metadata:[ \t]*\r?\n(?:[ \t]+.*\n)*?[ \t]{2}name:[ \t]*([a-z0-9]([-a-z0-9]*[a-z0-9])?)[ \t]*\r?$", re.M)
_SUSPEND = re.compile(r"^(  suspend:[ \t]*)(true|false)([ \t]*\r?)$", re.M)


def _documentos(texto):
    """Los documentos del archivo, con sus separadores, para volver a unirlos igual."""
    partes, inicio = [], 0
    for separador in _SEPARADOR.finditer(texto):
        partes.append(texto[inicio:separador.start()])
        partes.append(separador.group(0))
        inicio = separador.end()
    partes.append(texto[inicio:])
    return partes


def _cronjob(documento):
    """El nombre del CronJob que define el documento, o None si no es uno."""
    if not _ES_CRONJOB.search(documento):
        return None
    nombre = _NOMBRE.search(documento)
    if not nombre:
        raise Rechazo("Un CronJob de los manifiestos no trae metadata.name")
    if len(_SUSPEND.findall(documento)) != 1:
        raise Rechazo(f"El CronJob {nombre.group(1)} tiene que tener exactamente una línea 'suspend:' en spec")
    return nombre.group(1)


def cronjobs_de(texto):
    """Los nombres de los CronJobs que definen los manifiestos, en orden."""
    return [nombre for nombre in map(_cronjob, _documentos(texto)) if nombre]


def conservar_activos(texto, activos):
    """Los manifiestos con `suspend: false` en los CronJobs que ya estaban activos.

    Un CronJob que no está en `activos` queda como dice su manifiesto: si es
    nuevo, llega suspendido; si estaba suspendido, sigue así. Nombrar uno que
    no está en los manifiestos es un error de quien llama, y se rechaza.
    """
    activos = set(activos)
    desconocidos = activos - set(cronjobs_de(texto))
    if desconocidos:
        raise Rechazo(f"No están en los manifiestos: {', '.join(sorted(desconocidos))}")
    partes = []
    for documento in _documentos(texto):
        if _cronjob(documento) in activos:
            documento = _SUSPEND.sub(lambda m: f"{m.group(1)}false{m.group(3)}", documento)
        partes.append(documento)
    return "".join(partes)


# ── Las referencias a la configuración global ───────────────────────────────
# Las dos formas en que los manifiestos de `k8s/tandas/` nombran la
# configuración global, en una línea cada una. Cualquier otra mención de
# `name: ojoalgasto` es una forma que esto no conoce: se rechaza en vez de
# dejarla apuntando al objeto compartido.
GLOBAL = "ojoalgasto"
_REFERENCIA = re.compile(
    r"(?P<antes>(?:configMapRef|secretKeyRef):\s*\{\s*name:\s*)" + GLOBAL + r"(?P<despues>\s*[,}])")
_MENCION = re.compile(r"\bname:\s*[\"']?" + GLOBAL + r"[\"']?\s*(?:[,}]|$)")
_SERVICIO = re.compile(r"^[a-z][a-z0-9-]{0,40}$")


def nombre_propio(servicio):
    """El nombre del ConfigMap y del Secret de un servicio en su satélite."""
    if not isinstance(servicio, str) or not _SERVICIO.match(servicio):
        raise Rechazo(f"Nombre de servicio inválido: {servicio!r}")
    return f"{GLOBAL}-{servicio}"


def referencias_propias(texto, servicio):
    """`texto` con sus referencias a `ojoalgasto` apuntando a las del servicio.

    Solo toca `configMapRef` y `secretKeyRef` con el nombre exacto: las
    etiquetas (`part-of: ojoalgasto`) y los demás Secrets (`ojoalgasto-rabbitmq`)
    quedan igual. Los comentarios no cuentan.
    """
    propio = nombre_propio(servicio)
    lineas = texto.splitlines(keepends=True)
    for i, linea in enumerate(lineas):
        codigo = linea.split("#", 1)[0]
        nuevo = _REFERENCIA.sub(lambda m: m["antes"] + propio + m["despues"], codigo)
        if _MENCION.search(nuevo):
            raise Rechazo(f"Línea {i + 1}: una referencia a {GLOBAL} con una forma que no se reescribe")
        lineas[i] = nuevo + linea[len(codigo):]
    return "".join(lineas)


def _referencias_en_archivo(opciones):
    with open(opciones.archivo, encoding="utf-8", newline="") as archivo:
        texto = archivo.read()
    nuevo = referencias_propias(texto, opciones.servicio)
    with open(opciones.archivo, "w", encoding="utf-8", newline="") as archivo:
        archivo.write(nuevo)


def _cronjobs_en_archivo(opciones):
    with open(opciones.archivo, encoding="utf-8", newline="") as archivo:
        texto = archivo.read()
    if opciones.tipo == "cronjobs":
        sys.stdout.write("".join(f"{nombre}\n" for nombre in cronjobs_de(texto)))
        return
    nuevo = conservar_activos(texto, [n for n in opciones.activos.split(",") if n])
    with open(opciones.archivo, "w", encoding="utf-8", newline="") as archivo:
        archivo.write(nuevo)


def main(argv=None):
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("tipo", choices=["configmap", "secreto", "cronjobs", "suspension", "referencias"])
    analizador.add_argument("--nucleo")
    analizador.add_argument("--satelite")
    analizador.add_argument("--servicio")
    analizador.add_argument("--claves", default="")
    analizador.add_argument("--nombre", help="configmap y secreto: el nombre en el satélite")
    analizador.add_argument("--archivo", help="cronjobs, suspension y referencias: el archivo de manifiestos armado")
    analizador.add_argument("--activos", default="", help="suspension: los CronJobs que ya estaban activos")
    opciones = analizador.parse_args(argv)
    if opciones.tipo == "referencias":
        if not opciones.archivo or not opciones.servicio:
            sys.exit("referencias requiere --archivo y --servicio")
        try:
            _referencias_en_archivo(opciones)
        except (Rechazo, OSError) as error:
            sys.exit(f"No se reescriben las referencias: {error}")
        return
    if opciones.tipo in ("cronjobs", "suspension"):
        if not opciones.archivo:
            sys.exit(f"{opciones.tipo} requiere --archivo")
        try:
            _cronjobs_en_archivo(opciones)
        except (Rechazo, OSError) as error:
            sys.exit(f"No se conserva el estado de los CronJobs: {error}")
        return
    if not opciones.nucleo:
        sys.exit("configmap y secreto requieren --nucleo")
    try:
        objeto = json.load(sys.stdin)
        if opciones.tipo == "configmap":
            if not opciones.satelite or not opciones.servicio:
                raise Rechazo("configmap requiere --satelite y --servicio")
            salida = configmap_para_satelite(objeto, opciones.nucleo, opciones.satelite, opciones.servicio,
                                             opciones.nombre)
        else:
            salida = secreto_para_satelite(objeto, opciones.nucleo,
                                           [c for c in opciones.claves.split(",") if c], opciones.nombre)
    except (Rechazo, json.JSONDecodeError, KeyError) as error:
        # El mensaje nunca incluye el contenido leído: podría ser un Secret.
        sys.exit(f"No se traslada: {error if isinstance(error, Rechazo) else type(error).__name__}")
    json.dump(salida, sys.stdout)


if __name__ == "__main__":
    main()
