from src.models.log_event import LogEvent
from src.services.metrics_service import MetricsService

def test_calcular_errores_500():
    eventos = [
        LogEvent("2026-11-03", "8.8.8.8", 500, 50, 60),
        LogEvent("2026-11-03", "8.8.8.8", 200, 40, 50),
        LogEvent("2026-11-03", "9.9.9.9", 500, 70, 80)
    ]

    servicio = MetricsService()
    resultado = servicio.calcular_metricas(eventos)

    assert resultado["total_errores_500"] == 2

def test_calcular_porcentaje():
    eventos = [
        LogEvent("2026-11-03", "8.8.8.8", 500, 50, 60),
        LogEvent("2026-11-03", "9.9.9.9", 200, 40, 50)
    ]

    resultado = MetricsService().calcular_metricas(eventos)

    assert resultado["porcentaje_errores_500"] == 50.0

def test_identificar_ips_criticas():
    eventos = [
        LogEvent("2026-11-03", "8.8.8.8", 500, 50, 60),
        LogEvent("2026-11-03", "8.8.8.8", 500, 40, 50),
        LogEvent("2026-11-03", "9.9.9.9", 500, 70, 80)
    ]

    resultado = MetricsService().calcular_metricas(eventos)

    assert resultado["ips_criticas"][0] == {
        "ip": "8.8.8.8",
        "errores_500": 2
    }

def test_sin_eventos():
    resultado = MetricsService().calcular_metricas([])

    assert resultado["total_errores_500"] == 0
    assert resultado["porcentaje_errores_500"] == 0.0
    assert resultado["ips_criticas"] == []