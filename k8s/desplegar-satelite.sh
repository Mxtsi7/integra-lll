#!/usr/bin/env bash
# Despliega un servicio en el namespace de otro integrante (ver k8s/reparto.env).
#
#     ./k8s/desplegar-satelite.sh notifications                 # construye, publica y aplica
#     SOLO_APLICAR=1 ./k8s/desplegar-satelite.sh notifications  # solo aplica
#     SOLO_ENSAYAR=1 ./k8s/desplegar-satelite.sh notifications  # valida contra el servidor y no cambia nada
#
# Cuánto se espera a que el consumidor conecte, antes de apuntar el núcleo:
#     PLAZO_CONSUMIDOR=120   segundos en total (entero, mayor que cero)
#     PAUSA_CONSUMIDOR=3     segundos entre consultas (mayor que cero)
#
# Requisitos: Python 3, kubectl con permiso de escritura en LOS DOS namespaces
# (el dueño del satélite lo da con el `rolebinding` que este guion imprime si
# falta), y el núcleo ya desplegado en la misma versión.
#
# Qué hace, en orden, y por qué en ese orden:
#   1. comprueba permisos y que el núcleo tenga lo que se va a copiar;
#   2. valida los manifiestos contra el servidor ANTES de copiar un secreto;
#   3. copia configuración y secretos, con las direcciones calificadas;
#   4. aplica el servicio y espera a que el consumidor esté escuchando;
#   5. recién entonces apunta el gateway y Auth del núcleo hacia el satélite.
# Si algo falla antes del paso 5, el núcleo no se entera de nada.
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
cd "$RAIZ"

SERVICIO="${1:-}"
# Por servicio: puerto, clave de reparto, qué claves del Secret global lee,
# si usa RabbitMQ, si tiene un consumidor al que esperar (y qué línea escribe
# cuando ya escucha) y qué Deployments tienen que quedar arriba antes de
# apuntar el núcleo.
LINEA_CONSUMIDOR="Escuchando "
case "$SERVICIO" in
  notifications)
    PUERTO=8005; CLAVE_REPARTO=NS_NOTIFICATIONS
    CLAVES_GLOBALES=SECRET_KEY,ELIMINACION_INTERNA_SECRET
    USA_RABBITMQ=1; ESPERA_CONSUMIDOR=1
    DEPLOYMENTS="notifications" ;;
  analytics)
    PUERTO=8004; CLAVE_REPARTO=NS_ANALYTICS
    CLAVES_GLOBALES=SECRET_KEY,ELIMINACION_INTERNA_SECRET
    # El consumidor de solapamientos va en el mismo pod que la API, como en
    # notifications. Escribe esta línea después de declarar su topología.
    USA_RABBITMQ=1; ESPERA_CONSUMIDOR=1
    LINEA_CONSUMIDOR="Consumiendo solapamientos"
    DEPLOYMENTS="analytics" ;;
  connectors)
    PUERTO=8003; CLAVE_REPARTO=NS_CONNECTORS
    # CLAVES_CIFRADO cifra los tokens de las cuentas conectadas: solo viaja
    # al satélite que las guarda.
    CLAVES_GLOBALES=SECRET_KEY,ELIMINACION_INTERNA_SECRET,CLAVES_CIFRADO
    # RabbitMQ sí: el worker publica las órdenes de cobro (RF-14). No hay
    # consumidor al que esperar; el que las aplica es el de subscriptions.
    USA_RABBITMQ=1; ESPERA_CONSUMIDOR=0
    DEPLOYMENTS="connectors connectors-worker" ;;
  *) echo "Uso: desplegar-satelite.sh notifications|connectors|analytics" >&2
     exit 1 ;;
esac

# ── Cuánto se espera al consumidor ──────────────────────────────────────────
# Se validan acá, antes de la primera orden al cluster: descubrir a mitad del
# despliegue que el plazo no es un número dejaría los secretos copiados y el
# servicio aplicado, sin saber si el consumidor conectó.
PLAZO_CONSUMIDOR="${PLAZO_CONSUMIDOR-120}"   # segundos, en total
PAUSA_CONSUMIDOR="${PAUSA_CONSUMIDOR-3}"     # segundos entre consultas
if ! [[ "$PLAZO_CONSUMIDOR" =~ ^[1-9][0-9]*$ ]]; then
  echo "PLAZO_CONSUMIDOR tiene que ser un número entero de segundos mayor que cero." >&2
  exit 1
