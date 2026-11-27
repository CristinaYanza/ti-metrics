import json
from pathlib import Path

from src.services.metrics_service import MetricsService


BASE_DIR = Path(__file__).resolve().parents[2]
REPORTS_DIR = BASE_DIR / "reports"


class ReportService:

    def __init__(self, metrics_service=None):
        self._metrics_service = metrics_service or MetricsService()

    def guardar_reporte(
        self,
        registros_csv,
        registros_json,
        invalidos,
        duplicados,
        eventos,
        datos_geograficos
    ):
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        reporte = {
            "proyecto": "TI-Metrics",
            "resumen": {
                "registros_csv": registros_csv,
                "registros_json": registros_json,
                "registros_invalidos": invalidos,
                "registros_duplicados": duplicados,
                "eventos_unicos": len(eventos)
            },
            "metricas": self._metrics_service.calcular_metricas(eventos),
            "datos_geograficos": datos_geograficos
        }

        ruta_reporte = REPORTS_DIR / "summary.json"

        with open(ruta_reporte, "w", encoding="utf-8") as archivo:
            json.dump(
                reporte,
                archivo,
                indent=4,
                ensure_ascii=False
            )

        return ruta_reporte