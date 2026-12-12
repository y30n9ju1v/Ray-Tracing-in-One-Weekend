from __future__ import annotations

from .vec3 import Point3, Vec3


class Ray:
    __slots__ = ("origin", "direction")

    def __init__(
        self,
        origin: Point3 | None = None,
        direction: Vec3 | None = None,
    ) -> None:
        self.origin: Point3 = origin if origin is not None else Point3()
        self.direction: Vec3 = direction if direction is not None else Vec3()

    def at(self, t: float) -> Point3:
        return self.origin + t * self.direction
