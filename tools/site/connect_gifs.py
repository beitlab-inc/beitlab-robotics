#!/usr/bin/env python3
"""Draw the "how to connect" animations for the board pages (site/assets/img/boards/*.gif).

Each animation shows one Beitlab board being connected to the computer that runs it:

  duo-s-connect.gif    Robotics Board v0.11 lowered onto a Milk-V Duo S (docs/board/index.html)
  uno-q-connect.gif    UNO Q robot shield pressed onto an Arduino UNO Q (docs/board/uno-q-shield.html)
  jetson-connect.gif   Jetson shield beside an Orin Nano developer kit, ribbon and power cable
                       (docs/board/jetson-shield.html)

The Beitlab boards are their real KiCad renders (hardware/kicad/<board>/pcb_top.png), read from the
sibling Robotics_board project or from the copy in site/product/. The host computers are simple
drawings: their outline and the parts that matter for the connection, not to scale in detail.

Run after a board render changes:  python3 tools/site/connect_gifs.py   (needs Pillow)
"""

from __future__ import annotations

import math
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
BOARD_ROOT = Path(os.environ.get("BOARD_ROOT", ROOT.parent / "Robotics_board"))
OUT = ROOT / "site" / "assets" / "img" / "boards"

BG = (20, 24, 33)          # --surface
TABLE = (26, 31, 42)
TEXT = (233, 236, 243)     # --text
MUTED = (154, 163, 182)    # --muted
ACCENT = (242, 140, 38)    # --accent
OK = (62, 207, 142)        # --ok
GOLD = (214, 178, 92)
FRAME_MS = 90
SIZE = (600, 420)
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default(size)


def render(board: str) -> Image.Image:
    rel = Path("hardware/kicad") / board / "pcb_top.png"
    for base in (BOARD_ROOT, ROOT / "site" / "product"):
        if (base / rel).exists():
            im = Image.open(base / rel).convert("RGBA")
            return im.crop(im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox())
    raise SystemExit(f"missing {rel}: check out Robotics_board or copy it to site/product/")


def ease(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ease_out(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def phase(f: int, start: int, end: int) -> float:
    return min(1.0, max(0.0, (f - start) / max(1, end - start)))


def shade(c, k: float):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3]) + tuple(c[3:])


class View:
    """Oblique view of a table: x right, y towards the viewer, z up, all in mm."""

    def __init__(self, size, points, kx=-0.34, ky=0.58, kz=0.86, top=46, bottom=72, side=18):
        """Scale and place the view so that every (x, y, z) in points fits between title and caption."""
        self.size, self.kx, self.ky, self.kz = size, kx, ky, kz
        us = [x + kx * y for x, y, z in points]
        vs = [ky * y - kz * z for x, y, z in points]
        w, h = size[0] - 2 * side, size[1] - top - bottom
        self.s = min(w / (max(us) - min(us)), h / (max(vs) - min(vs)))
        self.ox = side + (w - self.s * (max(us) - min(us))) / 2 - self.s * min(us)
        self.oy = top + (h - self.s * (max(vs) - min(vs))) / 2 - self.s * min(vs)

    def p(self, x, y, z=0.0):
        return (self.ox + self.s * (x + self.kx * y), self.oy + self.s * (self.ky * y - self.kz * z))

    def texture(self, tex: Image.Image, x0, y0, z, w_mm):
        """Map a top-view image (w_mm wide) onto the plane at height z, top-left corner at x0, y0."""
        ppm = tex.width / w_mm
        target = max(1.0, self.s * 1.25)
        if ppm > target * 1.4:
            tex = tex.resize((round(w_mm * target), round(tex.height * target / ppm)), Image.LANCZOS)
            ppm = target
        a, b, e = self.s / ppm, self.s * self.kx / ppm, self.s * self.ky / ppm
        c = self.ox + self.s * x0 + self.s * self.kx * y0
        f = self.oy + self.s * self.ky * y0 - self.s * self.kz * z
        data = (1 / a, -b / (a * e), -c / a + b * f / (a * e), 0, 1 / e, -f / e)
        return tex.transform(self.size, Image.AFFINE, data, resample=Image.BICUBIC)


