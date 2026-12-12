from __future__ import annotations

import math
import sys
from typing import TYPE_CHECKING

import numpy as np

from .color import color_to_rgb_u8
from .hittable import Hittable
from .interval import Interval
from .ray import Ray
from .rtweekend import INFINITY, degrees_to_radians, random_double
from .vec3 import Color, Point3, Vec3, cross, random_in_unit_disk, unit_vector

if TYPE_CHECKING:
    from viewer import ViserViewer


class Camera:
    def __init__(self) -> None:
        self.aspect_ratio: float = 1.0  # 이미지 너비/높이 비율
        self.image_width: int = 100  # 렌더링 이미지 가로 픽셀 수
        self.samples_per_pixel: int = 10  # 픽셀당 무작위 샘플 수
        self.max_depth: int = 10  # 광선 최대 반사 횟수

        self.vfov: float = 90.0  # 수직 시야각(도 단위)
        self.lookfrom: Point3 = Point3(0.0, 0.0, 0.0)  # 카메라 위치
        self.lookat: Point3 = Point3(0.0, 0.0, -1.0)  # 카메라가 바라보는 지점
        self.vup: Vec3 = Vec3(0.0, 1.0, 0.0)  # 카메라 기준 "위쪽" 방향

        self.defocus_angle: float = 0.0  # 각 픽셀을 통과하는 광선의 변동 각도
        self.focus_dist: float = 10.0  # lookfrom에서 완벽히 초점이 맞는 평면까지의 거리

        self._image_height: int = 0
        self._pixel_samples_scale: float = 0.0
        self._center: Point3 = Point3(0.0, 0.0, 0.0)
        self._pixel00_loc: Point3 = Point3(0.0, 0.0, 0.0)
        self._pixel_delta_u: Vec3 = Vec3(0.0, 0.0, 0.0)
        self._pixel_delta_v: Vec3 = Vec3(0.0, 0.0, 0.0)
        self._u: Vec3 = Vec3(0.0, 0.0, 0.0)
        self._v: Vec3 = Vec3(0.0, 0.0, 0.0)
        self._w: Vec3 = Vec3(0.0, 0.0, 0.0)
        self._defocus_disk_u: Vec3 = Vec3(0.0, 0.0, 0.0)  # 초점 흐림 원판 수평 반지름 벡터
        self._defocus_disk_v: Vec3 = Vec3(0.0, 0.0, 0.0)  # 초점 흐림 원판 수직 반지름 벡터

    def render(
        self,
        world: Hittable,
        viewer: ViserViewer | None = None,
    ) -> np.ndarray:
        self._initialize()
        if viewer is not None:
            viewer.sync_camera(self.lookfrom, self._u, self._v, self._w, self.vfov)

        framebuffer = (
            viewer.framebuffer
            if viewer is not None
            else np.zeros((self._image_height, self.image_width, 3), dtype=np.uint8)
        )

        for j in range(self._image_height):
            print(
                f"\r남은 스캔라인: {self._image_height - j} ",
                end="",
                file=sys.stderr,
                flush=True,
            )
            for i in range(self.image_width):
                pixel_color = Color(0.0, 0.0, 0.0)
                for _ in range(self.samples_per_pixel):
                    r = self._get_ray(i, j)
                    pixel_color += self._ray_color(r, self.max_depth, world)

                rgb = color_to_rgb_u8(self._pixel_samples_scale * pixel_color)
                if viewer is not None:
                    viewer.set_pixel(i, j, rgb)
                else:
                    framebuffer[j, i] = rgb

            # 8스캔라인마다(그리고 마지막 줄에서) viser 화면과 진행률 갱신
            if viewer is not None and ((j + 1) % 8 == 0 or j == self._image_height - 1):
                viewer.update((j + 1) / self._image_height * 100.0)

        print("\r완료.                      ", file=sys.stderr)
        return framebuffer

    def _initialize(self) -> None:
        self._image_height = max(1, int(self.image_width / self.aspect_ratio))
        self._pixel_samples_scale = 1.0 / self.samples_per_pixel

        self._center = self.lookfrom

        # 뷰포트 크기 결정
        theta = degrees_to_radians(self.vfov)
        h = math.tan(theta / 2.0)
        viewport_height = 2.0 * h * self.focus_dist
        viewport_width = viewport_height * (self.image_width / self._image_height)

        # 카메라 좌표계의 단위 기저 벡터 u, v, w 계산
        self._w = unit_vector(self.lookfrom - self.lookat)
        self._u = unit_vector(cross(self.vup, self._w))
        self._v = cross(self._w, self._u)

        # 뷰포트 가로 및 세로 가장자리 벡터 계산
        viewport_u = viewport_width * self._u
        viewport_v = viewport_height * (-self._v)

        # 인접 픽셀 간의 가로·세로 델타 벡터 계산
        self._pixel_delta_u = viewport_u / self.image_width
        self._pixel_delta_v = viewport_v / self._image_height

        # 좌측 상단 픽셀 위치 계산
        viewport_upper_left = (
            self._center
            - (self.focus_dist * self._w)
            - viewport_u / 2.0
            - viewport_v / 2.0
        )
        self._pixel00_loc = viewport_upper_left + 0.5 * (
            self._pixel_delta_u + self._pixel_delta_v
        )

        # 카메라 초점 흐림 원판 기저 벡터 계산
        defocus_radius = self.focus_dist * math.tan(
            degrees_to_radians(self.defocus_angle / 2.0)
        )
        self._defocus_disk_u = self._u * defocus_radius
        self._defocus_disk_v = self._v * defocus_radius

    def _get_ray(self, i: int, j: int) -> Ray:
        # 초점 흐림 원판에서 출발해 픽셀 (i, j) 주변의
        # 무작위 샘플 지점을 향하는 카메라 광선 생성
        offset = self._sample_square()
        pixel_sample = (
            self._pixel00_loc
            + ((i + offset.x) * self._pixel_delta_u)
            + ((j + offset.y) * self._pixel_delta_v)
        )

        # defocus_angle이 0 이하면 카메라 중심에서, 크면 원판에서 출발
        ray_origin = (
            self._center if self.defocus_angle <= 0.0 else self._defocus_disk_sample()
        )
        ray_direction = pixel_sample - ray_origin

        return Ray(ray_origin, ray_direction)

    def _sample_square(self) -> Vec3:
        # [-0.5, -0.5] ~ [+0.5, +0.5] 단위 정사각형 내부의 무작위 점으로 향하는 벡터 반환
        return Vec3(random_double() - 0.5, random_double() - 0.5, 0.0)

    def _defocus_disk_sample(self) -> Point3:
        # 카메라 초점 흐림 원판 내부의 무작위 점 반환
        p = random_in_unit_disk()
        return (
            self._center
            + (p.x * self._defocus_disk_u)
            + (p.y * self._defocus_disk_v)
        )

    def _ray_color(self, r: Ray, depth: int, world: Hittable) -> Color:
        # 광선 반사 횟수 한도를 초과하면 더 이상 빛을 수집하지 않습니다.
        if depth <= 0:
            return Color(0.0, 0.0, 0.0)

        if (rec := world.hit(r, Interval(0.001, INFINITY))) is not None:
            if rec.mat is not None and (result := rec.mat.scatter(r, rec)) is not None:
                attenuation, scattered = result
                return attenuation * self._ray_color(scattered, depth - 1, world)
            return Color(0.0, 0.0, 0.0)

        unit_direction = unit_vector(r.direction)
        a = 0.5 * (unit_direction.y + 1.0)
        return (1.0 - a) * Color(1.0, 1.0, 1.0) + a * Color(0.5, 0.7, 1.0)
