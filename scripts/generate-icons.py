#!/usr/bin/env python3
"""Generate optically centered dual-theme SVG and 1024x1024 PNG plugin icons.

Derives all icons from the library's 5-ray fanning-pages mark (originally in
assets/education-agent-skills-icon.svg), optically centered inside a safe zone
that survives rounded-square and circular masks across Claude Directory,
Antigravity, and OpenAI Codex, with an inverted light tile for edu-student so
Learner Mode is visually unmistakable from Educator plugins.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image, ImageDraw

# Original 5-ray fanning-pages mark polygons (512x512 source coordinates),
# with slightly reinforced lower-left spine tips so the mark stays crisp at 16-24px.
RAW_RAYS = [
    [(301.8, 89.7), (113.3, 228.5), (113.3, 300.5), (109.4, 347.6), (102.8, 389.5),
     (86.5, 444.0), (105.5, 412.5), (125.5, 359.4), (147.0, 274.3), (303.1, 170.9)],
    [(376.4, 150.0), (229.8, 235.1), (156.5, 282.2), (135.6, 359.4),
     (99.5, 439.0), (133.5, 398.0), (180.0, 320.1), (364.7, 232.4)],
    [(430.1, 224.6), (317.5, 270.4), (186.6, 329.3), (143.4, 397.4),
     (107.5, 440.5), (136.0, 421.5), (195.8, 367.3), (393.5, 311.0)],
    [(460.2, 311.0), (366.0, 333.2), (194.5, 379.1), (150.0, 419.6),
     (116.5, 443.2), (170.0, 424.5), (197.0, 410.5), (409.2, 386.9)],
    [(466.8, 397.4), (202.3, 420.9), (118.0, 451.0), (415.7, 451.0)],
]

# Warm Academic Editorial palette (all >= 4.5:1 WCAG AA contrast):
# - Calm dark tiles for Band A Educator packs
# - Distinct muted neutral stone-grey for the legacy Complete Archive so it never
#   resembles edu-core at thumbnail size
# - Inverted Warm Cream + Deep Teal bordered tile for Band B Student Study Coach
ICON_SPECS = {
    "education-agent-skills":    {"bg": "#4E555E", "fg": "#F7F4EC", "border": None},
    "educator-toolkit":  {"bg": "#1B2B44", "fg": "#E6C272", "border": None},
    "edu-core":                  {"bg": "#1D4E56", "fg": "#F7F4EC", "border": None},
    "edu-literacy":              {"bg": "#682B42", "fg": "#F7F4EC", "border": None},
    "edu-inclusion":             {"bg": "#9E4738", "fg": "#F7F4EC", "border": None},
    "edu-ai":                    {"bg": "#274878", "fg": "#F7F4EC", "border": None},
    "edu-experiential":          {"bg": "#2B583E", "fg": "#F7F4EC", "border": None},
    "edu-leadership":            {"bg": "#343E48", "fg": "#E6C272", "border": None},
    "edu-history":               {"bg": "#5E3A2A", "fg": "#F7F4EC", "border": None},
    "edu-systems":               {"bg": "#985718", "fg": "#F7F4EC", "border": None},
    "edu-student":               {"bg": "#F5F0E4", "fg": "#1E7A6D", "border": "#1E7A6D"},
}

# Border geometry in 512px reference space (aligned identically between SVG and PNG):
# Outer edge at 32px, stroke width 22px -> inner edge at 54px, corner radius 72px
# (survives both rounded-square squircle masks and tighter avatar crops cleanly).
BORDER_OUTER = 32.0
BORDER_WIDTH = 22.0
BORDER_RADIUS = 72.0


def centered_rays(size: float, safe_fraction: float = 0.64) -> list[list[tuple[float, float]]]:
    xs = [pt[0] for ray in RAW_RAYS for pt in ray]
    ys = [pt[1] for ray in RAW_RAYS for pt in ray]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    w, h = max_x - min_x, max_y - min_y
    scale = (size * safe_fraction) / max(w, h)
    cx, cy = (min_x + max_x) / 2.0, (min_y + max_y) / 2.0
    target_cx = size * 0.505
    target_cy = size * 0.495
    return [
        [
            (round((x - cx) * scale + target_cx, 2), round((y - cy) * scale + target_cy, 2))
            for x, y in ray
        ]
        for ray in RAW_RAYS
    ]


def build_tile_svg(bg: str, fg: str, border: str | None) -> str:
    size = 512.0
    rays = centered_rays(size, safe_fraction=0.58 if border else 0.66)
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" fill="none">',
        f'  <rect width="512" height="512" fill="{bg}"/>',
    ]
    if border:
        # SVG strokes are centered on the path, so offset by half stroke width to match
        # Pillow's inward rounded_rectangle stroke exactly (outer edge = BORDER_OUTER).
        half = BORDER_WIDTH / 2.0
        pos = BORDER_OUTER + half
        span = size - 2.0 * pos
        rx = BORDER_RADIUS - half
        lines.append(
            f'  <rect x="{pos:.1f}" y="{pos:.1f}" width="{span:.1f}" height="{span:.1f}" '
            f'rx="{rx:.1f}" stroke="{border}" stroke-width="{BORDER_WIDTH:.1f}" fill="none"/>'
        )
    for ray in rays:
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ray) + " Z"
        lines.append(f'  <path d="{d}" fill="{fg}"/>')
    lines.append("</svg>\n")
    return "\n".join(lines)


def build_transparent_mark_svg(fg: str) -> str:
    size = 512.0
    rays = centered_rays(size, safe_fraction=0.78)
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" fill="none">',
    ]
    for ray in rays:
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ray) + " Z"
        lines.append(f'  <path d="{d}" fill="{fg}"/>')
    lines.append("</svg>\n")
    return "\n".join(lines)


def render_tile_png(path: Path, bg: str, fg: str, border: str | None, out_size: int = 1024) -> None:
    ss = out_size * 2
    img = Image.new("RGB", (ss, ss), bg)
    draw = ImageDraw.Draw(img)
    if border:
        inset = int(round(ss * (BORDER_OUTER / 512.0)))
        radius = int(round(ss * (BORDER_RADIUS / 512.0)))
        width = int(round(ss * (BORDER_WIDTH / 512.0)))
        draw.rounded_rectangle(
            [inset, inset, ss - inset, ss - inset],
            radius=radius,
            outline=border,
            width=width,
        )
    rays = centered_rays(float(ss), safe_fraction=0.58 if border else 0.66)
    for ray in rays:
        draw.polygon(ray, fill=fg)
    final = img.resize((out_size, out_size), Image.Resampling.LANCZOS)
    final.save(path, format="PNG", optimize=True)


def generate_all(root: Path) -> None:
    icons_dir = root / "plugin-src/icons"
    icons_dir.mkdir(parents=True, exist_ok=True)
    for slug, spec in sorted(ICON_SPECS.items()):
        (icons_dir / f"{slug}.svg").write_text(
            build_tile_svg(spec["bg"], spec["fg"], spec["border"]),
            encoding="utf-8",
        )
        render_tile_png(
            icons_dir / f"{slug}.png",
            spec["bg"],
            spec["fg"],
            spec["border"],
            out_size=1024,
        )
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "readme-mark-light.svg").write_text(
        build_transparent_mark_svg("#1A2E35"),
        encoding="utf-8",
    )
    (assets_dir / "readme-mark-dark.svg").write_text(
        build_transparent_mark_svg("#F7F4EC"),
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    generate_all(args.root.resolve())
    print(f"Generated {len(ICON_SPECS)} plugin SVG+PNG icon pairs and adaptive README marks.")


if __name__ == "__main__":
    main()