class Scene:
    def __init__(self, view: View, title: str):
        self.v = view
        self.title = title
        self.im = None
        self.d = None

    def new(self):
        self.im = Image.new("RGBA", self.v.size, BG + (255,))
        self.d = ImageDraw.Draw(self.im, "RGBA")
        w, h = self.v.size
        self.d.rectangle((0, h - 60, w, h), fill=(15, 18, 24, 255))

    def poly(self, pts, fill, outline=None, width=1):
        self.d.polygon([self.v.p(*q) for q in pts], fill=fill, outline=outline, width=width)

    def box(self, x0, y0, x1, y1, z0, z1, color, outline=None):
        """A solid block; the top, front (y1) and right (x1) faces are the visible ones."""
        self.poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], shade(color, 0.62))
        self.poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], shade(color, 0.78))
        self.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], color, outline)

    def slab(self, x0, y0, w, h, z, tex, edge, alpha=1.0):
        """A board: its render on top, 1.6 mm of edge below."""
        t = 1.6
        self.poly([(x0, y0 + h, z - t), (x0 + w, y0 + h, z - t), (x0 + w, y0 + h, z), (x0, y0 + h, z)], shade(edge, 0.7))
        self.poly([(x0 + w, y0, z - t), (x0 + w, y0 + h, z - t), (x0 + w, y0 + h, z), (x0 + w, y0, z)], shade(edge, 0.85))
        layer = self.v.texture(tex, x0, y0, z, w)
        if alpha < 1.0:
            layer.putalpha(layer.getchannel("A").point(lambda a: int(a * alpha)))
        self.im.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def shadow(self, x0, y0, w, h, strength):
        if strength <= 0:
            return
        layer = Image.new("RGBA", self.v.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).polygon(
            [self.v.p(x0, y0), self.v.p(x0 + w, y0), self.v.p(x0 + w, y0 + h), self.v.p(x0, y0 + h)],
            fill=(0, 0, 0, int(120 * strength)))
        self.im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(6 + 8 * (1 - strength))))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def text(self, xy, s, fill=TEXT, size=15, bold=False, anchor="la"):
        self.d.text(xy, s, fill=fill, font=font(size, bold), anchor=anchor)

    def label(self, at, s, dx=24, dy=-26, color=ACCENT):
        """A callout: a dot on the part, a leader and the text."""
        x, y = at
        tx, ty = x + dx, y + dy
        self.d.line([(x, y), (tx, ty)], fill=color + (255,), width=2)
        self.d.ellipse((x - 3.5, y - 3.5, x + 3.5, y + 3.5), fill=color + (255,))
        f = font(13, True)
        anchor = "ls" if dx >= 0 else "rs"
        bb = self.d.textbbox((tx + (4 if dx >= 0 else -4), ty - 3), s, font=f, anchor=anchor)
        self.d.rounded_rectangle((bb[0] - 5, bb[1] - 4, bb[2] + 5, bb[3] + 4), 5, fill=(10, 12, 17, 225))
        self.d.text((tx + (4 if dx >= 0 else -4), ty - 3), s, fill=TEXT, font=f, anchor=anchor)

    def chrome(self, steps, current, done=False):
        w, h = self.v.size
        self.text((18, 16), self.title, size=15, bold=True)
        y = h - 42
        n = len(steps)
        num, line = steps[current]
        for i in range(n):
            cx = 30 + i * 22
            col = OK if (done or i < current) else (ACCENT if i == current else (60, 66, 82))
            self.d.ellipse((cx - 8, y - 8, cx + 8, y + 8), fill=col + (255,))
            self.text((cx, y), str(i + 1), fill=(10, 12, 17), size=11, bold=True, anchor="mm")
        x = 30 + n * 22
        self.text((x, y), line, fill=OK if done else TEXT, size=14, bold=True, anchor="lm")
        self.text((x, y + 20), num, fill=MUTED, size=11, anchor="lm")


