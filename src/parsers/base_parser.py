from abc import ABC, abstractmethod


class BaseLogParser(ABC):

    def __init__(self, ruta=None):
        self._ruta = ruta

    @property
    def ruta(self):
        return self._ruta

    @ruta.setter
    def ruta(self, nueva_ruta):
        self._ruta = nueva_ruta

    @abstractmethod
    def leer(self):
        pass