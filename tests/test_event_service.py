from src.services.event_service import EventService

def test_normalizar_evento():
    evento = {
        "timestamp": "2026-11-03 10:00:00",
        "ip": "8.8.8.8",
        "status_code": 500,
        "cpu": 50,
        "memory": 60
    }

    resultado = EventService().normalizar_evento(evento)

    assert resultado is not None
    assert resultado.ip == "8.8.8.8"

def test_rechazar_evento_invalido():
    evento = {
        "timestamp": "2026-11-03 10:00:00",
        "ip": "8.8.8.8",
        "status_code": 700,
        "cpu": 50,
        "memory": 60
    }

    assert EventService().normalizar_evento(evento) is None

def test_eliminar_duplicados():
    evento = {
        "timestamp": "2026-11-03 10:00:00",
        "ip": "8.8.8.8",
        "status_code": 500,
        "cpu": 50,
        "memory": 60
    }

    unicos, invalidos, duplicados = (
        EventService().filtrar_y_deduplicar([evento, evento])
    )

    assert len(unicos) == 1
    assert invalidos == 0
    assert duplicados == 1

def test_contar_eventos_invalidos():
    evento = {
        "timestamp": "",
        "ip": "",
        "status_code": 500,
        "cpu": 50,
        "memory": 60
    }

    unicos, invalidos, duplicados = (
        EventService().filtrar_y_deduplicar([evento])
    )

    assert len(unicos) == 0
    assert invalidos == 1
    assert duplicados == 0

def test_rechazar_datos_incompletos():
    evento = {"timestamp": "2026-11-03", "ip": "8.8.8.8"}

    assert EventService().normalizar_evento(evento) is None

def test_rechazar_evento_no_diccionario():
    assert EventService().normalizar_evento("inválido") is None