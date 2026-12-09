import datetime
from dataclasses import dataclass


@dataclass
class Magazzino:
    id: int

    def __eq__(self, other):
        return isinstance(other, Magazzino) and self.id == other.id

    def __str__(self):
        return f"{self.id}"

    def __repr__(self):
        return f"{self.id}"