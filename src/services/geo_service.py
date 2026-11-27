import requests
import time


class GeoService:

    def __init__(self, timeout=10, pausa=1.5):
        self._timeout = timeout
        self._pausa = pausa

    def consultar_ip(self, ip):
        """Consulta la información geográfica aproximada de una IP."""

        url = f"http://ip-api.com/json/{ip}"

        parametros = {
            "fields": "status,message,query,country,regionName,city,lat,lon"
        }

        try:
            respuesta = requests.get(
                url,
                params=parametros,
                timeout=self._timeout
            )

            respuesta.raise_for_status()
            datos = respuesta.json()

            if datos.get("status") != "success":
                return {
                    "ip": ip,
                    "estado": "error",
                    "mensaje": datos.get("message", "Consulta fallida")
                }

            return {
                "ip": datos.get("query", ip),
                "pais": datos.get("country"),
                "region": datos.get("regionName"),
                "ciudad": datos.get("city"),
                "latitud": datos.get("lat"),
                "longitud": datos.get("lon"),
                "estado": "success"
            }

        except (requests.RequestException, ValueError) as error:
            return {
                "ip": ip,
                "estado": "error",
                "mensaje": str(error)
            }

    def consultar_ips(self, ips):
        """Consulta cada IP una sola vez."""

        ips_unicas = sorted(set(ips))
        resultados = []

        for indice, ip in enumerate(ips_unicas):
            resultados.append(self.consultar_ip(ip))

            if indice < len(ips_unicas) - 1:
                time.sleep(self._pausa)

        return resultados