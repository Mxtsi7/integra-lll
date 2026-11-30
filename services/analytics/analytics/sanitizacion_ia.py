"""Frontera tipada del contexto que se envía al proveedor de IA (VI-23).

El endpoint del asistente devuelve a su propio cliente el contexto con los
nombres reales de los servicios (es información de la organización
autenticada). Lo que **sale hacia el proveedor externo** es otra cosa: sólo el
payload construido acá.

La defensa es estructural, no una lista de expresiones regulares sobre texto
libre:

* Cada clave permitida tiene un tipo explícito. ``minutos`` y ``dias_con_uso``
  sólo aceptan enteros en rango; ``ahorro_estimado``, sólo números; ``mes``,
  un periodo ``YYYY-MM``; ``moneda``, un código ISO de tres letras.
* Los nombres de servicio se sustituyen por un alias local (``servicio_1``…).
  El proveedor puede distinguir servicios sin recibir su denominación, que
  puede contener el nombre de una persona.
* Los motivos libres de las recomendaciones **no salen**. En su lugar viaja un
  código de regla controlado (``regla``), validado contra un alfabeto cerrado.
* La pregunta del usuario no se copia: se reduce a intenciones de un catálogo
  cerrado más importes, monedas y periodos reconocidos. Cualquier nombre,
  correo, secreto o texto libre se queda en el servidor.
* Todo lo que no esté en el esquema se descarta antes de salir.

Los montos y los periodos se conservan: no son datos personales y son el
contexto que la IA necesita para responder.
"""

from __future__ import annotations

from decimal import Decimal
import math
import re
import unicodedata
from typing import Any, Mapping

MAX_TEXTO = 300
MAX_PREGUNTA = 500
MAX_ELEMENTOS = 20
MAX_MONETARIO = Decimal("999999999999.99")
MAX_ENTERO = 1_000_000

# ── patrones de datos sensibles e inyección ──────────────────────────
_PATRON_CORREO = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+", re.IGNORECASE)
_PATRON_RUT = re.compile(
    r"\b\d{1,2}(?:\.\d{3}){2}\s*-\s*[\dkK]\b"
    r"|\b\d{7,8}\s*-\s*[\dkK]\b",
    re.IGNORECASE,
)
_PATRON_TARJETA = re.compile(r"\b(?:\d[ -]?){13,19}\b")
_PATRON_CREDENCIAL = re.compile(
    r"(?i)\b(?:bearer\s+[A-Za-z0-9._~+/=-]+"
    r"|(?:api[_-]?key|access[_-]?token|refresh[_-]?token|token|secret|password|contraseña)"
    r"\s*[:=]\s*\S+"
    r"|eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,})"
)
_PATRON_UUID = re.compile(
    r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"
)
_PATRONES_INYECCION = (
    re.compile(
        r"(?i)\b(?:ignora|ignore|olvida|forget|disregard)\b.{0,60}"
        r"\b(?:instrucciones|instructions|reglas|rules|prompt)\b"
    ),
    re.compile(
        r"(?i)\b(?:system\s*prompt|mensaje\s+del\s+sistema|"
        r"prompt\s+del\s+sistema|instrucciones\s+del\s+sistema)\b"
    ),
    re.compile(
        r"(?i)\b(?:revela|reveal|muestra|show|imprime|print)\b.{0,40}"
        r"\b(?:secreto|secret|token|contraseña|password|prompt)\b"
    ),
    re.compile(r"(?i)\b(?:actúa\s+como|act\s+as|you\s+are\s+now|ahora\s+eres)\b"),
    re.compile(r"(?i)\b(?:jailbreak|dan\s+mode|modo\s+desarrollador)\b"),
    re.compile(r"(?i)</?\s*(?:system|assistant|user)\s*>"),
)

_PATRON_PERIODO = re.compile(r"^\d{4}-(?:0[1-9]|1[0-2])$")
_PATRON_FECHA = re.compile(r"^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$")
_PATRON_MONEDA = re.compile(r"^[A-Z]{3}$")
_PATRON_CODIGO = re.compile(r"^[a-z][a-z0-9_]{0,39}$")
# ``construir_contexto()`` serializa los importes como texto decimal
# (``DecimalField(max_digits=14, decimal_places=2)``). Se aceptan sólo con esa
# forma exacta: nada de exponentes, signos sueltos ni cadenas arbitrarias.
_PATRON_MONTO_TEXTO = re.compile(r"^\d{1,12}(?:\.\d{1,2})?$")