fi
# Una pausa de cero es el defecto que esto corrige: consultar sin esperar.
if ! [[ "$PAUSA_CONSUMIDOR" =~ ^([0-9]+)(\.[0-9]+)?$ ]] || [[ "$PAUSA_CONSUMIDOR" =~ ^[0.]+$ ]]; then
  echo "PAUSA_CONSUMIDOR tiene que ser un número de segundos mayor que cero." >&2
  exit 1
fi

PYTHON=""
for candidato in python3 python; do
  if command -v "$candidato" >/dev/null 2>&1 && "$candidato" -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1; then
    PYTHON="$candidato"
    break
  fi
done
if [ -z "$PYTHON" ]; then
  echo "No hay un Python 3 que funcione (se probaron python3 y python). No se despliega." >&2
  exit 1
fi

# reparto.env no se ejecuta: se lee. Solo admite el alfabeto de un namespace.
leer_reparto() {
  sed -n "s/^$1=\([a-z0-9-]*\)[[:space:]]*\$/\1/p" k8s/reparto.env | tail -n 1
}
NS_NUCLEO="$(leer_reparto NS_NUCLEO)"
NS_SATELITE="$(leer_reparto "$CLAVE_REPARTO")"
if [ -z "$NS_NUCLEO" ] || [ -z "$NS_SATELITE" ]; then
  echo "k8s/reparto.env no declara NS_NUCLEO o $CLAVE_REPARTO. No se despliega." >&2
  exit 1
fi
if [ "$NS_NUCLEO" = "$NS_SATELITE" ]; then
  echo "El satélite no puede ser el namespace del núcleo." >&2
  exit 1
fi
# Mientras la cuota global de Services esté llena, la API de connectors corre
# en el pod `web` del núcleo (k8s/parches/connectors-api-en-web.yaml) y acá
# solo van el worker y la purga, que no necesitan Service.
API_EN_EL_NUCLEO=""
if [ "$SERVICIO" = "connectors" ] && [ "$(leer_reparto CONNECTORS_API)" = "web" ]; then
  API_EN_EL_NUCLEO="web"
  DEPLOYMENTS="connectors-worker"
fi

REGISTRO="${REGISTRO:-ghcr.io/felipeorellanacaro}"
ETIQUETA="${ETIQUETA:-$(git rev-parse --short HEAD)}"
IMAGEN="$REGISTRO/ojoalgasto-$SERVICIO:$ETIQUETA"
[[ "$IMAGEN" =~ ^[a-zA-Z0-9][a-zA-Z0-9._/@:-]+$ ]] || { echo "Referencia de imagen inválida" >&2; exit 1; }
URL_SATELITE="http://$SERVICIO.$NS_SATELITE:$PUERTO"
# Con la API en el pod web, el núcleo la busca ahí (lo mismo que escribe desplegar.sh).
[ -n "$API_EN_EL_NUCLEO" ] && URL_SATELITE="http://$API_EN_EL_NUCLEO:$PUERTO"

echo "── $SERVICIO: núcleo $NS_NUCLEO → satélite $NS_SATELITE ($IMAGEN) ──"

echo "── permisos ──"
for ns in "$NS_NUCLEO" "$NS_SATELITE"; do
  for recurso in deployments.apps secrets configmaps; do
    if [ "$(kubectl auth can-i create "$recurso" -n "$ns" 2>/dev/null || true)" != "yes" ]; then
      echo "Esta cuenta no puede crear $recurso en $ns." >&2
      if [ "$ns" = "$NS_SATELITE" ]; then
        echo "El dueño de ese namespace tiene que correr, con SU cuenta:" >&2
        echo "  kubectl create rolebinding acceso-nucleo --clusterrole=student-workspace-admin --user=<tu usuario> -n $NS_SATELITE" >&2
        echo "(tu usuario es el que muestra: kubectl auth whoami)" >&2
      fi
      exit 1
    fi
  done
done

echo "── el núcleo tiene lo que se va a copiar ──"
REQUERIDOS="ghcr ojoalgasto ojoalgasto-bd-$SERVICIO"
[ "$USA_RABBITMQ" = "1" ] && REQUERIDOS="$REQUERIDOS ojoalgasto-rabbitmq"
for secreto in $REQUERIDOS; do
  kubectl get secret "$secreto" -n "$NS_NUCLEO" >/dev/null 2>&1 || {
    echo "Falta el Secret $secreto en $NS_NUCLEO: desplegar el núcleo primero (k8s/desplegar.sh)." >&2
    exit 1
  }
