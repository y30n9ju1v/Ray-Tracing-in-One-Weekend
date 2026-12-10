from __future__ import annotations

from camera import Camera
from hittable_list import HittableList
from material import Dielectric, Lambertian, Material, Metal
from rtweekend import random_double
from sphere import Sphere
from vec3 import Color, Point3, Vec3
from viewer import ViserViewer


def main() -> None:
    world = HittableList()

    # 바닥과 무작위 구체들로 최종 장면 구성
    ground_material = Lambertian(Color(0.5, 0.5, 0.5))
    world.add(Sphere(Point3(0.0, -1000.0, 0.0), 1000.0, ground_material))

    for a in range(-11, 11):
        for b in range(-11, 11):
            choose_mat = random_double()
            center = Point3(
                a + 0.9 * random_double(),
                0.2,
                b + 0.9 * random_double(),
            )

            if (center - Point3(4.0, 0.2, 0.0)).length() > 0.9:
                sphere_material: Material

                if choose_mat < 0.8:
                    # 난반사(diffuse)
                    albedo = Color.random() * Color.random()
                    sphere_material = Lambertian(albedo)
                    world.add(Sphere(center, 0.2, sphere_material))
                elif choose_mat < 0.95:
                    # 금속(metal)
                    albedo = Color.random(0.5, 1.0)
                    fuzz = random_double(0.0, 0.5)
                    sphere_material = Metal(albedo, fuzz)
                    world.add(Sphere(center, 0.2, sphere_material))
                else:
                    # 유리(glass)
                    sphere_material = Dielectric(1.5)
                    world.add(Sphere(center, 0.2, sphere_material))

    material1 = Dielectric(1.5)
    world.add(Sphere(Point3(0.0, 1.0, 0.0), 1.0, material1))

    material2 = Lambertian(Color(0.4, 0.2, 0.1))
    world.add(Sphere(Point3(-4.0, 1.0, 0.0), 1.0, material2))

    material3 = Metal(Color(0.7, 0.6, 0.5), 0.0)
    world.add(Sphere(Point3(4.0, 1.0, 0.0), 1.0, material3))

    cam = Camera()

    # 최종 렌더링용 카메라 설정
    cam.aspect_ratio = 16.0 / 9.0
    cam.image_width = 1200       # 빠른 미리보기용: 400
    cam.samples_per_pixel = 500  # 빠른 미리보기용: 10~20
    cam.max_depth = 50           # 빠른 미리보기용: 20

    cam.vfov = 20.0
    cam.lookfrom = Point3(13.0, 2.0, 3.0)
    cam.lookat = Point3(0.0, 0.0, 0.0)
    cam.vup = Vec3(0.0, 1.0, 0.0)

    cam.defocus_angle = 0.6
    cam.focus_dist = 10.0

    # viser 실시간 점진적 렌더링 및 3D 장면 미리보기
    image_height = max(1, int(cam.image_width / cam.aspect_ratio))
    viewer = ViserViewer(cam.image_width, image_height, title="Final Scene")
    # 반지름 1000의 거대한 바닥 구체를 제외하고 3D 뷰포트에 배치
    viewer.sync_spheres(
        obj for obj in world.objects
        if isinstance(obj, Sphere) and obj.radius < 100.0
    )

    cam.render(world, viewer=viewer)
    viewer.save_png("final_scene.png")
    viewer.sleep_forever()


if __name__ == "__main__":
    main()
