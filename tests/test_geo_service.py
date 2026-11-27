from unittest.mock import patch, Mock

from src.services.geo_service import GeoService

def test_consultar_ip_exitosa():
    respuesta = Mock()
    respuesta.json.return_value = {
        "status": "success",
        "query": "8.8.8.8",
        "country": "United States",
        "regionName": "California",
        "city": "Mountain View",
        "lat": 37.4,
        "lon": -122.0
    }

    servicio = GeoService()

    with patch("src.services.geo_service.requests.get",
               return_value=respuesta):
        resultado = servicio.consultar_ip("8.8.8.8")

    assert resultado["estado"] == "success"
    assert resultado["ip"] == "8.8.8.8"
    assert resultado["pais"] == "United States"

def test_consultar_ip_fallida():
    respuesta = Mock()
    respuesta.json.return_value = {
        "status": "fail",
        "message": "invalid query"
    }

    servicio = GeoService()

    with patch("src.services.geo_service.requests.get",
               return_value=respuesta):
        resultado = servicio.consultar_ip("direccion-invalida")

    assert resultado["estado"] == "error"
    assert resultado["mensaje"] == "invalid query"

def test_consultar_ips_sin_repetidos():
    servicio = GeoService()

    with patch.object(
        servicio,
        "consultar_ip",
        return_value={"estado": "success"}
    ) as consulta:

        with patch("src.services.geo_service.time.sleep"):
            resultado = servicio.consultar_ips([
                "8.8.8.8",
                "1.1.1.1",
                "8.8.8.8"
            ])

    assert len(resultado) == 2
    assert consulta.call_count == 2

def test_error_conexion_api():
    import requests

    servicio = GeoService()

    with patch(
        "src.services.geo_service.requests.get",
        side_effect=requests.RequestException("Error de conexión")
    ):
        resultado = servicio.consultar_ip("8.8.8.8")

    assert resultado["estado"] == "error"
    assert resultado["mensaje"] == "Error de conexión"