#!/usr/bin/env python3
"""
High-end animated Pixel-Art SVG generator for GitHub Profile (Fjz-123 / Jingzhao Feng).
Produces ultra-compact, crisp, self-hosted, GitHub-Camo-safe animated SVGs:
  - assets/hero_banner.svg       (960x320) Animated Chongqing Midnight Pixel Studio
  - assets/status_card.svg       (960x236) Retro Cyberdeck Operator Sheet + Skill Matrix
  - assets/card_paper_ppt.svg    (472x196) Clickable Cartridge Card 01: paper-ppt-cn
  - assets/card_ai_lab.svg       (472x196) Clickable Cartridge Card 02: AI & Agent Lab
  - assets/footer_banner.svg     (960x104) Animated Pixel Campfire & Starry Skyline Footer
"""

import math
import random
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).resolve().parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ==================== Editorial Neo-Retro Palette ====================
C = {
    "bg": "#0B0E17",
    "panel": "#111626",
    "panel_hi": "#1A2238",
    "panel_lo": "#080B13",
    "border": "#283354",
    "border_hi": "#3D4E7A",
    "sky0": "#0C1124",
    "sky1": "#141B38",
    "sky2": "#212145",
    "sky3": "#35264A",
    "sky4": "#4D314F",
    "mtn_far": "#1A1E36",
    "mtn_mid": "#13172B",
    "mtn_near": "#0D1121",
    "river0": "#090F20",
    "river1": "#111B36",
    "amber": "#FFB84D",
    "amber_hi": "#FFE19C",
    "orange": "#F07B3F",
    "coral": "#E84A5F",
    "cyan": "#5CE1E6",
    "cyan_dim": "#2B7A8C",
    "mint": "#4ADE80",
    "lavender": "#A78BFA",
    "cream": "#F4EFE6",
    "muted": "#8C96B2",
    "dim": "#525D7A",
    "wood": "#4A3228",
    "wood_hi": "#6B4738",
}

