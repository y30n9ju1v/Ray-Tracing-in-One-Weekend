# *Ray Tracing in One Weekend* (v4.x) 한국어 AsciiDoc + Python/`viser` 번역 및 설계 규칙

이 문서는 *Ray Tracing in One Weekend* (v4.x)을 **한국어 AsciiDoc**과 **Python + `viser`** 코드로 번역·이식할 때 모든 챕터가 일관된 문체, 서식, API, 모듈 구조를 유지하도록 정한 기준서입니다.

---

## 1. 파일 및 디렉터리 구조

프로젝트 루트(`rtow/`)에 마스터 문서 `index.adoc`과 챕터별 `.adoc` 파일을 배치합니다. (`source/`는 원문 참조용이며 수정하지 않습니다.)

```text
rtow/
├── index.adoc                        # 마스터 문서 (전 챕터 include)
├── 01-overview.adoc                  # 1. 개요
├── 02-output-an-image.adoc           # 2. 이미지 출력하기
├── 03-the-vec3-class.adoc            # 3. vec3 클래스
├── 04-rays-camera-background.adoc    # 4. 광선, 간단한 카메라, 그리고 배경
├── 05-adding-a-sphere.adoc           # 5. 구체 추가하기
├── 06-surface-normals-and-objects.adoc # 6. 표면 법선과 다중 객체
├── 07-moving-camera-into-class.adoc  # 7. 카메라 코드를 별도 클래스로 분리하기
├── 08-antialiasing.adoc              # 8. 안티앨리어싱
├── 09-diffuse-materials.adoc         # 9. 난반사 재질
├── 10-metal.adoc                     # 10. 금속
├── 11-dielectrics.adoc               # 11. 유전체
├── 12-positionable-camera.adoc       # 12. 이동 가능한 카메라
├── 13-defocus-blur.adoc              # 13. 초점 흐림(피사계 심도)
├── 14-where-next.adoc                # 14. 다음 단계는?
└── CONVENTIONS.md                    # 이 문서
```

> 참고: `source/toc.json`의 실제 챕터 수와 제목을 최종 기준으로 삼되, 파일명은 반드시 두 자리 숫자 + 영문 케밥 케이스(`NN-slug.adoc`)를 따릅니다.

### 마스터 문서(`index.adoc`) 헤더 표준

```asciidoc
= 주말에 끝내는 레이 트레이싱 (Python + Viser 에디션)
Peter Shirley, Trevor David Black, Steve Hollasch (원저)
:doctype: book
:lang: ko
:toc: left
:toclevels: 3
:sectnums:
:sectnumlevels: 3
:stem: latexmath
:source-highlighter: highlight.js
:icons: font
:xrefstyle: short
:chapter-signifier:

// 각 챕터 포함
include::01-overview.adoc[]
include::02-output-an-image.adoc[]
...
```

---

## 2. AsciiDoc 작성 규칙

### 2.1 제목 계층과 앵커(ID)
- 각 챕터 파일은 **최상위 제목을 `==` (레벨 1)**로 시작합니다(`index.adoc`에서 `:sectnums:`로 자동 번호 부여).
  - 챕터 제목: `== 개요`
  - 절(Section): `=== PPM 이미지 형식`
  - 항(Subsection): `==== 선형 공간에서 감마 공간으로`
- 모든 챕터와 절에는 고유한 영문 ID를 부여해 교차 참조 충돌을 방지합니다.
  - 챕터 ID: `[[ch02-output-an-image]]`
  - 절 ID: `[[sec-ch02-progress-indicator]]`
  - 교차 참조: `<<ch03-the-vec3-class,3장>>`, `<<sec-ch06-front-faces,앞면과 뒷면 구분>>`

### 2.2 수식 (`:stem: latexmath`)
- 인라인 수식: `stem:[\mathbf{P}(t) = \mathbf{A} + t\mathbf{b}]`
  - **주의**: 인라인 `stem:[...]` 안에 닫는 대괄호 `]`가 들어가면 반드시 `\]`로 이스케이프합니다. 예: `stem:[[0, 1\]]`
- 블록 수식:
  ```asciidoc
  [stem]
  ++++
  \mathbf{P}(t) = \mathbf{A} + t\mathbf{b}
  ++++
  ```

