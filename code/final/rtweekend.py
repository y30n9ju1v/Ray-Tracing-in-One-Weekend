from __future__ import annotations

import math
import random

# 상수
INFINITY: float = math.inf
PI: float = math.pi


# 유틸리티 함수
def degrees_to_radians(degrees: float) -> float:
    return degrees * PI / 180.0


def random_double(min_val: float | None = None, max_val: float | None = None) -> float:
    """인자가 없으면 [0, 1), (min_val, max_val)이 주어지면 [min_val, max_val) 범위의 실수 난수를 반환합니다."""
    if min_val is None or max_val is None:
        return random.random()
    return min_val + (max_val - min_val) * random.random()
