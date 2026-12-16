#!/usr/bin/env python3
"""Stand-in host boards for the connection animations, built as KiCad boards from library parts.

The Milk-V Duo S, the Arduino UNO Q and the Jetson Orin Nano developer kit are not Beitlab designs, so
the animations show stand-ins: the right outline, the connectors that matter for the connection in
the right places, and generic chips and passives. Each one is drawn in the coordinates of the Beitlab
board it meets, with its headers taken from that board's footprints, so the pins line up in Blender:

  duo_s.kicad_pcb    in balance_carrier coordinates; J3/J4 under the carrier's J8/J9 sockets
  uno_q.kicad_pcb    in unoq_shield coordinates; female headers under J4-J7, JSPI under J8
  jetson_kit.kicad_pcb  own coordinates, 100 x 79 mm, 40-pin header along the back edge
  pi5.kicad_pcb      in pi5_shield coordinates; 40-pin header under J30, holes under H1-H4

Run with KiCad's Python (needs pcbnew):  python3 tools/site/connect3d/host_boards.py OUT_DIR
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

import pcbnew

FP = Path("/usr/share/kicad/footprints")
MM = pcbnew.FromMM


def board_root() -> Path:
    import os
    here = Path(__file__).resolve().parents[3]
    return Path(os.environ.get("BOARD_ROOT", here.parent / "Robotics_board"))


def new_board(layers=4):
    b = pcbnew.BOARD()
    b.SetCopperLayerCount(layers)
    return b


def rect_outline(b, x0, y0, x1, y1, r=1.0):
    """Edge.Cuts rectangle with rounded corners."""
    def seg(a, c):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pcbnew.VECTOR2I(MM(a[0]), MM(a[1])))
        s.SetEnd(pcbnew.VECTOR2I(MM(c[0]), MM(c[1])))
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetWidth(MM(0.1))
        b.Add(s)

    def arc(cx, cy, sx, sy):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_ARC)
        s.SetCenter(pcbnew.VECTOR2I(MM(cx), MM(cy)))
        s.SetStart(pcbnew.VECTOR2I(MM(sx), MM(sy)))
        s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(90, pcbnew.DEGREES_T))
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetWidth(MM(0.1))
        b.Add(s)

    seg((x0 + r, y0), (x1 - r, y0)); seg((x1, y0 + r), (x1, y1 - r))
    seg((x1 - r, y1), (x0 + r, y1)); seg((x0, y1 - r), (x0, y0 + r))
    arc(x1 - r, y0 + r, x1 - r, y0); arc(x1 - r, y1 - r, x1, y1 - r)
    arc(x0 + r, y1 - r, x0 + r, y1); arc(x0 + r, y0 + r, x0, y0 + r)


def copy_outline(b, src):
    for d in src.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts:
            b.Add(d.Duplicate())


def place(b, lib, name, x, y, rot=0.0, ref="", extra_z=()):
    fp = pcbnew.FootprintLoad(str(FP / f"{lib}.pretty"), name)
    if fp is None:
        raise SystemExit(f"missing footprint {lib}:{name}")
    fp.SetReference(ref)
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)
    b.Add(fp)
    fp.SetPosition(pcbnew.VECTOR2I(MM(x), MM(y)))
    fp.SetOrientationDegrees(rot)
    models = list(fp.Models())
    for dz in extra_z:  # stacked copies of the same part (USB-A pairs)
        for m in models:
            c = pcbnew.FP_3DMODEL()
            c.m_Filename = m.m_Filename
            c.m_Offset = pcbnew.VECTOR3D(m.m_Offset.x, m.m_Offset.y, m.m_Offset.z + dz)
            c.m_Rotation = m.m_Rotation
            c.m_Scale = m.m_Scale
            fp.Models().append(c)
    return fp


def place_c(b, lib, name, cx, cy, rot=0.0, ref="", extra_z=()):
    """Like place(), but with the part's body (its bounding box) centred on cx, cy."""
    fp = place(b, lib, name, 0, 0, rot, ref, extra_z)
    bb = fp.GetBoundingBox(False)
    c = bb.GetCenter()
    fp.SetPosition(pcbnew.VECTOR2I(MM(cx) - c.x, MM(cy) - c.y))
    return fp


def size_of(lib, name, rot=0.0):
    b = pcbnew.BOARD()
    bb = place(b, lib, name, 0, 0, rot).GetBoundingBox(False)
    return pcbnew.ToMM(bb.GetWidth()), pcbnew.ToMM(bb.GetHeight())


def pads_of(fp):
    return sorted((round(pcbnew.ToMM(p.GetPosition().x), 2), round(pcbnew.ToMM(p.GetPosition().y), 2))
                  for p in fp.Pads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH)


