"""Arithmetic model for comparing BDD runners; not a CAD kernel."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Box:
    length: float
    width: float
    height: float

    def __post_init__(self):
        if not all(
            isfinite(value) and value > 0
            for value in (self.length, self.width, self.height)
        ):
            raise ValueError("Box dimensions must be finite and positive")

    @property
    def volume(self):
        return self.length * self.width * self.height

    @property
    def bounding_box(self):
        return self.length, self.width, self.height