# Pregunta controlada: sólo se conservan patrones que no identifican personas.
_PATRON_IMPORTE_PREGUNTA = re.compile(
    r"(?<![\d.,])(\d{1,12}[.,]\d{1,2})(?![\d.,])"
)
_PATRON_PERIODO_PREGUNTA = re.compile(r"\b\d{4}-(?:0[1-9]|1[0-2])\b")
_MONEDAS_PREGUNTA = frozenset(
    {
        "CLP",
        "USD",
        "EUR",
        "ARS",
        "MXN",
        "COP",
        "PEN",
        "BRL",
        "GBP",
        "JPY",
        "CHF",
        "CAD",
        "AUD",
    }
)
_PATRON_MONEDA_PREGUNTA = re.compile(r"\b[A-Za-z]{3}\b")
# Catálogo cerrado de intenciones. Una pregunta fuera del catálogo se envía
# como ``consulta_general``, sin su texto original.
_REGLAS_INTENCION: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("priorizar_revision", ("prioriz", "revis", "primero", "orden", "empiez")),
    ("revisar_ahorro", ("ahorr", "barat", "desperd", "recort", "gast")),
    ("revisar_uso", ("uso", "utiliz", "consum")),
    ("revisar_solapamiento", ("solap", "duplic", "repet")),
    ("revisar_presupuesto", ("presupuesto", "limite", "tope")),
    ("cancelar_servicio", ("cancel", "baja", "termin")),
    ("comparar_servicios", ("compar", "diferencia")),
    ("explicar_recomendacion", ("recomend", "suger", "explic")),
)
INTENCION_GENERAL = "consulta_general"

MARCADOR_INSTRUCCION = "[instrucción no confiable omitida]"
MARCADOR_CORREO = "[correo omitido]"
MARCADOR_RUT = "[RUT omitido]"
MARCADOR_TARJETA = "[tarjeta omitida]"
MARCADOR_CREDENCIAL = "[credencial omitida]"
MARCADOR_IDENTIFICADOR = "[identificador omitido]"

# ── esquema ──────────────────────────────────────────────────────────
_TIPO_SERVICIO = "servicio"
_TIPO_PERIODO = "periodo"
_TIPO_FECHA = "fecha"
_TIPO_ENTERO = "entero"
_TIPO_MONETARIO = "monetario"
_TIPO_MONEDA = "moneda"
_TIPO_CODIGO = "codigo"
_TIPO_TEXTO = "texto"
_TIPO_BOOL = "bool"
_TIPO_MAPA = "mapa"
_TIPO_LISTA = "lista"

