"""`desplegar-satelite.sh` conserva el estado de los CronJobs que ya existen.

El 29-11-2026 un despliegue normal de los satélites dejó suspendidos
`generar-alertas` (que mandaba correos cada hora) y `purgar-archivos`: sus
manifiestos dicen `suspend: true`, para que la PRIMERA vez lleguen sin correr,
y el guion los aplicaba tal cual en cada despliegue.

Ahora el guion lee el estado vivo de cada CronJob antes de aplicar:

    no existe            llega como dice el manifiesto (suspendido)
    suspendido           sigue suspendido
    activo               sigue activo
    no se pudo leer      no se despliega

Dos capas de pruebas: las funciones de `k8s/satelite.py` contra los
manifiestos reales, y el guion REAL entero con un `kubectl` doble (como en
`test_satelite_espera_consumidor.py`), que contesta el estado del CronJob y
guarda lo que se le pide aplicar. Ningún cluster se toca: el doble va primero
en el PATH y `KUBECONFIG` apunta a un archivo vacío.
"""
import base64
import importlib.util
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess

import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[2]
GUION = RAIZ / "k8s/desplegar-satelite.sh"
BASH = shutil.which("bash")


@pytest.fixture(scope="module")
def satelite():
    spec = importlib.util.spec_from_file_location("satelite", RAIZ / "k8s/satelite.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _manifiesto(nombre):
    return (RAIZ / "k8s/tandas" / nombre).read_text(encoding="utf-8")


def _suspend(texto, cronjob):
    return next(d for d in yaml.safe_load_all(texto)
                if d and d["kind"] == "CronJob" and d["metadata"]["name"] == cronjob)["spec"]["suspend"]


# ── las funciones, contra los manifiestos reales ────────────────────────────

@pytest.mark.parametrize("archivo, esperados", [
    ("alertas-notifications.yaml", ["generar-alertas"]),
    ("worker-connectors.yaml", ["purgar-archivos"]),
    ("notifications.yaml", []),
    ("connectors.yaml", []),
])
def test_encuentra_los_cronjobs_de_cada_manifiesto(satelite, archivo, esperados):
    assert satelite.cronjobs_de(_manifiesto(archivo)) == esperados


@pytest.mark.parametrize("archivo, cronjob", [
    ("alertas-notifications.yaml", "generar-alertas"),
    ("worker-connectors.yaml", "purgar-archivos"),
])
def test_todo_cronjob_de_tanda_llega_suspendido_la_primera_vez(satelite, archivo, cronjob):
    """La regla que se conserva: lo que no existía no arranca solo."""
    texto = _manifiesto(archivo)
    assert _suspend(texto, cronjob) is True
    assert satelite.conservar_activos(texto, []) == texto


@pytest.mark.parametrize("archivo, cronjob", [
    ("alertas-notifications.yaml", "generar-alertas"),
    ("worker-connectors.yaml", "purgar-archivos"),
])
def test_el_activo_queda_activo_y_nada_mas_cambia(satelite, archivo, cronjob):
    texto = _manifiesto(archivo)
    nuevo = satelite.conservar_activos(texto, [cronjob])

    assert _suspend(nuevo, cronjob) is False
    # Una sola línea distinta: la de `suspend`. Los comentarios que hablan de
    # `"suspend":false` y el resto de los documentos quedan iguales.
    distintas = [(a, b) for a, b in zip(texto.splitlines(), nuevo.splitlines()) if a != b]
    assert distintas == [("  suspend: true", "  suspend: false")]
    assert satelite.conservar_activos(nuevo, [cronjob]) == nuevo


def test_con_varios_documentos_solo_cambia_el_nombrado(satelite):
    armado = "---\n" + _manifiesto("notifications.yaml") + "---\n" + _manifiesto("alertas-notifications.yaml") \
        + "---\n" + _manifiesto("worker-connectors.yaml")
    nuevo = satelite.conservar_activos(armado, ["purgar-archivos"])

    assert _suspend(nuevo, "purgar-archivos") is False
    assert _suspend(nuevo, "generar-alertas") is True
    assert len(list(yaml.safe_load_all(nuevo))) == len(list(yaml.safe_load_all(armado)))


def test_respeta_los_fines_de_linea_de_windows(satelite):
    texto = _manifiesto("alertas-notifications.yaml").replace("\n", "\r\n")
    nuevo = satelite.conservar_activos(texto, ["generar-alertas"])
    assert "\r\n  suspend: false\r\n" in nuevo
    assert nuevo.count("\r\n") == texto.count("\r\n")


def test_nombrar_un_cronjob_que_no_esta_se_rechaza(satelite):
    with pytest.raises(satelite.Rechazo, match="generar-alertas"):
        satelite.conservar_activos(_manifiesto("worker-connectors.yaml"), ["generar-alertas"])


@pytest.mark.parametrize("cambio", [
    lambda t: t.replace("  suspend: true\n", ""),
    lambda t: t.replace("  suspend: true\n", "  suspend: true\n  suspend: true\n"),
])
def test_un_cronjob_sin_una_linea_suspend_clara_se_rechaza(satelite, cambio):
    """Si alguien cambia la forma del manifiesto, mejor abortar que dejar
    pasar en silencio un estado equivocado."""
    with pytest.raises(satelite.Rechazo, match="suspend"):
        satelite.cronjobs_de(cambio(_manifiesto("worker-connectors.yaml")))


def test_la_orden_reescribe_el_archivo_en_su_lugar(satelite, tmp_path, capsys):
    archivo = tmp_path / "manifiestos.yaml"
    archivo.write_bytes(_manifiesto("alertas-notifications.yaml").encode("utf-8"))

    satelite.main(["cronjobs", "--archivo", str(archivo)])
    assert capsys.readouterr().out == "generar-alertas\n"

    satelite.main(["suspension", "--archivo", str(archivo), "--activos", "generar-alertas"])
    assert _suspend(archivo.read_text(encoding="utf-8"), "generar-alertas") is False


def test_la_orden_falla_sin_tocar_el_archivo(satelite, tmp_path):
    archivo = tmp_path / "manifiestos.yaml"
    original = _manifiesto("alertas-notifications.yaml").encode("utf-8")
    archivo.write_bytes(original)

    with pytest.raises(SystemExit) as salida:
        satelite.main(["suspension", "--archivo", str(archivo), "--activos", "purgar-archivos"])
    assert "No se conserva" in str(salida.value)
    assert archivo.read_bytes() == original


# ── el guion real, con un kubectl doble ─────────────────────────────────────

KUBECTL_DOBLE = r"""#!/usr/bin/env bash
# Doble de kubectl. Anota cada llamada y guarda lo que se le pide aplicar.
printf '%s\n' "$*" >> "$DOBLE_REGISTRO"
ultimo="${!#}"
case "$*" in
  "auth can-i "*) echo yes ;;
  "get configmap ojoalgasto -n "*" -o json") cat "$DOBLE_DATOS/configmap.json" ;;
  "get configmap ojoalgasto -n "*" -o jsonpath="*) printf 'subscriptions' ;;
  "get secret "*" -o json") cat "$DOBLE_DATOS/secreto-$3.json" ;;
  "get cronjob "*)
    case "$DOBLE_CRONJOB" in
      activo) printf '%s=false' "$3" ;;
      suspendido) printf '%s=true' "$3" ;;
      sin-campo) printf '%s=' "$3" ;;
      ausente) : ;;
      error) echo "error: You must be logged in to the server" >&2; exit 1 ;;
    esac ;;
  "wait "*) exit 0 ;;
  "logs "*) echo "Escuchando notifications.dominio.v2" ;;
  "apply "*"-f -") cat > /dev/null ;;
  "apply "*"--dry-run=server -f "*) cp "$ultimo" "$DOBLE_DATOS/ensayado.yaml" ;;
  "apply "*"-f "*) cp "$ultimo" "$DOBLE_DATOS/aplicado.yaml" ;;
  *) : ;;
esac
"""


def _b64(texto):
    return base64.b64encode(texto.encode()).decode()


def _secreto(nombre, **claves):
    return {"apiVersion": "v1", "kind": "Secret", "type": "Opaque",
            "metadata": {"name": nombre, "namespace": "student-forellana"},
            "data": {clave: _b64(valor) for clave, valor in claves.items()}}


@pytest.fixture
def desplegar(tmp_path):
    if BASH is None:
        pytest.skip("Requiere bash")
    binarios, datos = tmp_path / "bin", tmp_path / "datos"
    binarios.mkdir()
    datos.mkdir()
    doble = binarios / "kubectl"
    doble.write_text(KUBECTL_DOBLE, encoding="utf-8", newline="\n")
    doble.chmod(doble.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    configmap = next(d for d in yaml.safe_load_all(
        (RAIZ / "k8s/00-configuracion.yaml").read_text(encoding="utf-8"))
        if d["kind"] == "ConfigMap" and d["metadata"]["name"] == "ojoalgasto")
    (datos / "configmap.json").write_text(json.dumps(configmap), encoding="utf-8")
    clave = "0f" * 32
    for secreto in (
        _secreto("ghcr", **{".dockerconfigjson": json.dumps({"auths": {"ghcr.io": {"auth": "eDp5"}}})}),
        _secreto("ojoalgasto", SECRET_KEY="s" * 64, ELIMINACION_INTERNA_SECRET="e" * 64, JWT_SECRET="j" * 64),
        _secreto("ojoalgasto-bd-notifications",
                 DATABASE_URL=f"postgres://svc_notifications:{clave}@postgres:5432/suscripciones"),
        _secreto("ojoalgasto-rabbitmq", RABBITMQ_URL=f"amqp://ojoalgasto:{clave}@rabbitmq:5672/"),
    ):
        (datos / f"secreto-{secreto['metadata']['name']}.json").write_text(json.dumps(secreto), encoding="utf-8")

    sin_cluster = tmp_path / "sin-cluster"
    sin_cluster.write_text("", encoding="utf-8")
    registro = tmp_path / "kubectl.log"
    registro.write_text("", encoding="utf-8")
    base = {
        **os.environ,
        "PATH": str(binarios) + os.pathsep + os.environ["PATH"],
        "KUBECONFIG": str(sin_cluster),
        "SOLO_APLICAR": "1",
        "ETIQUETA": "prueba",
        "PAUSA_CONSUMIDOR": "1",
        "PLAZO_CONSUMIDOR": "10",
        "DOBLE_REGISTRO": registro.as_posix(),
        "DOBLE_DATOS": datos.as_posix(),
    }
    base.pop("SOLO_ENSAYAR", None)

    def ejecutar(estado, **extra):
        resultado = subprocess.run([BASH, str(GUION), "notifications"], capture_output=True, text=True,
                                   encoding="utf-8", errors="replace",
                                   env={**base, "DOBLE_CRONJOB": estado, **extra}, timeout=120)
        llamadas = registro.read_text(encoding="utf-8").splitlines()
        leer = lambda nombre: (datos / nombre).read_text(encoding="utf-8") if (datos / nombre).exists() else None
        return resultado, llamadas, leer("ensayado.yaml"), leer("aplicado.yaml")

    return ejecutar


@pytest.mark.parametrize("estado, esperado, aviso", [
    ("activo", False, "generar-alertas: activo, sigue activo"),
    ("sin-campo", False, "generar-alertas: activo, sigue activo"),
    ("suspendido", True, "generar-alertas: suspendido, sigue suspendido"),
    ("ausente", True, "generar-alertas: nuevo, llega suspendido"),
])
def test_el_despliegue_aplica_el_cronjob_con_el_estado_que_tenia(desplegar, estado, esperado, aviso):
    resultado, llamadas, ensayado, aplicado = desplegar(estado)

    assert resultado.returncode == 0, resultado.stderr[-800:]
    assert aviso in resultado.stdout
    assert any(l.startswith("get cronjob generar-alertas -n student-maximiliano-saez-cd928ab3cf06 --ignore-not-found")
               for l in llamadas)
    # Lo que se valida contra el servidor es lo mismo que se aplica.
    assert _suspend(ensayado, "generar-alertas") is esperado
    assert _suspend(aplicado, "generar-alertas") is esperado


def test_si_no_se_puede_leer_el_estado_no_se_despliega_ni_se_copian_secretos(desplegar):
    resultado, llamadas, ensayado, aplicado = desplegar("error")

    assert resultado.returncode == 1
    assert "no se decide su estado" in resultado.stderr
    assert (ensayado, aplicado) == (None, None)
    assert not any(l.startswith("apply ") for l in llamadas)
    # Lo único que se leyó del Secret global fue para comprobar que existía.
    assert not any(l.startswith("get secret ") and l.endswith("-o json") for l in llamadas)


def test_el_ensayo_muestra_que_lo_conservaria_sin_aplicar_nada(desplegar):
    resultado, llamadas, ensayado, aplicado = desplegar("activo", SOLO_ENSAYAR="1")

    assert resultado.returncode == 0, resultado.stderr[-800:]
    assert "generar-alertas: activo, sigue activo" in resultado.stdout
    assert _suspend(ensayado, "generar-alertas") is False
    assert aplicado is None
