from src.parsers.base_parser import BaseLogParser
from src.parsers.csv_parser import CSVLogParser
from src.parsers.json_parser import JSONLogParser

def test_csv_parser():
    parser = CSVLogParser()
    datos = parser.leer()

    assert isinstance(parser, BaseLogParser)
    assert len(datos) == 8

def test_json_parser():
    parser = JSONLogParser()
    datos = parser.leer()

    assert isinstance(parser, BaseLogParser)
    assert len(datos) == 4

def test_herencia_y_polimorfismo():
    parsers = [CSVLogParser(), JSONLogParser()]

    for parser in parsers:
        assert isinstance(parser, BaseLogParser)
        assert len(parser.leer()) > 0

def test_csv_archivo_inexistente(tmp_path):
    ruta = tmp_path / "inexistente.csv"

    parser = CSVLogParser(ruta)
    datos = parser.leer()

    assert datos == []

def test_json_archivo_inexistente(tmp_path):
    ruta = tmp_path / "inexistente.json"

    parser = JSONLogParser(ruta)
    datos = parser.leer()

    assert datos == []

def test_json_formato_invalido(tmp_path):
    ruta = tmp_path / "invalido.json"
    ruta.write_text("{ contenido incorrecto }", encoding="utf-8")

    parser = JSONLogParser(ruta)
    datos = parser.leer()

    assert datos == []

def test_json_no_es_lista(tmp_path):
    ruta = tmp_path / "objeto.json"
    ruta.write_text('{"ip": "8.8.8.8"}', encoding="utf-8")

    parser = JSONLogParser(ruta)
    datos = parser.leer()

    assert datos == []