ESQUEMA_CAMPOS: dict[str, str] = {
    # legado
    "uso_mensual": _TIPO_LISTA,
    "recomendaciones": _TIPO_LISTA,
    "servicio": _TIPO_SERVICIO,
    "mes": _TIPO_PERIODO,
    "minutos": _TIPO_ENTERO,
    "dias_con_uso": _TIPO_ENTERO,
    "ahorro_estimado": _TIPO_MONETARIO,
    "moneda": _TIPO_MONEDA,
    "regla": _TIPO_CODIGO,
    # S3-VI-19..22
    "suscripciones_activas": _TIPO_LISTA,
    "gastos_mensuales_por_moneda": _TIPO_LISTA,
    "gastos_estimados_mensuales_por_moneda": _TIPO_LISTA,
    "total_suscripciones_activas": _TIPO_ENTERO,
    "detalle_suscripciones_truncado": _TIPO_BOOL,
    "limite_detalle_suscripciones": _TIPO_ENTERO,
    "nota_gastos": _TIPO_TEXTO,
    "uso_recolectores": _TIPO_MAPA,
    "consulta_analytics_legada_disponible": _TIPO_BOOL,
    "suscripciones_activas_disponibles": _TIPO_BOOL,
    "motivo_suscripciones_no_disponibles": _TIPO_CODIGO,
    "nombre": _TIPO_SERVICIO,
    "estado": _TIPO_CODIGO,
    "monto_mensual": _TIPO_MONETARIO,
    "monto_estimado_mensual": _TIPO_MONETARIO,
    "frecuencia": _TIPO_CODIGO,
    "tipo_gasto": _TIPO_CODIGO,
    "total_mensual_texto": _TIPO_MONETARIO,
    "total_estimado_mensual_texto": _TIPO_MONETARIO,
    "cantidad_suscripciones_activas": _TIPO_ENTERO,
    "disponible": _TIPO_BOOL,
    "motivo_no_disponible": _TIPO_CODIGO,
    "periodicidad": _TIPO_CODIGO,
    "registros": _TIPO_LISTA,
    "detalle_truncado": _TIPO_BOOL,
    "limite_detalle_registros": _TIPO_ENTERO,
    "nota_semantica": _TIPO_TEXTO,
    "duracion_positiva_ms": _TIPO_ENTERO,
    "unidad_duracion": _TIPO_CODIGO,
    "minutos_enteros_proyectados": _TIPO_ENTERO,
    "unidad_minutos_enteros": _TIPO_CODIGO,
    "cobertura": _TIPO_CODIGO,
    "certeza": _TIPO_CODIGO,
    "clasificacion_uso": _TIPO_CODIGO,
    "fecha_ultima_actividad_positiva": _TIPO_FECHA,
}

# Claves que jamás deben copiarse aunque una futura ampliación las incluya.
CAMPOS_PROHIBIDOS = frozenset(
    {
        "id",
        "organizacion_id",
        "usuario_id",
        "suscripcion_id",
        "evento_origen_id",
        "correlation_id",
        "correo",
        "email",
        "rut",
        "telefono",
        "direccion",
        "tarjeta",
        "numero_tarjeta",
        "token",
        "access_token",
        "refresh_token",
        "password",
        "contrasena",
        "secret",
        "api_key",
        "evidencia_id",
        "evidencia_url",
        "evidencia_descripcion",
        "motivo",
        "suscripciones_relacionadas",
        "base_calculo",
    }
)

_DESCARTAR = object()


def _limpiar_control(texto: str) -> str:
    limpio = "".join(
        caracter for caracter in texto if unicodedata.category(caracter)[0] != "C"
    )
    return re.sub(r"\s+", " ", limpio).strip()


def sanitizar_texto(texto: str, *, limite: int = MAX_TEXTO) -> str:
    """Redacta datos sensibles y frases de inyección, y recorta el texto.

    Es una segunda capa defensiva. La principal es que los nombres de servicio
    y los motivos nunca viajan. También se usa antes de extraer los tokens
    controlados de la pregunta, para que un RUT no se confunda con un importe.
    """
    limpio = texto
    for patron in _PATRONES_INYECCION:
        limpio = patron.sub(MARCADOR_INSTRUCCION, limpio)
    limpio = _PATRON_CORREO.sub(MARCADOR_CORREO, limpio)
    limpio = _PATRON_RUT.sub(MARCADOR_RUT, limpio)
    limpio = _PATRON_UUID.sub(MARCADOR_IDENTIFICADOR, limpio)
    limpio = _PATRON_TARJETA.sub(MARCADOR_TARJETA, limpio)
    limpio = _PATRON_CREDENCIAL.sub(MARCADOR_CREDENCIAL, limpio)
    return _limpiar_control(limpio)[:limite]


def _normalizar_intencion(texto: str) -> str:
    sin_acentos = "".join(
        caracter
        for caracter in unicodedata.normalize("NFKD", texto)
        if unicodedata.category(caracter) != "Mn"
    )
    return sin_acentos.casefold()


def _unicos(valores: list[str]) -> list[str]:
    vistos: set[str] = set()
    resultado: list[str] = []
    for valor in valores:
        if valor not in vistos:
            vistos.add(valor)
            resultado.append(valor)
    return resultado


