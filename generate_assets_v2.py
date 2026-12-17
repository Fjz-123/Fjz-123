#!/usr/bin/env python3
"""
V2 Refined Pixel-Art SVG Compiler for Fjz-123 (Jingzhao Feng).
Palette harmonized with Gojo-inspired Obsidian + Six-Eyes Ice-Blue + Silver + restrained Chongqing Amber.
Generates BOTH English (assets/en/) and Simplified Chinese (assets/zh/) editions + crisp nav pills.
"""

import math
import random
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
EN_DIR = ASSETS / "en"
ZH_DIR = ASSETS / "zh"
NAV_DIR = ASSETS / "nav"
for d in (EN_DIR, ZH_DIR, NAV_DIR):
    d.mkdir(parents=True, exist_ok=True)

# ==================== Harmonized Obsidian × Six-Eyes Ice-Blue Palette ====================
C = {
    "gh_bg": "#0D1117",      # Exact GitHub Dark background for seamless edge melting!
    "surface": "#101622",    # Ultra-subtle glass elevation
    "surface_hi": "#151E30",
    "line": "#1E2A40",       # Delicate hairline border
    "line_hi": "#2E4366",
    "sky0": "#0D1117",
    "sky1": "#101829",
    "sky2": "#14213B",
    "sky3": "#1A2B4D",
    "mtn_far": "#141D33",
    "mtn_mid": "#101729",
    "mtn_near": "#0B101C",
    "river0": "#0B101B",
    "river1": "#101A2E",
    "ice": "#38BDF8",        # Signature Six-Eyes Electric Ice-Blue
    "ice_hi": "#93E5FF",
    "ice_pale": "#E0F4FF",
    "ice_dim": "#1E5B7A",
    "indigo": "#818CF8",
    "amber": "#F5B971",      # Restrained 10% warm Chongqing lantern micro-accent
    "amber_dim": "#B87A3D",
    "silver": "#EAF2FF",
    "muted": "#7D8CA8",
    "dim": "#47556E",
    "mint": "#34D399",
    "wood": "#2B2428",
    "wood_hi": "#3D3238",
}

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
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "00100", "00100", "01000"],
    ":": ["00000", "00100", "00100", "00000", "00100", "00100", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "@": ["01110", "10001", "10111", "10101", "10111", "10000", "01110"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "[": ["01110", "01000", "01000", "01000", "01000", "01000", "01110"],
    "]": ["01110", "00010", "00010", "00010", "00010", "00010", "01110"],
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

ZH_FONT = "'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', 'Hiragino Sans GB', sans-serif"
MONO_FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


class PixelCanvas:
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


def measure_px_text(text, px_size=2, spacing=1):
    w = 0
    for i, ch in enumerate(text.upper()):
        gw = len(FONT_5X7.get(ch, FONT_5X7[" "])[0])
        w += gw * px_size + (spacing * px_size if i < len(text) - 1 else 0)
    return w


def px_text_svg(text, x, y, px_size=2, color=C["silver"], shadow=None, spacing=1):
    main_cmds, shad_cmds = [], []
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
                    px_x, px_y = cx + rx0 * px_size, y + ry * px_size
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


def refined_frame_svg(w, h, bg=C["surface"], line=C["line"], hi=C["line_hi"], accent=C["ice"]):
    """Delicate 2px pixel-notched gallery frame that blends gracefully into GitHub #0D1117."""
    p = 2
    return f"""
  <path d="M{p*3},0 H{w-p*3} V{p} H{w-p} V{p*3} H{w} V{h-p*3} H{w-p} V{h-p} H{w-p*3} V{h} H{p*3} V{h-p} H{p} V{h-p*3} H0 V{p*3} H{p} V{p} H{p*3} Z" fill="{bg}"/>
  <path d="M{p*3},0 H{w-p*3} V{p} H{p*3} Z M{p*3},{h-p} H{w-p*3} V{h} H{p*3} Z M0,{p*3} H{p} V{h-p*3} H0 Z M{w-p},{p*3} H{w} V{h-p*3} H{w-p} Z" fill="{line}"/>
  <rect x="{p}" y="{p}" width="{p*2}" height="{p}" fill="{line}"/>
  <rect x="{w-p*3}" y="{p}" width="{p*2}" height="{p}" fill="{line}"/>
  <rect x="{p}" y="{h-p*2}" width="{p*2}" height="{p}" fill="{line}"/>
  <rect x="{w-p*3}" y="{h-p*2}" width="{p*2}" height="{p}" fill="{line}"/>
  <!-- Delicate ice-blue pixel corner pins -->
  <rect x="8" y="8" width="3" height="3" fill="{accent}" opacity="0.75"/>
  <rect x="{w-11}" y="8" width="3" height="3" fill="{accent}" opacity="0.75"/>
  <rect x="8" y="{h-11}" width="3" height="3" fill="{hi}"/>
  <rect x="{w-11}" y="{h-11}" width="3" height="3" fill="{hi}"/>
"""


def scan_def():
    return """<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.06"/></pattern>"""


# ==============================================================================
# 0. CLICKABLE LANGUAGE & INTERACTIVE PORTAL PILLS (assets/nav/)
# ==============================================================================
def build_nav_pills():
    pills = [
        ("btn_zh_active.svg", 170, "简体中文", True, C["ice"]),
        ("btn_zh_idle.svg", 170, "简体中文", False, C["muted"]),
        ("btn_en_active.svg", 160, "ENGLISH", True, C["ice"]),
        ("btn_en_idle.svg", 160, "ENGLISH", False, C["muted"]),
        ("btn_portal_zh.svg", 286, "✦ 进入全屏交互式像素主页 ↗", True, C["amber"]),
        ("btn_portal_en.svg", 296, "✦ INTERACTIVE PIXEL STUDIO ↗", True, C["amber"]),
    ]
    for fname, w, label, active, col in pills:
        h = 34
        bg = "#132033" if active else C["gh_bg"]
        bd = col if active else C["line_hi"]
        dot = f'<rect x="12" y="14" width="6" height="6" fill="{col}"/>' if active and not label.startswith("✦") else ""
        tx = w // 2 + (5 if dot else 0)
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges">
  <rect x="2" y="0" width="{w-4}" height="{h}" fill="{bg}"/>
  <rect x="0" y="2" width="{w}" height="{h-4}" fill="{bg}"/>
  <rect x="2" y="0" width="{w-4}" height="2" fill="{bd}"/>
  <rect x="2" y="{h-2}" width="{w-4}" height="2" fill="{bd}"/>
  <rect x="0" y="2" width="2" height="{h-4}" fill="{bd}"/>
  <rect x="{w-2}" y="2" width="2" height="{h-4}" fill="{bd}"/>
  {dot}
  <text x="{tx}" y="22" text-anchor="middle" font-family="{ZH_FONT}" font-size="12.5" font-weight="700" letter-spacing="0.8" fill="{col if active else C['muted']}">{escape(label)}</text>
</svg>"""
        (NAV_DIR / fname).write_text(svg, encoding="utf-8")


# ==============================================================================
# 1. REFINED ANIMATED HERO BANNER (960 x 304) — EN & 简体中文
# ==============================================================================
def build_hero(lang="en"):
    W, H, S = 240, 76, 4
    pc = PixelCanvas(W, H, scale=S)
    rng = random.Random(2026)

    # Seamless obsidian-to-midnight-cyan dithered sky
    pc.rect(0, 0, W, 16, C["sky0"])
    pc.dither_vband(0, 14, W, 16, C["sky0"], C["sky1"])
    pc.dither_vband(0, 30, W, 16, C["sky1"], C["sky2"])
    pc.dither_vband(0, 46, W, 14, C["sky2"], C["sky3"])

    # Crescent ice-silver moon with subtle cool halo
    mx, my = 205, 14
    pc.circle(mx, my, 8, "#162642")
    pc.circle(mx, my, 5, C["ice_pale"])
    pc.circle(mx + 3, my - 2, 4, C["sky0"])

    # Far Chongqing mountain ridge
    for x in range(W):
        mh = int(45 - 6 * math.sin(x * 0.03 + 0.7) - 3 * math.cos(x * 0.07))
        pc.rect(x, mh, 1, 61 - mh, C["mtn_far"])

    # Refined skyline (right scenic zone x>=134) — cool slate towers with ice-blue + restrained warm amber windows!
    buildings = [
        (136, 33, 14, 28, False),
        (152, 24, 16, 37, True),
        (170, 34, 18, 27, True),
        (190, 29, 16, 32, False),
        (208, 37, 15, 24, False),
        (224, 32, 16, 29, True),
    ]
    for bx, by, bw, bh, is_warm in buildings:
        pc.rect(bx, by, bw, bh, C["mtn_mid"])
        pc.rect(bx - 1, by, bw + 2, 1, "#213254")
        if bw >= 16 and by <= 29:
            pc.rect(bx + 2, by - 3, bw - 4, 3, "#192642")
            pc.rect(bx + bw // 2, by - 8, 1, 5, C["dim"])
            pc.px(bx + bw // 2, by - 9, C["ice"])
        for wy in range(by + 4, min(by + bh - 4, 54), 4):
            for wx in range(bx + 2, bx + bw - 3, 3):
                if rng.random() < 0.36:
                    wcol = C["ice"] if rng.random() < 0.62 else (C["amber"] if is_warm else C["ice_dim"])
                    pc.rect(wx, wy, 2, 2, wcol)

    # Riverfront & monorail viaduct
    pc.rect(0, 60, W, 16, C["river0"])
    pc.dither_vband(0, 60, W, 6, C["river1"], C["river0"])
    pc.rect(130, 56, W - 130, 2, "#1E2D4A")
    for px in range(140, W, 24):
        pc.rect(px, 58, 2, 10, "#121B2E")
        pc.px(px, 55, C["ice_hi"])

    for _ in range(36):
        rx = rng.randint(132, W - 8)
        ry = rng.randint(62, 73)
        pc.rect(rx, ry, rng.randint(2, 6), 1, rng.choice([C["ice_dim"], "#1E3A5F", C["amber_dim"]]))

    # Seamless GitHub-dark (#0D1117) editorial velvet fade on left side!
    for x in range(148):
        for y in range(H):
            if x < 126:
                pc.px(x, y, C["gh_bg"])
            else:
                fade = (148 - x) / 22.0
                thresh = (BAYER_4[y & 3][x & 3] + 0.5) / 16.0
                if fade > thresh:
                    pc.px(x, y, C["gh_bg"])

    # Foreground right-side cozy cyber-pixel desk studio
    pc.rect(160, 41, 76, 33, C["mtn_near"])
    pc.rect(160, 41, 76, 1, C["line_hi"])
    pc.rect(160, 41, 1, 33, C["line"])
    pc.rect(235, 41, 1, 33, C["line"])
    pc.rect(164, 44, 32, 17, "#111B33")
    pc.rect(164, 44, 32, 1, C["line_hi"])
    pc.rect(180, 44, 1, 17, C["line"])
    # Subtle warm micro-lantern inside studio (one warm focal point!)
    pc.rect(170, 42, 1, 3, C["dim"])
    pc.rect(168, 45, 5, 4, C["amber_dim"])
    pc.rect(169, 46, 3, 2, C["amber"])

    # Desk + dual glow monitor
    pc.rect(162, 63, 72, 3, C["wood_hi"])
    pc.rect(162, 66, 72, 8, C["wood"])
    pc.rect(199, 46, 27, 15, "#19263D")
    pc.rect(200, 47, 25, 13, "#080D17")
    pc.rect(210, 61, 5, 2, "#243554")
    pc.rect(206, 62, 13, 1, C["line_hi"])
    pc.rect(197, 64, 23, 1, C["ice_dim"])
    # Coffee mug
    pc.rect(185, 58, 5, 5, C["silver"])
    pc.rect(190, 59, 2, 3, C["muted"])
    # Black cat with glowing ice-blue eyes!
    cat = [
        ".k...k..",
        ".kk.kk..",
        ".kkkkk..",
        ".kckkc..",
        ".kkkkk..",
        "..kkkk..",
        "..kkkkk.",
        ".kkkkkk.",
    ]
    pc.sprite(167, 55, cat, {"k": "#06080E", "c": C["ice_hi"]})

    # Twinkling stars in scenic right sky
    stars = []
    for i in range(28):
        sx = rng.randint(132, W - 8) * S
        sy = rng.randint(4, 24) * S
        col = rng.choice([C["silver"], C["ice_hi"], C["ice"]])
        stars.append(f'<rect class="tw{(i % 3) + 1}" x="{sx}" y="{sy}" width="4" height="4" fill="{col}"/>')

    # Gorgeous animated pixel aurora ribbon + diagonal shooting stars + floating cyan spirit motes!
    fx_anim = f"""
    <!-- Soft shimmering ice-blue pixel aurora ribbon -->
    <g class="aurora" opacity="0.22">
      <rect x="548" y="36" width="96" height="4" fill="{C['ice']}"/>
      <rect x="580" y="32" width="124" height="4" fill="{C['ice_hi']}"/>
      <rect x="640" y="28" width="112" height="4" fill="{C['indigo']}"/>
      <rect x="708" y="32" width="84" height="4" fill="{C['ice']}"/>
    </g>

    <!-- Diagonal pixel shooting stars (流星) -->
    <g class="meteor1">
      <rect x="0" y="0" width="4" height="4" fill="#FFFFFF"/>
      <rect x="-4" y="-4" width="4" height="4" fill="{C['ice_hi']}"/>
      <rect x="-8" y="-8" width="4" height="4" fill="{C['ice']}" opacity="0.7"/>
      <rect x="-12" y="-12" width="4" height="4" fill="{C['ice_dim']}" opacity="0.4"/>
    </g>
    <g class="meteor2">
      <rect x="0" y="0" width="4" height="4" fill="#FFFFFF"/>
      <rect x="-4" y="-4" width="4" height="4" fill="{C['ice_hi']}"/>
      <rect x="-8" y="-8" width="4" height="4" fill="{C['indigo']}" opacity="0.6"/>
    </g>

    <!-- Floating luminous cyan spirit motes (苍蓝光尘) -->
    <rect class="mote1" x="536" y="260" width="4" height="4" fill="{C['ice_hi']}"/>
    <rect class="mote2" x="592" y="272" width="4" height="4" fill="{C['ice']}"/>
    <rect class="mote3" x="632" y="248" width="4" height="4" fill="{C['indigo']}"/>
    <rect class="mote1" x="920" y="132" width="4" height="4" fill="{C['ice_hi']}"/>

    <!-- Gliding Chongqing monorail -->
    <g clip-path="url(#viaduct-clip)">
      <g class="train">
        <rect x="0" y="212" width="56" height="12" fill="{C['silver']}"/>
        <rect x="4" y="216" width="8" height="4" fill="{C['ice_hi']}"/>
        <rect x="16" y="216" width="8" height="4" fill="{C['ice_hi']}"/>
        <rect x="28" y="216" width="8" height="4" fill="{C['ice_hi']}"/>
        <rect x="40" y="216" width="8" height="4" fill="{C['amber']}"/>
        <rect x="0" y="220" width="56" height="4" fill="{C['ice']}"/>
      </g>
    </g>

    <!-- Live desk monitor code & steam & blinking cat -->
    <rect x="808" y="196" width="32" height="4" fill="{C['ice']}"/>
    <rect x="848" y="196" width="16" height="4" fill="{C['amber']}"/>
    <rect x="808" y="204" width="52" height="4" fill="{C['ice_hi']}"/>
    <rect x="808" y="212" width="24" height="4" fill="{C['indigo']}"/>
    <rect x="840" y="212" width="36" height="4" fill="{C['silver']}" opacity="0.65"/>
    <rect x="808" y="220" width="44" height="4" fill="{C['mint']}"/>
    <rect class="cursor" x="808" y="228" width="8" height="4" fill="{C['ice_hi']}"/>
    <g class="steam">
      <rect x="744" y="220" width="4" height="4" fill="{C['silver']}" opacity="0.6"/>
      <rect x="748" y="212" width="4" height="4" fill="{C['silver']}" opacity="0.38"/>
    </g>
    <g class="cat-blink">
      <rect x="676" y="232" width="4" height="4" fill="#06080E"/>
      <rect x="688" y="232" width="4" height="4" fill="#06080E"/>
    </g>
"""

    # Language-specific typography block
    if lang == "zh":
        pill_svg = f"""
        <rect x="40" y="34" width="248" height="28" fill="#101828"/>
        <rect x="40" y="34" width="248" height="2" fill="{C['line_hi']}"/>
        <rect x="40" y="60" width="248" height="2" fill="{C['line']}"/>
        <rect class="led" x="52" y="45" width="6" height="6" fill="{C['ice']}"/>
        <text x="68" y="52" font-family="{ZH_FONT}" font-size="12" font-weight="600" letter-spacing="1.2" fill="{C['ice_pale']}">在线 · 中国北京 · GMT+8</text>
"""
        title_block = f"""
        <text x="42" y="122" font-family="{ZH_FONT}" font-size="42" font-weight="800" letter-spacing="4" fill="{C['silver']}">冯敬钊</text>
        <text x="194" y="120" font-family="{MONO_FONT}" font-size="19" font-weight="700" letter-spacing="2" fill="{C['ice']}">/ JINGZHAO FENG</text>
        <rect x="40" y="136" width="446" height="2" fill="{C['line_hi']}"/>
        <rect class="scan-bar" x="40" y="136" width="64" height="2" fill="{C['ice_hi']}"/>
        <text x="42" y="164" font-family="{ZH_FONT}" font-size="15" font-weight="700" letter-spacing="1.2" fill="{C['amber']}">世界模型 · 人工智能系统 · Agent 技能</text>
        <text x="42" y="196" font-family="{MONO_FONT}" font-size="12.5" font-weight="600" fill="{C['ice_hi']}">&gt; World Models · AI Systems · Agent Skills</text>
        <text x="42" y="220" font-family="{ZH_FONT}" font-size="12.5" fill="{C['muted']}">▸ 专注世界模型训练、智能体架构与程序化视觉工程</text>
"""
        tags_str = "[ WORLD MODELS ] [ AI SYSTEMS ] [ AGENTS ]"
    else:
        pill_txt, pw = px_text_svg("ONLINE  BEIJING  GMT+8", 64, 42, px_size=2, color=C["ice_pale"])
        pbox = pw + 38
        pill_svg = f"""
        <rect x="40" y="34" width="{pbox}" height="28" fill="#101828"/>
        <rect x="40" y="34" width="{pbox}" height="2" fill="{C['line_hi']}"/>
        <rect x="40" y="60" width="{pbox}" height="2" fill="{C['line']}"/>
        <rect class="led" x="50" y="45" width="6" height="6" fill="{C['ice']}"/>
        {pill_txt}
"""
        name_txt, nw = px_text_svg("JINGZHAO FENG", 40, 84, px_size=6, color=C["silver"], shadow="#162642")
        h_txt, _ = px_text_svg("WORLD MODELS / AI SYSTEMS / AGENT SKILLS", 40, 146, px_size=2, color=C["amber"])
        s1, _ = px_text_svg("> @FJZ-123 // BEIJING AI & WORLD MODEL LAB", 40, 184, px_size=2, color=C["ice_hi"])
        s2, _ = px_text_svg("> MODEL TRAINING / CODEX SKILLS / 3D CRAFT", 40, 208, px_size=2, color=C["muted"])
        title_block = f"""
        {name_txt}
        <rect x="40" y="134" width="{nw}" height="2" fill="{C['line_hi']}"/>
        <rect class="scan-bar" x="40" y="134" width="64" height="2" fill="{C['ice_hi']}"/>
        {h_txt}
        {s1}
        {s2}
"""
        tags_str = "[ WORLD MODELS ] [ AI SYSTEMS ] [ AGENTS ]"

    tags_txt, tw = px_text_svg(tags_str, 52, 254, px_size=2, color=C["silver"])
    tbox = tw + 24

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 304" width="960" height="304" shape-rendering="crispEdges">
  <defs>
    {scan_def()}
    <clipPath id="fc"><rect x="2" y="2" width="956" height="300"/></clipPath>
    <clipPath id="viaduct-clip"><rect x="528" y="208" width="110" height="18"/></clipPath>
    <style>
      .tw1 {{ animation: tw 2.6s steps(2, end) infinite; }}
      .tw2 {{ animation: tw 3.5s steps(2, end) 0.8s infinite; }}
      .tw3 {{ animation: tw 4.3s steps(2, end) 1.5s infinite; }}
      @keyframes tw {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.15; }} }}
      .led {{ animation: led 1.6s steps(2, end) infinite; }}
      @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
      .cursor {{ animation: cur 1s steps(1, end) infinite; }}
      @keyframes cur {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .aurora {{ animation: au 7s ease-in-out infinite alternate; }}
      @keyframes au {{ 0% {{ transform: translateX(-18px); opacity: 0.14; }} 100% {{ transform: translateX(18px); opacity: 0.32; }} }}
      .meteor1 {{ animation: m1 5.5s linear infinite; }}
      @keyframes m1 {{ 0%, 72% {{ transform: translate(560px, -16px); opacity: 0; }} 75% {{ opacity: 1; }} 94% {{ transform: translate(760px, 140px); opacity: 0; }} 100% {{ opacity: 0; }} }}
      .meteor2 {{ animation: m2 7.5s linear 2.8s infinite; }}
      @keyframes m2 {{ 0%, 76% {{ transform: translate(720px, -16px); opacity: 0; }} 79% {{ opacity: 0.9; }} 96% {{ transform: translate(910px, 128px); opacity: 0; }} 100% {{ opacity: 0; }} }}
      .mote1 {{ animation: mo 4.2s steps(6, end) infinite; }}
      .mote2 {{ animation: mo 5.4s steps(6, end) 1.4s infinite; }}
      .mote3 {{ animation: mo 4.8s steps(6, end) 2.5s infinite; }}
      @keyframes mo {{ 0% {{ transform: translateY(0px); opacity: 0; }} 25% {{ opacity: 0.85; }} 100% {{ transform: translateY(-64px); opacity: 0; }} }}
      .scan-bar {{ animation: sb 4.2s ease-in-out infinite alternate; }}
      @keyframes sb {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(360px); }} }}
      .steam {{ animation: st 2.5s steps(4, end) infinite; }}
      @keyframes st {{ 0% {{ transform: translateY(4px); opacity: 0.1; }} 50% {{ transform: translateY(-4px); opacity: 0.75; }} 100% {{ transform: translateY(-12px); opacity: 0; }} }}
      .train {{ animation: tr 6.2s linear infinite; }}
      @keyframes tr {{ 0% {{ transform: translateX(472px); }} 100% {{ transform: translateX(644px); }} }}
      .cat-blink {{ animation: cb 5.2s steps(1, end) infinite; }}
      @keyframes cb {{ 0%, 92%, 100% {{ opacity: 0; }} 94%, 98% {{ opacity: 1; }} }}
    </style>
  </defs>

  <g clip-path="url(#fc)">
    {pc.to_svg_paths()}
    {''.join(stars)}
    {fx_anim}
    {pill_svg}
    {title_block}

    <rect x="40" y="244" width="{tbox}" height="30" fill="#101828"/>
    <rect x="40" y="244" width="{tbox}" height="2" fill="{C['ice']}" opacity="0.55"/>
    <rect x="40" y="272" width="{tbox}" height="2" fill="{C['line']}"/>
    {tags_txt}

    <rect x="2" y="2" width="956" height="300" fill="url(#scan)"/>
  </g>

  {refined_frame_svg(960, 304, bg="none", line=C["line"], hi=C["line_hi"], accent=C["ice"])}
</svg>"""
    out_dir = ZH_DIR if lang == "zh" else EN_DIR
    (out_dir / "hero_banner.svg").write_text(svg, encoding="utf-8")


# ==============================================================================
# 2. REFINED OPERATOR & SKILL MATRIX CARD (960 x 220) — EN & 简体中文
# ==============================================================================
def build_status(lang="en"):
    # Silver-haired, round-sunglasses, glowing Six-Eyes ice-blue pixel portrait! (matches his GitHub avatar!)
    av = PixelCanvas(16, 16, scale=4)
    av_rows = [
        "...wwwwwwwwww...",
        "..wllwwwwwwllw..",
        ".wlwwwwwwwwwwlw.",
        ".wwlsssssssswww.",
        ".wwsbbbsbbbswww.",
        ".wwsbcbwbcbwsw..",
        "..wsbbbsbbbsww..",
        "...wsssssssw....",
        "....wsssssw.....",
        "...kddddddddk...",
        "..kddddddddddk..",
        "..kddddcdddddk..",
        "..kddddcdddddk..",
        "..kddddddddddk..",
        "...kkkkkkkkkk...",
        "................",
    ]
    av.sprite(0, 0, av_rows, {
        "w": "#E2ECFA", "l": "#A7C0E3", "s": "#EED4C4", "b": "#0C111C",
        "c": C["ice"], "k": "#090D16", "d": "#1A243B",
    })

    if lang == "zh":
        lh = f'<text x="28" y="34" font-family="{ZH_FONT}" font-size="14" font-weight="700" letter-spacing="1.5" fill="{C["ice_hi"]}">运行档案</text><text x="104" y="34" font-family="{MONO_FONT}" font-size="11.5" fill="{C["dim"]}">// OPERATOR.SYS</text>'
        rh = f'<text x="506" y="34" font-family="{ZH_FONT}" font-size="14" font-weight="700" letter-spacing="1.5" fill="{C["ice_hi"]}">能力矩阵</text><text x="582" y="34" font-family="{MONO_FONT}" font-size="11.5" fill="{C["dim"]}">// SKILL LOADOUT</text>'
        rows = [
            ("代号", "Fjz-123（冯敬钊）", C["silver"]),
            ("方向", "世界模型 · 人工智能系统", C["ice_hi"]),
            ("专注", "World Models / Agent Skills", C["silver"]),
            ("坐标", "中国 · 北京  ·  2023 加入", C["muted"]),
            ("状态", "探索世界模型与智能体工程", C["amber"]),
        ]
        skills = [
            ("世界模型 / PyTorch 深度学习", 10),
            ("人工智能系统 / GPU 算力训练", 9),
            ("Agent 技能 / Codex 工程", 9),
            ("程序化视觉 / Three.js 3D", 8),
            ("自动化工具链 / CLI", 9),
        ]
        active_lbl = "在线中"
        cur_x = 342
    else:
        lt_svg, _ = px_text_svg("OPERATOR.SYS // PROFILE", 28, 22, px_size=2, color=C["ice_hi"])
        rt_svg, _ = px_text_svg("SKILL MATRIX // LOADOUT", 506, 22, px_size=2, color=C["ice_hi"])
        lh, rh = lt_svg, rt_svg
        rows = [
            ("HANDLE", "Fjz-123 (Jingzhao Feng)", C["silver"]),
            ("ROLE", "World Models & AI Systems", C["ice_hi"]),
            ("FOCUS", "World Models / Agent Skills", C["silver"]),
            ("BASE", "Beijing, China · Since 2023", C["muted"]),
            ("QUEST", "Autonomous Lab & Systems", C["amber"]),
        ]
        skills = [
            ("WORLD MODELS / PYTORCH", 10),
            ("AI SYSTEMS / GPU TRAIN", 9),
            ("AGENT SKILLS / CODEX", 9),
            ("CREATIVE / THREE.JS", 8),
            ("AUTOMATION / CLI", 9),
        ]
        active_lbl = "ACTIVE"
        cur_x = 394

    info_svg = []
    for i, (k, v, vc) in enumerate(rows):
        ry = 72 + i * 26
        if lang == "zh":
            info_svg.append(f'<text x="128" y="{ry + 11}" font-family="{ZH_FONT}" font-size="12.5" font-weight="600" fill="{C["muted"]}">{escape(k)}</text>')
            info_svg.append(f'<text x="176" y="{ry + 11}" font-family="{ZH_FONT}" font-size="13" font-weight="600" fill="{vc}">{escape(v)}</text>')
        else:
            kt, _ = px_text_svg(k, 128, ry, px_size=2, color=C["muted"])
            info_svg.append(kt)
            info_svg.append(f'<text x="206" y="{ry + 11}" font-family="{MONO_FONT}" font-size="12.5" font-weight="600" fill="{vc}">{escape(v)}</text>')

    bars_svg = []
    # Harmonized Six-Eyes monochrome ice-blue gradient across segments!
    seg_cols = ["#1C4E73", "#20628F", "#2477AB", "#298CC7", "#30A2E2", "#38BDF8", "#50C8FA", "#6AD3FC", "#84DEFD", "#A6E8FF", "#C4F0FF", "#E0F7FF"]
    for idx, (lbl, filled) in enumerate(skills):
        by = 68 + idx * 28
        if lang == "zh":
            bars_svg.append(f'<text x="506" y="{by + 11}" font-family="{ZH_FONT}" font-size="12.5" font-weight="600" fill="{C["silver"]}">{escape(lbl)}</text>')
        else:
            lt, _ = px_text_svg(lbl, 506, by + 1, px_size=2, color=C["silver"])
            bars_svg.append(lt)
        bx0 = 766
        for s in range(12):
            sx = bx0 + s * 14
            if s < filled:
                col = seg_cols[s]
                cls = f"seg-p{((idx + s) % 4) + 1}"
                bars_svg.append(f'<rect class="{cls}" x="{sx}" y="{by}" width="10" height="12" fill="{col}"/>')
            else:
                bars_svg.append(f'<rect x="{sx}" y="{by}" width="10" height="12" fill="#162033"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220" width="960" height="220" shape-rendering="crispEdges">
  <defs>
    {scan_def()}
    <style>
      .blink {{ animation: bl 1.1s steps(1, end) infinite; }}
      @keyframes bl {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .seg-p1 {{ animation: sp 3.2s ease-in-out 0.0s infinite; }}
      .seg-p2 {{ animation: sp 3.2s ease-in-out 0.3s infinite; }}
      .seg-p3 {{ animation: sp 3.2s ease-in-out 0.6s infinite; }}
      .seg-p4 {{ animation: sp 3.2s ease-in-out 0.9s infinite; }}
      @keyframes sp {{ 0%, 100% {{ opacity: 0.85; }} 50% {{ opacity: 1; }} }}
    </style>
  </defs>

  {refined_frame_svg(960, 220)}
  <rect x="480" y="18" width="2" height="184" fill="{C['line']}"/>

  <rect x="28" y="46" width="428" height="2" fill="{C['line']}"/>
  {lh}

  <!-- Gojo-inspired Pixel Portrait Bezel -->
  <rect x="28" y="68" width="80" height="80" fill="#0B101C"/>
  <rect x="28" y="68" width="80" height="2" fill="{C['ice']}" opacity="0.6"/>
  <rect x="28" y="146" width="80" height="2" fill="{C['line']}"/>
  <rect x="28" y="68" width="2" height="80" fill="{C['line']}"/>
  <rect x="106" y="68" width="2" height="80" fill="{C['line']}"/>
  <g transform="translate(36, 76)">
    {av.to_svg_paths()}
  </g>
  <rect x="28" y="156" width="80" height="22" fill="#0E1E2B"/>
  <rect x="28" y="156" width="80" height="2" fill="{C['ice']}" opacity="0.5"/>
  <rect x="38" y="164" width="6" height="6" fill="{C['ice']}"/>
  <text x="50" y="171" font-family="{ZH_FONT if lang == 'zh' else MONO_FONT}" font-size="11" font-weight="700" fill="{C['ice_hi']}">{active_lbl}</text>

  {''.join(info_svg)}
  <rect class="blink" x="{cur_x}" y="174" width="7" height="12" fill="{C['ice']}"/>

  <rect x="506" y="46" width="426" height="2" fill="{C['line']}"/>
  {rh}
  {''.join(bars_svg)}

  <rect x="2" y="2" width="956" height="216" fill="url(#scan)"/>
</svg>"""
    out_dir = ZH_DIR if lang == "zh" else EN_DIR
    (out_dir / "status_card.svg").write_text(svg, encoding="utf-8")


# ==============================================================================
# 3. REFINED PROJECT CARTRIDGE CARDS (472 x 182) — EN & 简体中文
# ==============================================================================
def build_cards(lang="en"):
    slide_icon = [
        "................",
        "..bbbbbbbbbbbb..",
        ".bccccccccccccb.",
        ".bc..........cb.",
        ".bc.aa.ccccc.cb.",
        ".bc.aa.......cb.",
        ".bc.aa.iiiii.cb.",
        ".bc....iiiii.cb.",
        ".bc.cccccccc.cb.",
        ".bc..........cb.",
        ".bccccccccccccb.",
        "..bbbbbbbbbbbb..",
        "......b..b......",
        ".....b....b.....",
        "....bb....bb....",
        "................",
    ]
    chip_icon = [
        "....c..c..c.....",
        "....c..c..c.....",
        "..bbbbbbbbbbb...",
        ".bdddddddddddb..",
        ".bd.iiiiiii.db..",
        "cbd.i.....i.dbc.",
        ".bd.i.ccc.i.db..",
        "cbd.i.cwc.i.dbc.",
        ".bd.i.ccc.i.db..",
        "cbd.i.....i.dbc.",
        ".bd.iiiiiii.db..",
        ".bdddddddddddb..",
        "..bbbbbbbbbbb...",
        "....c..c..c.....",
        "....c..c..c.....",
        "................",
    ]

    specs = [
        {
            "file": "card_paper_ppt.svg",
            "accent": C["ice"],
            "icon": slide_icon,
            "pal": {"b": "#070B12", "c": C["ice"], "a": C["amber"], "i": C["ice_hi"]},
            "tag_en": "QUEST 01 // PYTHON // * 3 STARS",
            "tag_zh": "项目 01  //  Python  ·  ★ 3",
            "title_en": "PAPER-PPT-CN",
            "title_zh": "paper-ppt-cn 学术演说",
            "l1_en": "Academic PPT & Slide Script Codex Skill",
            "l2_en": "Template-driven · Paper parsing · Traceable citations",
            "l1_zh": "中文学术 PPT 与逐页讲稿自动生成 Skill",
            "l2_zh": "模板驱动 · 论文数据源解析 · 可追溯引用来源",
            "foot_en": "CODEX SKILL / PYTHON",
            "foot_zh": "Codex Skill · 学术效率",
            "cta_en": "OPEN >",
            "cta_zh": "查看仓库 →",
        },
        {
            "file": "card_ai_lab.svg",
            "accent": C["indigo"],
            "icon": chip_icon,
            "pal": {"b": "#070B12", "d": "#1A253D", "c": C["ice"], "i": C["indigo"], "w": "#FFFFFF"},
            "tag_en": "QUEST 02 // R&D // ACTIVE LAB",
            "tag_zh": "项目 02  //  实验研发  ·  持续更新",
            "title_en": "WORLD MODEL & AI LAB",
            "title_zh": "世界模型与智能体实验室",
            "l1_en": "World Models, AI Systems & Agent Workflows",
            "l2_en": "GPU training · Codex Skills · Procedural 3D",
            "l1_zh": "世界模型训练、人工智能系统与多智能体工程",
            "l2_zh": "GPU 实验编排 · Agent 技能 · 程序化视觉",
            "foot_en": "WORLD MODELS / AI / AGENTS",
            "foot_zh": "世界模型 · AI 系统 · Agent",
            "cta_en": "EXPLORE >",
            "cta_zh": "进入仓库 →",
        },
    ]

    out_dir = ZH_DIR if lang == "zh" else EN_DIR
    for sp in specs:
        ic = PixelCanvas(16, 16, scale=3)
        ic.sprite(0, 0, sp["icon"], sp["pal"])
        acc = sp["accent"]
        if lang == "zh":
            tag_el = f'<text x="24" y="30" font-family="{ZH_FONT}" font-size="12" font-weight="700" letter-spacing="1" fill="{acc}">{escape(sp["tag_zh"])}</text>'
            title_el = f'<text x="96" y="74" font-family="{ZH_FONT}" font-size="20" font-weight="800" fill="{C["silver"]}">{escape(sp["title_zh"])}</text>'
            l1, l2 = sp["l1_zh"], sp["l2_zh"]
            foot_el = f'<text x="24" y="164" font-family="{ZH_FONT}" font-size="12" fill="{C["muted"]}">{escape(sp["foot_zh"])}</text>'
            cta_el = f'<text x="448" y="164" text-anchor="end" font-family="{ZH_FONT}" font-size="12.5" font-weight="700" fill="{acc}">{escape(sp["cta_zh"])}</text>'
        else:
            tag_el, _ = px_text_svg(sp["tag_en"], 24, 20, px_size=2, color=acc)
            title_el, _ = px_text_svg(sp["title_en"], 96, 56, px_size=3, color=C["silver"], shadow="#16243D")
            l1, l2 = sp["l1_en"], sp["l2_en"]
            foot_el, _ = px_text_svg(sp["foot_en"], 24, 154, px_size=2, color=C["muted"])
            cw = measure_px_text(sp["cta_en"], px_size=2)
            cta_el, _ = px_text_svg(sp["cta_en"], 448 - cw, 154, px_size=2, color=acc)

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 472 182" width="472" height="182" shape-rendering="crispEdges">
  <defs>
    {scan_def()}
    <style>
      .pulse {{ animation: pu 3.4s ease-in-out infinite; }}
      @keyframes pu {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    </style>
  </defs>

  {refined_frame_svg(472, 182, accent=acc)}
  <rect class="pulse" x="24" y="4" width="76" height="3" fill="{acc}"/>

  {tag_el}
  <rect x="24" y="40" width="424" height="2" fill="{C['line']}"/>

  <rect x="24" y="54" width="58" height="58" fill="#0A0F1A"/>
  <rect x="24" y="54" width="58" height="2" fill="{acc}" opacity="0.65"/>
  <rect x="24" y="110" width="58" height="2" fill="{C['line']}"/>
  <g transform="translate(29, 59)">
    {ic.to_svg_paths()}
  </g>

  {title_el}
  <text x="96" y="98" font-family="{ZH_FONT}" font-size="13" fill="{C['silver']}" opacity="0.92">{escape(l1)}</text>
  <text x="96" y="120" font-family="{ZH_FONT}" font-size="12" fill="{C['muted']}">{escape(l2)}</text>

  <rect x="24" y="140" width="424" height="2" fill="{C['line']}"/>
  {foot_el}
  {cta_el}
  <rect x="2" y="2" width="468" height="178" fill="url(#scan)"/>
</svg>"""
        (out_dir / sp["file"]).write_text(svg, encoding="utf-8")


# ==============================================================================
# 4. REFINED STARLIGHT & WAVE FOOTER (960 x 88) — EN & 简体中文
# ==============================================================================
def build_footer(lang="en"):
    W, H, S = 240, 22, 4
    pc = PixelCanvas(W, H, scale=S)
    pc.rect(0, 0, W, H, C["gh_bg"])
    pc.dither_vband(0, 0, W, 12, C["gh_bg"], "#10192B")
    for x in range(W):
        hh = int(17 + 2 * math.sin(x * 0.05) + math.cos(x * 0.11))
        pc.rect(x, hh, 1, H - hh, "#0A0E17")

    # Small glowing pixel campfire on left
    pc.circle(38, 15, 5, "#1E1924")
    pc.rect(34, 17, 8, 2, C["wood_hi"])

    stars = []
    for i, (sx, sy) in enumerate([(28, 16), (68, 24), (108, 14), (208, 20), (764, 18), (824, 14), (876, 26), (924, 16)]):
        stars.append(f'<rect class="tw{(i % 2) + 1}" x="{sx}" y="{sy}" width="4" height="4" fill="{C["ice_hi"]}"/>')

    # Animated pixel equalizer / pulse bars on far right
    eq = []
    for i in range(6):
        ex = 856 + i * 10
        eq.append(f'<rect class="eq{(i % 3) + 1}" x="{ex}" y="44" width="6" height="18" fill="{C["ice"]}" opacity="0.75"/>')

    if lang == "zh":
        txt_block = f"""
        <text x="480" y="38" text-anchor="middle" font-family="{ZH_FONT}" font-size="14" font-weight="700" letter-spacing="2" fill="{C['silver']}">感谢来访 · 保持好奇，持续创造</text>
        <text x="480" y="60" text-anchor="middle" font-family="{MONO_FONT}" font-size="11.5" letter-spacing="1.2" fill="{C['ice']}">GITHUB.COM/FJZ-123  ·  点击顶部可体验全屏交互式像素主页</text>
"""
    else:
        s1 = "THANKS FOR STOPPING BY THE LAB"
        s2 = "GITHUB.COM/FJZ-123  //  STAY CURIOUS, KEEP BUILDING"
        w1, w2 = measure_px_text(s1, 2), measure_px_text(s2, 2)
        t1, _ = px_text_svg(s1, 480 - w1 // 2, 24, px_size=2, color=C["silver"])
        t2, _ = px_text_svg(s2, 480 - w2 // 2, 48, px_size=2, color=C["ice"])
        txt_block = t1 + "\n" + t2

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 88" width="960" height="88" shape-rendering="crispEdges">
  <defs>
    {scan_def()}
    <clipPath id="fc"><rect x="2" y="2" width="956" height="84"/></clipPath>
    <style>
      .tw1 {{ animation: tw 3s steps(2, end) infinite; }}
      .tw2 {{ animation: tw 4s steps(2, end) 1.2s infinite; }}
      @keyframes tw {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.15; }} }}
      .fl1 {{ animation: fl 0.75s steps(2, end) infinite; }}
      @keyframes fl {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
      .emb {{ animation: em 2.4s steps(4, end) infinite; }}
      @keyframes em {{ 0% {{ transform: translateY(0px); opacity: 1; }} 100% {{ transform: translateY(-24px); opacity: 0; }} }}
      .eq1 {{ animation: eq 1.4s steps(3, end) infinite; transform-origin: center bottom; }}
      .eq2 {{ animation: eq 1.8s steps(3, end) 0.3s infinite; transform-origin: center bottom; }}
      .eq3 {{ animation: eq 1.2s steps(3, end) 0.6s infinite; transform-origin: center bottom; }}
      @keyframes eq {{ 0%, 100% {{ transform: scaleY(0.35); }} 50% {{ transform: scaleY(1); }} }}
    </style>
  </defs>

  <g clip-path="url(#fc)">
    {pc.to_svg_paths()}
    {''.join(stars)}
    <g class="fl1">
      <rect x="142" y="54" width="16" height="12" fill="{C['amber_dim']}"/>
      <rect x="146" y="48" width="8" height="12" fill="{C['amber']}"/>
    </g>
    <rect class="emb" x="148" y="38" width="4" height="4" fill="{C['ice_hi']}"/>
    {''.join(eq)}
    {txt_block}
    <rect x="2" y="2" width="956" height="84" fill="url(#scan)"/>
  </g>
  {refined_frame_svg(960, 88, bg="none")}
</svg>"""
    out_dir = ZH_DIR if lang == "zh" else EN_DIR
    (out_dir / "footer_banner.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    build_nav_pills()
    for lang in ("en", "zh"):
        build_hero(lang)
        build_status(lang)
        build_cards(lang)
        build_footer(lang)
    print("All V2 EN + ZH pixel assets generated successfully!")