def place_matching(b, lib, name, target, ref):
    """Place a through-hole part so that its pins sit exactly on the target footprint's pins."""
    want = pads_of(target)
    cx = sum(p[0] for p in want) / len(want)
    cy = sum(p[1] for p in want) / len(want)
    for rot in (0, 90, 180, -90):
        fp = place(b, lib, name, 0, 0, rot, ref)
        got = pads_of(fp)
        gx = sum(p[0] for p in got) / len(got)
        gy = sum(p[1] for p in got) / len(got)
        fp.SetPosition(pcbnew.VECTOR2I(MM(cx - gx), MM(cy - gy)))
        if pads_of(fp) == want:
            return fp
        b.Remove(fp)
    raise SystemExit(f"cannot match {name} to {target.GetReference()}")


def scatter(b, rnd, n, box, keep_out):
    """Passives in the free space, for a populated look."""
    parts = [("Resistor_SMD", "R_0402_1005Metric"), ("Capacitor_SMD", "C_0402_1005Metric"),
             ("Capacitor_SMD", "C_0603_1608Metric"), ("Resistor_SMD", "R_0603_1608Metric")]
    placed = 0
    tries = 0
    while placed < n and tries < n * 40:
        tries += 1
        x, y = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3])
        if any(k[0] - 1.5 < x < k[2] + 1.5 and k[1] - 1.5 < y < k[3] + 1.5 for k in keep_out):
            continue
        lib, name = rnd.choice(parts)
        place(b, lib, name, x, y, rnd.choice((0, 90)), f"P{placed}")
        keep_out.append((x - 1, y - 1, x + 1, y + 1))
        placed += 1


def duo_s(out: Path):
    src = pcbnew.LoadBoard(str(board_root() / "hardware/kicad/balance_carrier/balance_carrier.kicad_pcb"))
    b = new_board()
    # Milk-V Duo S, as Robotics_board's generate_pcb.py has it (duo-files DUO_S_MB_V1_2-TOP.dxf):
    # 43.18 mm square, top edge at DUO_TOP, centred on DUO_CX. scenes.py fits the RJ45 and the
    # upright USB-A into their keep-out boxes from the same file.
    cx, top = 123.1, 103.41
    rect_outline(b, cx - 21.59, top, cx + 21.59, top + 43.18, 1.5)
    place_matching(b, "Connector_PinHeader_2.54mm", "PinHeader_2x13_P2.54mm_Vertical", src.FindFootprintByReference("J8"), "J3")
    place_matching(b, "Connector_PinHeader_2.54mm", "PinHeader_2x13_P2.54mm_Vertical", src.FindFootprintByReference("J9"), "J4")
    for ref in ("H5", "H6", "H7", "H8"):
        p = src.FindFootprintByReference(ref).GetPosition()
        place(b, "MountingHole", "MountingHole_2.7mm_M2.5_Pad", pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), 0, ref)
    place_c(b, "Connector_RJ", "RJ45_Molex_9346520x_Horizontal", 127.4, 112.0, 180, "J1")
    place_c(b, "Connector_USB", "USB_A_TE_292303-7_Horizontal", 113.5, 110.0, 180, "J2")
    place_c(b, "Connector_USB", "USB_C_Receptacle_Amphenol_12401610E4-2A", 123.0, 142.0, 0, "J5")
    place(b, "Package_BGA", "BGA-256_11.0x11.0mm_Layout20x20_P0.5mm_Ball0.3mm_Pad0.25mm_NSMD", 117.0, 131.0, 0, "U1")
    place(b, "Package_BGA", "BGA-100_11.0x11.0mm_Layout10x10_P1.0mm_Ball0.5mm_Pad0.4mm_NSMD", 131.0, 130.5, 0, "U2")
    keep = [(104, 108, 109, 143), (137.5, 108, 145, 143), (107, 103, 140, 124), (110, 125, 137, 137), (116, 136, 130, 147)]
    scatter(b, random.Random(1), 45, (104, 105, 142, 145), keep)
    b.Save(str(out / "duo_s.kicad_pcb"))


