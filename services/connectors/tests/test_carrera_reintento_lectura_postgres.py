"""
Dos lecturas de la misma cuenta a la vez: la que llega tarde no borra el
reintento que dejó la otra (revisión de #252).

Desde que la primera lectura sale al conectar la cuenta, puede coincidir con
la de Beat. El orden que se fuerza acá, con dos conexiones de verdad:

    1. A pide la primera página y se queda "hablando con el proveedor".
    2. B pide la misma página, la procesa y mueve el cursor.
    3. B pide la segunda, recibe un 429 y anota su reintento: `reintentando`,
       un fallo, su cadena y la hora del próximo intento.
    4. A vuelve del proveedor. El cursor ya no es el que vio: descarta.

Antes, A terminaba igual por el camino del éxito y dejaba la cuenta `al_dia`,
con cero fallos y sin cadena: el reintento de B quedaba huérfano y su tarea,
al volver, ya no era la dueña de nada.

`transaction=True` porque pytest-django envuelve cada prueba en una
transacción que no se confirma, y la otra conexión no vería nada. Solo contra
PostgreSQL: SQLite bloquea la base entera.
"""

import threading
import uuid
from datetime import timedelta

import pytest
from django.db import connection, connections
from django.utils import timezone

from connectors import lectura_programada
from connectors.lectura_correo import ErrorTransitorio, PaginaDeMensajes
from connectors.lectura_programada import leer_cuenta
from connectors.models import AvanceDeLectura, CuentaConectada

ORG = uuid.UUID("11111111-1111-1111-1111-111111111111")

#: Cuánto se espera a que un hilo llegue a su punto de encuentro. Generoso: si
#: se agota es que algo no pasó, no que el equipo esté lento.
ESPERA = 15.0


@pytest.fixture
def solo_postgres():
    if connection.vendor != "postgresql":
        pytest.skip("dos conexiones de verdad: solo contra PostgreSQL")


class Hilo(threading.Thread):
    """Una tarea con su propia conexión, que guarda su resultado o su error."""

    def __init__(self, nombre, trabajo):
        super().__init__(name=nombre, daemon=True)
        self._trabajo = trabajo
        self.resultado = None
        self.error = None

    def run(self):
        try:
            self.resultado = self._trabajo()
        except BaseException as exc:  # noqa: BLE001 — se revisa en el principal
            self.error = exc
        finally:
            connections.close_all()


class LectorConCuota:
    """Entrega la primera página y responde 429 en la segunda. La tarea `A` se
    queda en el proveedor, con su primera página pedida, hasta que la suelten."""

    PROVEEDOR = "gmail"

    def __init__(self):
        self.pedidos = []
        self.a_leyendo = threading.Event()
        self.a_puede_volver = threading.Event()

    def leer_mensajes(self, *, organizacion_id, cuenta_id, filtro=None, pagina=None, limite=25):
        nombre = threading.current_thread().name
        self.pedidos.append((nombre, pagina))
        if nombre == "A":
            self.a_leyendo.set()
            assert self.a_puede_volver.wait(ESPERA), "nadie soltó a A en el proveedor"
        if pagina is None:
            return PaginaDeMensajes((), "pagina-2")
        raise ErrorTransitorio("Gmail pidió bajar el ritmo (429).", codigo="cuota_excedida")


@pytest.mark.django_db(transaction=True)
def test_la_lectura_descartada_no_borra_el_reintento_de_la_otra(solo_postgres, claves, monkeypatch):
    cuenta = CuentaConectada.objects.create(
        organizacion_id=ORG, proveedor="gmail", cuenta_externa="p@gmail.com",
        access_token="tok", refresh_token="ref", token_expira_en=timezone.now() + timedelta(minutes=50),
    )
    lector = LectorConCuota()
    monkeypatch.setitem(lectura_programada.LECTORES, "gmail", lector)
    a = Hilo("A", lambda: leer_cuenta(cuenta.pk))
    b = Hilo("B", lambda: leer_cuenta(cuenta.pk))

    try:
        a.start()
        assert lector.a_leyendo.wait(ESPERA), "A nunca llegó al proveedor"

        b.start()
        b.join(ESPERA)
        assert not b.is_alive(), "B no terminó"
        assert b.error is None, b.error
        # B avanzó una página y la segunda le respondió 429.
        assert b.resultado["error"] == "cuota_excedida"
        assert b.resultado["reintentar_en"] > 0

        antes = AvanceDeLectura.objects.get(cuenta=cuenta)
        assert antes.estado_lectura == AvanceDeLectura.EstadoLectura.REINTENTANDO
        assert antes.fallos_seguidos == 1
        assert str(antes.cadena_de_reintento) == b.resultado["cadena"]
        assert antes.proximo_intento_en is not None
    finally:
        lector.a_puede_volver.set()
        a.join(ESPERA)

    assert not a.is_alive(), "A no terminó"
    assert a.error is None, a.error
    # A pidió la misma primera página que B, y al volver la descartó.
    assert lector.pedidos[0] == ("A", None)

    despues = AvanceDeLectura.objects.get(cuenta=cuenta)
    assert despues.estado_lectura == AvanceDeLectura.EstadoLectura.REINTENTANDO
    assert despues.fallos_seguidos == 1
    assert despues.cadena_de_reintento == antes.cadena_de_reintento
    assert despues.proximo_intento_en == antes.proximo_intento_en
    assert despues.ultimo_error == "cuota_excedida"
    assert a.resultado["omitida"] == "otra_lectura_en_curso"
