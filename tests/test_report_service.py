import json

from src.services.report_service import ReportService

def test_generar_reporte(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "src.services.report_service.REPORTS_DIR",
        tmp_path
    )

    eventos = [
        {
            "timestamp": "2026-11-03 10:00:00",
            "ip": "8.8.8.8",
            "status_code": 500,
            "cpu": 50,
            "memory": 60
        },
        {
            "timestamp": "2026-11-03 10:01:00",
            "ip": "9.9.9.9",
            "status_code": 200,
            "cpu": 40,
            "memory": 50
        }
    ]

    datos_geograficos = [
        {
            "ip": "8.8.8.8",
            "pais": "United States",
            "estado": "success"
        }
    ]

    servicio = ReportService()

    ruta = servicio.guardar_reporte(
        2,
        0,
        0,
        0,
        eventos,
        datos_geograficos
    )

    assert ruta.exists()

    with open(ruta, "r", encoding="utf-8") as archivo:
        reporte = json.load(archivo)

    assert reporte["proyecto"] == "TI-Metrics"
    assert reporte["resumen"]["registros_csv"] == 2
    assert reporte["resumen"]["eventos_unicos"] == 2
    assert reporte["metricas"]["total_errores_500"] == 1
    assert reporte["datos_geograficos"] == datos_geograficos