def uno_q(out: Path):
    src = pcbnew.LoadBoard(str(board_root() / "hardware/kicad/unoq_shield/unoq_shield.kicad_pcb"))
    b = new_board()
    copy_outline(b, src)
    for ref, name in (("J4", "PinSocket_1x10_P2.54mm_Vertical"), ("J5", "PinSocket_1x08_P2.54mm_Vertical"),
                      ("J6", "PinSocket_1x08_P2.54mm_Vertical"), ("J7", "PinSocket_1x06_P2.54mm_Vertical")):
        place_matching(b, "Connector_PinSocket_2.54mm", name, src.FindFootprintByReference(ref), ref)
    place_matching(b, "Connector_PinHeader_2.54mm", "PinHeader_2x03_P2.54mm_Vertical", src.FindFootprintByReference("J8"), "JSPI")
    # The shield's J4-J7 are stacking headers: sockets on top, long male pins down into the UNO Q.
    # Their library models only show the socket, so scenes.py adds the pins at these positions.
    pins = [p for ref in ("J4", "J5", "J6", "J7") for p in pads_of(src.FindFootprintByReference(ref))]
    (out / "unoq_stacking_pins.json").write_text(json.dumps(pins))
    for ref in ("H1", "H2", "H3", "H4"):
        p = src.FindFootprintByReference(ref).GetPosition()
        place(b, "MountingHole", "MountingHole_3.2mm_M3_Pad", pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), 0, ref)
    place_c(b, "Connector_USB", "USB_C_Receptacle_Amphenol_12401610E4-2A", 24.5, 35.0, -90, "J1")
    place(b, "Package_BGA", "BGA-256_14.0x14.0mm_Layout16x16_P0.8mm_Ball0.45mm_Pad0.32mm_NSMD", 40.0, 38.0, 0, "U1")
    place(b, "Package_BGA", "BGA-100_11.0x11.0mm_Layout10x10_P1.0mm_Ball0.5mm_Pad0.4mm_NSMD", 56.0, 37.0, 0, "U2")
    place(b, "Package_QFP", "LQFP-64_10x10mm_P0.5mm", 72.0, 40.0, 45, "U3")
    for i in range(13):
        for j in range(8):
            place(b, "LED_SMD", "LED_0603_1608Metric", 38.0 + i * 2.0, 50.5 + j * 1.9, 0, f"D{i * 8 + j}")
    place(b, "Connector_JST", "JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal", 84.0, 57.0, 90, "J9")
    keep = [(17, 19, 66, 26), (25, 68, 67, 74), (20, 28, 30, 42), (31, 29, 64, 46), (65, 33, 79, 47),
            (36, 48, 65, 66), (79, 38, 89, 62), (31, 67, 37, 74), (83, 34, 89, 41), (83, 62, 89, 69)]
    scatter(b, random.Random(2), 70, (22, 24, 86, 70), keep)
    b.Save(str(out / "uno_q.kicad_pcb"))


def jetson_kit(out: Path):
    b = new_board()
    rect_outline(b, 0, 0, 100, 79, 2.0)
    for x, y in ((3.5, 3.5), (96.5, 3.5), (3.5, 75.5), (96.5, 75.5)):
        place(b, "MountingHole", "MountingHole_2.7mm_M2.5_Pad", x, y)
    place(b, "Connector_PinHeader_2.54mm", "PinHeader_2x20_P2.54mm_Vertical", 74.13, 2.46, -90, "J12")  # pin 1 at the right end
    place(b, "Connector_PinHeader_2.54mm", "PinHeader_2x06_P2.54mm_Vertical", 85.0, 5.0, 90, "J14")
    place_c(b, "Connector_BarrelJack", "BarrelJack_CUI_PJ-063AH_Horizontal", 9.0, 72.0, 90, "J16")
    place_c(b, "Connector_Video", "HDMI_A_Molex_208658-1001_Horizontal", 25.5, 73.0, 0, "J17")
    place_c(b, "Connector_USB", "USB_A_TE_292303-7_Horizontal", 43.0, 72.0, 0, "J6", extra_z=(7.0,))
    place_c(b, "Connector_USB", "USB_A_TE_292303-7_Horizontal", 60.0, 72.0, 0, "J7", extra_z=(7.0,))
    place_c(b, "Connector_RJ", "RJ45_Molex_9346520x_Horizontal", 78.5, 67.0, 0, "J9")
    place_c(b, "Connector_USB", "USB_C_Receptacle_Amphenol_12401610E4-2A", 93.5, 74.0, 0, "J10")
    place(b, "Connector_FFC-FPC", "Hirose_FH12-22S-0.5SH_1x22-1MP_P0.50mm_Horizontal", 6.0, 30.0, 90, "J20")
    place(b, "Connector_FFC-FPC", "Hirose_FH12-22S-0.5SH_1x22-1MP_P0.50mm_Horizontal", 94.0, 30.0, -90, "J21")
    keep = [(0, 0, 100, 10), (14, 12, 86, 62), (0, 60, 100, 79), (0, 20, 11, 40), (89, 20, 100, 40)]
    scatter(b, random.Random(3), 50, (4, 8, 96, 66), keep)
    b.Save(str(out / "jetson_kit.kicad_pcb"))


