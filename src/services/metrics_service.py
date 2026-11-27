from collections import Counter

class MetricsService:

    def calcular_metricas(self, eventos):
        total_eventos = len(eventos)

        errores_500 = [
            evento for evento in eventos
            if self._obtener_valor(evento, "status_code") == 500
        ]

        cantidad_errores = len(errores_500)

        if total_eventos > 0:
            porcentaje = round(
                cantidad_errores / total_eventos * 100, 2
            )
        else:
            porcentaje = 0.0

        conteo_ips = Counter(
            self._obtener_valor(evento, "ip")
            for evento in errores_500
        )

        ips_criticas = [
            {"ip": ip, "errores_500": cantidad}
            for ip, cantidad in conteo_ips.most_common()
        ]

        return {
            "total_errores_500": cantidad_errores,
            "porcentaje_errores_500": porcentaje,
            "ips_criticas": ips_criticas
        }

    @staticmethod
    def _obtener_valor(evento, atributo):
        if isinstance(evento, dict):
            return evento[atributo]

        return getattr(evento, atributo)