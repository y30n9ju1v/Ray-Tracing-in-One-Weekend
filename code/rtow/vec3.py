from __future__ import annotations

import math

from .rtweekend import random_double


class Vec3:
    __slots__ = ("x", "y", "z")

    def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> None:
        self.x: float = float(x)
        self.y: float = float(y)
        self.z: float = float(z)

    def __neg__(self) -> Vec3:
        return Vec3(-self.x, -self.y, -self.z)

    def __getitem__(self, i: int) -> float:
        if i == 0:
            return self.x
        if i == 1:
            return self.y
        if i == 2:
            return self.z
        raise IndexError("Vec3 index out of range")

    def __setitem__(self, i: int, value: float) -> None:
        if i == 0:
            self.x = float(value)
        elif i == 1:
            self.y = float(value)
        elif i == 2:
            self.z = float(value)
        else:
            raise IndexError("Vec3 index out of range")

    def __iadd__(self, v: Vec3) -> Vec3:
        self.x += v.x
        self.y += v.y
        self.z += v.z
        return self

    def __imul__(self, t: float) -> Vec3:
        self.x *= t
        self.y *= t
        self.z *= t
        return self

    def __itruediv__(self, t: float) -> Vec3:
        return self.__imul__(1.0 / t)

    def length(self) -> float:
        return math.sqrt(self.length_squared())

    def length_squared(self) -> float:
        return self.x * self.x + self.y * self.y + self.z * self.z

    def near_zero(self) -> bool:
        """벡터의 모든 성분이 0에 매우 가까우면 True를 반환합니다."""
        s = 1e-8
        return (abs(self.x) < s) and (abs(self.y) < s) and (abs(self.z) < s)

    @staticmethod
    def random(min_val: float | None = None, max_val: float | None = None) -> Vec3:
        if min_val is None or max_val is None:
            return Vec3(random_double(), random_double(), random_double())
        return Vec3(
            random_double(min_val, max_val),
            random_double(min_val, max_val),
            random_double(min_val, max_val),
        )

    def to_tuple(self) -> tuple[float, float, float]:
        """Viser 3D API 등에 넘길 (x, y, z) 튜플을 반환합니다."""
        return (self.x, self.y, self.z)

    # 벡터 연산자 오버로딩
    def __add__(self, other: Vec3) -> Vec3:
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: Vec3) -> Vec3:
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other: Vec3 | float | int) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self.x * other.x, self.y * other.y, self.z * other.z)
        return Vec3(self.x * other, self.y * other, self.z * other)

    def __rmul__(self, t: float | int) -> Vec3:
        return Vec3(t * self.x, t * self.y, t * self.z)

    def __truediv__(self, t: float | int) -> Vec3:
        return (1.0 / t) * self

    def __str__(self) -> str:
        return f"{self.x} {self.y} {self.z}"

    def __repr__(self) -> str:
        return f"Vec3({self.x}, {self.y}, {self.z})"


# Point3와 Color는 Vec3의 단순 별칭이지만, 코드에서 기하학적·색상 의미를 명확히 하는 데 유용합니다.
Point3 = Vec3
Color = Vec3


# 벡터 유틸리티 함수
def dot(u: Vec3, v: Vec3) -> float:
    return u.x * v.x + u.y * v.y + u.z * v.z


def cross(u: Vec3, v: Vec3) -> Vec3:
    return Vec3(
        u.y * v.z - u.z * v.y,
        u.z * v.x - u.x * v.z,
        u.x * v.y - u.y * v.x,
    )


def unit_vector(v: Vec3) -> Vec3:
    return v / v.length()


def random_in_unit_disk() -> Vec3:
    while True:
        p = Vec3(random_double(-1.0, 1.0), random_double(-1.0, 1.0), 0.0)
        if p.length_squared() < 1.0:
            return p


def random_unit_vector() -> Vec3:
    while True:
        p = Vec3.random(-1.0, 1.0)
        lensq = p.length_squared()
        if 1e-160 < lensq <= 1.0:
            return p / math.sqrt(lensq)


def random_on_hemisphere(normal: Vec3) -> Vec3:
    on_unit_sphere = random_unit_vector()
    if dot(on_unit_sphere, normal) > 0.0:  # 법선과 같은 반구에 위치
        return on_unit_sphere
    return -on_unit_sphere


def reflect(v: Vec3, n: Vec3) -> Vec3:
    return v - 2.0 * dot(v, n) * n


def refract(uv: Vec3, n: Vec3, etai_over_etat: float) -> Vec3:
    cos_theta = min(dot(-uv, n), 1.0)
    r_out_perp = etai_over_etat * (uv + cos_theta * n)
    r_out_parallel = -math.sqrt(abs(1.0 - r_out_perp.length_squared())) * n
    return r_out_perp + r_out_parallel
