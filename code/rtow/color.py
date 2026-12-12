from __future__ import annotations

import math

from .interval import Interval
from .vec3 import Color

_INTENSITY: Interval = Interval(0.000, 0.999)


def linear_to_gamma(linear_component: float) -> float:
    if linear_component > 0.0:
        return math.sqrt(linear_component)
    return 0.0


def color_to_rgb_u8(pixel_color: Color) -> tuple[int, int, int]:
    r = pixel_color.x
    g = pixel_color.y
    b = pixel_color.z

    # 감마 2 기준으로 선형 공간에서 감마 공간으로 변환합니다.
    r = linear_to_gamma(r)
    g = linear_to_gamma(g)
    b = linear_to_gamma(b)

    # [0, 1] 범위의 색상 성분을 [0, 255] 바이트 범위로 변환합니다.
    rbyte = int(256 * _INTENSITY.clamp(r))
    gbyte = int(256 * _INTENSITY.clamp(g))
    bbyte = int(256 * _INTENSITY.clamp(b))

    return (rbyte, gbyte, bbyte)
