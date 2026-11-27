import json

from src.parsers.base_parser import BaseLogParser, DATA_DIR


class JSONLogParser(BaseLogParser):

    def leer(self):
        ruta = self.ruta or DATA_DIR / "events.json"

        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                print("Error: el JSON debe contener una lista.")
                return []

            return datos

        except (OSError, json.JSONDecodeError) as error:
            print(f"Error al leer el JSON: {error}")
            return []