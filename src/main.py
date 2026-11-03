from collections import Counter

from src.parsers.csv_parser import leer_csv
from src.parsers.json_parser import leer_json
from src.services.geo_service import consultar_ips
from src.services.report_service import guardar_reporte

def normalizar_evento(evento):
    try:
        campos = ["timestamp", "ip", "status_code", "cpu", "memory"]

        if not isinstance(evento, dict) or any(c not in evento for c in campos):
            return None

        evento = {
            "timestamp": str(evento["timestamp"]).strip(),
            "ip": str(evento["ip"]).strip(),
            "status_code": int(evento["status_code"]),
            "cpu": float(evento["cpu"]),
            "memory": float(evento["memory"])
        }

        if not evento["timestamp"] or not evento["ip"]:
            return None
        if not 100 <= evento["status_code"] <= 599:
            return None
        if not 0 <= evento["cpu"] <= 100 or not 0 <= evento["memory"] <= 100:
            return None

        return evento

    except (ValueError, TypeError, OverflowError):
        return None

def filtrar_y_deduplicar(eventos):
    vistos = set()
    unicos = []
    invalidos = duplicados = 0

    for evento in eventos:
        evento = normalizar_evento(evento)

        if evento is None:
            invalidos += 1
        elif tuple(evento.values()) in vistos:
            duplicados += 1
        else:
            vistos.add(tuple(evento.values()))
            unicos.append(evento)

    return unicos, invalidos, duplicados

def main():
    print("========== TI-METRICS ==========")

    csv, json = leer_csv(), leer_json()
    eventos, invalidos, duplicados = filtrar_y_deduplicar(csv + json)

    errores = Counter(e["ip"] for e in eventos if e["status_code"] == 500)
    total = sum(errores.values())
    porcentaje = total / len(eventos) * 100 if eventos else 0

    print(f"CSV: {len(csv)} | JSON: {len(json)}")
    print(f"Inválidos: {invalidos} | Duplicados: {duplicados}")
    print(f"Eventos únicos: {len(eventos)}")
    print(f"Errores HTTP 500: {total} ({porcentaje:.2f}%)")
    print(f"IPs críticas: {errores.most_common()}")

    datos = consultar_ips([e["ip"] for e in eventos])
    for dato in datos:
        print(f'{dato["ip"]}: {dato["estado"]}')

    ruta = guardar_reporte(
        registros_csv=len(csv), registros_json=len(json),
        invalidos=invalidos, duplicados=duplicados,
        eventos=eventos, datos_geograficos=datos
    )
    print(f"Reporte guardado en: {ruta}")

if __name__ == "__main__":
    main()