### 2.3 코드 블록과 리스팅
- 모든 Python 코드는 `[source,python]`을 사용하고, 터미널 명령은 `[source,bash]`를 사용합니다.
- 원서의 번호 매긴 코드 리스팅에는 블록 제목(`.파일명: 설명`)을 붙입니다.
  ```asciidoc
  .vec3.py: Vec3 클래스 기본 정의
  [source,python]
  ----
  ...
  ----
  ```
- 원서(Markdeep)의 코드 추가/삭제 강조(`<ins>`/`<del>`)는 AsciiDoc에서 깨지므로, Python 주석(`# 추가`, `# 수정`)이나 AsciiDoc 콜아웃(`<1>`, `<2>`)으로 명확히 표시합니다.

### 2.4 어드모니션(Admonition) 블록
- 원서의 참고/주의 사항은 `[NOTE]`, `[IMPORTANT]`, `[WARNING]` 블록으로 변환합니다.
- **Python + `viser` 전용 해설**은 `[TIP]` 블록으로 통일합니다.
  ```asciidoc
  [TIP]
  .Python + Viser 팁: PPM 파일 대신 브라우저에서 실시간 확인하기
  ====
  원서에서는 표준 출력으로 PPM 텍스트 파일을 생성하지만, 이 에디션에서는 NumPy 배열에 픽셀을 채우고 `viser`의 `server.gui.add_image()`로 브라우저에서 렌더링 과정을 실시간으로 확인합니다.
  ====
  ```

### 2.5 그림 및 이미지
- 원서의 도해와 렌더링 결과 이미지는 로컬 `images/` 디렉터리에 보관하고 `:imagesdir: images`(개별 챕터에는 `ifndef::imagesdir[:imagesdir: images]`)를 사용해 오프라인·GitHub 환경에서도 깨지지 않도록 합니다.
- 그림 제목은 AsciiDoc의 자동 번호(`:figure-caption: 그림`)와 중복되지 않도록 수동 번호 없이 `.한국어 설명` 형식을 사용합니다.
  ```asciidoc
  .뷰포트와 픽셀 격자 구조
  image::fig-1.03-cam-geom.jpg[뷰포트와 픽셀 격자 구조,align=center]
  ```

---

## 3. 한국어 번역 및 문체 가이드