done
kubectl get configmap ojoalgasto -n "$NS_NUCLEO" >/dev/null
# La clave de Gemini (analytics) es opcional, pero no poder leerla no es lo
# mismo que no tenerla. Con --ignore-not-found, «no existe» sale vacío y bien;
# cualquier otro fallo (Forbidden, sin conexión) detiene el despliegue acá,
# antes de copiar o aplicar nada, con el error de kubectl a la vista.
SECRETO_IA=""
if [ "$SERVICIO" = "analytics" ]; then
  SECRETO_IA="$(kubectl get secret ojoalgasto-ia -n "$NS_NUCLEO" -o name --ignore-not-found)" || {
    echo "No se pudo leer el Secret ojoalgasto-ia en $NS_NUCLEO (ver el error de kubectl): se detiene el despliegue de analytics." >&2
    exit 1
  }
fi

if [ "${SOLO_APLICAR:-0}" != "1" ] && [ "${SOLO_ENSAYAR:-0}" != "1" ]; then
  echo "── construyendo y publicando la imagen ──"
  docker build -q -f k8s/Dockerfile.servicio --build-arg "SERVICIO=services/$SERVICIO" -t "$IMAGEN" .
  docker push -q "$IMAGEN"
fi

MANIFIESTOS="$(mktemp)"
trap 'rm -f "$MANIFIESTOS"' EXIT
MARCA_IMAGEN="IMAGEN_$(printf '%s' "$SERVICIO" | tr '[:lower:]' '[:upper:]')"
for f in "k8s/tandas/$SERVICIO.yaml" "k8s/tandas/alertas-$SERVICIO.yaml" "k8s/tandas/worker-$SERVICIO.yaml"; do
  [ -f "$f" ] || continue
  [ -n "$API_EN_EL_NUCLEO" ] && [ "$f" = "k8s/tandas/$SERVICIO.yaml" ] && continue
  echo "---"
  sed -e "s|$MARCA_IMAGEN|$IMAGEN|g" "$f"
done > "$MANIFIESTOS"
# En el satélite, el ConfigMap y el Secret global de cada servicio se llaman
# `ojoalgasto-<servicio>`. Dos servicios pueden compartir el namespace
# (connectors y analytics), y con un solo `ojoalgasto` cada despliegue borraba
# las claves del otro, porque kubectl apply quita lo que ya no declara: el
# 29-11-2026 desplegar analytics le quitó a connectors su CLAVES_CIFRADO. Los
# archivos de k8s/tandas/ dicen `ojoalgasto` porque también se aplican en el
# núcleo; acá se reescriben sus referencias, y el ensayo ya las ve así.
PROPIO="ojoalgasto-$SERVICIO"
"$PYTHON" k8s/satelite.py referencias --archivo "$MANIFIESTOS" --servicio "$SERVICIO"

echo "── el estado de los CronJobs que ya existen ──"
# Un CronJob llega SUSPENDIDO la primera vez (su manifiesto dice
# `suspend: true`) y alguien lo habilita a mano cuando corresponde. Aplicar el
# manifiesto tal cual lo volvía a suspender en cada despliegue: el 29-11-2026
# uno dejó sin correos de alertas y sin purga a dos CronJobs activos. Así que
# se lee el estado vivo y el que estaba activo sigue activo; el nuevo y el
# suspendido quedan como dice el manifiesto.
#
# `--ignore-not-found` distingue «no existe» (salida vacía, sale bien) de un
# error al leer (sale mal): sin saber el estado no se decide, se aborta antes
# de copiar un solo secreto. `nombre=` sin valor es un CronJob sin el campo,
# que Kubernetes trata como activo.
CRONJOBS="$("$PYTHON" k8s/satelite.py cronjobs --archivo "$MANIFIESTOS" | tr -d '\r')"
ACTIVOS=""
for cronjob in $CRONJOBS; do
  if ! vivo="$(kubectl get cronjob "$cronjob" -n "$NS_SATELITE" --ignore-not-found \
                 -o jsonpath='{.metadata.name}={.spec.suspend}')"; then
    echo "No se pudo leer el CronJob $cronjob en $NS_SATELITE: no se decide su estado y no se despliega." >&2
    exit 1
  fi
  case "$vivo" in
    "") echo "   $cronjob: nuevo, llega suspendido (se habilita a mano)" ;;
    "$cronjob=true") echo "   $cronjob: suspendido, sigue suspendido" ;;
    "$cronjob=false" | "$cronjob=")
      echo "   $cronjob: activo, sigue activo"
      ACTIVOS="${ACTIVOS:+$ACTIVOS,}$cronjob" ;;
    *) echo "Respuesta inesperada al leer el CronJob $cronjob: no se despliega." >&2; exit 1 ;;
  esac
done
if [ -n "$ACTIVOS" ]; then
  "$PYTHON" k8s/satelite.py suspension --archivo "$MANIFIESTOS" --activos "$ACTIVOS"