def gif(frames, durations, path: Path):
    """One palette for the whole animation, so colours do not flicker between frames."""
    keys = frames[::8] + [frames[-1]]
    sheet = Image.new("RGB", (keys[0].width, keys[0].height * len(keys)))
    for i, k in enumerate(keys):
        sheet.paste(k.convert("RGB"), (0, i * k.height))
    pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    out = [f.convert("RGB").quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    path.parent.mkdir(parents=True, exist_ok=True)
    out[0].save(path, save_all=True, append_images=out[1:], duration=durations, loop=0, optimize=True, disposal=1)
    print(f"{path.relative_to(ROOT)}: {len(frames)} frames, {path.stat().st_size / 1024:.0f} KB")


def pcb(w_mm, h_mm, ppm, color, seed, parts=60):
    """A plain host board drawn from above: solder mask, a few passives, mounting holes."""
    im = Image.new("RGBA", (round(w_mm * ppm), round(h_mm * ppm)), color + (255,))
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    for _ in range(parts):
        x, y = rnd.uniform(3, w_mm - 5), rnd.uniform(3, h_mm - 5)
        if rnd.random() < 0.5:
            d.rectangle((x * ppm, y * ppm, (x + 1.0) * ppm, (y + 0.5) * ppm), fill=(150, 120, 90))
        else:
            d.rectangle((x * ppm, y * ppm, (x + 0.5) * ppm, (y + 1.0) * ppm), fill=(60, 60, 64))
    d.rectangle((0, 0, im.width - 1, im.height - 1), outline=shade(color, 1.5), width=max(1, int(ppm * 0.3)))
    return im, d


def hole(d, x, y, ppm, r=1.6, ring=(200, 170, 90)):
    d.ellipse(((x - r - 0.8) * ppm, (y - r - 0.8) * ppm, (x + r + 0.8) * ppm, (y + r + 0.8) * ppm), fill=ring)
    d.ellipse(((x - r) * ppm, (y - r) * ppm, (x + r) * ppm, (y + r) * ppm), fill=(14, 16, 20))


def chip(d, x0, y0, x1, y1, ppm, color=(28, 30, 34)):
    d.rectangle((x0 * ppm, y0 * ppm, x1 * ppm, y1 * ppm), fill=color, outline=(70, 74, 82))


def hold(frames, durations, n_ms):
    durations[-1] += n_ms


# --------------------------------------------------------------------------------------------
# 1. Robotics Board v0.11 on the Milk-V Duo S
# --------------------------------------------------------------------------------------------

def duo_s():
    carrier = render("balance_carrier")          # 100 x 66 mm, origin = board top-left
    view = View(SIZE, [(0, 0, 34), (100, 0, 34), (0, 66, 0), (100, 66, 0), (108, 66, 0), (108, 0, 34)])
    sc = Scene(view, "Robotics Board v0.11  +  Milk-V Duo S")

    # The Duo S in carrier coordinates: its J3/J4 header columns sit under J8/J9.
    DX, DY, DW, DH = 0.6, 3.6, 45.4, 43.0
    ppm = 12
    duo, d = pcb(DW, DH, ppm, (24, 46, 86), 3)
    chip(d, 15, 25, 27, 37, ppm)                 # SoC
    chip(d, 29, 27, 35, 33, ppm, (40, 40, 46))
    for hx, hy in [(3.4, 2.4), (41.5, 2.4), (3.4, 40.4), (41.5, 40.4)]:
        hole(d, hx, hy, ppm, 1.2)
    cols = [2.7 - DX, 5.3 - DX, 40.8 - DX, 43.3 - DX]
    rows = [9.7 - DY + i * 2.54 for i in range(13)]
    for cx in (cols[0], cols[2]):
        d.rectangle(((cx - 1.3) * ppm, (rows[0] - 1.3) * ppm, (cx + 3.8) * ppm, (rows[-1] + 1.3) * ppm), fill=(18, 18, 20))

    standoffs = [(4.0, 6.0), (42.1, 6.0), (4.0, 44.0), (42.1, 44.0)]
    pins = [(DX + cx, DY + ry) for cx in cols for ry in rows]
    notch_parts = [  # (x0, y0, x1, y1, height, colour): they rise through the carrier's notch
        (9.2, DY, 25.2, 20.0, 13.5, (176, 180, 188)),
        (27.2, DY, 36.6, 17.5, 7.0, (150, 156, 166)),
    ]
    steps = [
        ("Pins up, with the RJ45 and USB-A end under the board's notch.", "Start with the Duo S"),
        ("Four M2.5 standoffs, 11 mm, in H5-H8.", "Fit the standoffs"),
        ("J8/J9 sockets on the board's bottom take the Duo S's J3/J4 headers.", "Lower the board onto the headers"),
        ("Two M3 screws in H1/H2 fix the stack to the chassis.", "RJ45 and USB-A come up through the notch"),
    ]

    frames, durations = [], []
    F = 60
    Z_TOP = 34.0
    for f in range(F):
        sc.new()
        appear = ease(phase(f, 0, 7))
        grow = ease_out(phase(f, 9, 16))
        carrier_alpha = ease(phase(f, 17, 21))
        drop = ease_out(phase(f, 21, 42))
        z_carrier = 11.0 + (Z_TOP - 11.0) * (1 - drop)
        step = 0 if f < 9 else 1 if f < 18 else 2 if f < 44 else 3

        y_shift = (1 - appear) * -20
        sc.shadow(DX, DY + y_shift, DW, DH, 0.6 * appear)
        sc.slab(DX, DY + y_shift, DW, DH, 1.6, duo, (30, 56, 100), alpha=appear)
        if appear > 0.6:
            hot = step == 2 and (f // 3) % 2 == 0
            for x, y in pins:
                sc.box(x - 0.32, y - 0.32, x + 0.32, y + 0.32, 1.6, 10.0, ACCENT if hot else GOLD)
            for x0, y0, x1, y1, ht, col in notch_parts:
                if z_carrier > ht + 2:
                    sc.box(x0, y0, x1, y1, 1.6, 1.6 + ht, col)
        if grow > 0:
            for x, y in standoffs:
                sc.box(x - 1.4, y - 1.4, x + 1.4, y + 1.4, 1.6, 1.6 + 9.4 * grow, (200, 200, 206))
        if carrier_alpha > 0:
            sc.shadow(0, 0, 100, 66, 0.35 * drop * carrier_alpha)
            sc.slab(0, 0, 100, 66, z_carrier, carrier, (30, 60, 40), alpha=carrier_alpha)
            for x0, y0, x1, y1, ht, col in notch_parts:
                if z_carrier <= ht + 2:  # the part of the jack above the board, seen through the notch
                    sc.box(x0, y0, x1, y1, z_carrier, 1.6 + ht, col)
        if step == 2 and 0.1 < drop < 1:
            sc.label(view.p(4.0, 25, z_carrier), "J9", -26, -18)
            sc.label(view.p(42.1, 25, z_carrier), "J8", 26, -20)
        if step == 3:
            sc.label(view.p(17, 10, 15), "RJ45", -26, -24)
            sc.label(view.p(31.9, 9, 8.6), "USB-A", 30, -26)
            sc.label(view.p(97, 4.5, 11), "H1", 22, -12, MUTED)
            sc.label(view.p(97, 58, 11), "H2", 22, 12, MUTED)
        sc.chrome(steps, step, done=f >= 52)
        frames.append(sc.im.copy())
        durations.append(FRAME_MS)
    hold(frames, durations, 2600)
    gif(frames, durations, OUT / "duo-s-connect.gif")


# --------------------------------------------------------------------------------------------
# 2. UNO Q robot shield on the Arduino UNO Q
# --------------------------------------------------------------------------------------------

UNO_HEADERS = [  # female headers on the UNO Q, the shield's stacking headers drop into them
    (17.5, 1.2, 43.0, 4.0), (44.4, 1.2, 64.7, 4.0),
    (26.7, 49.5, 47.0, 52.1), (49.5, 49.5, 64.7, 52.1),
]
JSPI = (63.0, 22.0, 67.0, 28.6)


def uno_q():
    shield = render("unoq_shield")               # 68.58 x 53.34 mm
    W, H = 68.58, 53.34
    view = View(SIZE, [(-2, 0, 36), (W, 0, 36), (-2, H, 0), (W + 4, H, 0), (W + 4, 0, 36)])
    sc = Scene(view, "UNO Q robot shield  +  Arduino UNO Q")

    ppm = 12
    uno, d = pcb(W, H, ppm, (22, 60, 66), 7, parts=50)
    chip(d, 22, 14, 34, 26, ppm)                 # QRB2210
    chip(d, 36, 15, 44, 23, ppm, (40, 40, 46))   # memory
    chip(d, 47, 30, 55, 38, ppm)                 # STM32U585
    for i in range(13):                          # LED matrix
        for j in range(8):
            x, y = 18 + i * 1.6, 31 + j * 1.6
            d.rectangle((x * ppm, y * ppm, (x + 0.7) * ppm, (y + 0.7) * ppm), fill=(210, 220, 230))
    for hx, hy in [(14.0, 2.5), (15.3, 50.8), (66.1, 7.6), (66.1, 35.5)]:
        hole(d, hx, hy, ppm, 1.6)

    steps = [
        ("Unplug USB-C and the battery before stacking.", "Power off the UNO Q"),
        ("Four stacking headers, plus the 2x3 socket on the shield's bottom for JSPI.", "Line up every header pin"),
        ("It sits about 11 mm above the UNO Q.", "Press the shield straight down"),
        ("Battery on J1: the shield powers the UNO Q through its 5V pin.", "Connected"),
    ]
    frames, durations = [], []
    F = 58
    for f in range(F):
        sc.new()
        appear = ease(phase(f, 0, 7))
        shield_alpha = ease(phase(f, 9, 15))
        drop = ease_out(phase(f, 20, 42))
        z = 11.0 + (36.0 - 11.0) * (1 - drop)
        step = 0 if f < 9 else 1 if f < 20 else 2 if f < 44 else 3

        sc.shadow(0, 0, W, H, 0.6 * appear)
        sc.slab(0, 0, W, H, 1.6, uno, (26, 70, 78), alpha=appear)
        if appear > 0.6:
            sc.box(-1.2, 6.0, 6.2, 15.0, 1.6, 4.8, (176, 180, 188))   # USB-C
            hot = step in (1, 2) and (f // 3) % 2 == 0
            for x0, y0, x1, y1 in UNO_HEADERS + [JSPI]:
                sc.box(x0, y0, x1, y1, 1.6, 10.1, (22, 22, 26), ACCENT + (255,) if hot else None)
        if shield_alpha > 0:
            sc.shadow(0, 0, W, H, 0.35 * drop * shield_alpha)
            if z > 12:  # the stacking headers' long pins under the front of the shield
                for x0, y0, x1, y1 in UNO_HEADERS[2:]:
                    n = int((x1 - x0) / 2.54) + 1
                    for i in range(n):
                        x = x0 + 1.27 + i * 2.54
                        if x < x1:
                            sc.box(x - 0.3, 50.5, x + 0.3, 51.1, z - 1.6 - 8.5, z - 1.6, GOLD)
            sc.slab(0, 0, W, H, z, shield, (30, 60, 40), alpha=shield_alpha)
        if step == 3:
            sc.label(view.p(3.5, 3.4, 12), "J1 battery", 24, -22)
            sc.label(view.p(38.1, 50.8, 12), "5V pin", 26, 18, OK)
        sc.chrome(steps, step, done=f >= 50)
        frames.append(sc.im.copy())
        durations.append(FRAME_MS)
    hold(frames, durations, 2600)
    gif(frames, durations, OUT / "uno-q-connect.gif")


# --------------------------------------------------------------------------------------------
# 3. Jetson shield beside a Jetson Orin Nano developer kit
# --------------------------------------------------------------------------------------------

def bezier(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * e for a, b, c, e in zip(p0, p1, p2, p3))


def catmull(points, n=60):
    out = []
    pts = [points[0]] + points + [points[-1]]
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - e) * t * t
                                    + (-a + 3 * b - 3 * c + e) * t ** 3) for a, b, c, e in zip(p0, p1, p2, p3)))
    out.append(points[-1])
    return out


