from src.parsers.csv_parser import CSVLogParser
from src.parsers.json_parser import JSONLogParser
from src.services.event_service import EventService
from src.services.geo_service import GeoService
from src.services.metrics_service import MetricsService
from src.services.report_service import ReportService

def main():
    print("========== TI-METRICS ==========")

    # 1. Lectura de archivos
    registros_csv = CSVLogParser().leer()
    registros_json = JSONLogParser().leer()

    # 2. Procesamiento de eventos
    servicio_eventos = EventService()

    eventos, invalidos, duplicados = servicio_eventos.filtrar_y_deduplicar(
        registros_csv + registros_json
    )

    # 3. Cálculo de métricas
    servicio_metricas = MetricsService()
    metricas = servicio_metricas.calcular_metricas(eventos)

    print(f"CSV: {len(registros_csv)} | JSON: {len(registros_json)}")
    print(f"Inválidos: {invalidos} | Duplicados: {duplicados}")
    print(f"Eventos únicos: {len(eventos)}")

    print(
        f"Errores HTTP 500: {metricas['total_errores_500']} "
        f"({metricas['porcentaje_errores_500']:.2f}%)"
    )

    ips_criticas = [
        (ip["ip"], ip["errores_500"])
        for ip in metricas["ips_criticas"]
    ]

    print(f"IPs críticas: {ips_criticas}")

    # 4. Consulta geográfica
    servicio_geo = GeoService()

    ips = [evento.ip for evento in eventos]
    datos_geograficos = servicio_geo.consultar_ips(ips)

    for dato in datos_geograficos:
        print(f"{dato['ip']}: {dato['estado']}")

    # 5. Generación del reporte
    servicio_reportes = ReportService()

    ruta = servicio_reportes.guardar_reporte(
        len(registros_csv),
        len(registros_json),
        invalidos,
        duplicados,
        eventos,
        datos_geograficos
    )

    print(f"Reporte guardado en: {ruta}")

if __name__ == "__main__":
    main()