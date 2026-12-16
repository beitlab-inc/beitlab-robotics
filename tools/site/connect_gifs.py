#!/usr/bin/env python3
"""Render the "how to connect" animations for the board pages (site/assets/img/boards/*.gif).

  duo-s-connect.gif    Robotics Board v0.11 lowered onto a Milk-V Duo S (docs/board/index.html)
  uno-q-connect.gif    UNO Q robot shield pressed onto an Arduino UNO Q (docs/board/uno-q-shield.html)
  jetson-connect.gif   Jetson shield beside an Orin Nano developer kit, ribbon and power cable
                       (docs/board/jetson-shield.html)

Pipeline, all under build/connect3d/ (not committed):
  1. kicad-cli exports each Beitlab board, with its parts, copper and mask, to GLB from the sibling
     Robotics_board project (only when the .kicad_pcb is newer than the GLB).
  2. connect3d/host_boards.py builds stand-ins for the Duo S, the UNO Q and the developer kit from
     KiCad library parts, in the Beitlab board's coordinates, and exports them to GLB.
  3. Blender (Cycles) renders each scene with connect3d/scenes.py, frame by frame.
  4. This script adds the title, the step captions and the labels, and writes the GIF.

Needs KiCad 10 (kicad-cli and its Python module), Blender 4.2 or newer (BLENDER=/path/to/blender)
and Pillow.  python3 tools/site/connect_gifs.py [duo_s uno_q jetson] [--compose-only]
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent / "connect3d"
BOARD_ROOT = Path(os.environ.get("BOARD_ROOT", ROOT.parent / "Robotics_board"))
WORK = ROOT / "build" / "connect3d"
OUT = ROOT / "site" / "assets" / "img" / "boards"
BLENDER = os.environ.get("BLENDER") or shutil.which("blender") or str(
    Path.home() / ".local/opt/blender-5.3.1-linux-x64/blender")

SIZE = (600, 420)
FRAME_MS = 90
TEXT = (233, 236, 243)
MUTED = (154, 163, 182)
BACKGROUND = (20, 24, 33)   # --surface in site.css
COLORS = {"accent": (242, 140, 38), "ok": (62, 207, 142), "muted": MUTED,
          "red": (226, 72, 72), "yellow": (235, 196, 40)}
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

SCENES = {
    "duo_s": {
        "gif": "duo-s-connect.gif", "board": "balance_carrier", "hold": 2600,
        "title": "Robotics Board v0.11  +  Milk-V Duo S",
        "steps": [
            ("Start with the Duo S", "Pins up, with the RJ45 and USB-A end under the board's notch."),
            ("Fit the standoffs", "Four M2.5 standoffs, 11 mm, in H5-H8."),
            ("Lower the board onto the headers", "J8/J9 sockets on the board's bottom take the Duo S's J3/J4 headers."),
            ("RJ45 and USB-A come up through the notch", "Two M3 screws in H1/H2 fix the stack to the chassis."),
        ],
    },
    "uno_q": {
        "gif": "uno-q-connect.gif", "board": "unoq_shield", "hold": 2600,
        "title": "UNO Q robot shield  +  Arduino UNO Q",
        "steps": [
            ("Power off the UNO Q", "Unplug USB-C and the battery before stacking."),
            ("Line up every header pin", "Four stacking headers, plus the 2x3 socket on the shield's bottom for JSPI."),
            ("Press the shield straight down", "It sits about 11 mm above the UNO Q."),
            ("Connected", "Battery on J1: the shield powers the UNO Q through its 5V pin."),
        ],
    },
    "jetson": {
        "gif": "jetson-connect.gif", "board": "jetson_shield", "hold": 2800,
        "title": "Jetson shield  +  Jetson Orin Nano developer kit",
        "steps": [
            ("Lay the shield beside the kit", "Nothing goes over the module's fan and heatsink."),
            ("Fit the 40-way ribbon cable", "Kit 40-pin header to J30, power off. Red wire on pin 1 at both ends."),
            ("Power cable: J32 to the DC jack", "XT30 to 5.5 x 2.5 mm barrel plug, centre positive. 12.1 V, 5 A."),
            ("Battery on J1", "The rocker on J26 now switches the robot and the Jetson."),
        ],
    },
}
HOSTS = ("duo_s", "uno_q", "jetson_kit")


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd[:6]), "..." if len(cmd) > 6 else "")
    subprocess.run([str(c) for c in cmd], check=True, **kw)


def export_glb(pcb: Path, glb: Path, beitlab: bool):
    if glb.exists() and glb.stat().st_mtime > pcb.stat().st_mtime:
        return
    extra = ["--include-tracks", "--include-zones", "--include-silkscreen"] if beitlab else []
    run(["kicad-cli", "pcb", "export", "glb", "-f", "--subst-models", "--include-pads", "--include-soldermask",
         *extra, "-o", glb, pcb], stdout=subprocess.DEVNULL)


def prepare(scenes):
    WORK.mkdir(parents=True, exist_ok=True)
    for name in scenes:
        board = SCENES[name]["board"]
        export_glb(BOARD_ROOT / "hardware/kicad" / board / f"{board}.kicad_pcb", WORK / f"{board}.glb", True)
    run([sys.executable, TOOLS / "host_boards.py", WORK])
    for host in HOSTS:
        export_glb(WORK / f"{host}.kicad_pcb", WORK / f"{host}.glb", False)


def render(name):
    frames = WORK / "frames" / name
    if frames.exists():
        shutil.rmtree(frames)
    run([BLENDER, "-b", "--factory-startup", "--python", TOOLS / "scenes.py", "--", name, WORK, frames],
        stdout=subprocess.DEVNULL)


# ---------------------------------------------------------------------------------------------
# captions, labels and the GIF
# ---------------------------------------------------------------------------------------------

def font(size, bold=False):
    try:
        return ImageFont.truetype(str(FONT_DIR / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)
    except OSError:
        return ImageFont.load_default(size)


def label(d, at, text, color, dx, dy):
    x, y = at
    tx, ty = x + dx, y + dy
    d.line([(x, y), (tx, ty)], fill=color + (255,), width=2)
    d.ellipse((x - 3.5, y - 3.5, x + 3.5, y + 3.5), fill=color + (255,), outline=(10, 12, 17, 255))
    f = font(13, True)
    anchor = "ls" if dx >= 0 else "rs"
    pos = (tx + (4 if dx >= 0 else -4), ty - 3)
    bb = d.textbbox(pos, text, font=f, anchor=anchor)
    d.rounded_rectangle((bb[0] - 5, bb[1] - 4, bb[2] + 5, bb[3] + 4), 5, fill=(10, 12, 17, 225))
    d.text(pos, text, fill=TEXT, font=f, anchor=anchor)


def chrome(im, spec, step, done):
    d = ImageDraw.Draw(im, "RGBA")
    w, h = im.size
    d.rectangle((0, 0, w, 40), fill=(10, 12, 17, 150))
    d.text((16, 20), spec["title"], fill=TEXT, font=font(15, True), anchor="lm")
    d.rectangle((0, h - 60, w, h), fill=(12, 14, 19, 235))
    y = h - 40
    steps = spec["steps"]
    for i in range(len(steps)):
        cx = 26 + i * 22
        col = COLORS["ok"] if (done or i < step) else (COLORS["accent"] if i == step else (60, 66, 82))
        d.ellipse((cx - 8, y - 8, cx + 8, y + 8), fill=col + (255,))
        d.text((cx, y), str(i + 1), fill=(10, 12, 17), font=font(11, True), anchor="mm")
    x = 26 + len(steps) * 22
    head, line = steps[step]
    d.text((x, y), head, fill=COLORS["ok"] if done else TEXT, font=font(14, True), anchor="lm")
    d.text((x, y + 20), line, fill=MUTED, font=font(11), anchor="lm")
    return d


def compose(name):
    spec = SCENES[name]
    frames_dir = WORK / "frames" / name
    meta = json.loads((frames_dir / "frames.json").read_text())["frames"]
    out = []
    prev = None
    for m in meta:
        shot = Image.open(frames_dir / f"{m['frame']:03d}.png").convert("RGBA")
        im = Image.new("RGBA", shot.size, BACKGROUND + (255,))
        im.alpha_composite(shot)   # boards and their shadows on the site's surface colour
        im = im.convert("RGB")
        sx = SIZE[0] / im.width
        im = im.resize(SIZE, Image.LANCZOS)
        if prev is not None:
            # keep last frame's pixels where the render only differs by noise: GIF stores less
            diff = ImageChops.difference(im, prev).convert("L").point(lambda v: 255 if v > 4 else 0)
            im = Image.composite(im, prev, diff)
        prev = im.copy()
        frame = im.convert("RGBA")
        d = chrome(frame, spec, m["step"], m["done"])
        for lb in m["labels"]:
            label(d, (lb["at"][0] * sx, lb["at"][1] * sx), lb["text"], COLORS[lb["color"]], lb["dx"], lb["dy"])
        out.append(frame.convert("RGB"))
    keys = out[::6] + [out[-1]]
    sheet = Image.new("RGB", (SIZE[0], SIZE[1] * len(keys)))
    for i, k in enumerate(keys):
        sheet.paste(k, (0, i * SIZE[1]))
    pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in out]
    durations = [FRAME_MS] * len(q)
    durations[-1] += spec["hold"]
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / spec["gif"]
    q[0].save(path, save_all=True, append_images=q[1:], duration=durations, loop=0, optimize=True, disposal=1)
    print(f"{path.relative_to(ROOT)}: {len(q)} frames, {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or list(SCENES)
    if "--compose-only" not in sys.argv:
        prepare(names)
        for n in names:
            render(n)
    for n in names:
        compose(n)