def pi5(out: Path):
    """Raspberry Pi 5 (85 x 56 mm), ports to the right, as Robotics_board's PI5.md places it: its
    top-left corner 3.0 mm right and 0.5 mm down from the shield's, holes on the shield's H1-H4."""
    src = pcbnew.LoadBoard(str(board_root() / "hardware/kicad/pi5_shield/pi5_shield.kicad_pcb"))
    h1 = src.FindFootprintByReference("H1").GetPosition()
    x0, y0 = pcbnew.ToMM(h1.x) - 3.5, pcbnew.ToMM(h1.y) - 3.5
    b = new_board(layers=6)
    rect_outline(b, x0, y0, x0 + 85, y0 + 56, 3.0)
    for ref in ("H1", "H2", "H3", "H4"):
        p = src.FindFootprintByReference(ref).GetPosition()
        place(b, "MountingHole", "MountingHole_2.7mm_M2.5_Pad", pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), 0, ref)
    place_matching(b, "Connector_PinHeader_2.54mm", "PinHeader_2x20_P2.54mm_Vertical", src.FindFootprintByReference("J30"), "J8")
    P = lambda x, y: (x0 + x, y0 + y)   # Pi coordinates, from its top-left corner
    # right edge, from the header side: two stacked USB-A pairs, then Ethernet (Pi 5 drawing)
    place_c(b, "Connector_USB", "USB_A_TE_292303-7_Horizontal", *P(85 - 6.5, 9.0), 90, "J5", extra_z=(7.0,))
    place_c(b, "Connector_USB", "USB_A_TE_292303-7_Horizontal", *P(85 - 6.5, 27.0), 90, "J6", extra_z=(7.0,))
    place_c(b, "Connector_RJ", "RJ45_Molex_9346520x_Horizontal", *P(85 - 9.0, 45.75), 90, "J7")
    # bottom edge: USB-C power, two micro HDMI; camera/display connectors inboard of them
    place_c(b, "Connector_USB", "USB_C_Receptacle_Amphenol_12401610E4-2A", *P(11.2, 53.5), 0, "J1")
    place_c(b, "Connector_Video", "HDMI_Micro-D_Molex_46765-0xxx", *P(25.8, 53.0), 0, "J2")
    place_c(b, "Connector_Video", "HDMI_Micro-D_Molex_46765-0xxx", *P(39.2, 53.0), 0, "J3")
    place(b, "Connector_FFC-FPC", "Hirose_FH12-22S-0.5SH_1x22-1MP_P0.50mm_Horizontal", *P(50.0, 49.0), 0, "J10")
    place(b, "Connector_FFC-FPC", "Hirose_FH12-22S-0.5SH_1x22-1MP_P0.50mm_Horizontal", *P(63.0, 49.0), 0, "J11")
    # PCIe flex connector on the left edge, fan connector by the header
    place(b, "Connector_FFC-FPC", "Hirose_FH12-16S-0.5SH_1x16-1MP_P0.50mm_Horizontal", *P(3.0, 26.0), 90, "J19")
    place(b, "Connector_JST", "JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal", *P(68.0, 10.0), 0, "J17")
    place(b, "Package_BGA", "BGA-256_14.0x14.0mm_Layout16x16_P0.8mm_Ball0.45mm_Pad0.32mm_NSMD", *P(28.0, 28.0), 0, "U1")
    place(b, "Package_BGA", "BGA-100_11.0x11.0mm_Layout10x10_P1.0mm_Ball0.5mm_Pad0.4mm_NSMD", *P(44.0, 28.0), 0, "U2")
    place(b, "Package_DFN_QFN", "QFN-56-1EP_7x7mm_P0.4mm_EP5.6x5.6mm", *P(62.0, 30.0), 0, "U3")
    keep = [(x0, y0, x0 + 85, y0 + 7), (x0 + 6, y0 + 7, x0 + 57, y0 + 47), (x0 + 70, y0, x0 + 87, y0 + 56),
            (x0, y0 + 46, x0 + 70, y0 + 56), (x0, y0 + 20, x0 + 6, y0 + 33), (x0 + 57, y0 + 25, x0 + 67, y0 + 35)]
    scatter(b, random.Random(4), 40, (x0 + 2, y0 + 6, x0 + 72, y0 + 50), keep)
    b.Save(str(out / "pi5.kicad_pcb"))


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    duo_s(out)
    uno_q(out)
    jetson_kit(out)
    pi5(out)
    print("host boards written to", out)
