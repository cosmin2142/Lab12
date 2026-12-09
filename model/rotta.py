import datetime
from dataclasses import dataclass


@dataclass
class Rotta:
    id: int
    id_magazzino1: int
    id_magazzino2: int
    distanza: float
    tipo_strada: float
    anno: int

    def __eq__(self, other):
        return isinstance(other, Rotta) and self.id == other.id

    def __str__(self):
        return f"{self.id_magazzino1}, {self.id_magazzino2}, {self.distanza}"

    def __repr__(self):
        return f"{self.id}"