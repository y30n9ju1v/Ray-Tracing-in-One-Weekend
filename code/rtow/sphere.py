from __future__ import annotations

import math
from typing import TYPE_CHECKING

from .hittable import HitRecord, Hittable
from .interval import Interval
from .ray import Ray
from .vec3 import Point3, dot

if TYPE_CHECKING:
    from .material import Material


class Sphere(Hittable):
    def __init__(
        self,
        center: Point3,
        radius: float,
        mat: Material | None = None,
    ) -> None:
        self.center: Point3 = center
        self.radius: float = max(0.0, radius)
        self.mat: Material | None = mat

    def hit(self, r: Ray, ray_t: Interval) -> HitRecord | None:
        oc = self.center - r.origin
        a = r.direction.length_squared()
        h = dot(r.direction, oc)
        c = oc.length_squared() - self.radius * self.radius

        discriminant = h * h - a * c
        if discriminant < 0:
            return None

        sqrtd = math.sqrt(discriminant)

        # 허용 구간 안에 있는 가장 가까운 근을 찾습니다.
        root = (h - sqrtd) / a
        if not ray_t.surrounds(root):
            root = (h + sqrtd) / a
            if not ray_t.surrounds(root):
                return None

        rec = HitRecord()
        rec.t = root
        rec.p = r.at(rec.t)
        outward_normal = (rec.p - self.center) / self.radius
        rec.set_face_normal(r, outward_normal)
        rec.mat = self.mat

        return rec
