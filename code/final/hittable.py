from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from interval import Interval
from ray import Ray
from vec3 import Point3, Vec3, dot

if TYPE_CHECKING:
    from material import Material


@dataclass
class HitRecord:
    p: Point3 = field(default_factory=lambda: Point3(0.0, 0.0, 0.0))
    normal: Vec3 = field(default_factory=lambda: Vec3(0.0, 0.0, 0.0))
    mat: Material | None = None
    t: float = 0.0
    front_face: bool = True

    def set_face_normal(self, r: Ray, outward_normal: Vec3) -> None:
        self.front_face = dot(r.direction, outward_normal) < 0.0
        self.normal = outward_normal if self.front_face else -outward_normal


class Hittable(ABC):
    @abstractmethod
    def hit(self, r: Ray, ray_t: Interval) -> HitRecord | None:
        ...
