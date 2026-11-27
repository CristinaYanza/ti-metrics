import csv

from src.parsers.base_parser import BaseLogParser, DATA_DIR


class CSVLogParser(BaseLogParser):

    def leer(self):
        ruta = self.ruta or DATA_DIR / "logs.csv"

        try:
            with open(ruta, "r", encoding="utf-8", newline="") as archivo:
                lector = csv.DictReader(archivo)
                return list(lector)

        except (OSError, csv.Error) as error:
            print(f"Error al leer el CSV: {error}")
            return []