from __future__ import annotations

import math
from collections.abc import Iterable
from pathlib import Path

import numpy as np
import viser
import viser.transforms as tf
from PIL import Image

from .sphere import Sphere
from .vec3 import Point3, Vec3


class ViserViewer:
    """레이 트레이싱 결과를 실시간 2D 이미지와 3D 장면으로 시각화하는 헬퍼."""

    def __init__(
        self,
        image_width: int,
        image_height: int,
        port: int = 8080,
        title: str = "Rendered Image",
    ) -> None:
        self.image_width: int = image_width
        self.image_height: int = image_height
        self.framebuffer: np.ndarray = np.zeros(
            (image_height, image_width, 3),
            dtype=np.uint8,
        )

        self.server: viser.ViserServer = viser.ViserServer(host="0.0.0.0", port=port)
        self.server.scene.set_up_direction("+y")

        self.gui_image: viser.GuiImageHandle = self.server.gui.add_image(
            image=self.framebuffer,
            label=title,
            format="png",
        )
        self.progress: viser.GuiProgressBarHandle = self.server.gui.add_progress_bar(
            value=0.0,
            animated=True,
        )
        self.frustum: viser.CameraFrustumHandle | None = None

    def set_pixel(self, i: int, j: int, rgb: tuple[int, int, int]) -> None:
        self.framebuffer[j, i] = rgb

    def update(self, progress_pct: float) -> None:
        img = self.framebuffer.copy()
        self.gui_image.image = img
        self.progress.value = progress_pct
        if self.frustum is not None:
            self.frustum.image = img

    def sync_spheres(self, spheres: Iterable[Sphere]) -> None:
        for idx, obj in enumerate(spheres):
            color = (180, 180, 180)
            mat = getattr(obj, "mat", None)
            if mat is not None and hasattr(mat, "albedo"):
                a = mat.albedo
                color = (int(a.x * 255), int(a.y * 255), int(a.z * 255))
            self.server.scene.add_icosphere(
                name=f"/world/sphere_{idx}",
                radius=obj.radius,
                color=color,
                position=obj.center.to_tuple(),
                subdivisions=3,
            )

    def sync_camera(
        self,
        lookfrom: Point3,
        u: Vec3,
        v: Vec3,
        w: Vec3,
        vfov_deg: float,
        scale: float = 0.5,
    ) -> None:
        # RTOW (+X=u, +Y=v, -Z=-w) -> OpenCV (+X=u, +Y=-v, +Z=-w)
        rot = np.column_stack([u.to_tuple(), (-v).to_tuple(), (-w).to_tuple()])
        wxyz = tuple(float(x) for x in tf.SO3.from_matrix(rot).wxyz)
        self.frustum = self.server.scene.add_camera_frustum(
            name="/camera/frustum",
            fov=math.radians(vfov_deg),
            aspect=self.image_width / self.image_height,
            scale=scale,
            thickness=0.02,
            thickness_units="world",
            color=(40, 140, 255),
            image=self.framebuffer,
            position=lookfrom.to_tuple(),
            wxyz=wxyz,
        )

    def add_debug_rays(
        self,
        segments: list[tuple[Point3, Point3]],
        color: tuple[int, int, int] = (255, 200, 40),
        name: str = "/debug/rays",
    ) -> None:
        if not segments:
            return
        points = np.array(
            [[s.to_tuple(), e.to_tuple()] for s, e in segments],
            dtype=np.float32,
        )
        colors = np.full_like(points, fill_value=color, dtype=np.uint8)
        self.server.scene.add_line_segments(
            name=name,
            points=points,
            colors=colors,
            thickness=0.01,
            thickness_units="world",
        )

    def save_png(self, path: str | Path) -> None:
        Image.fromarray(self.framebuffer).save(path)

    def sleep_forever(self) -> None:
        self.server.sleep_forever()