# ==================== 5x7 Crisp Pixel Bitmap Font ====================
FONT_5X7 = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["01110", "10000", "11110", "10001", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "00100", "00100", "01000"],
    ":": ["00000", "00100", "00100", "00000", "00100", "00100", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "@": ["01110", "10001", "10111", "10101", "10111", "10000", "01110"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "[": ["01110", "01000", "01000", "01000", "01000", "01000", "01110"],
    "]": ["01110", "00010", "00010", "00010", "00010", "00010", "01110"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "*": ["00100", "00100", "11111", "01110", "01010", "10001", "00000"],
    ">": ["10000", "01000", "00100", "00010", "00100", "01000", "10000"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}

BAYER_4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


class PixelCanvas:
    """Logical pixel-art buffer compiled into color-grouped compact SVG <path> layers."""

    def __init__(self, w, h, scale=4):
        self.w = w
        self.h = h
        self.scale = scale
        self.grid = [[None] * w for _ in range(h)]

    def px(self, x, y, color):
        ix, iy = int(x), int(y)
        if 0 <= ix < self.w and 0 <= iy < self.h:
            self.grid[iy][ix] = color

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(self.h, y + h)):
            row = self.grid[yy]
            for xx in range(max(0, x), min(self.w, x + w)):
                row[xx] = color

    def dither_vband(self, x, y, w, h, col_a, col_b):
        for yy in range(y, y + h):
            t = (yy - y) / max(1, h - 1)
            for xx in range(x, x + w):
                thresh = (BAYER_4[yy & 3][xx & 3] + 0.5) / 16.0
                self.px(xx, yy, col_b if t > thresh else col_a)

    def circle(self, cx, cy, r, color):
        for yy in range(int(cy - r), int(cy + r) + 1):
            for xx in range(int(cx - r), int(cx + r) + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.px(xx, yy, color)

    def sprite(self, x, y, rows, palette):
        for dy, line in enumerate(rows):
            for dx, ch in enumerate(line):
                if ch in palette and palette[ch]:
                    self.px(x + dx, y + dy, palette[ch])

    def to_svg_paths(self):
        """Run-length merge per row + group by fill color into ultra-compact <path> tags."""
        s = self.scale
        by_color = defaultdict(list)
        for y in range(self.h):
            row = self.grid[y]
            x = 0
            while x < self.w:
                col = row[x]
                if col is None:
                    x += 1
                    continue
                x0 = x
                while x < self.w and row[x] == col:
                    x += 1
                rw = (x - x0) * s
                by_color[col].append(f"M{x0 * s},{y * s}h{rw}v{s}h-{rw}z")
        return "\n".join(f'<path fill="{col}" d="{"".join(cmds)}"/>' for col, cmds in by_color.items())


def measure_pixel_text(text, px_size=2, spacing=1):
    w = 0
    for i, ch in enumerate(text.upper()):
        gw = len(FONT_5X7.get(ch, FONT_5X7[" "])[0])
        w += gw * px_size
        if i < len(text) - 1:
            w += spacing * px_size
    return w


def pixel_text_svg(text, x, y, px_size=3, color="#F4EFE6", shadow=None, spacing=1):
    """Renders crisp pixel bitmap text as compact grouped <path> primitives (zero font fallback)."""
    main_cmds = []
    shad_cmds = []
    cx = x
    for i, ch in enumerate(text.upper()):
        glyph = FONT_5X7.get(ch, FONT_5X7[" "])
        gw = len(glyph[0])
        for ry, row in enumerate(glyph):
            rx = 0
            while rx < gw:
                if row[rx] == "1":
                    rx0 = rx
                    while rx < gw and row[rx] == "1":
                        rx += 1
                    rw = (rx - rx0) * px_size
                    px_x = cx + rx0 * px_size
                    px_y = y + ry * px_size
                    if shadow:
                        shad_cmds.append(f"M{px_x + px_size},{px_y + px_size}h{rw}v{px_size}h-{rw}z")
                    main_cmds.append(f"M{px_x},{px_y}h{rw}v{px_size}h-{rw}z")
                else:
                    rx += 1
        cx += gw * px_size + (spacing * px_size if i < len(text) - 1 else 0)
    parts = []
    if shadow and shad_cmds:
        parts.append(f'<path fill="{shadow}" d="{"".join(shad_cmds)}"/>')
    if main_cmds:
        parts.append(f'<path fill="{color}" d="{"".join(main_cmds)}"/>')
    return "\n".join(parts), cx - x


def pixel_frame_svg(w, h, bg=C["panel"], border=C["border"], hi=C["border_hi"]):
    p = 4
    return f"""
  <path d="M{p*2},0 H{w-p*2} V{p} H{w-p} V{p*2} H{w} V{h-p*2} H{w-p} V{h-p} H{w-p*2} V{h} H{p*2} V{h-p} H{p} V{h-p*2} H0 V{p*2} H{p} V{p} H{p*2} Z" fill="{bg}"/>
  <path d="M{p*2},0 H{w-p*2} V{p} H{p*2} Z M{p*2},{h-p} H{w-p*2} V{h} H{p*2} Z M0,{p*2} H{p} V{h-p*2} H0 Z M{w-p},{p*2} H{w} V{h-p*2} H{w-p} Z" fill="{border}"/>
  <rect x="{p}" y="{p}" width="{p}" height="{p}" fill="{border}"/>
  <rect x="{w-p*2}" y="{p}" width="{p}" height="{p}" fill="{border}"/>
  <rect x="{p}" y="{h-p*2}" width="{p}" height="{p}" fill="{border}"/>
  <rect x="{w-p*2}" y="{h-p*2}" width="{p}" height="{p}" fill="{border}"/>
  <rect x="{p*2}" y="{p}" width="{w-p*4}" height="{p}" fill="{hi}" opacity="0.55"/>
  <rect x="{p*3}" y="{p*3}" width="{p}" height="{p}" fill="{hi}"/>
  <rect x="{w-p*4}" y="{p*3}" width="{p}" height="{p}" fill="{hi}"/>
  <rect x="{p*3}" y="{h-p*4}" width="{p}" height="{p}" fill="{hi}"/>
  <rect x="{w-p*4}" y="{h-p*4}" width="{p}" height="{p}" fill="{hi}"/>
"""


def scanlines_pattern_def():
    return """
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="2" fill="#000000" opacity="0.09"/>
    </pattern>
"""


# ==============================================================================
# 1. HERO BANNER: CHONGQING MIDNIGHT PIXEL STUDIO (960 x 320, logical 240 x 80 @4x)
# ==============================================================================
def build_hero_banner():
    W, H, S = 240, 80, 4
    pc = PixelCanvas(W, H, scale=S)
    rng = random.Random(2026)

    # 1. Dithered twilight sky gradient
    pc.rect(0, 0, W, 16, C["sky0"])
    pc.dither_vband(0, 12, W, 14, C["sky0"], C["sky1"])
    pc.dither_vband(0, 26, W, 16, C["sky1"], C["sky2"])
    pc.dither_vband(0, 42, W, 14, C["sky2"], C["sky3"])
    pc.dither_vband(0, 56, W, 10, C["sky3"], C["sky4"])

    # 2. Crescent pixel moon with soft pixel halo
    mx, my = 204, 15
    pc.circle(mx, my, 8, "#232952")
    pc.circle(mx, my, 6, C["amber_hi"])
    pc.circle(mx + 3, my - 2, 5, C["sky0"])

    # 3. Far Chongqing mountain ridge silhouette
    for x in range(W):
        mh = int(47 - 6 * math.sin(x * 0.03 + 0.7) - 3 * math.cos(x * 0.07))
        pc.rect(x, mh, 1, 64 - mh, C["mtn_far"])

    # 4. Midground stepped skyline concentrated cleanly in the scenic right half (x >= 134)
    #    so the left editorial typography zone stays ultra-clean and legible!
    buildings = [
        (134, 34, 14, 30, True),
        (150, 25, 16, 39, True),   # high-rise tower with crimson spire
        (168, 35, 18, 29, True),   # warm stepped Hongyadong terrace
        (188, 30, 16, 34, True),
        (206, 38, 16, 26, False),
        (222, 33, 18, 31, True),
    ]
    for bx, by, bw, bh, is_warm in buildings:
        col_b = C["mtn_mid"] if bx % 2 == 0 else "#181E38"
        pc.rect(bx, by, bw, bh, col_b)
        pc.rect(bx - 1, by, bw + 2, 2, "#252D52")
        if bw >= 16 and by <= 30:
            pc.rect(bx + 2, by - 3, bw - 4, 3, "#1D2444")
            pc.rect(bx + bw // 2, by - 9, 1, 6, C["dim"])
            pc.px(bx + bw // 2, by - 10, C["coral"])
        for wy in range(by + 4, min(by + bh - 4, 56), 4):
            for wx in range(bx + 2, bx + bw - 3, 3):
                if rng.random() < (0.52 if is_warm else 0.28):
                    wcol = C["amber"] if rng.random() < 0.72 else (C["cyan"] if rng.random() < 0.55 else C["orange"])
                    pc.rect(wx, wy, 2, 2, wcol)

    # 5. Riverfront & viaduct (cleanly across right scenic window)
    pc.rect(0, 62, W, 18, C["river0"])
    pc.dither_vband(0, 62, W, 8, C["river1"], C["river0"])
    pc.rect(128, 58, W - 128, 2, "#202A4B")
    for px in range(138, W, 24):
        pc.rect(px, 60, 2, 10, "#13182E")
        pc.px(px, 57, C["amber"])

    # Soft water shimmer on right riverfront
    for _ in range(42):
        rx = rng.randint(132, W - 8)
        ry = rng.randint(64, 77)
        rw = rng.randint(2, 6)
        pc.rect(rx, ry, rw, 1, rng.choice([C["amber"], C["orange"], C["cyan_dim"]]))

    # 6. Clean editorial velvet-indigo Bayer-dithered fade on left typography zone (x=0..144)
    for x in range(148):
        for y in range(H):
            if x < 126:
                # Deep velvety midnight canvas with subtle top-to-bottom Bayer gradient
                t = y / H
                thresh = (BAYER_4[y & 3][x & 3] + 0.5) / 16.0
                pc.px(x, y, "#0F1426" if t * 0.75 > thresh else C["bg"])
            else:
                fade = (148 - x) / 22.0
                thresh = (BAYER_4[y & 3][x & 3] + 0.5) / 16.0
                if fade > thresh:
                    pc.px(x, y, "#0E1324")

    # 7. Foreground Right-Side Cozy Pixel Studio Window & Desk (x=156..234, y=42..78)
    pc.rect(158, 42, 78, 36, C["mtn_near"])
    pc.rect(158, 42, 78, 2, C["border_hi"])
    pc.rect(158, 42, 2, 36, C["border"])
    pc.rect(234, 42, 2, 36, C["border"])
    # Night window looking out onto the glowing monorail skyline!
    pc.rect(162, 46, 34, 18, "#141D3B")
    pc.rect(162, 46, 34, 1, C["border_hi"])
    pc.rect(179, 46, 1, 18, C["border"])
    # Distant tower lights seen through window
    pc.rect(166, 54, 4, 10, "#1C2446")
    pc.px(167, 56, C["amber"])
    pc.rect(182, 51, 6, 13, "#1B2242")
    pc.px(184, 54, C["amber"])
    pc.px(186, 58, C["cyan"])
    # Hanging warm amber pixel lantern inside studio
    pc.rect(168, 44, 1, 3, C["dim"])
    pc.rect(166, 47, 5, 5, C["orange"])
    pc.rect(167, 48, 3, 3, C["amber_hi"])

    # Wooden developer desk
    pc.rect(160, 66, 74, 4, C["wood_hi"])
    pc.rect(160, 70, 74, 8, C["wood"])
    pc.rect(162, 66, 70, 1, "#8A604D")

    # Pixel coding monitor
    pc.rect(198, 48, 28, 15, "#1E2845")
    pc.rect(199, 49, 26, 13, "#0A1020")
    pc.rect(209, 63, 6, 3, "#2A3659")
    pc.rect(205, 65, 14, 2, "#3A4975")
    pc.rect(196, 67, 24, 2, "#2F3D66")
    pc.rect(197, 67, 22, 1, C["cyan_dim"])

    # Coffee mug
    pc.rect(184, 61, 5, 5, C["cream"])
    pc.rect(189, 62, 2, 3, C["muted"])
    pc.rect(185, 62, 3, 1, C["orange"])

    # Pixel black cat sitting on window sill
    cat_sprite = [
        ".k...k..",
        ".kk.kk..",
        ".kkkkk..",
        ".kgkkg..",
        ".kkkkk..",
        "..kkkk..",
        "..kkkkk.",
        ".kkkkkk.",
        ".kkkkkk.",
    ]
    pc.sprite(165, 57, cat_sprite, {"k": "#070910", "g": C["mint"]})

    # Twinkling stars cleanly in the scenic sky (right half + upper margin)
    stars_svg = []
    for i in range(26):
        sx = rng.randint(134, W - 8) * S
        sy = rng.randint(4, 26) * S
        cls = f"tw{(i % 3) + 1}"
        col = rng.choice([C["cream"], C["amber_hi"], C["cyan"]])
        stars_svg.append(f'<rect class="{cls}" x="{sx}" y="{sy}" width="4" height="4" fill="{col}"/>')

    clouds_svg = """
    <g class="cloud-a" opacity="0.26">
      <rect x="612" y="56" width="56" height="8" fill="#5B6799"/>
      <rect x="624" y="48" width="32" height="8" fill="#707EB8"/>
      <rect x="632" y="44" width="16" height="4" fill="#8C96B2"/>
    </g>
    <g class="cloud-b" opacity="0.2">
      <rect x="772" y="92" width="48" height="8" fill="#5B6799"/>
      <rect x="784" y="84" width="24" height="8" fill="#707EB8"/>
    </g>
"""

    # Animated glowing Chongqing monorail gliding cleanly between the left scrim and the studio wall!
    train_svg = f"""
    <g clip-path="url(#viaduct-clip)">
      <g class="train">
        <rect x="0" y="220" width="60" height="12" fill="{C['cream']}"/>
        <rect x="4" y="224" width="8" height="4" fill="{C['amber']}"/>
        <rect x="16" y="224" width="8" height="4" fill="{C['amber']}"/>
        <rect x="28" y="224" width="8" height="4" fill="{C['amber']}"/>
        <rect x="40" y="224" width="8" height="4" fill="{C['cyan']}"/>
        <rect x="52" y="224" width="4" height="4" fill="{C['amber_hi']}"/>
        <rect x="0" y="228" width="60" height="4" fill="{C['coral']}"/>
      </g>
    </g>
"""

    studio_anim = f"""
    <rect x="804" y="204" width="32" height="4" fill="{C['cyan']}"/>
    <rect x="844" y="204" width="16" height="4" fill="{C['amber']}"/>
    <rect x="804" y="212" width="52" height="4" fill="{C['mint']}"/>
    <rect x="804" y="220" width="24" height="4" fill="{C['lavender']}"/>
    <rect x="836" y="220" width="40" height="4" fill="{C['cream']}" opacity="0.7"/>
    <rect x="804" y="228" width="44" height="4" fill="{C['orange']}"/>
    <rect class="cursor" x="804" y="236" width="8" height="4" fill="{C['cyan']}"/>
    <g class="steam">
      <rect x="740" y="232" width="4" height="4" fill="{C['cream']}" opacity="0.72"/>
      <rect x="744" y="224" width="4" height="4" fill="{C['cream']}" opacity="0.5"/>
      <rect x="740" y="216" width="4" height="4" fill="{C['cream']}" opacity="0.32"/>
    </g>
    <g class="cat-blink">
      <rect x="668" y="240" width="4" height="4" fill="#070910"/>
      <rect x="680" y="240" width="4" height="4" fill="#070910"/>
    </g>
"""

    # Left Hero Pixel Typography (razor-sharp on clean deep-indigo backdrop!)
    pill_txt, pill_w = pixel_text_svg("ONLINE  CHONGQING  GMT+8", 68, 45, px_size=2, color=C["cream"])
    pill_box_w = pill_w + 42

    name_txt, name_w = pixel_text_svg("JINGZHAO FENG", 44, 90, px_size=6, color=C["cream"], shadow="#1C2747")
    handle_txt, _ = pixel_text_svg("@FJZ-123 // AI SYSTEMS & AGENT LAB", 44, 152, px_size=2, color=C["amber"])
    sub1_txt, _ = pixel_text_svg("> MODEL TRAINING / AGENT SKILLS", 44, 194, px_size=2, color=C["cyan"])
    sub2_txt, _ = pixel_text_svg("> CREATIVE CODING & AI WORKFLOWS", 44, 218, px_size=2, color=C["muted"])

    tags_str = "[ PYTHON ]  [ PYTORCH ]  [ CODEX ]  [ 3D ]"
    tags_txt, tags_w = pixel_text_svg(tags_str, 56, 265, px_size=2, color=C["amber_hi"])
    tags_box_w = tags_w + 24

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 320" width="960" height="320" shape-rendering="crispEdges">
  <defs>
    {scanlines_pattern_def()}
    <clipPath id="frame-clip"><rect x="4" y="4" width="952" height="312"/></clipPath>
    <clipPath id="viaduct-clip"><rect x="524" y="216" width="108" height="18"/></clipPath>
    <style>
      .tw1 {{ animation: tw 2.8s steps(2, end) infinite; }}
      .tw2 {{ animation: tw 3.6s steps(2, end) 0.9s infinite; }}
      .tw3 {{ animation: tw 4.4s steps(2, end) 1.7s infinite; }}
      @keyframes tw {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} }}
      .led {{ animation: led 1.8s steps(2, end) infinite; }}
      @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      .cursor {{ animation: cur 1.1s steps(1, end) infinite; }}
      @keyframes cur {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .steam {{ animation: st 2.6s steps(4, end) infinite; }}
      @keyframes st {{ 0% {{ transform: translateY(4px); opacity: 0.1; }} 50% {{ transform: translateY(-4px); opacity: 0.85; }} 100% {{ transform: translateY(-12px); opacity: 0; }} }}
      .train {{ animation: tr 6.5s linear infinite; }}
      @keyframes tr {{ 0% {{ transform: translateX(464px); }} 100% {{ transform: translateX(636px); }} }}
      .cloud-a {{ animation: cl 18s linear infinite alternate; }}
      .cloud-b {{ animation: cl 24s linear infinite alternate-reverse; }}
      @keyframes cl {{ 0% {{ transform: translateX(-14px); }} 100% {{ transform: translateX(14px); }} }}
      .cat-blink {{ animation: cb 5.5s steps(1, end) infinite; }}
      @keyframes cb {{ 0%, 92%, 100% {{ opacity: 0; }} 94%, 98% {{ opacity: 1; }} }}
    </style>
  </defs>

  <g clip-path="url(#frame-clip)">
    {pc.to_svg_paths()}
    {''.join(stars_svg)}
    {clouds_svg}
    {train_svg}
    {studio_anim}

    <!-- Status Pill -->
    <rect x="44" y="37" width="{pill_box_w}" height="30" fill="#0B1020"/>
    <rect x="44" y="37" width="{pill_box_w}" height="2" fill="{C['border_hi']}"/>
    <rect x="44" y="65" width="{pill_box_w}" height="2" fill="{C['border']}"/>
    <rect x="44" y="37" width="2" height="30" fill="{C['border']}"/>
    <rect x="{44 + pill_box_w - 2}" y="37" width="2" height="30" fill="{C['border']}"/>
    <rect class="led" x="54" y="48" width="8" height="8" fill="{C['mint']}"/>
    {pill_txt}

    <!-- Hero Title & Subtitles -->
    {name_txt}
    <rect x="44" y="140" width="{name_w}" height="2" fill="{C['border_hi']}"/>
    {handle_txt}
    {sub1_txt}
    {sub2_txt}

    <!-- Bottom Tech Tag Bar (auto-fitted width!) -->
    <rect x="44" y="255" width="{tags_box_w}" height="32" fill="#131930"/>
    <rect x="44" y="255" width="{tags_box_w}" height="2" fill="{C['amber']}" opacity="0.72"/>
    <rect x="44" y="285" width="{tags_box_w}" height="2" fill="{C['border']}"/>
    {tags_txt}

    <rect x="4" y="4" width="952" height="312" fill="url(#scan)"/>
  </g>

  <path d="M8,0 H952 V4 H956 V8 H960 V312 H956 V316 H952 V320 H8 V316 H4 V312 H0 V8 H4 V4 H8 Z M8,4 V8 H4 V312 H8 V316 H952 V312 H956 V8 H952 V4 Z" fill="{C['border_hi']}" fill-rule="evenodd"/>
  <rect x="12" y="12" width="4" height="4" fill="{C['amber']}"/>
  <rect x="944" y="12" width="4" height="4" fill="{C['amber']}"/>
  <rect x="12" y="304" width="4" height="4" fill="{C['amber']}"/>
  <rect x="944" y="304" width="4" height="4" fill="{C['amber']}"/>
</svg>"""
    (OUT_DIR / "hero_banner.svg").write_text(svg, encoding="utf-8")


# ==============================================================================
# 2. OPERATOR STATUS & SKILL MATRIX CARD (960 x 236)
# ==============================================================================
def build_status_card():
    av = PixelCanvas(16, 16, scale=4)
    av_rows = [
        "....bbbbbbbb....",
        "...bhhhhhhhhb...",
        "..bhhhhhhhhhhb..",
        "..bhsssssssshh..",
        "..bhsccccccssh..",
        "..bhscwccwcshb..",
        "..bhsssssssshh..",
        "...bhssmmsshh...",
        "....bssssssb....",
        "...bddddddddb...",
        "..bdddddddddd...",
        "..bdddadddddd...",
        "..bdddaaddddd...",
        "..bdddddddddd...",
        "...bddddddddb...",
        "................",
    ]
    av.sprite(0, 0, av_rows, {
        "b": "#070910", "h": "#1C2340", "s": "#F1CFAF", "c": C["cyan"],
        "w": "#FFFFFF", "m": "#C98B6B", "d": "#253054", "a": C["amber"],
    })

    left_hdr, _ = pixel_text_svg("OPERATOR.SYS // PROFILE", 28, 24, px_size=2, color=C["amber"])
    right_hdr, _ = pixel_text_svg("SKILL MATRIX // LOADOUT", 508, 24, px_size=2, color=C["cyan"])

    info_rows = [
        ("HANDLE", "Fjz-123 (Jingzhao Feng)", C["cream"]),
        ("ROLE", "AI Builder & Researcher", C["cyan"]),
        ("FOCUS", "LLM / Agent Skills / Training", C["cream"]),
        ("BASE", "Chongqing, CN  ·  Since 2023", C["muted"]),
        ("QUEST", "Autonomous Lab & Systems", C["amber_hi"]),
    ]
    info_svg = []
    for i, (k, v, vc) in enumerate(info_rows):
        ry = 76 + i * 28
        kt, _ = pixel_text_svg(k, 126, ry, px_size=2, color=C["muted"])
        info_svg.append(kt)
        info_svg.append(
            f'<text x="208" y="{ry + 12}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
            f'font-size="13" font-weight="600" fill="{vc}">{escape(v)}</text>'
        )

    skills = [
        ("PYTHON / PYTORCH", 10, C["amber"]),
        ("AGENT SKILLS / CODEX", 9, C["cyan"]),
        ("MODEL TRAINING / GPU", 8, C["coral"]),
        ("CREATIVE / THREE.JS", 8, C["mint"]),
        ("AUTOMATION / CLI", 9, C["lavender"]),
    ]
    bars_svg = []
    for idx, (label, filled, col) in enumerate(skills):
        by = 72 + idx * 30
        lt, _ = pixel_text_svg(label, 508, by + 2, px_size=2, color=C["cream"])
        bars_svg.append(lt)
        bx0 = 768
        for seg in range(12):
            sx = bx0 + seg * 14
            if seg < filled:
                bars_svg.append(f'<rect x="{sx}" y="{by}" width="10" height="14" fill="{col}"/>')
                bars_svg.append(f'<rect x="{sx}" y="{by}" width="10" height="3" fill="#FFFFFF" opacity="0.35"/>')
            else:
                bars_svg.append(f'<rect x="{sx}" y="{by}" width="10" height="14" fill="#1B233D"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 236" width="960" height="236" shape-rendering="crispEdges">
  <defs>
    {scanlines_pattern_def()}
    <style>
      .blink {{ animation: bl 1.2s steps(1, end) infinite; }}
      @keyframes bl {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    </style>
  </defs>

  {pixel_frame_svg(960, 236)}
  <rect x="480" y="20" width="2" height="196" fill="{C['border']}"/>

  <rect x="28" y="48" width="428" height="2" fill="{C['border']}"/>
  {left_hdr}

  <rect x="28" y="72" width="80" height="80" fill="#0A0E1B"/>
  <rect x="28" y="72" width="80" height="2" fill="{C['border_hi']}"/>
  <rect x="28" y="150" width="80" height="2" fill="{C['border']}"/>
  <rect x="28" y="72" width="2" height="80" fill="{C['border']}"/>
  <rect x="106" y="72" width="2" height="80" fill="{C['border']}"/>
  <g transform="translate(36, 80)">
    {av.to_svg_paths()}
  </g>
  <rect x="28" y="162" width="80" height="22" fill="#142322"/>
  <rect x="28" y="162" width="80" height="2" fill="{C['mint']}" opacity="0.7"/>
  <rect x="36" y="170" width="6" height="6" fill="{C['mint']}"/>
  <text x="48" y="177" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="700" fill="{C['mint']}">ACTIVE</text>

  {''.join(info_svg)}
  <rect class="blink" x="394" y="188" width="8" height="13" fill="{C['amber']}"/>

  <rect x="508" y="48" width="424" height="2" fill="{C['border']}"/>
  {right_hdr}
  {''.join(bars_svg)}

  <rect x="4" y="4" width="952" height="228" fill="url(#scan)"/>
</svg>"""
    (OUT_DIR / "status_card.svg").write_text(svg, encoding="utf-8")


# ==============================================================================
# 3. RETRO GAME CARTRIDGE PROJECT CARDS (472 x 196 each)
# ==============================================================================
def build_cartridge_card(filename, quest_tag, title, zh_line1, zh_line2, footer_tags, accent, icon_rows, icon_pal):
    ic = PixelCanvas(16, 16, scale=3)
    ic.sprite(0, 0, icon_rows, icon_pal)

    tag_svg, _ = pixel_text_svg(quest_tag, 24, 22, px_size=2, color=accent)
    title_svg, _ = pixel_text_svg(title, 96, 62, px_size=3, color=C["cream"], shadow="#1D2645")
    foot_svg, _ = pixel_text_svg(footer_tags, 24, 160, px_size=2, color=C["muted"])
    open_w = measure_pixel_text("OPEN >", px_size=2)
    open_svg, _ = pixel_text_svg("OPEN >", 448 - open_w, 160, px_size=2, color=accent)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 472 196" width="472" height="196" shape-rendering="crispEdges">
  <defs>{scanlines_pattern_def()}</defs>

  {pixel_frame_svg(472, 196)}

  <rect x="24" y="6" width="96" height="4" fill="{accent}"/>
  <rect x="352" y="6" width="16" height="4" fill="{C['border_hi']}"/>
  <rect x="374" y="6" width="16" height="4" fill="{C['border_hi']}"/>
  <rect x="396" y="6" width="16" height="4" fill="{C['border_hi']}"/>

  {tag_svg}
  <rect x="24" y="44" width="424" height="2" fill="{C['border']}"/>

  <rect x="24" y="58" width="58" height="58" fill="#0A0E1B"/>
  <rect x="24" y="58" width="58" height="2" fill="{accent}" opacity="0.75"/>
  <rect x="24" y="114" width="58" height="2" fill="{C['border']}"/>
  <g transform="translate(29, 63)">
    {ic.to_svg_paths()}
  </g>

  {title_svg}
  <text x="96" y="104" font-family="'Microsoft YaHei', 'PingFang SC', 'Noto Sans SC', sans-serif" font-size="13.5" fill="{C['cream']}" opacity="0.92">{escape(zh_line1)}</text>
  <text x="96" y="126" font-family="'Microsoft YaHei', 'PingFang SC', 'Noto Sans SC', sans-serif" font-size="12.5" fill="{C['muted']}">{escape(zh_line2)}</text>

  <rect x="24" y="146" width="424" height="2" fill="{C['border']}"/>
  {foot_svg}
  {open_svg}

  <rect x="4" y="4" width="464" height="188" fill="url(#scan)"/>
</svg>"""
    (OUT_DIR / filename).write_text(svg, encoding="utf-8")


def build_project_cards():
    slide_icon = [
        "................",
        "..bbbbbbbbbbbb..",
        ".bccccccccccccb.",
        ".bc..........cb.",
        ".bc.aa.ccccc.cb.",
        ".bc.aa.......cb.",
        ".bc.aa.mmmmm.cb.",
        ".bc....mmmmm.cb.",
        ".bc.cccccccc.cb.",
        ".bc..........cb.",
        ".bccccccccccccb.",
        "..bbbbbbbbbbbb..",
        "......b..b......",
        ".....b....b.....",
        "....bb....bb....",
        "................",
    ]
    build_cartridge_card(
        filename="card_paper_ppt.svg",
        quest_tag="QUEST 01 // PYTHON // * 3 STARS",
        title="PAPER-PPT-CN",
        zh_line1="中文学术 PPT 与逐页讲稿自动生成 Skill",
        zh_line2="模板驱动 · 论文数据源解析 · 可追溯引用来源",
        footer_tags="CODEX SKILL / PYTHON",
        accent=C["amber"],
        icon_rows=slide_icon,
        icon_pal={"b": "#070910", "c": C["cyan"], "a": C["amber"], "m": C["mint"]},
    )

    chip_icon = [
        "....c..c..c.....",
        "....c..c..c.....",
        "..bbbbbbbbbbb...",
        ".bdddddddddddb..",
        ".bd.aaaaaaa.db..",
        "cbd.a.....a.dbc.",
        ".bd.a.mmm.a.db..",
        "cbd.a.mwm.a.dbc.",
        ".bd.a.mmm.a.db..",
        "cbd.a.....a.dbc.",
        ".bd.aaaaaaa.db..",
        ".bdddddddddddb..",
        "..bbbbbbbbbbb...",
        "....c..c..c.....",
        "....c..c..c.....",
        "................",
    ]
    build_cartridge_card(
        filename="card_ai_lab.svg",
        quest_tag="QUEST 02 // R&D // ACTIVE LAB",
        title="AI & AGENT LAB",
        zh_line1="模型训练实验与多智能体自动化工作流",
        zh_line2="GPU 实验编排 · 程序化视觉 · Three.js 创作",
        footer_tags="PYTORCH / AGENTS / 3D",
        accent=C["cyan"],
        icon_rows=chip_icon,
        icon_pal={"b": "#070910", "d": "#243054", "c": C["cyan"], "a": C["amber"], "m": C["coral"], "w": "#FFFFFF"},
    )


# ==============================================================================
# 4. PIXEL CAMPFIRE & STARRY HORIZON FOOTER (960 x 104)
# ==============================================================================
def build_footer_banner():
    W, H, S = 240, 26, 4
    pc = PixelCanvas(W, H, scale=S)
    rng = random.Random(77)

    pc.rect(0, 0, W, H, C["panel_lo"])
    pc.dither_vband(0, 0, W, 14, "#0C1022", "#141A33")
    for x in range(W):
        hh = int(19 + 2 * math.sin(x * 0.05) + math.cos(x * 0.11))
        pc.rect(x, hh, 1, H - hh, "#090C16")

    # Warm campfire halo on dark ground
    pc.circle(47, 17, 7, "#241724")
    pc.circle(47, 18, 4, "#382026")

    tree = [
        "...t...",
        "..ttt..",
        ".ttttt.",
        "..ttt..",
        ".ttttt.",
        "ttttttt",
        "...w...",
    ]
    for tx in (12, 24, 206, 219):
        pc.sprite(tx, 12, tree, {"t": "#152338", "w": "#2B1E1A"})

    pc.rect(42, 20, 10, 2, C["wood_hi"])
    pc.rect(44, 19, 6, 2, C["wood"])

    # Stars kept cleanly outside the centered typography zone!
    stars = []
    star_coords = [
        (36, 16), (72, 24), (112, 16), (144, 28), (192, 16), (224, 24),
        (748, 20), (784, 32), (824, 16), (860, 28), (896, 16), (924, 28),
    ]
    for i, (sx, sy) in enumerate(star_coords):
        stars.append(f'<rect class="tw{(i % 2) + 1}" x="{sx}" y="{sy}" width="4" height="4" fill="{C["cream"]}"/>')

    s1 = "THANKS FOR STOPPING BY THE LAB"
    s2 = "GITHUB.COM/FJZ-123  //  STAY CURIOUS, KEEP BUILDING"
    w1 = measure_pixel_text(s1, px_size=2)
    w2 = measure_pixel_text(s2, px_size=2)
    center_x = 528  # optical center balancing the campfire on left
    t1, _ = pixel_text_svg(s1, center_x - w1 // 2, 32, px_size=2, color=C["cream"])
    t2, _ = pixel_text_svg(s2, center_x - w2 // 2, 58, px_size=2, color=C["amber"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 104" width="960" height="104" shape-rendering="crispEdges">
  <defs>
    {scanlines_pattern_def()}
    <clipPath id="fc"><rect x="4" y="4" width="952" height="96"/></clipPath>
    <style>
      .tw1 {{ animation: tw 3s steps(2, end) infinite; }}
      .tw2 {{ animation: tw 4s steps(2, end) 1.2s infinite; }}
      @keyframes tw {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.2; }} }}
      .fl1 {{ animation: fl 0.7s steps(2, end) infinite; }}
      .fl2 {{ animation: fl 0.9s steps(2, end) 0.2s infinite; }}
      @keyframes fl {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
      .emb {{ animation: em 2.2s steps(4, end) infinite; }}
      @keyframes em {{ 0% {{ transform: translateY(0px); opacity: 1; }} 100% {{ transform: translateY(-28px); opacity: 0; }} }}
    </style>
  </defs>

  <g clip-path="url(#fc)">
    {pc.to_svg_paths()}
    {''.join(stars)}

    <g class="fl1">
      <rect x="176" y="64" width="24" height="12" fill="{C['coral']}"/>
      <rect x="180" y="56" width="16" height="12" fill="{C['orange']}"/>
    </g>
    <g class="fl2">
      <rect x="184" y="60" width="8" height="12" fill="{C['amber_hi']}"/>
      <rect x="188" y="52" width="4" height="8" fill="{C['amber']}"/>
    </g>
    <g class="emb">
      <rect x="184" y="44" width="4" height="4" fill="{C['amber_hi']}"/>
      <rect x="196" y="48" width="4" height="4" fill="{C['orange']}"/>
    </g>

    {t1}
    {t2}
    <rect x="4" y="4" width="952" height="96" fill="url(#scan)"/>
  </g>

  <path d="M8,0 H952 V4 H956 V8 H960 V96 H956 V100 H952 V104 H8 V100 H4 V96 H0 V8 H4 V4 H8 Z M8,4 V8 H4 V96 H8 V100 H952 V96 H956 V8 H952 V4 Z" fill="{C['border_hi']}" fill-rule="evenodd"/>
</svg>"""
    (OUT_DIR / "footer_banner.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    build_hero_banner()
    build_status_card()
    build_project_cards()
    build_footer_banner()
    for p in sorted(OUT_DIR.glob("*.svg")):
        print(f"Generated {p.name:<24} {p.stat().st_size:>6} bytes")