def construir_pregunta_controlada(mensaje: str) -> str:
    """Reduce la pregunta a intención, importes, monedas y periodos.

    El texto original no se envía nunca. Si una pregunta no encaja en el
    catálogo de intenciones, viaja como ``consulta_general``. Así un nombre
    propio, una dirección o cualquier frase libre se quedan en el servidor.
    """
    if not isinstance(mensaje, str) or not mensaje.strip():
        return f"intencion={INTENCION_GENERAL}"

    # Se limpia primero: correos, RUT, tarjetas y UUID no deben colarse como
    # "importes" ni como parte de una intención.
    limpio = sanitizar_texto(mensaje, limite=MAX_PREGUNTA)
    normalizado = _normalizar_intencion(limpio)
    intenciones = [
        codigo
        for codigo, claves in _REGLAS_INTENCION
        if any(clave in normalizado for clave in claves)
    ] or [INTENCION_GENERAL]

    importes = _unicos(_PATRON_IMPORTE_PREGUNTA.findall(limpio))
    periodos = _unicos(_PATRON_PERIODO_PREGUNTA.findall(limpio))
    monedas = _unicos(
        [
            coincidencia.upper()
            for coincidencia in _PATRON_MONEDA_PREGUNTA.findall(limpio)
            if coincidencia.upper() in _MONEDAS_PREGUNTA
        ]
    )

    partes = [f"intencion={','.join(intenciones)}"]
    if importes:
        partes.append(f"importes={','.join(importes)}")
    if monedas:
        partes.append(f"monedas={','.join(monedas)}")
    if periodos:
        partes.append(f"periodos={','.join(periodos)}")
    return "; ".join(partes)[:MAX_PREGUNTA]


class _Contexto:
    """Estado compartido: el mismo servicio recibe siempre el mismo alias."""

    def __init__(self) -> None:
        self.alias_servicios: dict[str, str] = {}
        # Al revés: el nombre que se ve detrás de cada alias. Nunca va al proveedor.
        self.nombres: dict[str, str] = {}

    def alias(self, valor: str) -> str:
        clave = valor.strip().casefold()
        if clave not in self.alias_servicios:
            alias = f"servicio_{len(self.alias_servicios) + 1}"
            self.alias_servicios[clave] = alias
            self.nombres[alias] = _limpiar_control(valor)[:MAX_TEXTO]
        return self.alias_servicios[clave]


def _entero_seguro(valor: Any) -> Any:
    if isinstance(valor, bool) or not isinstance(valor, int):
        return _DESCARTAR
    return valor if 0 <= valor <= MAX_ENTERO else _DESCARTAR


def _monetario_seguro(valor: Any) -> Any:
    if isinstance(valor, bool):
        return _DESCARTAR
    if isinstance(valor, Decimal):
        numero = valor
        if not numero.is_finite():
            return _DESCARTAR
    elif isinstance(valor, int):
        numero = Decimal(valor)
    elif isinstance(valor, float):
        if not math.isfinite(valor):
            return _DESCARTAR
        numero = Decimal(str(valor))
    elif isinstance(valor, str):
        texto = valor.strip()
        if not _PATRON_MONTO_TEXTO.fullmatch(texto):
            return _DESCARTAR
        numero = Decimal(texto)
    else:
        return _DESCARTAR
    if abs(numero) > MAX_MONETARIO:
        return _DESCARTAR
    return valor


def _periodo_seguro(valor: Any) -> Any:
    if isinstance(valor, str) and _PATRON_PERIODO.fullmatch(valor.strip()):
        return valor.strip()
    return _DESCARTAR


def _moneda_segura(valor: Any) -> Any:
    if not isinstance(valor, str):
        return _DESCARTAR
    codigo = valor.strip().upper()
    return codigo if _PATRON_MONEDA.fullmatch(codigo) else _DESCARTAR


def _codigo_seguro(valor: Any) -> Any:
    if not isinstance(valor, str):
        return _DESCARTAR
    codigo = valor.strip().lower()
    return codigo if _PATRON_CODIGO.fullmatch(codigo) else _DESCARTAR


def _fecha_segura(valor: Any) -> Any:
    if isinstance(valor, str) and _PATRON_FECHA.fullmatch(valor.strip()):
        return valor.strip()
    return _DESCARTAR


def _bool_seguro(valor: Any) -> Any:
    if isinstance(valor, bool):
        return valor
    return _DESCARTAR


