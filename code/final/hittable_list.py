from __future__ import annotations

from hittable import HitRecord, Hittable
from interval import Interval
from ray import Ray


class HittableList(Hittable):
    def __init__(self, obj: Hittable | None = None) -> None:
        self.objects: list[Hittable] = []
        if obj is not None:
            self.add(obj)

    def clear(self) -> None:
        self.objects.clear()

    def add(self, obj: Hittable) -> None:
        self.objects.append(obj)

    def hit(self, r: Ray, ray_t: Interval) -> HitRecord | None:
        closest_rec: HitRecord | None = None
        closest_so_far = ray_t.max

        for obj in self.objects:
            if (
                rec := obj.hit(r, Interval(ray_t.min, closest_so_far))
            ) is not None:
                closest_so_far = rec.t
                closest_rec = rec

        return closest_rec
