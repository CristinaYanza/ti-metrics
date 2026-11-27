from abc import ABC, abstractmethod
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"

class BaseLogParser(ABC):

    def __init__(self, ruta=None):
        self._ruta = Path(ruta) if ruta is not None else None

    @property
    def ruta(self):
        return self._ruta

    @ruta.setter
    def ruta(self, nueva_ruta):
        self._ruta = Path(nueva_ruta) if nueva_ruta is not None else None

    @abstractmethod
    def leer(self):
        pass