fi

echo "── validando los manifiestos contra el servidor ──"
# Pasa por la cuota, el LimitRange y los permisos del satélite sin guardar
# nada. Si el servidor los rechaza, se aborta acá: sin un solo secreto copiado.
kubectl apply -n "$NS_SATELITE" --dry-run=server -f "$MANIFIESTOS"

if [ "${SOLO_ENSAYAR:-0}" = "1" ]; then
  echo
  echo "Ensayo terminado: el servidor acepta los manifiestos. No se cambió nada."
  exit 0
fi

echo "── configuración y secretos ──"
# Cada traslado es una tubería entre dos kubectl: el valor no toca el disco,
# la línea de comandos ni la pantalla. satelite.py califica las direcciones
# (`postgres` → `postgres.$NS_NUCLEO`) y deja pasar solo las claves nombradas.
kubectl get configmap ojoalgasto -n "$NS_NUCLEO" -o json \
  | "$PYTHON" k8s/satelite.py configmap --nucleo "$NS_NUCLEO" --satelite "$NS_SATELITE" --servicio "$SERVICIO" \
      --nombre "$PROPIO" \
  | kubectl apply -n "$NS_SATELITE" -f - >/dev/null
echo "   configmap ojoalgasto → $PROPIO"

# El tercer argumento, si va, es el nombre que el Secret lleva en el satélite.
trasladar_secreto() {
  kubectl get secret "$1" -n "$NS_NUCLEO" -o json \
    | "$PYTHON" k8s/satelite.py secreto --nucleo "$NS_NUCLEO" --claves "$2" ${3:+--nombre "$3"} \
    | kubectl apply -n "$NS_SATELITE" -f - >/dev/null
  echo "   $1${3:+ → $3}: $2"
}
trasladar_secreto ghcr .dockerconfigjson
# Del Secret global solo lo que el servicio lee. Se quedan en el núcleo la
# clave administradora de PostgreSQL, el secreto de los JWT, las claves de
# cifrado de los conectores y la cuenta de correo.
trasladar_secreto ojoalgasto "$CLAVES_GLOBALES" "$PROPIO"
trasladar_secreto "ojoalgasto-bd-$SERVICIO" DATABASE_URL
[ "$USA_RABBITMQ" = "1" ] && trasladar_secreto ojoalgasto-rabbitmq RABBITMQ_URL
# Las credenciales OAuth de Google y Microsoft van en un Secret aparte, y son
# opcionales: sin ellas connectors funciona, pero no se puede conectar una
# cuenta de correo.
if [ "$SERVICIO" = "connectors" ]; then
  if [ -n "$(kubectl get secret ojoalgasto-conectores -n "$NS_NUCLEO" -o name 2>/dev/null)" ]; then
    trasladar_secreto ojoalgasto-conectores OAUTH_GMAIL_CLIENT_ID,OAUTH_GMAIL_CLIENT_SECRET,OAUTH_OUTLOOK_CLIENT_ID,OAUTH_OUTLOOK_CLIENT_SECRET
  else
    echo "   ojoalgasto-conectores: no existe en $NS_NUCLEO; no se podrán conectar cuentas de correo (k8s/README.md)" >&2
  fi
fi
# La clave de Gemini también va aparte y es opcional: sin ella analytics
# funciona, pero el asistente responde con el resumen automático. Se leyó al
# comprobar el núcleo; si no está ahí no se toca la del satélite, por si se
# creó directamente en él.
if [ "$SERVICIO" = "analytics" ]; then
  if [ -n "$SECRETO_IA" ]; then
    trasladar_secreto ojoalgasto-ia GEMINI_API_KEY
  else
    echo "   ojoalgasto-ia: no existe en $NS_NUCLEO; el asistente responderá con el resumen automático" >&2
  fi
fi
# S3-FE-21: lo que usan SOLO los Jobs de alertas (el secreto del directorio y
# la cuenta de correo), en un Secret aparte para que la API no lo reciba. Si
# el núcleo todavía no lo tiene, el despliegue sigue: los Jobs lo referencian
# como opcional y sin él los correos quedan diferidos.
if [ "$SERVICIO" = "notifications" ]; then
  if [ -n "$(kubectl get secret ojoalgasto-alertas -n "$NS_NUCLEO" -o name 2>/dev/null)" ]; then
    trasladar_secreto ojoalgasto-alertas DIRECTORIO_INTERNO_SECRET,EMAIL_HOST_USER,EMAIL_HOST_PASSWORD,DEFAULT_FROM_EMAIL
  else
    echo "   ojoalgasto-alertas: no existe en $NS_NUCLEO; las alertas no saldrán por correo (k8s/tandas/README.md)" >&2
  fi
