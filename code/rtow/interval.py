from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from .rtweekend import INFINITY


@dataclass
class Interval:
    min: float = INFINITY  # 기본 구간은 비어 있음
    max: float = -INFINITY

    EMPTY: ClassVar[Interval]
    UNIVERSE: ClassVar[Interval]

    def size(self) -> float:
        return self.max - self.min

    def contains(self, x: float) -> bool:
        return self.min <= x <= self.max

    def surrounds(self, x: float) -> bool:
        return self.min < x < self.max

    def clamp(self, x: float) -> float:
        if x < self.min:
            return self.min
        if x > self.max:
            return self.max
        return x


Interval.EMPTY = Interval(+INFINITY, -INFINITY)
Interval.UNIVERSE = Interval(-INFINITY, +INFINITY)