### 3.1 문체와 표기
- **문체**: 자연스럽고 명료한 기술 서적 한국어(**합니다/합시다** 체). 번역투 직역을 피하고 개념이 직관적으로 읽히도록 다듬습니다.
- **영문 병기**: 전문 용어가 처음 등장할 때는 `한국어 용어(English Term)`로 병기하고, 이후에는 한국어 용어를 일관되게 사용합니다.
- **코드 식별자**: 클래스·함수·변수·모듈명(`Vec3`, `Ray`, `HitRecord`, `server.gui.add_image`)은 원문 그대로 백틱(`` ` ``)으로 감쌉니다.

### 3.2 핵심 용어집 (Glossary)

| 원문 (English) | 한국어 번역 | 비고 |
| --- | --- | --- |
| ray | 광선 | |
| ray tracing / ray tracer | 레이 트레이싱(광선 추적) / 레이 트레이서 | |
| pixel / scanline | 픽셀 / 스캔라인 | |
| aspect ratio | 종횡비 | |
| viewport | 뷰포트 | |
| focal length | 초점 거리 | 카메라 중심~뷰포트 거리 |
| focus distance | 포커스 거리(초점 맞춤 거리) | Ch.13 `focus_dist`, `focal length`와 구분 |
| field of view (`vfov`) | 시야각(수직 시야각) | |
| hittable | 광선 교차 대상 | 클래스명 `Hittable` |
| hit record | 교차 기록 | 클래스명 `HitRecord` |
| surface normal / outward normal | 표면 법선 / 외향 법선 | |
| front face | 앞면 | |
| interval | 구간 | 클래스명 `Interval` |
| antialiasing | 안티앨리어싱 | |
| samples per pixel | 픽셀당 샘플 수 | |
| diffuse | 난반사 | |
| Lambertian | 람베르트 | 클래스명 `Lambertian` |
| albedo / reflectance | 알베도 / 반사율 | |
| shadow acne | 섀도우 아크네 | |
| gamma correction | 감마 보정 | |
| linear space / gamma space | 선형 공간 / 감마 공간 | |
| material | 재질 | 클래스명 `Material` |
| scatter / scattered ray | 산란 / 산란 광선 | |
| attenuation | 감쇠 | |
| metal / fuzziness | 금속 / 거칠기(퍼즈) | 클래스명 `Metal` |
| dielectric | 유전체 | 클래스명 `Dielectric` |
| refraction / refractive index | 굴절 / 굴절률 | |
| Snell's law | 스넬의 법칙 | |
| total internal reflection | 전반사 | |
| Schlick approximation | 슐릭 근사 | |
| positionable camera | 이동 가능한 카메라 | |
| defocus blur / depth of field | 초점 흐림(피사계 심도) | |
| defocus disk | 초점 흐림 원판 | |
| camera frustum | 카메라 절두체(프러스텀) | `viser` 3D 시각화 |

---

## 4. Python + `viser` 환경 및 API 기준

### 4.1 실행 환경
- **Python**: 3.10 이상 (표준 타입 힌트 `float | None`, `list[...]`, `tuple[...]`, `from __future__ import annotations` 사용)
- **필수 패키지**: `viser`, `numpy`, `pillow`
- **설치 명령** (`uv` 권장):
  ```bash
  uv pip install viser numpy pillow
  # 또는
  pip install viser numpy pillow
  ```
- 실행 후 브라우저에서 `http://localhost:8080`에 접속해 실시간 렌더링 이미지와 3D 장면을 확인합니다.

### 4.2 검증된 `viser` API 요약 (`viser` v1.x 기준)

모든 챕터의 코드는 공식 `viser` API 시그니처만 사용합니다.

1. **서버 시작 및 좌표계 설정**
   ```python
   import viser

   server = viser.ViserServer(host="0.0.0.0", port=8080)
   # 중요: viser 기본 상향축은 +Z이지만, 이 책(RTOW)은 오른손 좌표계 +Y 상향축을 사용합니다.
   server.scene.set_up_direction("+y")
   ```
2. **2D 렌더링 이미지 표시 및 점진적(Progressive) 업데이트 (`server.gui.add_image`)**
   ```python
   import numpy as np

   # shape: (H, W, 3), dtype: np.uint8
   framebuffer = np.zeros((image_height, image_width, 3), dtype=np.uint8)
   gui_image = server.gui.add_image(
       image=framebuffer,
       label="Rendered Image",
       format="png",  # 또는 "jpeg", jpeg_quality=85
   )

   # 스캔라인 루프 도중 주기적으로 갱신 (매 픽셀이 아니라 4~8 스캔라인마다 갱신 권장)
   gui_image.image = framebuffer.copy()
   ```
3. **진행률 표시줄 (`server.gui.add_progress_bar`)**
   ```python
   progress = server.gui.add_progress_bar(value=0.0, animated=True)
   # 값 범위: 0.0 ~ 100.0
   progress.value = (j + 1) / image_height * 100.0
   ```
4. **GUI 컨트롤 (`add_folder`, `add_slider`, `add_button`)**
   ```python
   with server.gui.add_folder("Render Settings"):
       vfov_slider = server.gui.add_slider(
           "Vertical FOV", min=10.0, max=120.0, step=1.0, initial_value=90.0
       )
       render_btn = server.gui.add_button("Re-render")

   @render_btn.on_click
   def _(_) -> None:
       ...
   ```
5. **3D 장면 시각화 (`server.scene`)**
   - **구체 (`add_icosphere`)**: 레이 트레이싱 대상 `Sphere`를 3D 뷰포트에 그대로 시각화
     ```python
     server.scene.add_icosphere(
         name=f"/world/sphere_{idx}",
         radius=sphere.radius,
         color=(180, 180, 180),  # 0~255 RGB 튜플
         position=sphere.center.to_tuple(),
         subdivisions=3,
     )
     ```
   - **카메라 절두체 (`add_camera_frustum`)**: 카메라 위치·방향·시야각과 렌더링된 이미지를 3D 공간에 투영
     - **좌표계 변환 주의**: `viser` 카메라는 OpenCV 규약(`+X` 오른쪽, `+Y` 아래, `+Z` 앞)을 따르므로, RTOW 카메라 기저 `(u, v, w)` (`+X=u` 오른쪽, `+Y=v` 위, `-Z=-w` 앞)를 회전 행렬 `R = np.column_stack([u, -v, -w])`로 변환해 `viser.transforms.SO3.from_matrix(R).wxyz`를 전달합니다. (`det(R) = +1`인 정직교 회전 행렬입니다.)
     ```python
     import viser.transforms as tf

     R = np.column_stack([u.to_tuple(), (-v).to_tuple(), (-w).to_tuple()])
     wxyz = tuple(tf.SO3.from_matrix(R).wxyz)

     frustum = server.scene.add_camera_frustum(
         name="/camera/frustum",
         fov=math.radians(vfov),
         aspect=image_width / image_height,
         scale=0.5,
         thickness=0.02,
         thickness_units="world",
         color=(40, 140, 255),
         image=framebuffer,
         position=lookfrom.to_tuple(),
         wxyz=wxyz,
     )
     # 렌더링 갱신 시: frustum.image = framebuffer.copy()
     ```
   - **광선/법선 디버그 선분 (`add_line_segments`)**: 샘플 광선이나 반사·굴절 경로를 3D로 시각화
     - **주의**: 구버전의 `line_width`는 deprecated 되었으므로 반드시 `thickness`와 `thickness_units="world"`(또는 `"screen"`)를 사용합니다.
     ```python
     # points: shape (N, 2, 3), colors: shape (N, 2, 3) uint8 또는 (3,)
     server.scene.add_line_segments(
         name="/debug/rays",
         points=points,
         colors=colors,
         thickness=0.01,
         thickness_units="world",
     )
     ```
   - **3D 이미지 평면 (`add_image`)**: 필요하면 3D 장면 좌표에 이미지 평면 배치
     ```python
     server.scene.add_image(
         name="/viewport_image",
         image=framebuffer,
         render_width=viewport_width,
         render_height=viewport_height,
         position=(0.0, 0.0, -focal_length),
     )
     ```
6. **서버 유지**
   ```python
   server.sleep_forever()
   ```

---

## 5. Python 코드 아키텍처 및 모듈 설계

### 5.1 설계 원칙: 교육적 명확성 + `viser` 실시간 시각화
1. **순수 Python 코어 + NumPy 프레임버퍼**:
   - `Vec3`, `Ray`, `HitRecord`, `Hittable`, `Sphere`, `Interval`, `Camera`, `Material`은 원서의 학습 흐름을 1:1로 따라갈 수 있도록 **읽기 쉬운 순수 Python(`math`, `random`, `dataclasses`, `abc`)**으로 작성합니다.
   - `numpy`는 **프레임버퍼(`(H, W, 3)` `uint8`)** 및 **`viser` 3D 지오메트리 배열** 전달에만 사용해 코드가 복잡해지지 않도록 합니다.
   - 이미지 파일 저장이 필요할 때는 `PIL.Image.fromarray(framebuffer).save("output.png")`를 사용합니다.
2. **Python다운 반환값 설계 (C++ 출력 매개변수 대체)**:
   - 원서 C++의 `bool hit(const ray& r, interval ray_t, hit_record& rec) const`는 Python에서 **`hit(self, r: Ray, ray_t: Interval) -> HitRecord | None`**으로 통일합니다.
   - 원서 C++의 `bool scatter(const ray& r_in, const hit_record& rec, color& attenuation, ray& scattered) const`는 Python에서 **`scatter(self, r_in: Ray, rec: HitRecord) -> tuple[Color, Ray] | None`**으로 통일합니다.
   - 이 패턴 덕분에 바다코끼리 연산자(`if (rec := world.hit(r, ray_t)) is not None:`)와 타입 체커가 깔끔하게 동작합니다.
3. **성능과 기본 해상도 가이드**:
   - 순수 Python 레이 트레이서는 C++보다 느리므로, 모든 챕터의 기본 실행 예제에서는 브라우저에서 빠르게 결과를 볼 수 있도록 **실습용 기본값**(`image_width = 400`, `samples_per_pixel = 10`~`50`, `max_depth = 10`~`50`)을 제공하고, 고화질 렌더링용 설정을 주석이나 `[TIP]`으로 함께 안내합니다.

### 5.2 전 챕터 공통 모듈 및 클래스 맵

| 모듈 | 주요 클래스 / 함수 | 도입 챕터 |
| --- | --- | --- |
| `rtweekend.py` | `INFINITY`, `PI`, `degrees_to_radians()`, `random_double()` | 6장 |
| `vec3.py` | `Vec3`, `Point3 = Vec3`, `Color = Vec3`, `dot()`, `cross()`, `unit_vector()`, `random_in_unit_disk()`, `random_unit_vector()`, `random_on_hemisphere()`, `reflect()`, `refract()` | 3장 (함수는 9~13장에서 점진적 추가) |
| `color.py` | `linear_to_gamma()`, `color_to_rgb_u8()` | 3장 (감마 보정은 9장에서 추가) |
| `ray.py` | `Ray(origin, direction)`, `at(t)` | 4장 |
| `interval.py` | `Interval(min, max)`, `size()`, `contains()`, `surrounds()`, `clamp()`, `Interval.EMPTY`, `Interval.UNIVERSE` | 6장 |
| `hittable.py` | `HitRecord`, `set_face_normal()`, `Hittable(ABC)` | 6장 |
| `hittable_list.py` | `HittableList(Hittable)` | 6장 |
| `sphere.py` | `Sphere(Hittable)` | 6장 |
| `material.py` | `Material(ABC)`, `Lambertian`, `Metal`, `Dielectric` | 10장 (9~11장에서 완성) |
| `camera.py` | `Camera`, `render(world, viewer=None)` | 7장 (8~13장에서 확장) |
| `viewer.py` | `ViserViewer` (2D 점진적 렌더링 + 진행률 + 3D 구체/카메라/광선 시각화) | 4~5장에서 간략 소개, 7장부터 표준 도우미로 활용 |

### 5.3 표준 `viewer.py` 도우미 패턴

2~3장에서는 `viser.ViserServer()`를 직접 10줄 내외로 호출해 진입 장벽을 낮추고, 7장(`Camera` 클래스 분리)부터는 아래 `ViserViewer` 도우미를 일관되게 사용합니다.

```python
# viewer.py
from __future__ import annotations

import math
from pathlib import Path
from typing import Iterable

import numpy as np
from PIL import Image
import viser
import viser.transforms as tf

from sphere import Sphere
from vec3 import Point3, Vec3


class ViserViewer:
    """레이 트레이싱 결과를 실시간 2D 이미지와 3D 장면으로 시각화하는 도우미."""

    def __init__(
        self,
        image_width: int,
        image_height: int,
        port: int = 8080,
        title: str = "Rendered Image",
    ) -> None:
        self.image_width = image_width
        self.image_height = image_height
        self.framebuffer = np.zeros((image_height, image_width, 3), dtype=np.uint8)

        self.server = viser.ViserServer(host="0.0.0.0", port=port)
        self.server.scene.set_up_direction("+y")

        self.gui_image = self.server.gui.add_image(
            image=self.framebuffer,
            label=title,
            format="png",
        )
        self.progress = self.server.gui.add_progress_bar(value=0.0, animated=True)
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
            if obj.mat is not None and hasattr(obj.mat, "albedo"):
                a = obj.mat.albedo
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
```

### 5.4 챕터별 `viser` 활용 로드맵

| 챕터 | `viser` 활용 포인트 |
| --- | --- |
| 2장 (이미지 출력) | `server.gui.add_image()` + `add_progress_bar()`로 그라데이션 이미지 실시간 출력 + PNG 저장 |
| 3장 (`Vec3`) | `color_to_rgb_u8()`로 NumPy 프레임버퍼에 기록 |
| 4장 (광선과 배경) | `add_camera_frustum()`으로 원점 카메라와 하늘 그라데이션 미리보기 |
| 5~6장 (구체·법선) | `add_icosphere()`로 3D 뷰포트에 구체 배치 + `add_line_segments()`로 샘플 광선·법선 시각화 |
| 7~8장 (카메라·AA) | `ViserViewer` 표준화, 진행률 바 + 8스캔라인마다 점진적 업데이트 |
| 9~11장 (재질) | 재질 알베도 색상을 3D 구체에 반영, 반사·굴절 디버그 광선 시각화 옵션 |
| 12~13장 (카메라·DOF) | `add_slider()`로 `vfov`, `defocus_angle` 조절 + `add_button("Re-render")` 인터랙티브 재렌더링 |
| 14장 (최종 장면) | 최종 장면을 `viser`에서 실시간 점진적 렌더링 + `output.png` 저장 + 병렬화/최적화 안내 |
