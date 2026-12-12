from __future__ import annotations

import math
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from .ray import Ray
from .rtweekend import random_double
from .vec3 import Color, dot, random_unit_vector, reflect, refract, unit_vector

if TYPE_CHECKING:
    from .hittable import HitRecord


class Material(ABC):
    @abstractmethod
    def scatter(self, r_in: Ray, rec: HitRecord) -> tuple[Color, Ray] | None:
        """입사 광선을 산란시켜 (감쇠 색상, 산란 광선) 튜플을 반환하거나, 흡수 시 None을 반환합니다."""
        return None


class Lambertian(Material):
    def __init__(self, albedo: Color) -> None:
        self.albedo: Color = albedo

    def scatter(self, r_in: Ray, rec: HitRecord) -> tuple[Color, Ray] | None:
        scatter_direction = rec.normal + random_unit_vector()

        # 퇴화(영벡터에 가까운) 산란 방향 방지
        if scatter_direction.near_zero():
            scatter_direction = rec.normal

        scattered = Ray(rec.p, scatter_direction)
        attenuation = self.albedo
        return (attenuation, scattered)


class Metal(Material):
    def __init__(self, albedo: Color, fuzz: float = 0.0) -> None:
        self.albedo: Color = albedo
        self.fuzz: float = fuzz if fuzz < 1.0 else 1.0

    def scatter(self, r_in: Ray, rec: HitRecord) -> tuple[Color, Ray] | None:
        reflected = reflect(r_in.direction, rec.normal)
        reflected = unit_vector(reflected) + (self.fuzz * random_unit_vector())
        scattered = Ray(rec.p, reflected)
        attenuation = self.albedo
        if dot(scattered.direction, rec.normal) > 0.0:
            return (attenuation, scattered)
        return None


class Dielectric(Material):
    def __init__(self, refraction_index: float) -> None:
        # 진공 또는 공기 중에서의 굴절률,
        # 또는 주변 매질의 굴절률에 대한 이 재질의 굴절률 비율
        self.refraction_index: float = refraction_index

    def scatter(self, r_in: Ray, rec: HitRecord) -> tuple[Color, Ray] | None:
        attenuation = Color(1.0, 1.0, 1.0)
        ri = (1.0 / self.refraction_index) if rec.front_face else self.refraction_index

        unit_direction = unit_vector(r_in.direction)
        cos_theta = min(dot(-unit_direction, rec.normal), 1.0)
        sin_theta = math.sqrt(1.0 - cos_theta * cos_theta)

        cannot_refract = ri * sin_theta > 1.0

        if cannot_refract or self._reflectance(cos_theta, ri) > random_double():
            direction = reflect(unit_direction, rec.normal)
        else:
            direction = refract(unit_direction, rec.normal, ri)

        scattered = Ray(rec.p, direction)
        return attenuation, scattered

    @staticmethod
    def _reflectance(cosine: float, refraction_index: float) -> float:
        # 슐릭 근사로 반사율 계산
        r0 = (1.0 - refraction_index) / (1.0 + refraction_index)
        r0 = r0 * r0
        return r0 + (1.0 - r0) * ((1.0 - cosine) ** 5)
