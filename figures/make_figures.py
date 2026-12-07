#!/usr/bin/env python3
"""Generate crisp vector SVG figures for The "Pro Enough" Guide to Digital Photography.

Run from the repository root:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent

# Pro Enough Series color palette (matches guide.css)
INK = "#0f172a"
MUTED = "#475569"
LIGHT_MUTED = "#64748b"
BORDER = "#cbd5e1"
SURFACE = "#f8fafc"
WHITE = "#ffffff"
BLUE = "#2563eb"
BLUE_SOFT = "#eff6ff"
BLUE_MID = "#93c5fd"
RED = "#dc2626"
RED_SOFT = "#fef2f2"
GREEN = "#16a34a"
GREEN_SOFT = "#f0fdf4"
AMBER = "#d97706"
AMBER_SOFT = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_SOFT = "#f5f3ff"

FONT = 'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif"'


def svg_wrap(width: int, height: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img">\n'
        f'  <defs>\n'
        f'    <marker id="arrow-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{INK}"/>\n'
        f'    </marker>\n'
        f'    <marker id="arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f'    </marker>\n'
        f'    <marker id="arrow-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>\n'
        f'    </marker>\n'
        f'    <marker id="arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f'    </marker>\n'
        f'    <marker id="arrow-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f'    </marker>\n'
        f'  </defs>\n'
        f'  <rect x="0" y="0" width="{width}" height="{height}" fill="{WHITE}" rx="8"/>\n'
        f'{body}\n'
        f'</svg>\n'
    )


def fig01_camera_anatomy() -> str:
    """Cutaway schematic of a mirrorless camera light path from lens to EVF/SD card."""
    w, h = 760, 340
    parts = []

    # Outer subtle border
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    # Camera body shell
    parts.append(f'  <rect x="330" y="90" width="235" height="175" fill="#e2e8f0" stroke="{INK}" stroke-width="2" rx="10"/>')
    # EVF hump on top
    parts.append(f'  <path d="M 415 90 L 430 48 L 545 48 L 560 90 Z" fill="#cbd5e1" stroke="{INK}" stroke-width="2"/>')
    # EVF eyepiece
    parts.append(f'  <rect x="545" y="55" width="28" height="26" fill="{INK}" rx="4"/>')
    parts.append(f'  <rect x="445" y="57" width="82" height="22" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1.5" rx="3"/>')
    parts.append(f'  <text x="486" y="72" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{BLUE}">EVF Screen</text>')

    # Lens barrel
    parts.append(f'  <rect x="115" y="106" width="215" height="143" fill="#f1f5f9" stroke="{INK}" stroke-width="2" rx="6"/>')
    parts.append(f'  <rect x="322" y="114" width="12" height="127" fill="#94a3b8" stroke="{INK}" stroke-width="1.5"/>')  # lens mount

    # Lens glass elements (front convex, middle element, rear element)
    parts.append(f'  <path d="M 140 116 Q 160 177 140 238 Q 130 177 140 116 Z" fill="{BLUE_MID}" fill-opacity="0.55" stroke="{BLUE}" stroke-width="1.8"/>')
    parts.append(f'  <path d="M 272 122 Q 288 177 272 232 Q 260 177 272 122 Z" fill="{BLUE_MID}" fill-opacity="0.55" stroke="{BLUE}" stroke-width="1.8"/>')

    # Aperture diaphragm blades
    parts.append(f'  <rect x="206" y="110" width="10" height="44" fill="{INK}" rx="2"/>')
    parts.append(f'  <rect x="206" y="201" width="10" height="44" fill="{INK}" rx="2"/>')

    # Incoming light rays (amber)
    parts.append(f'  <line x1="25" y1="138" x2="140" y2="138" stroke="{AMBER}" stroke-width="2" marker-end="url(#arrow-amber)"/>')
    parts.append(f'  <line x1="25" y1="177" x2="135" y2="177" stroke="{AMBER}" stroke-width="2" marker-end="url(#arrow-amber)"/>')
    parts.append(f'  <line x1="25" y1="216" x2="140" y2="216" stroke="{AMBER}" stroke-width="2" marker-end="url(#arrow-amber)"/>')

    # Refracted rays through aperture to sensor
    parts.append(f'  <polyline points="145,138 211,160 272,158 418,177" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    parts.append(f'  <line x1="145" y1="177" x2="418" y2="177" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    parts.append(f'  <polyline points="145,216 211,195 272,197 418,177" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5,3"/>')

    # Mechanical Shutter curtain
    parts.append(f'  <line x1="392" y1="112" x2="392" y2="152" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
    parts.append(f'  <line x1="392" y1="203" x2="392" y2="243" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
    parts.append(f'  <line x1="392" y1="152" x2="392" y2="203" stroke="{RED}" stroke-width="1.2" stroke-dasharray="3,3"/>')

    # Bayer filter + CMOS Sensor + IBIS springs
    parts.append(f'  <rect x="416" y="132" width="6" height="90" fill="{GREEN}" rx="1"/>')  # Bayer CFA
    parts.append(f'  <rect x="422" y="128" width="12" height="98" fill="{BLUE}" stroke="{INK}" stroke-width="1.5" rx="2"/>')  # CMOS sensor
    # IBIS indicators
    parts.append(f'  <line x1="428" y1="114" x2="428" y2="125" stroke="{PURPLE}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="428" y1="229" x2="428" y2="240" stroke="{PURPLE}" stroke-width="1.8"/>')

    # Image Processor chip
    parts.append(f'  <rect x="466" y="148" width="68" height="58" fill="{INK}" rx="6"/>')
    parts.append(f'  <text x="500" y="174" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{WHITE}">Image</text>')
    parts.append(f'  <text x="500" y="190" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{WHITE}">Processor</text>')

    # Data paths from sensor -> processor -> EVF / Rear LCD / SD Card
    parts.append(f'  <line x1="436" y1="177" x2="462" y2="177" stroke="{BLUE}" stroke-width="2" marker-end="url(#arrow-blue)"/>')
    parts.append(f'  <polyline points="500,148 500,83" fill="none" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrow-blue)"/>')

    # Rear LCD screen on right side of camera
    parts.append(f'  <rect x="559" y="116" width="10" height="122" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1.8" rx="2"/>')
    parts.append(f'  <line x1="534" y1="177" x2="555" y2="177" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrow-blue)"/>')

    # Bayer grid callout inset on right
    parts.append(f'  <rect x="598" y="42" width="140" height="132" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.4" rx="6"/>')
    parts.append(f'  <text x="668" y="61" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{INK}">Bayer Color Filter</text>')
    # 4x4 RGGB grid
    gx, gy, cell = 632, 70, 18
    bayer = [
        [RED, GREEN, RED, GREEN],
        [GREEN, BLUE, GREEN, BLUE],
        [RED, GREEN, RED, GREEN],
        [GREEN, BLUE, GREEN, BLUE],
    ]
    for r in range(4):
        for c in range(4):
            lbl = "R" if bayer[r][c] == RED else ("G" if bayer[r][c] == GREEN else "B")
            parts.append(f'  <rect x="{gx + c*cell}" y="{gy + r*cell}" width="{cell-1}" height="{cell-1}" fill="{bayer[r][c]}" fill-opacity="0.82" rx="2"/>')
            parts.append(f'  <text x="{gx + c*cell + cell/2 - 0.5}" y="{gy + r*cell + 12}" text-anchor="middle" {FONT} font-size="9" font-weight="700" fill="{WHITE}">{lbl}</text>')
    parts.append(f'  <text x="668" y="158" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">50% Green, 25% Red,</text>')
    parts.append(f'  <text x="668" y="169" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">25% Blue photosites</text>')

    # Output box (SD Card / RAW)
    parts.append(f'  <rect x="598" y="198" width="140" height="66" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="1.5" rx="6"/>')
    parts.append(f'  <text x="668" y="219" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{GREEN}">Memory Card</text>')
    parts.append(f'  <text x="668" y="236" text-anchor="middle" {FONT} font-size="10" fill="{INK}">RAW (12/14-bit) or</text>')
    parts.append(f'  <text x="668" y="250" text-anchor="middle" {FONT} font-size="10" fill="{INK}">JPEG / HEIF (8/10-bit)</text>')
    parts.append(f'  <polyline points="500,206 500,232 594,232" fill="none" stroke="{GREEN}" stroke-width="1.8" marker-end="url(#arrow-green)"/>')

    # Labels with leader lines
    def label(x: int, y: int, title: str, sub: str, lx: int, ly: int, color: str = INK):
        parts.append(f'  <line x1="{x}" y1="{y}" x2="{lx}" y2="{ly}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="2,2"/>')
        parts.append(f'  <circle cx="{lx}" cy="{ly}" r="2.5" fill="{color}"/>')
        ty = y - 16 if y < ly else y + 13
        parts.append(f'  <text x="{x}" y="{ty}" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{color}">{title}</text>')
        parts.append(f'  <text x="{x}" y="{ty + 13}" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">{sub}</text>')

    parts.append(f'  <text x="58" y="114" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{AMBER}">Light Rays</text>')
    parts.append(f'  <text x="58" y="127" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">from scene</text>')

    label(145, 58, "Glass Elements", "Focuses light", 145, 114, BLUE)
    label(238, 58, "Aperture Blades", "Controls light + DoF", 211, 108, INK)
    label(368, 58, "Shutter", "Controls exposure time", 392, 108, RED)
    label(210, 292, "Lens Mount", "Interchangeable lenses", 328, 242, MUTED)
    label(426, 292, "CMOS Sensor + IBIS", "Turns photons into data", 426, 242, BLUE)
    label(564, 292, "Rear LCD", "Live view &amp; review", 564, 240, BLUE)

    return svg_wrap(w, h, "\n".join(parts))


def fig02_sensor_sizes() -> str:
    """To-scale comparison of digital camera sensor sizes."""
    w, h = 760, 320
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    # Scale: 1 mm = 6.2 px -> Medium Format 44x33 = 272.8 x 204.6 px
    scale = 6.0
    ox, oy = 46, 272  # bottom-left origin for nested rectangles

    sensors = [
        ("Medium Format (44×33 mm)", 44.0, 33.0, PURPLE, PURPLE_SOFT, "0.79× crop · 1,452 mm²"),
        ("Full Frame (36×24 mm)", 36.0, 24.0, BLUE, BLUE_SOFT, "1.0× baseline · 864 mm²"),
        ("APS-C (23.5×15.6 mm)", 23.5, 15.6, GREEN, GREEN_SOFT, "1.5× crop (1.6× Canon) · 367 mm²"),
        ("Micro Four Thirds (17.3×13 mm)", 17.3, 13.0, AMBER, AMBER_SOFT, "2.0× crop · 225 mm²"),
        ("1-Inch Compact (13.2×8.8 mm)", 13.2, 8.8, RED, RED_SOFT, "2.7× crop · 116 mm²"),
        ("Smartphone 1/1.3\" (~9.8×7.3 mm)", 9.8, 7.3, INK, "#e2e8f0", "~3.7× crop · ~72 mm²"),
    ]

    # Draw nested rectangles from largest to smallest anchored at bottom-left
    for name, sw, sh, stroke, fill, meta in sensors:
        rw = sw * scale
        rh = sh * scale
        x = ox
        y = oy - rh
        parts.append(
            f'  <rect x="{x:.1f}" y="{y:.1f}" width="{rw:.1f}" height="{rh:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2" rx="2"/>'
        )

    # Short labels inside the top strips of the larger sensors
    parts.append(f'  <text x="{ox+8}" y="{oy - 33*scale + 16}" {FONT} font-size="11" font-weight="700" fill="{PURPLE}">Medium Format (44×33 mm)</text>')
    parts.append(f'  <text x="{ox+8}" y="{oy - 24*scale + 16}" {FONT} font-size="11" font-weight="700" fill="{BLUE}">Full Frame (36×24 mm)</text>')
    parts.append(f'  <text x="{ox+8}" y="{oy - 15.6*scale + 15}" {FONT} font-size="10.5" font-weight="700" fill="{GREEN}">APS-C</text>')
    parts.append(f'  <text x="{ox+108}" y="{oy - 13*scale + 13}" {FONT} font-size="9.5" font-weight="700" fill="{AMBER}">MFT</text>')
    parts.append(f'  <text x="{ox+82}" y="{oy - 8.8*scale + 13}" {FONT} font-size="9" font-weight="700" fill="{RED}">1"</text>')
    parts.append(f'  <text x="{ox+8}" y="{oy - 7.3*scale + 16}" {FONT} font-size="9" font-weight="700" fill="{INK}">Phone</text>')

    # Title on left above diagram
    parts.append(f'  <text x="{ox}" y="42" {FONT} font-size="13" font-weight="700" fill="{INK}">Exact Relative Sensor Area (Drawn to Scale)</text>')
    parts.append(f'  <text x="{ox}" y="58" {FONT} font-size="10.5" fill="{MUTED}">Larger sensors gather more total light and yield shallower DoF at the same framing.</text>')

    # Right-side comparison table / legend cards
    rx = 345
    parts.append(f'  <text x="{rx}" y="42" {FONT} font-size="13" font-weight="700" fill="{INK}">Sensor Format Breakdown</text>')
    row_y = 66
    for idx, (name, sw, sh, stroke, fill, meta) in enumerate(sensors):
        y = row_y + idx * 38
        area_ratio = (sw * sh) / (9.8 * 7.3)
        parts.append(f'  <rect x="{rx}" y="{y}" width="388" height="31" fill="{WHITE}" stroke="{BORDER}" stroke-width="1" rx="5"/>')
        parts.append(f'  <rect x="{rx+7}" y="{y+7}" width="16" height="17" fill="{fill}" stroke="{stroke}" stroke-width="2" rx="2"/>')
        parts.append(f'  <text x="{rx+31}" y="{y+14}" {FONT} font-size="10.5" font-weight="700" fill="{INK}">{name}</text>')
        parts.append(f'  <text x="{rx+31}" y="{y+26}" {FONT} font-size="9.5" fill="{MUTED}">{meta}</text>')
        badge = f"{area_ratio:.1f}× phone" if idx < 5 else "1.0× base"
        parts.append(f'  <rect x="{rx+308}" y="{y+6}" width="72" height="19" fill="{fill}" stroke="{stroke}" stroke-width="1" rx="9"/>')
        parts.append(f'  <text x="{rx+344}" y="{y+19}" text-anchor="middle" {FONT} font-size="9.5" font-weight="700" fill="{stroke}">{badge}</text>')

    # Footer note
    parts.append(f'  <text x="{ox}" y="298" {FONT} font-size="10" fill="{MUTED}">Note: Full Frame (36×24 mm) matches classic 35mm film and is the standard reference for "equivalent focal length."</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig03_exposure_triangle() -> str:
    """Exposure Triangle + 1-stop equivalence ladder."""
    w, h = 760, 370
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    # Left half: Exposure Triangle
    cx, cy = 175, 195
    top = (175, 78)
    bl = (68, 272)
    br = (282, 272)

    parts.append(f'  <text x="175" y="36" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">The Exposure Triangle</text>')
    parts.append(f'  <text x="175" y="52" text-anchor="middle" {FONT} font-size="10" fill="{MUTED}">Every side controls brightness + a creative trade-off</text>')

    # Triangle fill & edges
    parts.append(f'  <polygon points="{top[0]},{top[1]} {bl[0]},{bl[1]} {br[0]},{br[1]}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2.2"/>')
    parts.append(f'  <text x="175" y="186" text-anchor="middle" {FONT} font-size="12" font-weight="700" fill="{INK}">BALANCED</text>')
    parts.append(f'  <text x="175" y="202" text-anchor="middle" {FONT} font-size="12" font-weight="700" fill="{INK}">EXPOSURE</text>')
    parts.append(f'  <text x="175" y="218" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">(Target Brightness)</text>')

    # Vertex cards
    def vcard(x: int, y: int, title: str, line1: str, line2: str, stroke: str, bg: str):
        bw, bh = 128, 56
        parts.append(f'  <rect x="{x-bw/2}" y="{y-bh/2}" width="{bw}" height="{bh}" fill="{bg}" stroke="{stroke}" stroke-width="1.8" rx="8"/>')
        parts.append(f'  <text x="{x}" y="{y-10}" text-anchor="middle" {FONT} font-size="11.5" font-weight="700" fill="{stroke}">{title}</text>')
        parts.append(f'  <text x="{x}" y="{y+5}" text-anchor="middle" {FONT} font-size="9.5" fill="{INK}">{line1}</text>')
        parts.append(f'  <text x="{x}" y="{y+18}" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">{line2}</text>')

    vcard(175, 92, "APERTURE (f-stop)", "Lens opening size", "Controls Depth of Field", BLUE, WHITE)
    vcard(94, 294, "SHUTTER SPEED", "Exposure duration", "Controls Motion Blur", GREEN, WHITE)
    vcard(256, 294, "ISO (Gain)", "Signal amplification", "Trade-off: Noise / Grain", AMBER, WHITE)

    # Vertical divider
    parts.append(f'  <line x1="342" y1="26" x2="342" y2="344" stroke="{BORDER}" stroke-width="1.2" stroke-dasharray="4,4"/>')

    # Right half: 1-Stop Equivalence Ladder
    lx = 362
    parts.append(f'  <text x="552" y="36" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Full-Stop Scale (Each Step = 2× or ½ Light)</text>')
    parts.append(f'  <text x="552" y="52" text-anchor="middle" {FONT} font-size="10" fill="{MUTED}">Move one scale right (+1 stop) &amp; another left (−1 stop) = same exposure</text>')

    # Direction banner
    parts.append(f'  <text x="{lx+6}" y="76" {FONT} font-size="10" font-weight="700" fill="{AMBER}">← BRIGHTER (+1 stop per step)</text>')
    parts.append(f'  <text x="738" y="76" text-anchor="end" {FONT} font-size="10" font-weight="700" fill="{MUTED}">DARKER (−1 stop per step) →</text>')

    def stop_row(y: int, label: str, sub_l: str, sub_r: str, vals: list[str], color: str, bg: str, hl_idx: int):
        parts.append(f'  <text x="{lx}" y="{y}" {FONT} font-size="11" font-weight="700" fill="{color}">{label}</text>')
        cw = 46
        gap = 2
        for i, v in enumerate(vals):
            bx = lx + i * (cw + gap)
            is_hl = (i == hl_idx)
            fcol = color if is_hl else bg
            tcol = WHITE if is_hl else INK
            parts.append(f'  <rect x="{bx}" y="{y+7}" width="{cw}" height="28" fill="{fcol}" stroke="{color}" stroke-width="{"2" if is_hl else "1.1"}" rx="4"/>')
            parts.append(f'  <text x="{bx+cw/2}" y="{y+25}" text-anchor="middle" {FONT} font-size="10" font-weight="700" fill="{tcol}">{v}</text>')
        parts.append(f'  <text x="{lx}" y="{y+48}" {FONT} font-size="9" fill="{MUTED}">{sub_l}</text>')
        parts.append(f'  <text x="{lx + len(vals)*(cw+gap) - 2}" y="{y+48}" text-anchor="end" {FONT} font-size="9" fill="{MUTED}">{sub_r}</text>')

    # 8 full stops each
    stop_row(100, "Aperture (f-number)", "Shallow DoF / Blurry BG", "Deep DoF / Everything Sharp",
             ["f/1.4", "f/2", "f/2.8", "f/4", "f/5.6", "f/8", "f/11", "f/16"], BLUE, BLUE_SOFT, 2)
    stop_row(172, "Shutter Speed (seconds)", "Motion Blur / Needs Tripod", "Freezes Fast Action",
             ["1/15", "1/30", "1/60", "1/125", "1/250", "1/500", "1/1000", "1/2000"], GREEN, GREEN_SOFT, 4)
    stop_row(244, "ISO (reversed: higher = brighter)", "More Noise (Brighter) ←", "→ Cleanest Base ISO",
             ["12800", "6400", "3200", "1600", "800", "400", "200", "100"], AMBER, AMBER_SOFT, 6)

    # Worked equivalence callout at bottom right
    parts.append(f'  <rect x="{lx}" y="306" width="382" height="44" fill="{WHITE}" stroke="{BLUE}" stroke-width="1.3" rx="6"/>')
    parts.append(f'  <text x="{lx+10}" y="324" {FONT} font-size="10" font-weight="700" fill="{BLUE}">Highlighted Equivalent Exposure Example:</text>')
    parts.append(f'  <text x="{lx+10}" y="340" {FONT} font-size="9" fill="{INK}">f/2.8 · 1/250 s · ISO 200  =  f/5.6 (−2) · 1/60 s (+2) · ISO 200 (same brightness)</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig04_aperture_dof() -> str:
    """Aperture opening sizes to scale + Depth of Field side view."""
    w, h = 760, 355
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    # Top panel: Aperture circles to scale (diameter proportional to 1/N)
    parts.append(f'  <text x="380" y="34" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Aperture Opening Sizes (Full Stops — Each Step Halves the Opening Area)</text>')

    f_stops = [
        ("f/1.4", 1.4, "2× light"),
        ("f/2", 2.0, "1×"),
        ("f/2.8", 2.8, "½"),
        ("f/4", 4.0, "¼"),
        ("f/5.6", 5.6, "⅛"),
        ("f/8", 8.0, "1/16"),
        ("f/11", 11.0, "1/32"),
        ("f/16", 16.0, "1/64"),
    ]
    max_r = 28.0  # for f/1.4 -> outer housing 34
    start_x = 66
    step_x = 89
    cy = 88
    for i, (lbl, n, area) in enumerate(f_stops):
        cx = start_x + i * step_x
        r = max_r * (1.4 / n)
        # Outer barrel ring
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="33" fill="#1e293b" stroke="{INK}" stroke-width="1.5"/>')
        # Subtle blade lines
        for ang in range(0, 360, 45):
            rad = math.radians(ang)
            x1 = cx + r * math.cos(rad)
            y1 = cy + r * math.sin(rad)
            x2 = cx + 32 * math.cos(rad + 0.45)
            y2 = cy + 32 * math.sin(rad + 0.45)
            parts.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#475569" stroke-width="0.9"/>')
        # Opening
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1.5"/>')
        parts.append(f'  <text x="{cx}" y="{cy+48}" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{INK}">{lbl}</text>')
        parts.append(f'  <text x="{cx}" y="{cy+61}" text-anchor="middle" {FONT} font-size="9" fill="{MUTED}">Area: {area}</text>')

    # Divider
    parts.append(f'  <line x1="24" y1="164" x2="736" y2="164" stroke="{BORDER}" stroke-width="1.2"/>')

    # Bottom panel: Two Depth of Field side-view comparisons
    parts.append(f'  <text x="380" y="186" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">How Aperture Controls Depth of Field (The Zone of Acceptable Sharpness)</text>')

    def dof_band(y: int, title: str, zone_x: int, zone_w: int, color: str, bg: str, note_bg: str):
        # Camera icon on left
        parts.append(f'  <rect x="34" y="{y+10}" width="38" height="26" fill="{INK}" rx="4"/>')
        parts.append(f'  <rect x="72" y="{y+15}" width="14" height="16" fill="#475569" rx="2"/>')
        parts.append(f'  <text x="34" y="{y+3}" {FONT} font-size="10.5" font-weight="700" fill="{color}">{title}</text>')

        # Optical axis
        parts.append(f'  <line x1="88" y1="{y+23}" x2="725" y2="{y+23}" stroke="{BORDER}" stroke-width="1.4" stroke-dasharray="4,3"/>')

        # Sharp DoF band
        parts.append(f'  <rect x="{zone_x}" y="{y+5}" width="{zone_w}" height="38" fill="{bg}" stroke="{color}" stroke-width="1.8" rx="4"/>')
        parts.append(f'  <text x="{zone_x + zone_w/2}" y="{y+55}" text-anchor="middle" {FONT} font-size="9.5" font-weight="700" fill="{color}">Sharp Zone (Depth of Field)</text>')

        # Foreground tree/object (x=185) — label below so it never touches title above
        parts.append(f'  <circle cx="185" cy="{y+23}" r="9" fill="#94a3b8" fill-opacity="{"0.9" if zone_x <= 185 else "0.35"}" stroke="{MUTED}" stroke-width="1.2"/>')
        parts.append(f'  <text x="185" y="{y+55}" text-anchor="middle" {FONT} font-size="9" fill="{MUTED}">Foreground</text>')

        # Subject (x=370) — focus plane
        parts.append(f'  <line x1="370" y1="{y+2}" x2="370" y2="{y+46}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="3,2"/>')
        parts.append(f'  <circle cx="370" cy="{y+23}" r="11" fill="{RED}"/>')
        parts.append(f'  <text x="370" y="{y-1}" text-anchor="middle" {FONT} font-size="9.5" font-weight="700" fill="{RED}">Focus Plane (Subject)</text>')

        # Background mountains (x=615)
        bg_op = "0.95" if (zone_x + zone_w) >= 615 else "0.30"
        parts.append(f'  <polygon points="590,{y+38} 615,{y+9} 640,{y+38}" fill="{MUTED}" fill-opacity="{bg_op}"/>')
        parts.append(f'  <polygon points="622,{y+38} 650,{y+14} 675,{y+38}" fill="#64748b" fill-opacity="{bg_op}"/>')
        parts.append(f'  <text x="632" y="{y+2}" text-anchor="middle" {FONT} font-size="9" fill="{MUTED}">Background ({note_bg})</text>')

    dof_band(206, "Wide Aperture (f/1.8) — Shallow DoF", 332, 86, BLUE, BLUE_SOFT, "Soft / Blurred")
    dof_band(280, "Narrow Aperture (f/11) — Deep DoF", 155, 535, GREEN, GREEN_SOFT, "Sharp / Detailed")

    return svg_wrap(w, h, "\n".join(parts))


def fig05_histograms() -> str:
    """Four-panel histogram reading guide."""
    w, h = 760, 340
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')
    parts.append(f'  <text x="380" y="33" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Reading the Histogram: Shadows (Left) · Midtones (Center) · Highlights (Right)</text>')

    def gauss(x: float, mu: float, sig: float, amp: float) -> float:
        return amp * math.exp(-0.5 * ((x - mu) / sig) ** 2)

    def panel(px: int, py: int, pw: int, ph: int, title: str, subtitle: str, color: str, curve_fn, warn_left=False, warn_right=False):
        parts.append(f'  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.3" rx="6"/>')
        parts.append(f'  <text x="{px+12}" y="{py+20}" {FONT} font-size="11.5" font-weight="700" fill="{color}">{title}</text>')
        parts.append(f'  <text x="{px+12}" y="{py+34}" {FONT} font-size="9.5" fill="{MUTED}">{subtitle}</text>')

        # Plot area
        gx, gy, gw, gh = px + 16, py + 44, pw - 32, ph - 66
        parts.append(f'  <rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>')
        # Vertical 5-zone guide lines
        for k in range(1, 5):
            vx = gx + k * gw / 5
            parts.append(f'  <line x1="{vx:.1f}" y1="{gy}" x2="{vx:.1f}" y2="{gy+gh}" stroke="#e2e8f0" stroke-width="1"/>')

        # Build histogram area path
        pts = [f"M {gx:.1f} {gy+gh:.1f}"]
        steps = 80
        for i in range(steps + 1):
            t = i / steps  # 0..1
            val = min(1.0, max(0.0, curve_fn(t)))
            x = gx + t * gw
            y = gy + gh - val * (gh - 6)
            pts.append(f"L {x:.1f} {y:.1f}")
        pts.append(f"L {gx+gw:.1f} {gy+gh:.1f} Z")
        parts.append(f'  <path d="{" ".join(pts)}" fill="{color}" fill-opacity="0.28" stroke="{color}" stroke-width="2"/>')

        # Clipping spikes
        if warn_left:
            parts.append(f'  <line x1="{gx+1}" y1="{gy+2}" x2="{gx+1}" y2="{gy+gh}" stroke="{RED}" stroke-width="3.5"/>')
            parts.append(f'  <text x="{gx+8}" y="{gy+14}" {FONT} font-size="9" font-weight="700" fill="{RED}">Shadow Clip!</text>')
        if warn_right:
            parts.append(f'  <line x1="{gx+gw-1}" y1="{gy+2}" x2="{gx+gw-1}" y2="{gy+gh}" stroke="{RED}" stroke-width="3.5"/>')
            parts.append(f'  <text x="{gx+gw-6}" y="{gy+14}" text-anchor="end" {FONT} font-size="9" font-weight="700" fill="{RED}">Blown Highlights!</text>')

        # Axis tone labels
        parts.append(f'  <text x="{gx}" y="{gy+gh+13}" {FONT} font-size="8.5" fill="{MUTED}">0 (Pure Black)</text>')
        parts.append(f'  <text x="{gx+gw/2}" y="{gy+gh+13}" text-anchor="middle" {FONT} font-size="8.5" fill="{MUTED}">Midtones</text>')
        parts.append(f'  <text x="{gx+gw}" y="{gy+gh+13}" text-anchor="end" {FONT} font-size="8.5" fill="{MUTED}">255 (Pure White)</text>')

    pw, ph = 352, 134
    # 1. Underexposed
    panel(22, 46, pw, ph, "1. Underexposed (Crushed Blacks)", "Piled against left wall — shadow detail lost, noisy if lifted", RED,
          lambda t: gauss(t, 0.08, 0.09, 0.92) + gauss(t, 0.24, 0.11, 0.42), warn_left=True)
    # 2. Well-Exposed
    panel(386, 46, pw, ph, "2. Well-Exposed (Balanced / Safe ETTR)", "Spans tones smoothly without smashing either wall", GREEN,
          lambda t: gauss(t, 0.36, 0.14, 0.58) + gauss(t, 0.62, 0.14, 0.78) + gauss(t, 0.80, 0.07, 0.28))
    # 3. Overexposed
    panel(22, 192, pw, ph, "3. Overexposed (Clipped Highlights)", "Piled against right wall — white sky cannot be recovered!", AMBER,
          lambda t: gauss(t, 0.72, 0.12, 0.48) + gauss(t, 0.95, 0.07, 0.96), warn_right=True)
    # 4. High Contrast (U-shape) vs Low Contrast (narrow mound)
    panel(386, 192, pw, ph, "4. High-Contrast Scene (U-Shaped)", "Bright sky + dark shadows: meter for highlights or bracket", BLUE,
          lambda t: gauss(t, 0.12, 0.08, 0.78) + gauss(t, 0.50, 0.18, 0.16) + gauss(t, 0.87, 0.08, 0.82))

    return svg_wrap(w, h, "\n".join(parts))


def fig06_focal_length_fov() -> str:
    """Focal length horizontal field-of-view fan diagram + distance vs perspective note."""
    w, h = 760, 345
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    # Left/Center: Fan diagram (overhead view)
    ox, oy = 68, 178
    R = 355
    parts.append(f'  <text x="245" y="34" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Horizontal Field of View (Full-Frame Equivalent)</text>')

    # Lenses: (mm, horiz FOV deg, color, label_r_frac)
    lenses = [
        ("16mm", 96.7, PURPLE, 0.96, "Ultra-Wide"),
        ("24mm", 73.7, BLUE, 0.96, "Wide"),
        ("35mm", 54.4, GREEN, 0.96, "Street / Doc"),
        ("50mm", 39.6, AMBER, 0.96, "Standard"),
        ("85mm", 23.9, RED, 0.96, "Portrait"),
        ("200mm", 10.3, INK, 0.96, "Telephoto"),
    ]

    # Draw wedges from widest to narrowest
    for mm, fov, color, _, desc in lenses:
        half = math.radians(fov / 2.0)
        # Keep fan inside canvas vertically (clamp radius so top stays below y=58)
        r = min(R, 122 / math.sin(half)) if math.sin(half) > 0.01 else R
        x1 = ox + r * math.cos(-half)
        y1 = oy + r * math.sin(-half)
        x2 = ox + r * math.cos(half)
        y2 = oy + r * math.sin(half)
        parts.append(
            f'  <path d="M {ox} {oy} L {x1:.1f} {y1:.1f} A {r:.1f} {r:.1f} 0 0 1 {x2:.1f} {y2:.1f} Z" '
            f'fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-width="1.6"/>'
        )
        # Label near top ray end (anchor 16mm left so it never collides with 24mm)
        if mm == "16mm":
            parts.append(f'  <text x="{x1-6:.1f}" y="{y1+2:.1f}" text-anchor="end" {FONT} font-size="10.5" font-weight="700" fill="{color}">{mm} ({round(fov)}°)</text>')
        else:
            parts.append(f'  <text x="{x1+6:.1f}" y="{y1+4:.1f}" {FONT} font-size="10.5" font-weight="700" fill="{color}">{mm} ({round(fov)}°)</text>')

    # Center axis
    parts.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox+R+5}" y2="{oy}" stroke="{BORDER}" stroke-width="1" stroke-dasharray="4,3"/>')

    # Camera icon at origin
    parts.append(f'  <rect x="{ox-34}" y="{oy-16}" width="26" height="32" fill="{INK}" rx="4"/>')
    parts.append(f'  <rect x="{ox-8}" y="{oy-10}" width="10" height="20" fill="#475569" rx="2"/>')
    parts.append(f'  <text x="{ox-21}" y="{oy+30}" text-anchor="middle" {FONT} font-size="9.5" font-weight="700" fill="{INK}">Camera</text>')

    # Right column: Practical guide + Perspective myth-buster box
    rx = 515
    parts.append(f'  <rect x="{rx}" y="26" width="222" height="170" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.3" rx="6"/>')
    parts.append(f'  <text x="{rx+12}" y="46" {FONT} font-size="11.5" font-weight="700" fill="{INK}">Common Focal Lengths</text>')
    rows = [
        ("16–24mm", "Interiors, drama, big skies", PURPLE),
        ("35mm", "Storytelling, travel, context", GREEN),
        ("50mm", "Natural eye feel, versatile", AMBER),
        ("85mm", "Flattering head &amp; shoulders", RED),
        ("200mm+", "Sports, wildlife, telephoto", INK),
    ]
    for i, (mm, use, col) in enumerate(rows):
        yy = 68 + i * 24
        parts.append(f'  <circle cx="{rx+16}" cy="{yy-4}" r="4" fill="{col}"/>')
        parts.append(f'  <text x="{rx+26}" y="{yy}" {FONT} font-size="10.5" font-weight="700" fill="{INK}">{mm}</text>')
        parts.append(f'  <text x="{rx+82}" y="{yy}" {FONT} font-size="9.5" fill="{MUTED}">{use}</text>')

    # Perspective box
    parts.append(f'  <rect x="{rx}" y="208" width="222" height="114" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="1.5" rx="6"/>')
    parts.append(f'  <text x="{rx+12}" y="228" {FONT} font-size="11" font-weight="700" fill="{BLUE}">Key Truth: Distance = Perspective</text>')
    parts.append(f'  <text x="{rx+12}" y="246" {FONT} font-size="9.5" fill="{INK}">Lenses do not warp faces—standing</text>')
    parts.append(f'  <text x="{rx+12}" y="260" {FONT} font-size="9.5" fill="{INK}">1 foot away does! An 85mm lens looks</text>')
    parts.append(f'  <text x="{rx+12}" y="274" {FONT} font-size="9.5" fill="{INK}">flattering because it makes you step</text>')
    parts.append(f'  <text x="{rx+12}" y="288" {FONT} font-size="9.5" fill="{INK}">back 6–8 feet, shrinking the nose-to-</text>')
    parts.append(f'  <text x="{rx+12}" y="302" {FONT} font-size="9.5" fill="{INK}">ear ratio and enlarging backgrounds.</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig07_lighting_setups() -> str:
    """Overhead diagrams of 4 essential lighting setups."""
    w, h = 760, 395
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')
    parts.append(f'  <text x="380" y="33" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Overhead Lighting Diagrams: Natural Window Light, Bounce Flash &amp; Classic Patterns</text>')

    def box(x: int, y: int, bw: int, bh: int, title: str, sub: str, col: str):
        parts.append(f'  <rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.3" rx="6"/>')
        parts.append(f'  <text x="{x+12}" y="{y+20}" {FONT} font-size="11" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'  <text x="{x+12}" y="{y+34}" {FONT} font-size="9.2" fill="{MUTED}">{sub}</text>')

    def head(cx: int, cy: int, facing_deg: float = 90):
        # Overhead head + nose pointer
        rad = math.radians(facing_deg)
        nx = cx + 15 * math.cos(rad)
        ny = cy + 15 * math.sin(rad)
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="12" fill="#fed7aa" stroke="{INK}" stroke-width="1.6"/>')
        parts.append(f'  <circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.2" fill="{INK}"/>')

    def cam(cx: int, cy: int):
        parts.append(f'  <rect x="{cx-13}" y="{cy-9}" width="26" height="18" fill="{INK}" rx="3"/>')
        parts.append(f'  <rect x="{cx-6}" y="{cy-14}" width="12" height="5" fill="#475569" rx="1"/>')
        parts.append(f'  <text x="{cx}" y="{cy+20}" text-anchor="middle" {FONT} font-size="8.5" font-weight="700" fill="{INK}">Camera</text>')

    # Panel 1 (Top-left): Window Light + Reflector
    box(22, 46, 352, 146, "1. Window Light + White Reflector (Top View)", "Turn off ceiling lights · Subject 45° to window", BLUE)
    # Window on left wall
    parts.append(f'  <rect x="36" y="92" width="10" height="78" fill="{BLUE_MID}" stroke="{BLUE}" stroke-width="2" rx="2"/>')
    parts.append(f'  <text x="52" y="104" {FONT} font-size="9" font-weight="700" fill="{BLUE}">Large Window</text>')
    # Light rays
    for ry in (106, 126, 146):
        parts.append(f'  <line x1="50" y1="{ry}" x2="176" y2="{ry}" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-amber)"/>')
    head(198, 126, 115)  # angled slightly toward window/camera
    # White reflector on shadow side
    parts.append(f'  <line x1="258" y1="100" x2="278" y2="152" stroke="{GREEN}" stroke-width="4" stroke-linecap="round"/>')
    parts.append(f'  <text x="284" y="124" {FONT} font-size="9" font-weight="700" fill="{GREEN}">White Reflector</text>')
    parts.append(f'  <text x="284" y="136" {FONT} font-size="8.5" fill="{MUTED}">(fills shadows)</text>')
    parts.append(f'  <line x1="258" y1="126" x2="216" y2="126" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="3,2" marker-end="url(#arrow-green)"/>')
    cam(198, 160)

    # Panel 2 (Top-right): Bounce Flash (Side View)
    box(386, 46, 352, 146, "2. Bounce Flash off Ceiling/Wall (Side View)", "Turns a tiny harsh strobe into a giant overhead softbox", AMBER)
    # Ceiling & rear wall
    parts.append(f'  <line x1="402" y1="96" x2="722" y2="96" stroke="{INK}" stroke-width="2.5"/>')
    parts.append(f'  <text x="562" y="91" text-anchor="middle" {FONT} font-size="9" font-weight="700" fill="{MUTED}">White Ceiling (Acts as Giant Softbox)</text>')
    # Camera + tilted flash on left
    parts.append(f'  <rect x="424" y="144" width="28" height="18" fill="{INK}" rx="3"/>')
    parts.append(f'  <polygon points="434,144 446,128 456,133 444,144" fill="{AMBER}" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(f'  <text x="438" y="176" text-anchor="middle" {FONT} font-size="8.5" font-weight="700" fill="{INK}">Camera + Flash</text>')
    # Subject standing on right
    parts.append(f'  <circle cx="670" cy="136" r="10" fill="#fed7aa" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="670" y1="146" x2="670" y2="170" stroke="{INK}" stroke-width="2.5"/>')
    parts.append(f'  <text x="670" y="182" text-anchor="middle" {FONT} font-size="8.5" font-weight="700" fill="{INK}">Subject</text>')
    # Bounce beam
    parts.append(f'  <line x1="452" y1="130" x2="554" y2="98" stroke="{AMBER}" stroke-width="2" marker-end="url(#arrow-amber)"/>')
    # Wide soft reflection cone
    parts.append(f'  <polygon points="545,97 575,97 682,158 648,158" fill="{AMBER}" fill-opacity="0.16"/>')
    parts.append(f'  <line x1="560" y1="99" x2="656" y2="132" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#arrow-amber)"/>')
    parts.append(f'  <text x="556" y="118" text-anchor="middle" {FONT} font-size="8.8" font-weight="700" fill="{AMBER}">Soft, broad spread</text>')

    # Panel 3 (Bottom): 4 Classic Portrait Key-Light Positions (Top View)
    box(22, 204, 716, 174, "3. The Four Classic Portrait Lighting Positions (Move One Key Light Around the Subject)", "Each position shifts the nose shadow and mood without buying extra lights", PURPLE)

    patterns = [
        ("Butterfly / Paramount", "Directly in front &amp; high", "Even, flattering cheek glow", 0, 30),
        ("Loop Lighting", "30°–45° off-axis, high", "Go-to everyday portrait light", -24, 22),
        ("Rembrandt Lighting", "45°–60° off-axis, high", "Light triangle on shadow cheek", -31, 14),
        ("Split Lighting", "90° straight to the side", "Dramatic half-lit, half-dark", -34, 0),
    ]
    for i, (name, pos, mood, dx, dy) in enumerate(patterns):
        cx = 112 + i * 176
        cy = 290
        # Subtle divider between cards
        if i > 0:
            parts.append(f'  <line x1="{cx-88}" y1="248" x2="{cx-88}" y2="368" stroke="#e2e8f0" stroke-width="1"/>')
        # Title centered above
        parts.append(f'  <text x="{cx}" y="256" text-anchor="middle" {FONT} font-size="10.2" font-weight="700" fill="{INK}">{name}</text>')
        # Orbit ring
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>')
        # Subject facing downward toward camera (90 deg)
        head(cx, cy, 90)
        # Key light (camera is below at cy+38, so +dy is toward camera / front)
        lx = cx + dx
        ly = cy + dy
        parts.append(f'  <circle cx="{lx}" cy="{ly}" r="7.5" fill="{AMBER}" stroke="{INK}" stroke-width="1.3"/>')
        parts.append(f'  <line x1="{lx}" y1="{ly}" x2="{cx + dx*0.42:.1f}" y2="{cy + dy*0.42:.1f}" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#arrow-amber)"/>')
        # Camera icon below orbit
        parts.append(f'  <rect x="{cx-9}" y="{cy+36}" width="18" height="8" fill="{INK}" rx="2"/>')
        # Centered 2-line caption below camera
        parts.append(f'  <text x="{cx}" y="352" text-anchor="middle" {FONT} font-size="9" fill="{MUTED}">{pos}</text>')
        parts.append(f'  <text x="{cx}" y="365" text-anchor="middle" {FONT} font-size="9" font-weight="600" fill="{PURPLE}">{mood}</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig08_composition_patterns() -> str:
    """Four-panel composition patterns schematic."""
    w, h = 760, 342
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')
    parts.append(f'  <text x="380" y="33" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Four High-Impact Composition Tools (Beyond Pointing &amp; Centering)</text>')

    fw, fh = 166, 114  # ~3:2 frame aspect ratio

    def frame(x: int, y: int, title: str, cap1: str, cap2: str, color: str):
        parts.append(f'  <rect x="{x}" y="{y}" width="{fw}" height="{fh}" fill="{WHITE}" stroke="{INK}" stroke-width="2" rx="3"/>')
        parts.append(f'  <text x="{x+fw/2}" y="{y-8}" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="{color}">{title}</text>')
        parts.append(f'  <text x="{x+fw/2}" y="{y+fh+16}" text-anchor="middle" {FONT} font-size="9.2" fill="{INK}">{cap1}</text>')
        parts.append(f'  <text x="{x+fw/2}" y="{y+fh+29}" text-anchor="middle" {FONT} font-size="9.2" fill="{MUTED}">{cap2}</text>')

    # 1. Rule of Thirds
    x1, y1 = 24, 64
    frame(x1, y1, "1. Rule of Thirds", "Place horizon &amp; eyes on", "third lines; leave room to look", BLUE)
    for k in (1, 2):
        parts.append(f'  <line x1="{x1 + k*fw/3:.1f}" y1="{y1}" x2="{x1 + k*fw/3:.1f}" y2="{y1+fh}" stroke="{BLUE_MID}" stroke-width="1.1" stroke-dasharray="4,3"/>')
        parts.append(f'  <line x1="{x1}" y1="{y1 + k*fh/3:.1f}" x2="{x1+fw}" y2="{y1 + k*fh/3:.1f}" stroke="{BLUE_MID}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    # Sky/ground split on lower third
    parts.append(f'  <rect x="{x1+1}" y="{y1 + 2*fh/3:.1f}" width="{fw-2}" height="{fh/3 - 1:.1f}" fill="{GREEN_SOFT}"/>')
    # Subject on right-upper power point
    sx, sy = x1 + 2*fw/3, y1 + fh/3
    parts.append(f'  <circle cx="{sx:.1f}" cy="{sy:.1f}" r="9" fill="{BLUE}"/>')
    parts.append(f'  <line x1="{sx:.1f}" y1="{sy+9:.1f}" x2="{sx:.1f}" y2="{y1+2*fh/3+6:.1f}" stroke="{BLUE}" stroke-width="3"/>')
    # Gaze arrow into open space
    parts.append(f'  <line x1="{sx-14:.1f}" y1="{sy:.1f}" x2="{x1+28:.1f}" y2="{sy:.1f}" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#arrow-amber)"/>')

    # 2. Leading Lines
    x2, y2 = 206, 64
    frame(x2, y2, "2. Leading Lines", "Roads, rails &amp; shadows guide", "the viewer straight to the subject", GREEN)
    vx, vy = x2 + fw*0.58, y2 + fh*0.42
    # Sky
    parts.append(f'  <rect x="{x2+1}" y="{y2+1}" width="{fw-2}" height="{fh*0.42}" fill="{BLUE_SOFT}"/>')
    # Converging road lines
    parts.append(f'  <polygon points="{x2+18},{y2+fh-1} {vx-4},{vy} {vx+4},{vy} {x2+fw-10},{y2+fh-1}" fill="#e2e8f0" stroke="{GREEN}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="{x2+1}" y1="{y2+fh*0.72:.1f}" x2="{vx-4:.1f}" y2="{vy:.1f}" stroke="{GREEN}" stroke-width="1.4" stroke-dasharray="4,2"/>')
    parts.append(f'  <line x1="{x2+fw-1}" y1="{y2+fh*0.65:.1f}" x2="{vx+4:.1f}" y2="{vy:.1f}" stroke="{GREEN}" stroke-width="1.4" stroke-dasharray="4,2"/>')
    parts.append(f'  <circle cx="{vx:.1f}" cy="{vy-4:.1f}" r="8" fill="{RED}"/>')

    # 3. Natural Framing
    x3, y3 = 388, 64
    frame(x3, y3, "3. Natural Framing", "Doorways, arches &amp; branches", "add instant foreground depth", PURPLE)
    # Dark archway border inside frame
    parts.append(f'  <path d="M {x3+1} {y3+1} H {x3+fw-1} V {y3+fh-1} H {x3+fw-26} V {y3+48} A 57 38 0 0 0 {x3+26} {y3+48} V {y3+fh-1} H {x3+1} Z" fill="#334155"/>')
    # Bright subject inside arch
    parts.append(f'  <circle cx="{x3+fw/2}" cy="{y3+68}" r="12" fill="{AMBER}"/>')
    parts.append(f'  <line x1="{x3+fw/2}" y1="{y3+80}" x2="{x3+fw/2}" y2="{y3+fh-8}" stroke="{AMBER}" stroke-width="4"/>')

    # 4. Figure-Ground Separation
    x4, y4 = 570, 64
    frame(x4, y4, "4. Figure-Ground", "Light subject on dark backdrop", "(or dark on light) = instant pop", RED)
    # Clean dark backdrop with bright subject + generous negative space
    parts.append(f'  <rect x="{x4+1}" y="{y4+1}" width="{fw-2}" height="{fh-2}" fill="#1e293b"/>')
    parts.append(f'  <circle cx="{x4+fw*0.70:.1f}" cy="{y4+fh*0.52:.1f}" r="15" fill="{WHITE}" stroke="{AMBER}" stroke-width="2.5"/>')
    parts.append(f'  <text x="{x4+22}" y="{y4+fh*0.54:.1f}" {FONT} font-size="9.5" fill="#94a3b8">Negative space</text>')

    # Bottom takeaway strip ("Work the Scene")
    parts.append(f'  <rect x="24" y="232" width="712" height="88" fill="{WHITE}" stroke="{BLUE}" stroke-width="1.4" rx="6"/>')
    parts.append(f'  <text x="38" y="253" {FONT} font-size="11" font-weight="700" fill="{BLUE}">The Pro Habit: "Work the Scene" Instead of Taking One Standing-Height Snap</text>')
    steps = [
        ("1. Edge Patrol", "Scan all 4 borders for", "stray poles or clutter"),
        ("2. Change Height", "Crouch low or step up—", "eye level looks ordinary"),
        ("3. Simplify", "Step closer or shift angle", "to clean the background"),
        ("4. Wait for Moment", "Hold your frame until", "gesture &amp; light align"),
    ]
    for i, (st, sd1, sd2) in enumerate(steps):
        sx = 38 + i * 176
        if i > 0:
            parts.append(f'  <line x1="{sx-12}" y1="264" x2="{sx-12}" y2="308" stroke="#e2e8f0" stroke-width="1"/>')
        parts.append(f'  <text x="{sx}" y="275" {FONT} font-size="10" font-weight="700" fill="{INK}">{st}</text>')
        parts.append(f'  <text x="{sx}" y="291" {FONT} font-size="9" fill="{MUTED}">{sd1}</text>')
        parts.append(f'  <text x="{sx}" y="304" {FONT} font-size="9" fill="{MUTED}">{sd2}</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig09_raw_vs_jpeg() -> str:
    """14-bit RAW vs 8-bit JPEG tonal levels & non-destructive editing pipeline."""
    w, h = 760, 325
    parts = []
    parts.append(f'  <rect x="8" y="8" width="{w-16}" height="{h-16}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2" rx="8"/>')

    parts.append(f'  <text x="380" y="33" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="{INK}">Why RAW Gives You Editing Headroom: 8-Bit JPEG vs. 14-Bit RAW</text>')

    # Top comparison bars
    # JPEG 8-bit: visible discrete bands
    parts.append(f'  <text x="26" y="64" {FONT} font-size="11" font-weight="700" fill="{RED}">8-Bit JPEG (256 tonal steps / channel)</text>')
    parts.append(f'  <text x="734" y="64" text-anchor="end" {FONT} font-size="10" fill="{MUTED}">Baked WB &amp; contrast · Pushing shadows causes banding</text>')
    n_bands = 16
    bx, bw = 26, 708
    for i in range(n_bands):
        lum = int(20 + (225 * i) / (n_bands - 1))
        col = f"rgb({lum},{lum},{lum})"
        parts.append(f'  <rect x="{bx + i*(bw/n_bands):.1f}" y="72" width="{bw/n_bands + 0.5:.1f}" height="28" fill="{col}"/>')
    parts.append(f'  <rect x="{bx}" y="72" width="{bw}" height="28" fill="none" stroke="{RED}" stroke-width="1.6" rx="3"/>')

    # RAW 14-bit: smooth gradient
    parts.append(f'  <defs><linearGradient id="rawgrad" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#141414"/><stop offset="50%" stop-color="#808080"/><stop offset="100%" stop-color="#f5f5f5"/></linearGradient></defs>')
    parts.append(f'  <text x="26" y="124" {FONT} font-size="11" font-weight="700" fill="{GREEN}">14-Bit RAW (16,384 tonal steps / channel — 64× more levels per channel!)</text>')
    parts.append(f'  <text x="734" y="124" text-anchor="end" {FONT} font-size="10" fill="{MUTED}">Lossless WB changes · Smooth shadow &amp; highlight recovery</text>')
    parts.append(f'  <rect x="{bx}" y="132" width="{bw}" height="28" fill="url(#rawgrad)" stroke="{GREEN}" stroke-width="1.6" rx="3"/>')

    # Divider
    parts.append(f'  <line x1="24" y1="178" x2="736" y2="178" stroke="{BORDER}" stroke-width="1.2"/>')

    # Bottom: Non-Destructive Universal RAW Editing Pipeline (5 clean stages)
    parts.append(f'  <text x="380" y="200" text-anchor="middle" {FONT} font-size="12.5" font-weight="700" fill="{INK}">The Non-Destructive RAW Editing Pipeline (Your Original File Is Never Overwritten)</text>')

    stages = [
        ("1. Sensor RAW", ".CR3 / .NEF / .ARW", "Read-only digital negative", BLUE, BLUE_SOFT),
        ("2. Base Setup", "Lens Fix · Crop", "White Balance &amp; Exposure", GREEN, GREEN_SOFT),
        ("3. Tones &amp; Masks", "Highlights / Shadows", "Sky &amp; subject local edits", AMBER, AMBER_SOFT),
        ("4. Color &amp; Clean", "Subtle HSL · Denoise", "Keep skin tones natural", PURPLE, PURPLE_SOFT),
        ("5. Export Copies", "sRGB JPEG / Print", "Edits saved in XMP", INK, "#e2e8f0"),
    ]
    sw, sh = 128, 76
    gap = 17
    sx0 = 26
    sy0 = 216
    for i, (t, s1, s2, col, bg) in enumerate(stages):
        x = sx0 + i * (sw + gap)
        parts.append(f'  <rect x="{x}" y="{sy0}" width="{sw}" height="{sh}" fill="{bg}" stroke="{col}" stroke-width="1.6" rx="6"/>')
        parts.append(f'  <text x="{x+sw/2}" y="{sy0+22}" text-anchor="middle" {FONT} font-size="10.5" font-weight="700" fill="{col}">{t}</text>')
        parts.append(f'  <text x="{x+sw/2}" y="{sy0+41}" text-anchor="middle" {FONT} font-size="9.5" font-weight="700" fill="{INK}">{s1}</text>')
        parts.append(f'  <text x="{x+sw/2}" y="{sy0+58}" text-anchor="middle" {FONT} font-size="8.8" fill="{MUTED}">{s2}</text>')
        if i < len(stages) - 1:
            ax1 = x + sw + 2
            ax2 = x + sw + gap - 3
            parts.append(f'  <line x1="{ax1}" y1="{sy0+sh/2}" x2="{ax2}" y2="{sy0+sh/2}" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow-ink)"/>')

    parts.append(f'  <text x="380" y="308" text-anchor="middle" {FONT} font-size="9.5" fill="{MUTED}">Because edits are stored as tiny text instructions (XMP / database), you can reset or re-export years later with zero quality loss.</text>')

    return svg_wrap(w, h, "\n".join(parts))


def main() -> None:
    figures = {
        "fig01_camera_anatomy.svg": fig01_camera_anatomy(),
        "fig02_sensor_sizes.svg": fig02_sensor_sizes(),
        "fig03_exposure_triangle.svg": fig03_exposure_triangle(),
        "fig04_aperture_dof.svg": fig04_aperture_dof(),
        "fig05_histograms.svg": fig05_histograms(),
        "fig06_focal_length_fov.svg": fig06_focal_length_fov(),
        "fig07_lighting_setups.svg": fig07_lighting_setups(),
        "fig08_composition_patterns.svg": fig08_composition_patterns(),
        "fig09_raw_vs_jpeg.svg": fig09_raw_vs_jpeg(),
    }
    for name, content in figures.items():
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path.name} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
