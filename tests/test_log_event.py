import pytest

from src.models.log_event import LogEvent

def test_crear_log_event():
    evento = LogEvent(
        "2026-11-03 10:00:00",
        "8.8.8.8",
        500,
        75.5,
        60.0
    )

    assert evento.ip == "8.8.8.8"
    assert evento.status_code == 500
    assert evento.cpu == 75.5
    assert evento.memory == 60.0

def test_convertir_a_diccionario():
    evento = LogEvent(
        "2026-11-03 10:00:00",
        "8.8.8.8",
        200,
        40,
        50
    )

    datos = evento.to_dict()

    assert datos["ip"] == "8.8.8.8"
    assert datos["status_code"] == 200

def test_atributos_solo_lectura():
    evento = LogEvent(
        "2026-11-03 10:00:00",
        "8.8.8.8",
        200,
        40,
        50
    )

    with pytest.raises(AttributeError):
        evento.ip = "1.1.1.1"