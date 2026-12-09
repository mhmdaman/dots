"""
<<<<<<< HEAD
Winter Lakeside Swing — halftone Pygame scene
---------------------------------------------
A crisp, dot-matrix winter afternoon scene inspired by the reference artwork.

Performance:
- The static halftone background (sky, afternoon sun, mountain, crystal-clear
  lake, snowbank, and oak/willow tree) is rendered once and cached.
- Each frame only updates the dynamic halftone cells affected by the gently
  oscillating swing, its soft snow shadow, and calm falling snowflakes.

Controls:
- F11 : Toggle fullscreen
- Esc : Quit

Install:
    python -m pip install pygame
=======
Four-Season Lakeside Swing — halftone Pygame scene
--------------------------------------------------
A crisp, dot-matrix lakeside scene that transitions organically through the
seasons every 5 seconds with no blurry post-processing:

1. Summer (Greenery): Lush backlit green foliage around the boughs and fine
   weeping-willow strands, diagonal sunbeams, vivid turquoise lake, dappled
   meadow grass, and fluttering butterflies.
2. Summer -> Autumn: Foliage shifts in a natural wave from green through warm
   gold into fiery amber and burnt orange as meadow grass turns golden and
   butterflies disperse.
3. Autumn: Fiery autumn canopy, golden leaf-covered bank, sunlit teal lake, and
   drifting autumn leaves.
4. Autumn -> Winter (Leaf Shedding): Individual leaves shed from the outer
   tendrils inward, spawning falling leaves from the branches and revealing the
   bare winter tree while crisp white snow accumulates organically on the ground
   and wooden swing seat.
5. Winter: Bare winter branches, bright pure-white snowbank, crystal-clear
   sunlit afternoon lake, and calm falling snowflakes (then blooms back into
   Summer).

Controls:
- Space : Pause / resume seasonal progression
- 1/2/3 : Jump to Summer / Autumn / Winter
- F11   : Toggle fullscreen
- Esc   : Quit

Install:
    python -m pip install pygame numpy
>>>>>>> 5bcaf83 (added different features)

Run:
    python first.py
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Sequence

<<<<<<< HEAD
=======
import numpy as np
>>>>>>> 5bcaf83 (added different features)
import pygame


# ---------------------------------------------------------------------
<<<<<<< HEAD
# Display & grid configuration
=======
# Display, grid & timing configuration
>>>>>>> 5bcaf83 (added different features)
# ---------------------------------------------------------------------
COLS = 160
ROWS = 194
CELL = 7
DOT_RADIUS = 3

WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
FPS = 60

SKY_END = 0.445
LAKE_END = 0.735

<<<<<<< HEAD
SUN_U = 0.275
SUN_V = 0.145
=======
SUN_U = 0.265
SUN_V = 0.142
>>>>>>> 5bcaf83 (added different features)

SWING_LEFT_U = 0.505
SWING_RIGHT_U = 0.680
SWING_SEAT_V = 0.698

<<<<<<< HEAD
=======
# 5 seconds per season with smooth natural transitions
SEASON_HOLD_SECONDS = 5.0
SUMMER_TO_AUTUMN_SECONDS = 2.6
AUTUMN_TO_WINTER_SECONDS = 3.4
WINTER_TO_SUMMER_SECONDS = 2.6

T_SUMMER_END = SEASON_HOLD_SECONDS
T_AUTUMN_START = T_SUMMER_END + SUMMER_TO_AUTUMN_SECONDS
T_AUTUMN_END = T_AUTUMN_START + SEASON_HOLD_SECONDS
T_WINTER_START = T_AUTUMN_END + AUTUMN_TO_WINTER_SECONDS
T_WINTER_END = T_WINTER_START + SEASON_HOLD_SECONDS
CYCLE_DURATION = T_WINTER_END + WINTER_TO_SUMMER_SECONDS

>>>>>>> 5bcaf83 (added different features)
Color = tuple[int, int, int]
Point = tuple[float, float]


@dataclass(frozen=True)
<<<<<<< HEAD
class Palette:
    """Cohesive winter-afternoon color palette."""

    sky_top: Color = (148, 182, 218)
    sky_bottom: Color = (206, 226, 244)
    sun_core: Color = (255, 252, 238)
    sun_halo: Color = (250, 232, 198)

    mountain_lit: Color = (182, 202, 224)
    mountain_shade: Color = (146, 168, 194)
    treeline: Color = (38, 50, 68)
    treeline_frost: Color = (212, 226, 240)

    lake_deep: Color = (40, 78, 114)
    lake_mid: Color = (68, 126, 164)
    lake_shallow: Color = (128, 184, 208)
    lake_sun_glow: Color = (255, 244, 210)
    lake_sparkle: Color = (255, 253, 242)

    snow_bright: Color = (254, 255, 255)
    snow_mid: Color = (242, 247, 253)
    snow_bottom: Color = (224, 234, 247)
    snow_shadow: Color = (184, 202, 226)

    bark_dark: Color = (32, 24, 20)
    bark_mid: Color = (58, 44, 34)
    bark_rim: Color = (88, 69, 53)
    moss: Color = (118, 114, 84)

    rope_core: Color = (214, 194, 140)
    rope_shade: Color = (164, 144, 98)
    seat_snow: Color = (252, 254, 255)
    seat_wood: Color = (148, 122, 84)
    seat_under: Color = (98, 82, 62)

    flake: Color = (253, 254, 255)
    letterbox: Color = (12, 15, 21)


PALETTE = Palette()


# ---------------------------------------------------------------------
# Color & geometry helpers
=======
class SeasonColors:
    """Crisp, bright seasonal palette."""

    sky_top: Color
    sky_bottom: Color
    sun_core: Color
    sun_halo: Color
    sunbeam_tint: Color

    mountain_lit: Color
    mountain_shade: Color
    treeline: Color
    treeline_highlight: Color

    lake_deep: Color
    lake_mid: Color
    lake_shallow: Color
    lake_sun_glow: Color
    lake_sparkle: Color
    lake_edge: Color

    ground_bright: Color
    ground_mid: Color
    ground_bottom: Color
    ground_shadow: Color


SUMMER_COLORS = SeasonColors(
    sky_top=(180, 224, 218),
    sky_bottom=(224, 244, 234),
    sun_core=(255, 254, 240),
    sun_halo=(248, 244, 210),
    sunbeam_tint=(246, 252, 224),
    mountain_lit=(176, 210, 204),
    mountain_shade=(136, 174, 174),
    treeline=(28, 60, 40),
    treeline_highlight=(72, 118, 58),
    lake_deep=(34, 118, 142),
    lake_mid=(60, 160, 178),
    lake_shallow=(104, 192, 200),
    lake_sun_glow=(250, 255, 238),
    lake_sparkle=(255, 255, 248),
    lake_edge=(182, 224, 196),
    ground_bright=(200, 230, 84),
    ground_mid=(168, 206, 60),
    ground_bottom=(144, 186, 50),
    ground_shadow=(48, 76, 32),
)

AUTUMN_COLORS = SeasonColors(
    sky_top=(176, 202, 196),
    sky_bottom=(226, 222, 192),
    sun_core=(255, 250, 230),
    sun_halo=(255, 230, 182),
    sunbeam_tint=(255, 236, 192),
    mountain_lit=(174, 184, 156),
    mountain_shade=(134, 150, 134),
    treeline=(42, 66, 34),
    treeline_highlight=(124, 106, 44),
    lake_deep=(38, 112, 140),
    lake_mid=(66, 152, 172),
    lake_shallow=(108, 178, 192),
    lake_sun_glow=(255, 246, 214),
    lake_sparkle=(255, 252, 238),
    lake_edge=(208, 200, 140),
    ground_bright=(246, 212, 90),
    ground_mid=(224, 180, 56),
    ground_bottom=(198, 150, 44),
    ground_shadow=(78, 66, 38),
)

WINTER_COLORS = SeasonColors(
    sky_top=(156, 190, 226),
    sky_bottom=(214, 232, 248),
    sun_core=(255, 253, 240),
    sun_halo=(252, 236, 204),
    sunbeam_tint=(248, 244, 230),
    mountain_lit=(188, 208, 230),
    mountain_shade=(150, 172, 198),
    treeline=(38, 50, 68),
    treeline_highlight=(216, 230, 244),
    lake_deep=(42, 82, 118),
    lake_mid=(70, 130, 168),
    lake_shallow=(132, 188, 212),
    lake_sun_glow=(255, 246, 216),
    lake_sparkle=(255, 254, 244),
    lake_edge=(214, 234, 246),
    ground_bright=(255, 255, 255),
    ground_mid=(246, 250, 255),
    ground_bottom=(230, 238, 250),
    ground_shadow=(186, 204, 228),
)

BARK_DARK: Color = (34, 25, 21)
BARK_MID: Color = (62, 47, 36)
BARK_RIM: Color = (94, 74, 56)
MOSS_SUMMER: Color = (128, 166, 60)
MOSS_AUTUMN: Color = (162, 124, 54)
MOSS_WINTER: Color = (118, 114, 84)

ROPE_CORE: Color = (224, 204, 148)
ROPE_SHADE: Color = (170, 150, 102)
SEAT_WOOD: Color = (158, 132, 92)
SEAT_UNDER: Color = (104, 86, 64)
SEAT_SNOW: Color = (254, 255, 255)
FLAKE_COLOR: Color = (254, 255, 255)
LETTERBOX_COLOR: Color = (12, 15, 21)


# ---------------------------------------------------------------------
# Color & math helpers
>>>>>>> 5bcaf83 (added different features)
# ---------------------------------------------------------------------
def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = clamp((x - edge0) / (edge1 - edge0))
    return t * t * (3.0 - 2.0 * t)


<<<<<<< HEAD
=======
def smoothstep_np(edge0: np.ndarray | float, edge1: np.ndarray | float, x: float) -> np.ndarray:
    t = np.clip((x - edge0) / np.maximum(1e-6, edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


>>>>>>> 5bcaf83 (added different features)
def mix(c1: Color, c2: Color, amount: float) -> Color:
    t = clamp(amount)
    return (
        round(c1[0] + (c2[0] - c1[0]) * t),
        round(c1[1] + (c2[1] - c1[1]) * t),
        round(c1[2] + (c2[2] - c1[2]) * t),
    )


<<<<<<< HEAD
def luminance(col: Color) -> float:
    return (0.2126 * col[0] + 0.7152 * col[1] + 0.0722 * col[2]) / 255.0


def dot_gap_color(col: Color) -> Color:
    """Compute the subtle cell-backdrop color so snow stays bright white."""
    lum = luminance(col)
    backdrop_weight = 0.34 + 0.44 * (lum ** 1.15)
    return mix((16, 21, 29), col, backdrop_weight)


def draw_halftone_dot(surface: pygame.Surface, gx: int, gy: int, col: Color) -> None:
    """Draw one halftone dot cell at grid coordinates (gx, gy)."""
    x0 = gx * CELL
    y0 = gy * CELL
    surface.fill(dot_gap_color(col), (x0, y0, CELL, CELL))
    pygame.draw.circle(surface, col, (x0 + CELL // 2, y0 + CELL // 2), DOT_RADIUS)
=======
def hash01(gx: float, gy: float, seed: float = 0.0) -> float:
    val = math.sin(gx * 12.9898 + gy * 78.233 + seed * 37.719) * 43758.5453
    return val - math.floor(val)


def value_noise(x: float, y: float, seed: float = 0.0) -> float:
    ix = math.floor(x)
    iy = math.floor(y)
    fx = x - ix
    fy = y - iy
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)

    a = hash01(ix, iy, seed)
    b = hash01(ix + 1, iy, seed)
    c = hash01(ix, iy + 1, seed)
    d = hash01(ix + 1, iy + 1, seed)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy


def fbm(x: float, y: float, seed: float = 0.0) -> float:
    return (
        0.58 * value_noise(x, y, seed)
        + 0.28 * value_noise(x * 2.1, y * 2.1, seed + 5.3)
        + 0.14 * value_noise(x * 4.3, y * 4.3, seed + 11.7)
    )
>>>>>>> 5bcaf83 (added different features)


def point_segment_distance(
    px: float, py: float, ax: float, ay: float, bx: float, by: float
) -> tuple[float, float]:
<<<<<<< HEAD
    """Return (distance, projection_t) from point (px, py) to segment AB."""
=======
>>>>>>> 5bcaf83 (added different features)
    dx = bx - ax
    dy = by - ay
    denom = dx * dx + dy * dy
    if denom <= 1e-9:
        return math.hypot(px - ax, py - ay), 0.0
    t = clamp(((px - ax) * dx + (py - ay) * dy) / denom)
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy)), t


# ---------------------------------------------------------------------
<<<<<<< HEAD
# Tree geometry (normalized coordinates, evaluated cleanly in grid space)
=======
# Fast crisp halftone renderer (preallocated buffers, zero blur)
# ---------------------------------------------------------------------
class HalftoneRenderer:
    """Converts a (COLS, ROWS, 3) grid array into crisp circular halftone dots."""

    def __init__(self) -> None:
        tile_dot = pygame.Surface((CELL, CELL)).convert()
        tile_dot.fill((0, 0, 0))
        pygame.draw.circle(tile_dot, (255, 255, 255), (CELL // 2, CELL // 2), DOT_RADIUS)

        tile_inv = pygame.Surface((CELL, CELL)).convert()
        tile_inv.fill((255, 255, 255))
        pygame.draw.circle(tile_inv, (0, 0, 0), (CELL // 2, CELL // 2), DOT_RADIUS)

        self.circle_mask = self._tile_surface(tile_dot)
        self.inv_circle_mask = self._tile_surface(tile_inv)

        self.dot_small = pygame.Surface((COLS, ROWS)).convert()
        self.gap_small = pygame.Surface((COLS, ROWS)).convert()
        self.dot_full = pygame.Surface((WIDTH, HEIGHT)).convert()
        self.gap_full = pygame.Surface((WIDTH, HEIGHT)).convert()

    @staticmethod
    def _tile_surface(tile: pygame.Surface) -> pygame.Surface:
        full = pygame.Surface((WIDTH, HEIGHT)).convert()
        for gx in range(COLS):
            full.blit(tile, (gx * CELL, 0))
        row_strip = full.subsurface((0, 0, WIDTH, CELL)).copy()
        for gy in range(1, ROWS):
            full.blit(row_strip, (0, gy * CELL))
        return full

    def render(self, grid_rgb: np.ndarray, out_surface: pygame.Surface) -> None:
        """Render float32/uint8 array of shape (COLS, ROWS, 3) onto out_surface."""
        dot_f = np.clip(grid_rgb, 0.0, 255.0)
        lum = (
            0.2126 * dot_f[..., 0] + 0.7152 * dot_f[..., 1] + 0.0722 * dot_f[..., 2]
        ) * (1.0 / 255.0)
        weight = (0.36 + 0.44 * (lum ** 1.12))[..., None]
        gap_base = np.array((16.0, 21.0, 29.0), dtype=np.float32)
        gap_u8 = (gap_base * (1.0 - weight) + dot_f * weight).astype(np.uint8)
        dot_u8 = dot_f.astype(np.uint8)

        pygame.surfarray.blit_array(self.dot_small, dot_u8)
        pygame.surfarray.blit_array(self.gap_small, gap_u8)

        pygame.transform.scale(self.dot_small, (WIDTH, HEIGHT), self.dot_full)
        pygame.transform.scale(self.gap_small, (WIDTH, HEIGHT), out_surface)

        self.dot_full.blit(self.circle_mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        out_surface.blit(self.inv_circle_mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        out_surface.blit(self.dot_full, (0, 0), special_flags=pygame.BLEND_RGB_ADD)


# ---------------------------------------------------------------------
# Tree geometry (shared across every season)
>>>>>>> 5bcaf83 (added different features)
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class BranchSegment:
    ax: float
    ay: float
    bx: float
    by: float
    ra: float
    rb: float


<<<<<<< HEAD
# Main sweeping limb supporting the swing and hanging moss.
=======
>>>>>>> 5bcaf83 (added different features)
MAIN_BRANCH_CURVE: tuple[tuple[float, float, float], ...] = (
    (-0.05, 0.282, 0.011),
    (0.10, 0.232, 0.013),
    (0.26, 0.205, 0.015),
    (0.42, 0.198, 0.016),
    (0.56, 0.211, 0.017),
    (0.68, 0.238, 0.019),
    (0.80, 0.285, 0.022),
    (0.90, 0.345, 0.025),
)

<<<<<<< HEAD
# Secondary canopy branches (normalized (u, v, thickness)).
SECONDARY_BRANCH_CURVES: tuple[tuple[tuple[float, float, float], ...], ...] = (
    # Upper canopy: sweeping asymmetrically from the trunk and tapering across the top
=======
SECONDARY_BRANCH_CURVES: tuple[tuple[tuple[float, float, float], ...], ...] = (
>>>>>>> 5bcaf83 (added different features)
    (
        (-0.04, 0.024, 0.008),
        (0.14, 0.014, 0.011),
        (0.34, 0.022, 0.013),
        (0.54, 0.036, 0.016),
        (0.73, 0.072, 0.020),
        (0.89, 0.140, 0.026),
    ),
<<<<<<< HEAD
    # Upper-left gnarled limbs reaching up and out (leaving the sun pocket clear)
    ((-0.03, 0.185, 0.009), (0.05, 0.142, 0.008), (0.11, 0.095, 0.007), (0.16, 0.042, 0.005)),
    ((0.03, 0.252, 0.010), (0.09, 0.198, 0.008), (0.13, 0.152, 0.006), (0.14, 0.092, 0.004)),
    ((0.12, 0.228, 0.008), (0.17, 0.182, 0.007), (0.20, 0.142, 0.005), (0.21, 0.098, 0.003)),
    # Central branching forks (gnarled, tapering into fine upper twigs)
=======
    ((-0.03, 0.185, 0.009), (0.05, 0.142, 0.008), (0.11, 0.095, 0.007), (0.16, 0.042, 0.005)),
    ((0.03, 0.252, 0.010), (0.09, 0.198, 0.008), (0.13, 0.152, 0.006), (0.14, 0.092, 0.004)),
    ((0.12, 0.228, 0.008), (0.17, 0.182, 0.007), (0.20, 0.142, 0.005), (0.21, 0.098, 0.003)),
>>>>>>> 5bcaf83 (added different features)
    ((0.33, 0.201, 0.010), (0.37, 0.152, 0.008), (0.39, 0.102, 0.006), (0.38, 0.048, 0.004)),
    ((0.37, 0.152, 0.006), (0.43, 0.118, 0.005), (0.48, 0.088, 0.003)),
    ((0.48, 0.203, 0.010), (0.53, 0.155, 0.008), (0.59, 0.116, 0.006), (0.64, 0.070, 0.004)),
    ((0.53, 0.155, 0.006), (0.54, 0.105, 0.004), (0.52, 0.062, 0.003)),
<<<<<<< HEAD
    # Right-side limbs growing out from trunk and main bough
=======
>>>>>>> 5bcaf83 (added different features)
    ((0.63, 0.225, 0.010), (0.69, 0.175, 0.008), (0.75, 0.142, 0.006), (0.81, 0.115, 0.005)),
    ((0.76, 0.266, 0.012), (0.81, 0.212, 0.010), (0.85, 0.178, 0.009), (0.89, 0.165, 0.010)),
    ((0.68, 0.098, 0.007), (0.75, 0.118, 0.010), (0.83, 0.132, 0.014), (0.90, 0.142, 0.018)),
    ((0.83, 0.298, 0.011), (0.87, 0.258, 0.013), (0.90, 0.232, 0.015)),
<<<<<<< HEAD
    # Delicate secondary twigs
=======
>>>>>>> 5bcaf83 (added different features)
    ((0.25, 0.206, 0.005), (0.28, 0.178, 0.004), (0.30, 0.155, 0.003)),
    ((0.69, 0.175, 0.005), (0.66, 0.132, 0.004), (0.64, 0.095, 0.003)),
    ((0.79, 0.088, 0.006), (0.73, 0.045, 0.004), (0.68, 0.015, 0.003)),
)


def _to_grid_segments(
    curves: Sequence[Sequence[tuple[float, float, float]]],
) -> list[BranchSegment]:
    segments: list[BranchSegment] = []
    for curve in curves:
        pts = [(u * COLS, v * ROWS, t * ROWS) for u, v, t in curve]
        for (ax, ay, ra), (bx, by, rb) in zip(pts[:-1], pts[1:]):
            segments.append(BranchSegment(ax, ay, bx, by, ra, rb))
    return segments


BRANCH_SEGMENTS = _to_grid_segments((MAIN_BRANCH_CURVE, *SECONDARY_BRANCH_CURVES))


def eval_curve_at_u(
    curve: Sequence[tuple[float, float, float]], u: float
) -> tuple[float, float]:
<<<<<<< HEAD
    """Interpolate (v, thickness) along a polyline curve at normalized horizontal u."""
=======
>>>>>>> 5bcaf83 (added different features)
    if u <= curve[0][0]:
        return curve[0][1], curve[0][2]
    for (u0, v0, t0), (u1, v1, t1) in zip(curve[:-1], curve[1:]):
        if u <= u1:
            alpha = (u - u0) / max(1e-6, u1 - u0)
            return v0 + (v1 - v0) * alpha, t0 + (t1 - t0) * alpha
    return curve[-1][1], curve[-1][2]


def main_branch_bottom_gy(gx: float) -> float:
<<<<<<< HEAD
    """Exact grid-Y of the underside of the main sweeping branch at grid-X gx."""
=======
>>>>>>> 5bcaf83 (added different features)
    v, thickness = eval_curve_at_u(MAIN_BRANCH_CURVE, gx / COLS)
    return (v + thickness * 0.72) * ROWS


<<<<<<< HEAD
def branch_color_at(gx: float, gy: float) -> Color | None:
    """Return bark color if (gx, gy) falls on a branch, otherwise None."""
    best_ratio = 1.0
    best_segment: BranchSegment | None = None

    for seg in BRANCH_SEGMENTS:
        pad = max(seg.ra, seg.rb) + 0.5
=======
def branch_distance_info(gx: float, gy: float) -> tuple[float, float] | None:
    """Return (best_ratio, min_pixel_distance) to the branch network, or None if far."""
    best_ratio = 2.0
    min_dist = 999.0

    for seg in BRANCH_SEGMENTS:
        pad = max(seg.ra, seg.rb) + 9.0
>>>>>>> 5bcaf83 (added different features)
        if (
            gx < min(seg.ax, seg.bx) - pad
            or gx > max(seg.ax, seg.bx) + pad
            or gy < min(seg.ay, seg.by) - pad
            or gy > max(seg.ay, seg.by) + pad
        ):
            continue
        dist, t = point_segment_distance(gx, gy, seg.ax, seg.ay, seg.bx, seg.by)
<<<<<<< HEAD
=======
        if dist < min_dist:
            min_dist = dist
>>>>>>> 5bcaf83 (added different features)
        radius = seg.ra + (seg.rb - seg.ra) * t
        if radius > 0.0 and dist < radius:
            ratio = dist / radius
            if ratio < best_ratio:
                best_ratio = ratio
<<<<<<< HEAD
                best_segment = seg

    if best_segment is None:
        return None

    # Subtle afternoon sun rim-light on sun-facing upper-left branch edges
    u = gx / COLS
    v = gy / ROWS
    sun_proximity = math.exp(-(((u - SUN_U) / 0.35) ** 2 + ((v - SUN_V) / 0.25) ** 2))
    shade = mix(PALETTE.bark_dark, PALETTE.bark_mid, best_ratio * 0.65)
    if best_ratio > 0.68 and sun_proximity > 0.15:
        shade = mix(shade, PALETTE.bark_rim, sun_proximity * 0.45)
=======

    if best_ratio < 1.0 or min_dist < 9.0:
        return best_ratio, min_dist
    return None


def branch_color_at(gx: float, gy: float) -> Color | None:
    info = branch_distance_info(gx, gy)
    if info is None or info[0] >= 1.0:
        return None
    best_ratio = info[0]
    u = gx / COLS
    v = gy / ROWS
    sun_proximity = math.exp(-(((u - SUN_U) / 0.35) ** 2 + ((v - SUN_V) / 0.25) ** 2))
    shade = mix(BARK_DARK, BARK_MID, best_ratio * 0.65)
    if best_ratio > 0.68 and sun_proximity > 0.15:
        shade = mix(shade, BARK_RIM, sun_proximity * 0.48)
>>>>>>> 5bcaf83 (added different features)
    return shade


def trunk_bounds_u(v: float) -> float:
<<<<<<< HEAD
    """Left edge of the tree trunk at normalized height v."""
=======
>>>>>>> 5bcaf83 (added different features)
    root_flare = 0.064 * math.exp(-((v - 0.775) / 0.085) ** 2)
    taper = 0.012 * v
    organic_edge = 0.0035 * math.sin(v * 32.0) + 0.002 * math.cos(v * 67.0)
    return 0.882 - taper - root_flare + organic_edge


def trunk_bottom_v(u: float) -> float:
<<<<<<< HEAD
    """Natural uneven root-base height where the trunk meets the snow."""
=======
>>>>>>> 5bcaf83 (added different features)
    return 0.790 + 0.005 * math.sin(u * 95.0) + 0.004 * math.cos(u * 42.0)


# ---------------------------------------------------------------------
<<<<<<< HEAD
# Scene layer samplers
# ---------------------------------------------------------------------
def mountain_ridge_v(u: float) -> float:
    """Normalized vertical coordinate of the distant mountain ridge."""
=======
# Environment samplers (Summer, Autumn, Winter)
# ---------------------------------------------------------------------
def mountain_ridge_v(u: float) -> float:
>>>>>>> 5bcaf83 (added different features)
    main_peak = 0.205 * math.exp(-((u - 0.415) / 0.235) ** 2)
    shoulder = 0.028 * math.exp(-((u - 0.19) / 0.13) ** 2)
    crags = 0.007 * math.sin(u * 23.0) + 0.0035 * math.sin(u * 53.0)
    return 0.345 - main_peak - shoulder + crags


def shore_v(u: float) -> float:
<<<<<<< HEAD
    """Normalized vertical coordinate of the foreground snowy lakeshore."""
    return LAKE_END + 0.0045 * math.sin(u * 11.0 + 0.4) + 0.0020 * math.sin(u * 27.0)


def sample_sky_and_mountain(gx: int, gy: int) -> Color:
    u = gx / COLS
    v = gy / ROWS

    col = mix(PALETTE.sky_top, PALETTE.sky_bottom, (v / SKY_END) ** 0.85)

    # Crisp afternoon sun and soft atmospheric glow
    aspect = HEIGHT / WIDTH
    sun_dist = math.hypot(u - SUN_U, (v - SUN_V) * aspect)
    halo = math.exp(-((sun_dist / 0.16) ** 2))
    corona = math.exp(-((sun_dist / 0.055) ** 2))
    col = mix(col, PALETTE.sun_halo, halo * 0.34)
    col = mix(col, PALETTE.sun_core, corona * 0.84)
    if sun_dist < 0.022:
        col = PALETTE.sun_core

    # Mountain silhouette behind the branches (sunlit left slope, cool right slope)
    ridge = mountain_ridge_v(u)
    if v > ridge:
        slope_light = smoothstep(0.56, 0.24, u)
        mountain_col = mix(PALETTE.mountain_shade, PALETTE.mountain_lit, slope_light)
        haze = smoothstep(ridge, SKY_END, v) * 0.25
        mountain_col = mix(mountain_col, PALETTE.sky_bottom, haze)
        col = mix(col, mountain_col, 0.82)

    # Far pine treeline with organic snow-frosted shoreline
=======
    return LAKE_END + 0.0045 * math.sin(u * 11.0 + 0.4) + 0.0020 * math.sin(u * 27.0)


def sunbeam_factor(u: float, v: float) -> float:
    beam_coord = (u - 0.18) - (v - 0.10) * 0.62
    beam1 = math.exp(-((beam_coord / 0.11) ** 2))
    beam2 = 0.65 * math.exp(-(((beam_coord - 0.21) / 0.085) ** 2))
    beam3 = 0.55 * math.exp(-(((beam_coord + 0.16) / 0.08) ** 2))
    vertical_fade = smoothstep(0.02, 0.16, v) * smoothstep(0.84, 0.22, v)
    return clamp((beam1 + beam2 + beam3) * vertical_fade)


def sample_sky_and_mountain(
    gx: int, gy: int, pal: SeasonColors, season_tag: str
) -> Color:
    u = gx / COLS
    v = gy / ROWS

    col = mix(pal.sky_top, pal.sky_bottom, (v / SKY_END) ** 0.85)

    aspect = HEIGHT / WIDTH
    sun_dist = math.hypot(u - SUN_U, (v - SUN_V) * aspect)
    halo = math.exp(-((sun_dist / 0.18) ** 2))
    corona = math.exp(-((sun_dist / 0.058) ** 2))
    col = mix(col, pal.sun_halo, halo * 0.40)
    col = mix(col, pal.sun_core, corona * 0.82)
    if sun_dist < 0.022:
        col = pal.sun_core

    ridge = mountain_ridge_v(u)
    if v > ridge:
        slope_light = smoothstep(0.56, 0.24, u)
        mountain_col = mix(pal.mountain_shade, pal.mountain_lit, slope_light)
        haze = smoothstep(ridge, SKY_END, v) * 0.25
        mountain_col = mix(mountain_col, pal.sky_bottom, haze)
        col = mix(col, mountain_col, 0.82)

    if season_tag in ("summer", "autumn"):
        beam = sunbeam_factor(u, v)
        col = mix(col, pal.sunbeam_tint, beam * 0.26)

>>>>>>> 5bcaf83 (added different features)
    tree_h = (
        0.022
        + 0.008 * math.sin(gx * 0.31)
        + 0.006 * math.sin(gx * 0.77 + 1.1)
        + 0.004 * math.cos(gx * 1.37)
    )
    if v > SKY_END - tree_h:
<<<<<<< HEAD
        col = PALETTE.treeline
        bank_band = smoothstep(SKY_END - 0.012, SKY_END, v)
        frost_hash = math.sin(gx * 12.9898 + gy * 78.233) * 43758.5453
        frost_frac = frost_hash - math.floor(frost_hash)
        if bank_band > 0.20 and frost_frac > 0.62 - 0.28 * bank_band:
            col = mix(col, PALETTE.treeline_frost, bank_band * 0.80)
=======
        col = pal.treeline
        if season_tag == "winter":
            bank_band = smoothstep(SKY_END - 0.012, SKY_END, v)
            if bank_band > 0.20 and hash01(gx, gy, 3.1) > 0.62 - 0.28 * bank_band:
                col = mix(col, pal.treeline_highlight, bank_band * 0.82)
        else:
            top_band = smoothstep(SKY_END - tree_h + 0.010, SKY_END - tree_h, v)
            if top_band > 0.15:
                col = mix(col, pal.treeline_highlight, top_band * 0.42)
>>>>>>> 5bcaf83 (added different features)

    return col


<<<<<<< HEAD
def sample_crystal_lake(gx: int, gy: int, shore: float) -> Color:
=======
def sample_lake(
    gx: int, gy: int, shore: float, pal: SeasonColors, season_tag: str
) -> Color:
>>>>>>> 5bcaf83 (added different features)
    u = gx / COLS
    v = gy / ROWS
    lake_pos = clamp((v - SKY_END) / max(1e-4, shore - SKY_END))

<<<<<<< HEAD
    # Crystal-clear alpine gradient: deep reflected blue -> clear mid teal -> shallow ice
    if lake_pos < 0.55:
        col = mix(PALETTE.lake_deep, PALETTE.lake_mid, smoothstep(0.05, 0.55, lake_pos))
    else:
        col = mix(PALETTE.lake_mid, PALETTE.lake_shallow, smoothstep(0.55, 1.0, lake_pos))

    # Subtle inverted reflection of the dark distant treeline near the far shore
    if lake_pos < 0.16:
        refl_strength = (1.0 - lake_pos / 0.16) * 0.55
        col = mix(col, PALETTE.treeline, refl_strength)

    # Subtle perspective water ripples (tighter far away, broader near the snowbank)
=======
    if lake_pos < 0.55:
        col = mix(pal.lake_deep, pal.lake_mid, smoothstep(0.05, 0.55, lake_pos))
    else:
        col = mix(pal.lake_mid, pal.lake_shallow, smoothstep(0.55, 1.0, lake_pos))

    if lake_pos < 0.16:
        col = mix(col, pal.treeline, (1.0 - lake_pos / 0.16) * 0.52)

>>>>>>> 5bcaf83 (added different features)
    depth_coord = (lake_pos ** 0.65) * 42.0
    wave = (
        0.60 * math.sin(depth_coord * 1.45 + math.sin(gx * 0.09) * 1.8)
        + 0.40 * math.sin(depth_coord * 2.65 - math.cos(gx * 0.16 + gy * 0.05) * 1.3)
    )
    if wave > 0.35:
        ripple_amt = smoothstep(0.35, 1.0, wave) * (0.20 + 0.18 * lake_pos)
<<<<<<< HEAD
        col = mix(col, (148, 198, 224), ripple_amt)

    # Afternoon sun-path shimmer across the crystal-clear lake
    sun_path_u = SUN_U + 0.050 * lake_pos
    sun_width = 0.045 + 0.110 * lake_pos
    sun_band = math.exp(-(((u - sun_path_u) / sun_width) ** 2))

    # Warm afternoon sheen in the sun corridor
    col = mix(col, PALETTE.lake_sun_glow, sun_band * (0.14 + 0.16 * (1.0 - lake_pos)))

    # Crisp sun-glint sparkles concentrated along wave crests in the sun path
    glint_hash = math.sin(gx * 12.9898 + gy * 78.233) * 43758.5453
    glint_frac = glint_hash - math.floor(glint_hash)
    glint_threshold = 0.9965 - 0.165 * sun_band * max(0.0, wave)
    if glint_frac > glint_threshold:
        intensity = smoothstep(glint_threshold, 1.0, glint_frac)
        glint_col = mix((198, 226, 244), PALETTE.lake_sparkle, clamp(0.45 + 0.55 * sun_band))
        col = mix(col, glint_col, 0.55 + 0.45 * intensity)

    # Translucent crystal-clear water edge meeting the snowbank
    if lake_pos > 0.945:
        edge_t = smoothstep(0.945, 1.0, lake_pos)
        col = mix(col, (206, 228, 244), edge_t * 0.72)
=======
        col = mix(col, pal.lake_shallow, ripple_amt * 0.85)

    if season_tag in ("summer", "autumn"):
        patch = math.exp(-(((u - 0.33) / 0.13) ** 2 + ((lake_pos - 0.56) / 0.26) ** 2))
        col = mix(col, pal.lake_sun_glow, patch * (0.50 if season_tag == "summer" else 0.40))
        sun_band = clamp(patch * 1.25)
    else:
        sun_path_u = SUN_U + 0.050 * lake_pos
        sun_width = 0.048 + 0.112 * lake_pos
        sun_band = math.exp(-(((u - sun_path_u) / sun_width) ** 2))
        col = mix(col, pal.lake_sun_glow, sun_band * (0.16 + 0.16 * (1.0 - lake_pos)))

    glint_frac = hash01(gx, gy)
    glint_threshold = 0.996 - 0.185 * sun_band * max(0.0, wave)
    if glint_frac > glint_threshold:
        intensity = smoothstep(glint_threshold, 1.0, glint_frac)
        glint_col = mix(pal.lake_shallow, pal.lake_sparkle, clamp(0.50 + 0.50 * sun_band))
        col = mix(col, glint_col, 0.58 + 0.42 * intensity)

    if lake_pos > 0.945:
        edge_t = smoothstep(0.945, 1.0, lake_pos)
        col = mix(col, pal.lake_edge, edge_t * 0.72)
>>>>>>> 5bcaf83 (added different features)

    return col


<<<<<<< HEAD
def sample_snowbank(gx: int, gy: int, shore: float) -> Color:
    u = gx / COLS
    v = gy / ROWS
    snow_pos = clamp((v - shore) / max(1e-4, 1.0 - shore))

    # Crisp pure-white snow with gentle afternoon light and cool foreground gradient
    col = mix(PALETTE.snow_bright, PALETTE.snow_mid, smoothstep(0.0, 0.55, snow_pos))
    col = mix(col, PALETTE.snow_bottom, smoothstep(0.50, 1.0, snow_pos) * 0.85)

    # Subtle sunlit warmth on the left-center snowbank
    sun_kiss = math.exp(-(((u - 0.34) / 0.25) ** 2 + ((snow_pos - 0.28) / 0.45) ** 2))
    col = mix(col, (255, 254, 249), sun_kiss * 0.40)

    # Soft cool shadow cast by the trunk on the right snowbank
    trunk_shadow = math.hypot((u - 0.83) / 0.085, (v - 0.798) / 0.032)
    if trunk_shadow < 1.0:
        col = mix(col, PALETTE.snow_shadow, (1.0 - trunk_shadow) * 0.42)

    # Very subtle crystalline snow texture
    fleck = math.sin(gx * 37.2 + gy * 91.5)
    if fleck > 0.96:
        col = mix(col, (214, 226, 242), 0.35)
=======
def sample_ground(
    gx: int, gy: int, shore: float, pal: SeasonColors, season_tag: str
) -> Color:
    u = gx / COLS
    v = gy / ROWS
    ground_pos = clamp((v - shore) / max(1e-4, 1.0 - shore))

    col = mix(pal.ground_bright, pal.ground_mid, smoothstep(0.0, 0.55, ground_pos))
    col = mix(col, pal.ground_bottom, smoothstep(0.50, 1.0, ground_pos) * 0.85)

    if season_tag == "winter":
        sun_kiss = math.exp(-(((u - 0.34) / 0.25) ** 2 + ((ground_pos - 0.28) / 0.45) ** 2))
        col = mix(col, (255, 254, 250), sun_kiss * 0.42)
    else:
        dapple = fbm(u * 9.0, v * 12.0, 4.2)
        canopy_shadow = math.exp(
            -(((u - 0.57) / 0.30) ** 2 + ((v - 0.855) / 0.105) ** 2)
        )
        right_sun_patch = math.exp(-(((u - 0.84) / 0.08) ** 2 + ((v - 0.91) / 0.045) ** 2))
        shadow_amt = clamp(canopy_shadow * (0.62 + 0.45 * dapple) - right_sun_patch * 0.65)
        col = mix(col, pal.ground_shadow, shadow_amt * (0.80 if season_tag == "summer" else 0.70))

        speck = hash01(gx, gy, 9.7)
        if speck > 0.86:
            col = mix(col, pal.ground_bright, 0.28)
        elif speck < 0.09 and season_tag == "autumn":
            col = mix(col, (212, 114, 34), 0.38)

    trunk_shadow = math.hypot((u - 0.83) / 0.085, (v - 0.798) / 0.032)
    if trunk_shadow < 1.0:
        col = mix(col, pal.ground_shadow, (1.0 - trunk_shadow) * 0.42)

    if season_tag == "winter" and math.sin(gx * 37.2 + gy * 91.5) > 0.96:
        col = mix(col, (218, 230, 246), 0.32)
>>>>>>> 5bcaf83 (added different features)

    return col


<<<<<<< HEAD
def make_background() -> tuple[pygame.Surface, list[list[Color]]]:
    """Render and cache the static halftone scene and its per-cell color table."""
    surface = pygame.Surface((WIDTH, HEIGHT)).convert()
    bg_colors: list[list[Color]] = [[(0, 0, 0)] * COLS for _ in range(ROWS)]
=======
# ---------------------------------------------------------------------
# Precomputed seasonal & organic foliage arrays
# ---------------------------------------------------------------------
def _tendril_spec(count: int = 44) -> list[tuple[float, float, float, float]]:
    rng = random.Random(107)
    strands: list[tuple[float, float, float, float]] = []
    for i in range(count):
        u = 0.02 + 0.43 * (i / max(1, count - 1)) + rng.uniform(-0.006, 0.006)
        top_v = 0.12 + 0.07 * math.sin(u * 5.0)
        arch_fade = clamp(1.0 - (u / 0.46) ** 1.35)
        max_len = 0.46 * arch_fade + 0.04
        length_v = clamp(rng.uniform(0.45, 1.0) * max_len, 0.05, 0.46)
        strands.append((u, top_v, length_v, rng.uniform(0.0, math.tau)))
    return strands


WILLOW_TENDRILS = _tendril_spec()


@dataclass
class SceneArrays:
    """Precomputed (COLS, ROWS, ...) arrays for instant, organic 60 FPS transitions."""

    env_summer: np.ndarray
    env_autumn: np.ndarray
    env_winter: np.ndarray

    ground_mask: np.ndarray
    ground_patch_order: np.ndarray

    has_leaf: np.ndarray
    leaf_summer: np.ndarray
    leaf_gold: np.ndarray
    leaf_autumn: np.ndarray
    leaf_turn_order: np.ndarray
    leaf_shed_order: np.ndarray
    leaf_bud_order: np.ndarray
    leaf_spawn_points: list[Point]


def build_scene_arrays() -> SceneArrays:
    env_summer = np.zeros((COLS, ROWS, 3), dtype=np.float32)
    env_autumn = np.zeros((COLS, ROWS, 3), dtype=np.float32)
    env_winter = np.zeros((COLS, ROWS, 3), dtype=np.float32)

    ground_mask = np.zeros((COLS, ROWS), dtype=bool)
    ground_patch_order = np.zeros((COLS, ROWS), dtype=np.float32)

    has_leaf = np.zeros((COLS, ROWS), dtype=bool)
    leaf_summer = np.zeros((COLS, ROWS, 3), dtype=np.float32)
    leaf_gold = np.zeros((COLS, ROWS, 3), dtype=np.float32)
    leaf_autumn = np.zeros((COLS, ROWS, 3), dtype=np.float32)
    leaf_turn_order = np.zeros((COLS, ROWS), dtype=np.float32)
    leaf_shed_order = np.ones((COLS, ROWS), dtype=np.float32)
    leaf_bud_order = np.ones((COLS, ROWS), dtype=np.float32)
    leaf_spawn_points: list[Point] = []
>>>>>>> 5bcaf83 (added different features)

    rng = random.Random(24)
    moss_strands: list[tuple[float, float, float, float]] = []
    for _ in range(18):
        mx = rng.uniform(5, COLS * 0.82)
        my = main_branch_bottom_gy(mx) - 0.3
        length = rng.uniform(7.0, 21.0)
        moss_strands.append((mx, my, length, rng.uniform(-0.6, 0.6)))

    for gy in range(ROWS):
        v = gy / ROWS
        for gx in range(COLS):
            u = gx / COLS

            if v < SKY_END:
<<<<<<< HEAD
                col = sample_sky_and_mountain(gx, gy)
            else:
                shore = shore_v(u)
                if v < shore:
                    col = sample_crystal_lake(gx, gy, shore)
                else:
                    col = sample_snowbank(gx, gy, shore)

            # Hanging moss anchored directly to the main branch underside with natural sway
=======
                cs = sample_sky_and_mountain(gx, gy, SUMMER_COLORS, "summer")
                ca = sample_sky_and_mountain(gx, gy, AUTUMN_COLORS, "autumn")
                cw = sample_sky_and_mountain(gx, gy, WINTER_COLORS, "winter")
            else:
                shore = shore_v(u)
                if v < shore:
                    cs = sample_lake(gx, gy, shore, SUMMER_COLORS, "summer")
                    ca = sample_lake(gx, gy, shore, AUTUMN_COLORS, "autumn")
                    cw = sample_lake(gx, gy, shore, WINTER_COLORS, "winter")
                else:
                    cs = sample_ground(gx, gy, shore, SUMMER_COLORS, "summer")
                    ca = sample_ground(gx, gy, shore, AUTUMN_COLORS, "autumn")
                    cw = sample_ground(gx, gy, shore, WINTER_COLORS, "winter")
                    ground_mask[gx, gy] = True
                    g_noise = fbm(u * 8.0, v * 10.0, 15.2)
                    ground_patch_order[gx, gy] = clamp(
                        0.68 * g_noise + 0.32 * hash01(gx, gy, 2.7)
                    )

>>>>>>> 5bcaf83 (added different features)
            for mx, my, length, phase in moss_strands:
                if my < gy < my + length:
                    progress = (gy - my) / length
                    strand_x = mx + math.sin((gy - my) * 0.16 + phase) * (0.45 + 0.65 * progress)
                    if abs(gx - strand_x) < 0.50 - 0.12 * progress:
<<<<<<< HEAD
                        col = mix(col, PALETTE.moss, 0.90 - 0.30 * progress)

            # Branch network
            bcol = branch_color_at(gx, gy)
            if bcol is not None:
                col = bcol

            # Large tree trunk on the right with natural bark grain and root base
            trunk_edge = trunk_bounds_u(v)
            if u > trunk_edge and v < trunk_bottom_v(u):
                grain = math.sin(gx * 1.65 + math.sin(gy * 0.13) * 2.1)
                col = PALETTE.bark_dark if grain < 0.12 else PALETTE.bark_mid
                if u < trunk_edge + 0.011:
                    col = PALETTE.bark_rim

            bg_colors[gy][gx] = col
            draw_halftone_dot(surface, gx, gy, col)

    return surface, bg_colors


# ---------------------------------------------------------------------
# Dynamic halftone overlays (swing + falling snowflakes)
# ---------------------------------------------------------------------
def blend_grid_dot(
    surface: pygame.Surface,
    bg_colors: list[list[Color]],
    frame_dots: dict[tuple[int, int], Color],
    gx: int,
    gy: int,
    overlay_col: Color,
    alpha: float,
) -> None:
    """Blend an overlay color onto halftone cell (gx, gy), preserving grid harmony."""
    if not (0 <= gx < COLS and 0 <= gy < ROWS) or alpha <= 0.01:
        return
    base = frame_dots.get((gx, gy), bg_colors[gy][gx])
    blended = mix(base, overlay_col, alpha)
    frame_dots[(gx, gy)] = blended
    draw_halftone_dot(surface, gx, gy, blended)


def draw_swing(
    surface: pygame.Surface,
    bg_colors: list[list[Color]],
    frame_dots: dict[tuple[int, int], Color],
    time_seconds: float,
) -> None:
    """Draw the gently swinging rope swing and its snow shadow in halftone dots."""
    # Preserve the gentle pendulum motion from the original code
=======
                        amt = 0.90 - 0.30 * progress
                        cs = mix(cs, MOSS_SUMMER, amt)
                        ca = mix(ca, MOSS_AUTUMN, amt)
                        cw = mix(cw, MOSS_WINTER, amt)

            binfo = branch_distance_info(gx, gy)
            if binfo is not None and binfo[0] < 1.0:
                bcol = branch_color_at(gx, gy)
                if bcol is not None:
                    cs = ca = cw = bcol

            trunk_edge = trunk_bounds_u(v)
            in_trunk = u > trunk_edge and v < trunk_bottom_v(u)
            if in_trunk:
                grain = math.sin(gx * 1.65 + math.sin(gy * 0.13) * 2.1)
                tcol = BARK_DARK if grain < 0.12 else BARK_MID
                if u < trunk_edge + 0.011:
                    tcol = BARK_RIM
                cs = ca = cw = tcol

            env_summer[gx, gy] = cs
            env_autumn[gx, gy] = ca
            env_winter[gx, gy] = cw

            # Organic cluster-based foliage tied to branches & fine weeping-willow strands
            if in_trunk or v > 0.68:
                continue

            branch_v, branch_t = eval_curve_at_u(MAIN_BRANCH_CURVE, u)
            if (
                abs(u - SWING_LEFT_U) < 0.014 or abs(u - SWING_RIGHT_U) < 0.014
            ) and v > branch_v:
                continue

            noise_macro = fbm(u * 10.0, v * 12.0, 2.5)
            noise_leaf = fbm(u * 26.0, v * 28.0, 8.9)
            fine = hash01(gx, gy, 7.3)

            # Canopy leaf clusters hugging the upper branches (organic scalloped edge)
            branch_dist = binfo[1] if binfo is not None else 99.0
            in_bough_cluster = (
                v < branch_v + branch_t * (0.45 + 0.95 * noise_macro)
                and branch_dist < 4.8 + 5.8 * noise_macro
                and noise_leaf > 0.30
            )
            # Crown density near top-left & top-right
            in_crown = (
                v < 0.16 + 0.06 * math.sin(u * 4.0)
                and (u < 0.38 or u > 0.60)
                and noise_macro > 0.36
                and noise_leaf > 0.28
            )

            # Fine, lacy weeping-willow strands draping down on the left
            in_tendril = False
            tendril_prog = 1.0
            for tu, tv0, tlen, phase in WILLOW_TENDRILS:
                if tv0 <= v <= tv0 + tlen:
                    prog = (v - tv0) / tlen
                    sway_u = tu + math.sin((v - tv0) * 18.0 + phase) * 0.006
                    half_w = 0.0062 * (1.05 - 0.45 * prog)
                    if abs(u - sway_u) < half_w and (
                        prog < 0.45 or noise_leaf > 0.33 + 0.24 * prog
                    ):
                        in_tendril = True
                        tendril_prog = min(tendril_prog, prog)
                        break

            if not (in_bough_cluster or in_crown or in_tendril):
                continue

            # Natural sunlit sky & bark pinholes inside the canopy for authentic depth
            if (in_bough_cluster or in_crown) and fine > 0.86 and noise_leaf < 0.46:
                continue

            has_leaf[gx, gy] = True
            if gy < ROWS * 0.45 and fine > 0.72:
                leaf_spawn_points.append((gx * CELL + CELL * 0.5, gy * CELL + CELL * 0.5))

            sun_lit = clamp(
                math.exp(-(((u - 0.24) / 0.28) ** 2 + ((v - 0.20) / 0.24) ** 2)) * 0.68
                + (noise_leaf - 0.38) * 1.15
            )

            # Summer lush greens
            if sun_lit < 0.32:
                scol = mix((36, 82, 28), (82, 140, 44), sun_lit / 0.32)
            elif sun_lit < 0.72:
                scol = mix((82, 140, 44), (184, 218, 76), (sun_lit - 0.32) / 0.40)
            else:
                scol = mix((184, 218, 76), (236, 248, 166), (sun_lit - 0.72) / 0.28)

            # Early-autumn gold (intermediate transition color)
            if sun_lit < 0.45:
                gcol = mix((134, 128, 36), (218, 182, 52), sun_lit / 0.45)
            else:
                gcol = mix((218, 182, 52), (252, 228, 128), (sun_lit - 0.45) / 0.55)

            # Peak autumn fiery orange / amber / sienna
            if sun_lit < 0.30:
                acol = mix((142, 48, 20), (214, 92, 28), sun_lit / 0.30)
            elif sun_lit < 0.70:
                acol = mix((214, 92, 28), (246, 170, 52), (sun_lit - 0.30) / 0.40)
            else:
                acol = mix((246, 170, 52), (255, 228, 150), (sun_lit - 0.70) / 0.30)

            leaf_summer[gx, gy] = scol
            leaf_gold[gx, gy] = gcol
            leaf_autumn[gx, gy] = acol

            # Organic turn / shed / spring-bud ordering spread evenly across [0, 1]
            leaf_turn_order[gx, gy] = clamp(
                (noise_macro - 0.28) * 1.15 + 0.30 * (1.0 - sun_lit) + 0.25 * fine
            )
            shed_bias = 0.24 * (0.35 + 0.65 * tendril_prog) if in_tendril else 0.0
            leaf_shed_order[gx, gy] = clamp(
                0.08
                + (noise_macro - 0.26) * 0.95
                + (noise_leaf - 0.30) * 0.65
                + 0.38 * fine
                - shed_bias
            )
            bud_delay = 0.32 * tendril_prog if in_tendril else 0.08 * min(1.0, branch_dist / 8.0)
            leaf_bud_order[gx, gy] = clamp(
                (noise_macro - 0.26) * 0.95 + 0.32 * fine + bud_delay
            )

    return SceneArrays(
        env_summer=env_summer,
        env_autumn=env_autumn,
        env_winter=env_winter,
        ground_mask=ground_mask,
        ground_patch_order=ground_patch_order,
        has_leaf=has_leaf,
        leaf_summer=leaf_summer,
        leaf_gold=leaf_gold,
        leaf_autumn=leaf_autumn,
        leaf_turn_order=leaf_turn_order,
        leaf_shed_order=leaf_shed_order,
        leaf_bud_order=leaf_bud_order,
        leaf_spawn_points=leaf_spawn_points,
    )


# ---------------------------------------------------------------------
# Grid-space overlays (swing, butterflies, falling leaves, snow)
# ---------------------------------------------------------------------
def blend_cell(
    grid: np.ndarray, gx: int, gy: int, col: Color, alpha: float
) -> None:
    if not (0 <= gx < COLS and 0 <= gy < ROWS) or alpha <= 0.01:
        return
    a = clamp(alpha)
    c = grid[gx, gy]
    c[0] = c[0] + (col[0] - c[0]) * a
    c[1] = c[1] + (col[1] - c[1]) * a
    c[2] = c[2] + (col[2] - c[2]) * a


def draw_swing_on_grid(
    grid: np.ndarray,
    time_seconds: float,
    snow_on_seat: float,
    seat_shadow_col: Color,
) -> None:
>>>>>>> 5bcaf83 (added different features)
    angle = 0.035 * math.sin(time_seconds * 0.82)
    seat_gy = ROWS * SWING_SEAT_V

    anchor_xs = (COLS * SWING_LEFT_U, COLS * SWING_RIGHT_U)
    seat_ends: list[Point] = []

    for ax in anchor_xs:
<<<<<<< HEAD
        # Tuck top of rope slightly inside the branch underside so it never floats
=======
>>>>>>> 5bcaf83 (added different features)
        ay = main_branch_bottom_gy(ax) - 0.4
        rope_len = seat_gy - ay
        sx = ax + rope_len * math.sin(angle)
        sy = ay + rope_len * math.cos(angle)
        seat_ends.append((sx, sy))

        y_start = max(0, math.ceil(ay))
        y_end = min(ROWS - 1, math.floor(sy))
        for gy in range(y_start, y_end + 1):
            t = (gy - ay) / max(1e-4, sy - ay)
            rx = ax + (sx - ax) * t
            base_gx = math.floor(rx)
            for dx in (-1, 0, 1):
                gx = base_gx + dx
                dist = abs(rx - gx)
                if dist < 1.12:
                    weight = clamp((1.0 - dist / 1.12) * 1.10, 0.0, 0.96)
<<<<<<< HEAD
                    rope_col = PALETTE.rope_core if dist < 0.55 else PALETTE.rope_shade
                    blend_grid_dot(surface, bg_colors, frame_dots, gx, gy, rope_col, weight)
=======
                    rope_col = ROPE_CORE if dist < 0.55 else ROPE_SHADE
                    blend_cell(grid, gx, gy, rope_col, weight)
>>>>>>> 5bcaf83 (added different features)

    (lx, ly), (rx, ry) = seat_ends
    seat_cx = 0.5 * (lx + rx)

<<<<<<< HEAD
    # Soft aligned shadow directly on the snow beneath the swing seat
=======
>>>>>>> 5bcaf83 (added different features)
    shadow_cy = ROWS * 0.772
    shadow_rx = 11.5
    shadow_ry = 2.6
    for gy in range(int(shadow_cy - shadow_ry), int(shadow_cy + shadow_ry) + 2):
        for gx in range(int(seat_cx - shadow_rx), int(seat_cx + shadow_rx) + 2):
            d = math.hypot((gx - seat_cx) / shadow_rx, (gy - shadow_cy) / shadow_ry)
            if d < 1.0:
<<<<<<< HEAD
                blend_grid_dot(
                    surface,
                    bg_colors,
                    frame_dots,
                    gx,
                    gy,
                    PALETTE.snow_shadow,
                    (1.0 - d) * 0.38,
                )

    # Snow-topped wooden seat aligned between the two rope ends
    x_min = max(0, math.floor(min(lx, rx)) - 2)
    x_max = min(COLS - 1, math.ceil(max(lx, rx)) + 2)
    seat_layers = (
        (-1, PALETTE.seat_snow, 0.96),
        (0, PALETTE.seat_wood, 0.94),
        (1, PALETTE.seat_under, 0.55),
=======
                blend_cell(grid, gx, gy, seat_shadow_col, (1.0 - d) * 0.40)

    x_min = max(0, math.floor(min(lx, rx)) - 2)
    x_max = min(COLS - 1, math.ceil(max(lx, rx)) + 2)
    top_col = mix(SEAT_WOOD, SEAT_SNOW, snow_on_seat)
    top_alpha = 0.25 + 0.72 * snow_on_seat
    seat_layers = (
        (-1, top_col, top_alpha),
        (0, SEAT_WOOD, 0.95),
        (1, SEAT_UNDER, 0.58),
>>>>>>> 5bcaf83 (added different features)
    )
    for gx in range(x_min, x_max + 1):
        t = clamp((gx - lx) / max(1e-4, rx - lx))
        edge_fade = smoothstep(0.0, 1.0, 1.0 - max(0.0, abs(gx - seat_cx) - (rx - lx) * 0.5 - 0.3))
        if edge_fade <= 0.05:
            continue
        base_gy = round(ly + (ry - ly) * t)
        for gy_off, layer_col, layer_alpha in seat_layers:
<<<<<<< HEAD
            blend_grid_dot(
                surface,
                bg_colors,
                frame_dots,
                gx,
                base_gy + gy_off,
                layer_col,
                layer_alpha * edge_fade,
            )
=======
            blend_cell(grid, gx, base_gy + gy_off, layer_col, layer_alpha * edge_fade)


def create_butterflies(count: int = 12) -> list[dict[str, float | Color]]:
    rng = random.Random(51)
    wing_colors: tuple[Color, ...] = (
        (255, 250, 210),
        (255, 206, 120),
        (255, 168, 118),
        (214, 244, 255),
    )
    butterflies: list[dict[str, float | Color]] = []
    for _ in range(count):
        butterflies.append(
            {
                "x": rng.uniform(WIDTH * 0.08, WIDTH * 0.84),
                "y": rng.uniform(HEIGHT * 0.34, HEIGHT * 0.90),
                "vx": rng.uniform(14.0, 26.0) * rng.choice((-1.0, 1.0)),
                "vy_amp": rng.uniform(10.0, 20.0),
                "phase": rng.uniform(0.0, math.tau),
                "flap_speed": rng.uniform(7.5, 11.5),
                "color": rng.choice(wing_colors),
            }
        )
    return butterflies


def update_and_draw_butterflies(
    grid: np.ndarray,
    butterflies: list[dict[str, float | Color]],
    dt: float,
    elapsed: float,
    visibility: float,
) -> None:
    if visibility <= 0.02:
        return

    for bf in butterflies:
        phase = float(bf["phase"])
        bf["x"] = float(bf["x"]) + float(bf["vx"]) * dt
        bf["y"] = float(bf["y"]) + math.sin(elapsed * 2.1 + phase) * float(bf["vy_amp"]) * dt

        if float(bf["x"]) < WIDTH * 0.04:
            bf["x"] = WIDTH * 0.04
            bf["vx"] = abs(float(bf["vx"]))
        elif float(bf["x"]) > WIDTH * 0.86:
            bf["x"] = WIDTH * 0.86
            bf["vx"] = -abs(float(bf["vx"]))

        if float(bf["y"]) < HEIGHT * 0.24:
            bf["y"] = HEIGHT * 0.24
        elif float(bf["y"]) > HEIGHT * 0.92:
            bf["y"] = HEIGHT * 0.92

        cx = round(float(bf["x"]) / CELL - 0.5)
        cy = round(float(bf["y"]) / CELL - 0.5)
        flap = abs(math.sin(elapsed * float(bf["flap_speed"]) + phase))
        wing_col = bf["color"]
        assert isinstance(wing_col, tuple)

        # Compact fluttering butterfly silhouette on the dot grid
        body_col = mix(wing_col, (140, 96, 52), 0.35)
        blend_cell(grid, cx, cy, body_col, 0.92 * visibility)
        if flap > 0.38:
            wa = clamp((0.68 + 0.32 * flap) * visibility)
            for dx in (-1, 1):
                blend_cell(grid, cx + dx, cy - 1, wing_col, wa)
                if flap > 0.65:
                    blend_cell(grid, cx + dx, cy, wing_col, wa * 0.72)
        else:
            blend_cell(grid, cx, cy - 1, wing_col, 0.94 * visibility)


def create_falling_leaves(count: int = 85) -> list[dict[str, float | Color]]:
    rng = random.Random(88)
    leaf_colors: tuple[Color, ...] = (
        (232, 118, 34),
        (246, 174, 56),
        (194, 72, 26),
        (252, 208, 86),
        (168, 56, 24),
    )
    leaves: list[dict[str, float | Color]] = []
    for _ in range(count):
        leaves.append(
            {
                "x": rng.uniform(0, WIDTH * 0.88),
                "y": rng.uniform(HEIGHT * 0.04, HEIGHT * 0.96),
                "speed": rng.uniform(36.0, 74.0),
                "sway_amp": rng.uniform(24.0, 48.0),
                "phase": rng.uniform(0.0, math.tau),
                "color": rng.choice(leaf_colors),
            }
        )
    return leaves


def update_and_draw_leaves(
    grid: np.ndarray,
    leaves: list[dict[str, float | Color]],
    spawn_points: list[Point],
    dt: float,
    elapsed: float,
    rng: random.Random,
    active_ratio: float,
    respawn_enabled: bool,
) -> None:
    if active_ratio <= 0.01:
        return

    active_count = round(len(leaves) * clamp(active_ratio))
    for leaf in leaves[:active_count]:
        phase = float(leaf["phase"])
        leaf["y"] = float(leaf["y"]) + float(leaf["speed"]) * dt
        leaf["x"] = float(leaf["x"]) + math.sin(elapsed * 1.45 + phase) * float(leaf["sway_amp"]) * dt

        if float(leaf["y"]) > HEIGHT + 4:
            if respawn_enabled and spawn_points:
                sx, sy = rng.choice(spawn_points)
                leaf["x"] = sx
                leaf["y"] = sy
            else:
                continue

        if float(leaf["x"]) < -4:
            leaf["x"] = WIDTH * 0.88
        elif float(leaf["x"]) > WIDTH + 4:
            leaf["x"] = 0.0

        gx = round(float(leaf["x"]) / CELL - 0.5)
        gy = round(float(leaf["y"]) / CELL - 0.5)
        col = leaf["color"]
        assert isinstance(col, tuple)
        tilt = 1 if math.cos(elapsed * 2.2 + phase) >= 0.0 else -1
        blend_cell(grid, gx, gy, col, 0.95)
        blend_cell(grid, gx + tilt, gy - 1, mix(col, (255, 224, 140), 0.35), 0.55)
>>>>>>> 5bcaf83 (added different features)


def create_snowflakes(count: int = 25) -> list[dict[str, float | int]]:
    rng = random.Random()
    flakes: list[dict[str, float | int]] = []
    for _ in range(count):
        flakes.append(
            {
                "x": rng.uniform(0, WIDTH),
                "y": rng.uniform(0, HEIGHT),
                "speed": rng.uniform(24.0, 48.0),
                "size": rng.choice((1, 1, 2)),
                "phase": rng.uniform(0, math.tau),
                "drift": rng.uniform(5.0, 10.0),
            }
        )
    return flakes


def update_and_draw_snowflakes(
<<<<<<< HEAD
    surface: pygame.Surface,
    bg_colors: list[list[Color]],
    frame_dots: dict[tuple[int, int], Color],
=======
    grid: np.ndarray,
>>>>>>> 5bcaf83 (added different features)
    flakes: list[dict[str, float | int]],
    dt: float,
    elapsed: float,
    rng: random.Random,
<<<<<<< HEAD
) -> None:
    """Advance snowflakes with the original gentle drift and render onto the dot grid."""
    for flake in flakes:
        flake["y"] += flake["speed"] * dt
        flake["x"] += math.sin(elapsed * 0.7 + flake["phase"]) * flake["drift"] * dt

        if flake["y"] > HEIGHT + 4:
            flake["y"] = -4
            flake["x"] = rng.uniform(0, WIDTH)

        if flake["x"] < -4:
            flake["x"] = WIDTH + 4
        elif flake["x"] > WIDTH + 4:
=======
    visibility: float,
) -> None:
    if visibility <= 0.01:
        return

    for flake in flakes:
        flake["y"] = float(flake["y"]) + float(flake["speed"]) * dt
        flake["x"] = float(flake["x"]) + (
            math.sin(elapsed * 0.7 + float(flake["phase"])) * float(flake["drift"]) * dt
        )

        if float(flake["y"]) > HEIGHT + 4:
            flake["y"] = -4
            flake["x"] = rng.uniform(0, WIDTH)

        if float(flake["x"]) < -4:
            flake["x"] = WIDTH + 4
        elif float(flake["x"]) > WIDTH + 4:
>>>>>>> 5bcaf83 (added different features)
            flake["x"] = -4

        gx_f = float(flake["x"]) / CELL - 0.5
        gy_f = float(flake["y"]) / CELL - 0.5
        radius = 0.85 if flake["size"] == 1 else 1.25

        gx0 = math.floor(gx_f)
        gy0 = math.floor(gy_f)
        for gy in range(gy0 - 1, gy0 + 2):
            for gx in range(gx0 - 1, gx0 + 2):
                dist = math.hypot(gx - gx_f, gy - gy_f)
                if dist < radius:
<<<<<<< HEAD
                    alpha = (1.0 - dist / radius) * 0.95
                    blend_grid_dot(surface, bg_colors, frame_dots, gx, gy, PALETTE.flake, alpha)
=======
                    alpha = (1.0 - dist / radius) * 0.95 * visibility
                    blend_cell(grid, gx, gy, FLAKE_COLOR, alpha)


# ---------------------------------------------------------------------
# Organic seasonal timeline & grid compositor
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class SeasonPhase:
    phase_name: str
    progress: float
    butterfly_vis: float
    leaf_fall_ratio: float
    leaf_respawn: bool
    snow_vis: float
    snow_on_seat: float
    seat_shadow_col: Color


def get_season_phase(cycle_time: float) -> SeasonPhase:
    t = cycle_time % CYCLE_DURATION

    if t < T_SUMMER_END:
        return SeasonPhase(
            phase_name="summer",
            progress=0.0,
            butterfly_vis=1.0,
            leaf_fall_ratio=0.0,
            leaf_respawn=False,
            snow_vis=0.0,
            snow_on_seat=0.0,
            seat_shadow_col=SUMMER_COLORS.ground_shadow,
        )

    if t < T_AUTUMN_START:
        p = smoothstep(T_SUMMER_END, T_AUTUMN_START, t)
        return SeasonPhase(
            phase_name="summer_to_autumn",
            progress=p,
            butterfly_vis=1.0 - smoothstep(0.0, 0.55, p),
            leaf_fall_ratio=0.38 * smoothstep(0.35, 1.0, p),
            leaf_respawn=True,
            snow_vis=0.0,
            snow_on_seat=0.0,
            seat_shadow_col=mix(SUMMER_COLORS.ground_shadow, AUTUMN_COLORS.ground_shadow, p),
        )

    if t < T_AUTUMN_END:
        return SeasonPhase(
            phase_name="autumn",
            progress=0.0,
            butterfly_vis=0.0,
            leaf_fall_ratio=0.42,
            leaf_respawn=True,
            snow_vis=0.0,
            snow_on_seat=0.0,
            seat_shadow_col=AUTUMN_COLORS.ground_shadow,
        )

    if t < T_WINTER_START:
        p = smoothstep(T_AUTUMN_END, T_WINTER_START, t)
        shed_burst = math.sin(clamp(p / 0.85) * math.pi)
        return SeasonPhase(
            phase_name="autumn_to_winter",
            progress=p,
            butterfly_vis=0.0,
            leaf_fall_ratio=clamp(0.42 + 0.58 * shed_burst),
            leaf_respawn=p < 0.72,
            snow_vis=smoothstep(0.42, 0.95, p),
            snow_on_seat=smoothstep(0.45, 0.95, p),
            seat_shadow_col=mix(AUTUMN_COLORS.ground_shadow, WINTER_COLORS.ground_shadow, p),
        )

    if t < T_WINTER_END:
        return SeasonPhase(
            phase_name="winter",
            progress=0.0,
            butterfly_vis=0.0,
            leaf_fall_ratio=0.0,
            leaf_respawn=False,
            snow_vis=1.0,
            snow_on_seat=1.0,
            seat_shadow_col=WINTER_COLORS.ground_shadow,
        )

    p = smoothstep(T_WINTER_END, CYCLE_DURATION, t)
    return SeasonPhase(
        phase_name="winter_to_summer",
        progress=p,
        butterfly_vis=smoothstep(0.45, 1.0, p),
        leaf_fall_ratio=0.0,
        leaf_respawn=False,
        snow_vis=1.0 - smoothstep(0.0, 0.55, p),
        snow_on_seat=1.0 - smoothstep(0.0, 0.60, p),
        seat_shadow_col=mix(WINTER_COLORS.ground_shadow, SUMMER_COLORS.ground_shadow, p),
    )


def compose_seasonal_grid(arrays: SceneArrays, phase: SeasonPhase) -> np.ndarray:
    """Assemble the (COLS, ROWS, 3) grid with organic per-cell transitions."""
    name = phase.phase_name
    p = phase.progress
    gm = arrays.ground_mask
    g_order = arrays.ground_patch_order

    if name == "summer":
        grid = arrays.env_summer.copy()
        grid[arrays.has_leaf] = arrays.leaf_summer[arrays.has_leaf]
        return grid

    if name == "summer_to_autumn":
        grid = arrays.env_summer * (1.0 - p) + arrays.env_autumn * p
        # Ground shifts in organic patches rather than a flat fade
        g_t = smoothstep_np(g_order * 0.45, g_order * 0.45 + 0.55, p)[..., None]
        grid[gm] = (arrays.env_summer * (1.0 - g_t) + arrays.env_autumn * g_t)[gm]

        # Leaves shift green -> golden-yellow -> fiery autumn orange organically
        alive = arrays.has_leaf & (arrays.leaf_shed_order >= 0.08 * p)
        local_t = smoothstep_np(
            arrays.leaf_turn_order * 0.42, arrays.leaf_turn_order * 0.42 + 0.58, p
        )
        t1 = np.clip(local_t * 2.0, 0.0, 1.0)[..., None]
        t2 = np.clip((local_t - 0.5) * 2.0, 0.0, 1.0)[..., None]
        leaf_col = np.where(
            local_t[..., None] < 0.5,
            arrays.leaf_summer * (1.0 - t1) + arrays.leaf_gold * t1,
            arrays.leaf_gold * (1.0 - t2) + arrays.leaf_autumn * t2,
        )
        grid[alive] = leaf_col[alive]
        return grid

    if name == "autumn":
        grid = arrays.env_autumn.copy()
        alive = arrays.has_leaf & (arrays.leaf_shed_order >= 0.08)
        grid[alive] = arrays.leaf_autumn[alive]
        return grid

    if name == "autumn_to_winter":
        sky_lake_t = smoothstep(0.10, 0.90, p)
        grid = arrays.env_autumn * (1.0 - sky_lake_t) + arrays.env_winter * sky_lake_t
        # Crisp white snow settles organically in patches onto the golden ground
        snow_t = smoothstep_np(
            g_order * 0.45 + 0.12, g_order * 0.45 + 0.55, p
        )[..., None]
        grid[gm] = (arrays.env_autumn * (1.0 - snow_t) + arrays.env_winter * snow_t)[gm]

        # Individual leaves shed steadily from outer tendrils inward across the transition
        shed_thresh = 0.08 + 0.96 * smoothstep(0.0, 0.92, p)
        alive = arrays.has_leaf & (arrays.leaf_shed_order >= shed_thresh)
        grid[alive] = arrays.leaf_autumn[alive]
        return grid

    if name == "winter":
        return arrays.env_winter.copy()

    # winter_to_summer: snow melts in sunlit patches and green buds bloom from boughs outward
    sky_lake_t = smoothstep(0.05, 0.92, p)
    grid = arrays.env_winter * (1.0 - sky_lake_t) + arrays.env_summer * sky_lake_t
    melt_t = smoothstep_np(g_order * 0.45, g_order * 0.45 + 0.55, p)[..., None]
    grid[gm] = (arrays.env_winter * (1.0 - melt_t) + arrays.env_summer * melt_t)[gm]

    bud_thresh = smoothstep(0.15, 0.96, p)
    alive = arrays.has_leaf & (arrays.leaf_bud_order <= bud_thresh)
    grid[alive] = arrays.leaf_summer[alive]
    return grid
>>>>>>> 5bcaf83 (added different features)


# ---------------------------------------------------------------------
# Window / main loop
# ---------------------------------------------------------------------
def fit_size(available_w: int, available_h: int) -> tuple[int, int]:
<<<<<<< HEAD
    """Largest scene size that fits while preserving the original aspect ratio."""
=======
>>>>>>> 5bcaf83 (added different features)
    scale = min(available_w / WIDTH, available_h / HEIGHT)
    return max(1, round(WIDTH * scale)), max(1, round(HEIGHT * scale))


def main() -> None:
    pygame.init()
<<<<<<< HEAD
    pygame.display.set_caption("Winter Lakeside Swing")
=======
    pygame.display.set_caption("Four-Season Lakeside Swing")
>>>>>>> 5bcaf83 (added different features)

    display_info = pygame.display.Info()
    screen_w = display_info.current_w or 1440
    screen_h = display_info.current_h or 900
    initial_w, initial_h = fit_size(int(screen_w * 0.90), int(screen_h * 0.86))

    screen = pygame.display.set_mode((initial_w, initial_h), pygame.RESIZABLE | pygame.DOUBLEBUF)
    clock = pygame.time.Clock()

    scene = pygame.Surface((WIDTH, HEIGHT)).convert()
<<<<<<< HEAD
    background, bg_colors = make_background()

    rng = random.Random()
    flakes = create_snowflakes(25)

    elapsed = 0.0
=======
    renderer = HalftoneRenderer()
    arrays = build_scene_arrays()

    rng = random.Random()
    butterflies = create_butterflies(12)
    leaves = create_falling_leaves(85)
    flakes = create_snowflakes(25)

    elapsed = 0.0
    season_clock = 0.0
    paused_season = False
>>>>>>> 5bcaf83 (added different features)
    running = True
    fullscreen = False
    windowed_size = (initial_w, initial_h)

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.04)
        elapsed += dt
<<<<<<< HEAD
=======
        if not paused_season:
            season_clock += dt
>>>>>>> 5bcaf83 (added different features)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
<<<<<<< HEAD

            elif event.type == pygame.VIDEORESIZE and not fullscreen:
                windowed_size = (max(320, event.w), max(320, event.h))

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
=======
            elif event.type == pygame.VIDEORESIZE and not fullscreen:
                windowed_size = (max(320, event.w), max(320, event.h))
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused_season = not paused_season
                elif event.key == pygame.K_1:
                    season_clock = 0.0
                elif event.key == pygame.K_2:
                    season_clock = T_AUTUMN_START
                elif event.key == pygame.K_3:
                    season_clock = T_WINTER_START
>>>>>>> 5bcaf83 (added different features)
                elif event.key == pygame.K_F11:
                    fullscreen = not fullscreen
                    if fullscreen:
                        windowed_size = screen.get_size()
                        screen = pygame.display.set_mode(
                            (0, 0), pygame.FULLSCREEN | pygame.DOUBLEBUF
                        )
                    else:
                        screen = pygame.display.set_mode(
                            windowed_size, pygame.RESIZABLE | pygame.DOUBLEBUF
                        )

<<<<<<< HEAD
        scene.blit(background, (0, 0))
        frame_dots: dict[tuple[int, int], Color] = {}

        draw_swing(scene, bg_colors, frame_dots, elapsed)
        update_and_draw_snowflakes(scene, bg_colors, frame_dots, flakes, dt, elapsed, rng)
=======
        phase = get_season_phase(season_clock)
        grid = compose_seasonal_grid(arrays, phase)

        draw_swing_on_grid(grid, elapsed, phase.snow_on_seat, phase.seat_shadow_col)
        update_and_draw_butterflies(grid, butterflies, dt, elapsed, phase.butterfly_vis)
        update_and_draw_leaves(
            grid,
            leaves,
            arrays.leaf_spawn_points,
            dt,
            elapsed,
            rng,
            phase.leaf_fall_ratio,
            phase.leaf_respawn,
        )
        update_and_draw_snowflakes(grid, flakes, dt, elapsed, rng, phase.snow_vis)

        renderer.render(grid, scene)
>>>>>>> 5bcaf83 (added different features)

        win_w, win_h = screen.get_size()
        target_w, target_h = fit_size(win_w, win_h)
        scaled_scene = pygame.transform.smoothscale(scene, (target_w, target_h))

<<<<<<< HEAD
        screen.fill(PALETTE.letterbox)
=======
        screen.fill(LETTERBOX_COLOR)
>>>>>>> 5bcaf83 (added different features)
        screen.blit(scaled_scene, ((win_w - target_w) // 2, (win_h - target_h) // 2))
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
