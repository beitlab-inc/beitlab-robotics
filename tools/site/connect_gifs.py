#!/usr/bin/env python3
"""Render the "how to connect" animations for the board pages (site/assets/img/boards/*.gif).

  duo-s-connect.gif    Robotics Board v0.12 lowered onto a Milk-V Duo S (docs/board/index.html)
  uno-q-connect.gif    UNO Q robot shield pressed onto an Arduino UNO Q (docs/board/uno-q-shield.html)
  jetson-connect.gif   Jetson shield beside an Orin Nano developer kit, ribbon and power cable
                       (docs/board/jetson-shield.html)
  pi5-connect.gif      Raspberry Pi 5 shield stacked on a Pi 5 (docs/board/pi5-shield.html)

Pipeline, all under build/connect3d/ (not committed):
  1. kicad-cli exports each Beitlab board, with its parts, copper and mask, to GLB from the sibling
     Robotics_board project (only when the .kicad_pcb is newer than the GLB).
  2. connect3d/host_boards.py builds stand-ins for the Duo S, the UNO Q, the developer kit and the Pi 5 from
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
        "title": "Robotics Board v0.12  +  Milk-V Duo S",
        "steps": [
            ("Disconnect power and set the Duo S pins up", "Align the RJ45 and USB-A ports with the notch in the carrier."),
            ("Fit the standoffs", "Four M2.5 standoffs, 11 mm, in H5-H8."),
            ("Lower the board onto the headers", "Match socket J8 to header J3 and J9 to J4. Check both rows before pressing."),
            ("RJ45 and USB-A come up through the notch", "Two M3 screws in H1/H2 fix the stack to the chassis."),
        ],
    },
    "uno_q": {
        "gif": "uno-q-connect.gif", "board": "unoq_shield", "hold": 2600,
        "title": "UNO Q robot shield v0.2  +  Arduino UNO Q",
        "steps": [
            ("Power off the UNO Q", "Unplug USB-C and the battery before stacking."),
            ("Line up every header pin", "Align the four stacking headers and the 2 × 3 socket for JSPI."),
            ("Press the shield straight down", "Check clearance over JCTL. The gap between boards is about 11 mm."),
            ("Check the power connections", "J1 takes the battery. The shield supplies the UNO Q through its 5V pin."),
        ],
    },
    "jetson": {
        "gif": "jetson-connect.gif", "board": "jetson_shield", "hold": 2800,
        "title": "Jetson shield v0.2  +  Jetson Orin Nano developer kit",
        "steps": [
            ("Disconnect all power and set the boards side by side", "Set the J26 rocker to OFF. Leave the fan and heatsink clear."),
            ("Fit the 40-way ribbon cable", "Connect the kit header to J30. Align the marked wire with pin 1 at both ends."),
            ("Use the tested Micro-Fit 3.0 lead from J32", "Verify 12.1 V, centre positive, on the 5.5 × 2.5 mm plug before connecting."),
            ("Connect the DC plug with power off", "Use J32 only. Keep J24 away from the kit. Connect the battery to J1 last."),
        ],
    },
    "pi5": {
        "gif": "pi5-connect.gif", "board": "pi5_shield", "hold": 2600,
        "title": "Pi 5 robotics shield v0.2  +  Raspberry Pi 5",
        "steps": [
            ("Disconnect the Pi's USB-C power", "The shield feeds the Pi through header pins 2 and 4. Use one supply."),
            ("Fit four 22 mm M2.5 standoffs", "In the Pi's mounting holes, under H1-H4. Fit any PCIe flex first."),
            ("Lower the shield onto the 40-pin header", "J30, the socket on the shield's underside, takes every pin."),
            ("Check the fit, then connect the battery to J1", "Leave USB-C unplugged. Check cooler and cable clearance."),
        ],
    },
}
HOSTS = ("duo_s", "uno_q", "jetson_kit", "pi5")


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