fi

echo "── aplicando el servicio ──"
kubectl apply -n "$NS_SATELITE" -f "$MANIFIESTOS"
for d in $DEPLOYMENTS; do
  kubectl rollout status "deployment/$d" -n "$NS_SATELITE" --timeout=300s
done

if [ "$ESPERA_CONSUMIDOR" = "1" ]; then
echo "── esperando al consumidor ──"
# La salud HTTP no prueba que el consumidor esté conectado al broker del
# núcleo: es otro contenedor y otra conexión. Se espera su propia línea.
#
# ── Pausa explícita y plazo total ───────────────────────────────────────────
# Antes la "pausa" entre consultas era un
# `kubectl wait --for=condition=Ready --timeout=10s`. Pero el timeout de
# `wait` es un máximo, no una pausa: después del rollout el pod YA está
# Ready, `wait` vuelve al instante, y los treinta intentos se agotaban en
# centésimas, antes de que el consumidor terminara de abrir RabbitMQ y
# declarar su topología. Un despliegue bueno abortaba con «no llegó a
# escuchar». Lo encontró la revisión de #164, que lo midió: 0,042 s.
#
# Ahora se duerme PAUSA_CONSUMIDOR entre consultas y se abandona al pasar
# PLAZO_CONSUMIDOR en total. Si el plazo vence, el núcleo no se toca.
#
# El `+ 1` es porque `date +%s` cuenta segundos enteros: partiendo en x,9 s,
# `vence` quedaba en x+4 y el guion se rendía con poco más de 3 segundos de
# los 4 pedidos. Con el `+ 1` espera el plazo entero, y como mucho uno más.
# Lo delató una corrida de la CI que midió 3,26 s.
escuchando=0
vence=$(( $(date +%s) + PLAZO_CONSUMIDOR + 1 ))
while :; do
  if kubectl logs "deployment/$SERVICIO" -n "$NS_SATELITE" -c consumidor --tail=50 2>/dev/null | grep -qF "$LINEA_CONSUMIDOR"; then
    escuchando=1
    break
  fi
  if [ "$(date +%s)" -ge "$vence" ]; then
    break
  fi
  sleep "$PAUSA_CONSUMIDOR"
done
if [ "$escuchando" != "1" ]; then
  echo "El consumidor no llegó a escuchar en ${PLAZO_CONSUMIDOR}s. El núcleo NO se apunta al satélite." >&2
  echo "Revisar: kubectl logs deployment/$SERVICIO -n $NS_SATELITE -c consumidor" >&2
  exit 1
fi
echo "   consumidor escuchando"
fi

echo "── apuntando el núcleo al satélite ──"
# Mismos valores que k8s/desplegar.sh escribe a partir de reparto.env, para
# que el próximo despliegue del núcleo no los revierta.
destinos="$(kubectl get configmap ojoalgasto -n "$NS_NUCLEO" -o jsonpath='{.data.ELIMINACION_DESTINOS}')"
case ",$destinos," in
  *",$SERVICIO,"*) ;;
  *) destinos="${destinos:+$destinos,}$SERVICIO" ;;
esac
CLAVE_URL="URL_$(printf '%s' "$SERVICIO" | tr '[:lower:]' '[:upper:]')"
# El parche va por argumento y no por la entrada estándar: `--patch-file
# /dev/stdin` no existe para kubectl.exe en Windows. No lleva secretos (una
# dirección interna y una lista de nombres), así que puede verse en argv.
PARCHE="$(printf '{"data":{"%s":"%s","ELIMINACION_DESTINOS":"%s"}}' "$CLAVE_URL" "$URL_SATELITE" "$destinos")"
kubectl patch configmap ojoalgasto -n "$NS_NUCLEO" --type=merge -p "$PARCHE"
# Un ConfigMap leído con envFrom no se recarga solo. De a uno y esperando:
# con la cuota al tope no caben dos rollouts a la vez, y Auth va antes que su
# worker para que ningún borrado se despache con la lista vieja de destinos.
for d in gateway auth auth-eliminaciones; do
  kubectl rollout restart "deployment/$d" -n "$NS_NUCLEO" >/dev/null
  kubectl rollout status "deployment/$d" -n "$NS_NUCLEO" --timeout=300s
done

echo
kubectl get pods -n "$NS_SATELITE" -o wide
echo
echo "Listo: $SERVICIO corre en $NS_SATELITE y el núcleo lo busca en $URL_SATELITE"