def jetson():
    shield = render("jetson_shield")             # 68.58 x 89.34 mm
    SX, SY, SW, SH = 118.0, -4.0, 68.58, 89.34   # shield on the table, right of the kit
    KX, KY, KW, KH = 0.0, 8.0, 100.0, 79.0       # developer kit carrier board
    hdr = (KX + 50.0, KY + 3.5, 9.0)                 # kit header centre (top of pins)
    j30 = (SX + 34.4, SY + 5.5, 9.5)                 # J30 centre on the shield
    jack = (KX + 8.5, KY + KH + 4.0, 5.5)            # plug end in front of the DC jack
    j32 = (SX + 31.4, SY + 13.7, 8.0)
    arch = [bezier(hdr, (hdr[0] + 6, hdr[1] - 22, 28), (j30[0] - 30, j30[1] - 24, 30), j30, k / 40) for k in range(41)]
    fit = [(KX - 2, KY + KH + 10, 0), (SX + SW + 4, SY, 0), (SX + SW + 4, SY + SH, 0), (KX, KY, 20)]
    fit += [(x + dx, y, z) for x, y, z in arch for dx in (-25.4, 25.4)]
    view = View(SIZE, fit, kx=-0.3, ky=0.72, kz=0.62)
    sc = Scene(view, "Jetson shield  +  Jetson Orin Nano developer kit")

    ppm = 10
    kit, d = pcb(KW, KH, ppm, (22, 26, 30), 11, parts=70)
    for hx, hy in [(4, 4), (96, 4), (4, 75), (96, 75)]:
        hole(d, hx, hy, ppm, 1.4)
    # 40-pin header along the back edge, pin 1 marked
    HX0, HY0 = 24.0, 2.2
    for i in range(20):
        for j in range(2):
            x, y = HX0 + i * 2.54, HY0 + j * 2.54
            d.rectangle(((x - 0.4) * ppm, (y - 0.4) * ppm, (x + 0.4) * ppm, (y + 0.4) * ppm), fill=GOLD)

    io = [  # front-edge connectors: (x0, x1, height, colour)
        (4, 13, 11, (66, 68, 76)),       # DC jack
        (16, 33, 6, (170, 175, 184)),    # DisplayPort
        (36, 51, 15, (170, 175, 184)),   # USB-A pair
        (53, 68, 15, (170, 175, 184)),   # USB-A pair
        (71, 87, 13.5, (176, 180, 188)), # RJ45
        (90, 98, 3.5, (170, 175, 184)),  # USB-C
    ]
    power_path = catmull([j32, (SX + 31, SY + 24, 16), (SX - 8, SY + 40, 3), (KX + 108, KY + 92, 0.6),
                          (KX + 60, KY + 98, 0.6), (KX + 20, KY + 95, 0.6), jack], 24)

    steps = [
        ("Nothing goes over the module's fan and heatsink.", "Stand the shield beside the kit"),
        ("Kit 40-pin header to J30. Red wire on pin 1 at both ends.", "Fit the 40-way ribbon cable"),
        ("XT30 to 5.5 x 2.5 mm barrel plug, centre positive. 12.1 V, 5 A.", "Power cable: J32 to the DC jack"),
        ("The rocker on J26 now switches the robot and the Jetson.", "Battery on J1"),
    ]
    frames, durations = [], []
    F = 74
    for f in range(F):
        sc.new()
        a_kit = ease(phase(f, 0, 7))
        slide = ease_out(phase(f, 3, 15))
        ribbon = ease(phase(f, 20, 38))
        power = ease(phase(f, 42, 58))
        step = 0 if f < 19 else 1 if f < 41 else 2 if f < 61 else 3
        sx = SX + (1 - slide) * 60

        sc.shadow(KX, KY, KW, KH, 0.6 * a_kit)
        sc.slab(KX, KY, KW, KH, 1.6, kit, (30, 34, 40), alpha=a_kit)
        sc.shadow(sx, SY, SW, SH, 0.6 * slide)
        sc.slab(sx, SY, SW, SH, 1.6, shield, (30, 60, 40), alpha=slide)
        if a_kit > 0.6:
            for i in range(20):  # header pins, behind the heatsink
                for j in range(2):
                    x, y = KX + HX0 + i * 2.54, KY + HY0 + j * 2.54
                    hot = step == 1 and ribbon < 0.25 and (f // 3) % 2 == 0
                    sc.box(x - 0.32, y - 0.32, x + 0.32, y + 0.32, 1.6, 9.0, ACCENT if hot else GOLD)
            # module heatsink and fan
            sc.box(KX + 18, KY + 16, KX + 82, KY + 60, 1.6, 18, (46, 50, 58))
            cx, cy = view.p(KX + 50, KY + 38, 18)
            rx, ry = 20 * view.s, 20 * view.s * view.ky
            sc.d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(24, 26, 30, 255), outline=(90, 96, 108, 255), width=2)
            ang = f * 0.5
            for k in range(7):
                t = ang + k * 2 * math.pi / 7
                sc.d.line([(cx, cy), (cx + rx * 0.85 * math.cos(t), cy + ry * 0.85 * math.sin(t))], fill=(70, 76, 88, 255), width=3)
            for x0, x1, ht, col in io:
                sc.box(KX + x0, KY + KH - 9, KX + x1, KY + KH + 1.5, 1.6, 1.6 + ht, col)
        if step == 0 and slide > 0.9:
            cx, cy = view.p(KX + 50, KY + 38, 18)
            for k in range(3):
                yy = cy - 22 - k * 9 - (f % 8)
                sc.d.line([(cx - 30 + k * 4, yy), (cx + 30 - k * 4, yy)], fill=(120, 170, 255, 110), width=2)
            sc.label((cx + 6, cy - 46), "keep clear: fan", 40, -10, MUTED)

        if ribbon > 0:
            # a flat grey ribbon arching from the kit header back and over to J30
            n = len(arch) - 1
            m = max(1, int(n * ribbon))
            pts = arch[:m + 1]
            half = 25.4
            for k in range(m):
                (x0, y0, z0), (x1, y1, z1) = pts[k], pts[k + 1]
                quad = [(x0 - half, y0, z0), (x0 + half, y0, z0), (x1 + half, y1, z1), (x1 - half, y1, z1)]
                lit = 0.78 + 0.22 * (k / n)
                sc.poly(quad, shade((196, 198, 204), lit) + (255,))
                red = [(x0 - half, y0, z0), (x0 - half + 2.2, y0, z0), (x1 - half + 2.2, y1, z1), (x1 - half, y1, z1)]
                sc.poly(red, (205, 60, 60, 255))
            sc.box(hdr[0] - 27, hdr[1] - 3.5, hdr[0] + 27, hdr[1] + 3.5, 9.0, 13.0, (30, 30, 34))
            if ribbon >= 1:
                sc.box(j30[0] - 27, j30[1] - 3.5, j30[0] + 27, j30[1] + 3.5, 9.5, 13.5, (30, 30, 34))
        if power > 0:
            m = max(2, int(len(power_path) * power))
            pts = [view.p(*q) for q in power_path[:m]]
            sc.d.line(pts, fill=(12, 12, 14, 255), width=7, joint="curve")
            sc.d.line(pts, fill=(70, 70, 78, 255), width=3, joint="curve")
            sc.box(j32[0] - 4.5, j32[1] - 2.6, j32[0] + 4.5, j32[1] + 2.6, 1.6, 9.0, (235, 196, 40))
            if power >= 1:
                sc.box(jack[0] - 2.6, jack[1] - 1, jack[0] + 2.6, jack[1] + 7, 3.0, 8.0, (20, 20, 22))
        if step == 1 and ribbon > 0.95:
            sc.label(view.p(j30[0] - 25, j30[1], 13.5), "J30", 26, -20)
            sc.label(view.p(hdr[0] - 25, hdr[1], 13), "pin 1", -22, -22, (205, 60, 60))
        if step >= 2 and power > 0.98:
            sc.label(view.p(*j32), "J32  12.1 V", 34, -18, (235, 196, 40))
            sc.label(view.p(jack[0], jack[1] + 3, 8), "DC jack", 18, 22)
        if step == 3:
            sc.label(view.p(sx + 6, SY + 39.5, 6), "J1 battery", 28, 24, OK)
            sc.label(view.p(sx + 5, SY + 86, 4), "J26 rocker", -30, 16, OK)
        sc.chrome(steps, step, done=f >= 67)
        frames.append(sc.im.copy())
        durations.append(FRAME_MS)
    hold(frames, durations, 2800)
    gif(frames, durations, OUT / "jetson-connect.gif")


if __name__ == "__main__":
    duo_s()
    uno_q()
    jetson()