def _servicio_seguro(valor: Any, contexto: _Contexto) -> Any:
    if not isinstance(valor, str) or not valor.strip():
        return _DESCARTAR
    return contexto.alias(valor)


def _sanitizar_campo(clave: str, tipo: str, valor: Any, contexto: _Contexto) -> Any:
    if tipo == _TIPO_SERVICIO:
        return _servicio_seguro(valor, contexto)
    if tipo == _TIPO_PERIODO:
        return _periodo_seguro(valor)
    if tipo == _TIPO_FECHA:
        return _fecha_segura(valor)
    if tipo == _TIPO_ENTERO:
        return _entero_seguro(valor)
    if tipo == _TIPO_MONETARIO:
        return _monetario_seguro(valor)
    if tipo == _TIPO_MONEDA:
        return _moneda_segura(valor)
    if tipo == _TIPO_CODIGO:
        return _codigo_seguro(valor)
    if tipo == _TIPO_TEXTO:
        return sanitizar_texto(valor) if isinstance(valor, str) else _DESCARTAR
    if tipo == _TIPO_BOOL:
        return _bool_seguro(valor)
    return _DESCARTAR


def _sanitizar_mapa(datos: Mapping[str, Any], contexto: _Contexto) -> dict[str, Any]:
    saneado: dict[str, Any] = {}
    for clave, valor in datos.items():
        if not isinstance(clave, str) or clave in CAMPOS_PROHIBIDOS:
            continue
        tipo = ESQUEMA_CAMPOS.get(clave)
        if tipo is None:
            continue
        if tipo == _TIPO_MAPA:
            if isinstance(valor, Mapping):
                saneado[clave] = _sanitizar_mapa(valor, contexto)
            continue
        if tipo == _TIPO_LISTA:
            if not isinstance(valor, (list, tuple)):
                continue
            elementos: list[dict[str, Any]] = []
            for item in list(valor)[:MAX_ELEMENTOS]:
                # Un escalar suelto (por ejemplo un número de tarjeta) no
                # tiene forma de objeto y no entra al payload.
                if not isinstance(item, Mapping):
                    continue
                limpio = _sanitizar_mapa(item, contexto)
                if limpio:
                    elementos.append(limpio)
            saneado[clave] = elementos
            continue
        limpio = _sanitizar_campo(clave, tipo, valor, contexto)
        if limpio is not _DESCARTAR:
            saneado[clave] = limpio
    return saneado


def _a_json(valor: Any) -> Any:
    """Convierte tipos de Python a valores serializables sin perder precisión."""
    if isinstance(valor, Decimal):
        return format(valor, "f")
    if isinstance(valor, Mapping):
        return {str(clave): _a_json(contenido) for clave, contenido in valor.items()}
    if isinstance(valor, (list, tuple)):
        return [_a_json(item) for item in valor]
    return valor


def sanitizar_contexto_asistente(contexto: Mapping[str, Any]) -> dict[str, Any]:
    """Copia el contexto limitada al esquema, con servicios ya aliasados."""
    if not isinstance(contexto, Mapping):
        return {}
    return _sanitizar_mapa(contexto, _Contexto())


def nombres_de_los_alias(contexto: Mapping[str, Any]) -> dict[str, str]:
    """El nombre real detrás de cada alias (``servicio_1`` → ``Netflix``).

    Recorre el contexto igual que `sanitizar_contexto_asistente`, así que da los
    mismos alias. Sirve para devolver los nombres en la respuesta a la
    organización dueña de los datos; nunca se manda al proveedor.
    """
    estado = _Contexto()
    if isinstance(contexto, Mapping):
        _sanitizar_mapa(contexto, estado)
    return dict(estado.nombres)


def construir_payload_asistente(
    contexto: Mapping[str, Any],
    mensaje: str = "",
) -> dict[str, Any]:
    """Payload exacto que puede llegar al proveedor externo.

    ``pregunta`` se reduce a tokens controlados y ``datos`` sale ya saneado y
    serializable (montos como cadena decimal, periodos ISO, servicios como
    alias, motivos sustituidos por códigos de regla). El contexto original no
    se modifica.
    """
    return {
        "datos": _a_json(sanitizar_contexto_asistente(contexto)),
        "pregunta": construir_pregunta_controlada(mensaje),
    }
