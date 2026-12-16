"""Blender scenes for the board connection animations (run by tools/site/connect_gifs.py).

    blender -b --factory-startup --python scenes.py -- SCENE GLB_DIR OUT_DIR [--frames a:b] [--preview]

SCENE is duo_s, uno_q or jetson. The boards come from GLB_DIR: the Beitlab boards exported from their
KiCad files and the host stand-ins from host_boards.py. Each pair shares the Beitlab board's KiCad
coordinates, so a header on one lands on the socket of the other. Writes OUT_DIR/NNN.png for every
frame and OUT_DIR/frames.json with the step shown and the 2D position of every label.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
SCENE, GLB, OUT = ARGS[0], Path(ARGS[1]), Path(ARGS[2])
PREVIEW = "--preview" in ARGS
FRAMES = None
for a in ARGS:
    if a.startswith("--frames="):
        lo, hi = a.split("=", 1)[1].split(":")
        FRAMES = range(int(lo), int(hi))

RES = (900, 630)


def K(x, y, z=0.0):
    """KiCad millimetres (y down) to Blender metres (y up)."""
    return Vector((x / 1000, -y / 1000, z / 1000))


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def phase(f, a, b):
    return min(1.0, max(0.0, (f - a) / max(1, b - a)))


# ---------------------------------------------------------------------------------------------
# scene, materials, import
# ---------------------------------------------------------------------------------------------

def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
            if any(d.type == kind for d in prefs.devices):
                for d in prefs.devices:
                    d.use = d.type == kind
                sc.cycles.device = "GPU"
                break
        except TypeError:
            continue
    sc.cycles.samples = 16 if PREVIEW else 80
    sc.cycles.use_denoising = True
    sc.cycles.seed = 7
    sc.cycles.max_bounces = 6
    sc.render.resolution_x, sc.render.resolution_y = RES
    sc.render.resolution_percentage = 50 if PREVIEW else 100
    sc.render.film_transparent = True   # the site's background goes in behind, in connect_gifs.py
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = -2.0

    world = bpy.data.worlds.new("world")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.006, 0.007, 0.010, 1)
    bg.inputs[1].default_value = 1.0

    # a dark table that catches soft shadows
    bpy.ops.mesh.primitive_plane_add(size=3, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = "floor"
    floor_mat = mat("floor", (0.030, 0.034, 0.046), rough=0.9)
    floor_mat.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.15
    floor.data.materials.append(floor_mat)
    floor.is_shadow_catcher = True         # only the boards' shadows reach the image

    def area(name, loc, size, energy, color=(1, 1, 1), target=(0, 0, 0)):
        """An area light at loc (metres from target), aimed at target."""
        loc = Vector(target) + Vector(loc)
        light = bpy.data.lights.new(name, "AREA")
        light.size = size
        light.energy = energy
        light.color = color
        o = bpy.data.objects.new(name, light)
        sc.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(target) - loc).to_track_quat("-Z", "Y").to_euler()
        return o

    return sc, area


def lights(area, target, behind=1):
    """Key light from the back left, cool fill from the right, rim from behind: none of them is
    mirrored by the boards into the camera, which looks from the front (behind=-1 when it looks
    from the back)."""
    area("key", (-0.22, 0.16 * behind, 0.32), 0.30, 14, target=target)
    area("fill", (0.30, -0.04 * behind, 0.14), 0.40, 4, (0.80, 0.88, 1.0), target=target)
    area("rim", (0.06, 0.30 * behind, 0.18), 0.25, 6, target=target)
    area("top", (0.0, 0.0, 0.45), 0.6, 3, target=target)


def mat(name, color, rough=0.5, metal=0.0, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit[0], 1)
        p.inputs["Emission Strength"].default_value = emit[1]
    return m


def load(name, glb_name=None):
    """Import a board GLB under one empty, so the whole board moves as one."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(GLB / f"{glb_name or name}.glb"))
    new = [o for o in bpy.data.objects if o not in before]
    rig = bpy.data.objects.new(f"rig_{name}", None)
    bpy.context.scene.collection.objects.link(rig)
    for o in new:
        if o.parent is None:
            o.parent = rig
    for o in new:
        for slot in getattr(o, "material_slots", []):
            m = slot.material
            if m and m.use_nodes and "Principled BSDF" in m.node_tree.nodes:
                p = m.node_tree.nodes["Principled BSDF"]
                if p.inputs["Roughness"].default_value < 0.2 and p.inputs["Metallic"].default_value < 0.5:
                    p.inputs["Roughness"].default_value = 0.35
    return rig, new


def recolor(objs, part, color, rough=0.45, alpha=1.0):
    """Recolour one kind of board layer; KiCad names the mesh data '<board>_soldermask', '<board>_PCB' ..."""
    m = mat(f"{part}_{color}", color, rough)
    m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = alpha
    if part == "_soldermask":  # satin, so the soft boxes do not wash the board out
        m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.25
    for o in objs:
        if o.type == "MESH" and o.data.name.split(".")[0].endswith(part):
            o.data.materials.clear()
            o.data.materials.append(m)


def beitlab_mask(objs):
    """The Beitlab boards' dark green solder mask, as in their KiCad renders."""
    recolor(objs, "_soldermask", (0.016, 0.055, 0.026), 0.5, alpha=0.93)
    for part in ("_copper", "_via"):  # under the mask copper only shows as a slightly lighter green
        recolor(objs, part, (0.05, 0.11, 0.04), 0.4)
    recolor(objs, "_PCB", (0.10, 0.10, 0.06), 0.6)


def fit_part(objs, ref, lo, hi, turn=None):
    """Fit a footprint's 3D model (the GLB node named after its reference) into the box lo..hi,
    given in KiCad mm. turn=(axis, degrees) first stands the part up, e.g. ("Y", 90)."""
    from mathutils import Matrix
    node = next(o for o in objs if o.name.split(".")[0] == ref and o.type == "EMPTY")
    bpy.context.view_layer.update()
    if turn:
        c = Vector(world_box(node)[0] + world_box(node)[1]) / 2
        node.matrix_world = (Matrix.Translation(c) @ Matrix.Rotation(math.radians(turn[1]), 4, turn[0])
                             @ Matrix.Translation(-c) @ node.matrix_world)
        bpy.context.view_layer.update()
    mn, mx = world_box(node)
    lo, hi = K(lo[0], hi[1], lo[2]), K(hi[0], lo[1], hi[2])   # KiCad y runs the other way
    scale = [(hi[i] - lo[i]) / (mx[i] - mn[i]) for i in range(3)]
    m = Matrix.Diagonal((*scale, 1.0))
    node.matrix_world = Matrix.Translation(lo - m @ Vector(mn)) @ m @ node.matrix_world
    bpy.context.view_layer.update()


def world_box(node):
    pts = [o.matrix_world @ Vector(c) for o in node.children_recursive if o.type == "MESH" for c in o.bound_box]
    return (Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)]))


def pins_mesh(name, xy, z0, z1, material, parent):
    """Square 0.64 mm header pins at KiCad positions xy, from z0 to z1 mm."""
    bm = bmesh.new()
    for x, y in xy:
        c = K(x, y)
        r = 0.00032
        res = bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(2 * r, 2 * r, (z1 - z0) / 1000), verts=res["verts"])
        bmesh.ops.translate(bm, vec=(c.x, c.y, (z0 + z1) / 2000), verts=res["verts"])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(material)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    return o


def camera(sc, loc, target, lens):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    cam.data.sensor_width = 36
    sc.camera = cam
    return cam


def box(name, lo, hi, material, bevel=0.0):
    lo, hi = Vector(lo), Vector(hi)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(lo + hi) / 2)
    o = bpy.context.object
    o.name = name
    o.scale = hi - lo
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    o.data.materials.append(material)
    return o


def hexpost(name, at, z0, z1, material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0025 / math.cos(math.pi / 6), depth=1,
                                        location=(at.x, at.y, 0))
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    o["z"] = (z0, z1)
    return o


def set_post(o, grow):
    z0, z1 = o["z"]
    h = max(1e-5, (z1 - z0) * grow)
    o.scale = (1, 1, h)
    o.location.z = z0 + h / 2
    o.hide_render = grow <= 0.001


def screen(sc, p):
    v = world_to_camera_view(sc, sc.camera, p)
    return [round(v.x * RES[0]), round((1 - v.y) * RES[1])]


def render_all(sc, n, state):
    """state(f) poses the scene and returns (step, done, {label: (world point, text, colour, dx, dy)})."""
    OUT.mkdir(parents=True, exist_ok=True)
    meta = []
    for f in (FRAMES or range(n)):
        step, done, labels = state(f)
        sc.render.filepath = str(OUT / f"{f:03d}.png")
        bpy.ops.render.render(write_still=True)
        meta.append({"frame": f, "step": step, "done": done,
                     "labels": [{"at": screen(sc, p), "text": t, "color": c, "dx": dx, "dy": dy}
                                for p, t, c, dx, dy in labels]})
    (OUT / "frames.json").write_text(json.dumps({"scene": SCENE, "frames": meta}, indent=1))


# ---------------------------------------------------------------------------------------------
# 1. Robotics Board v0.12 lowered onto a Milk-V Duo S
# ---------------------------------------------------------------------------------------------

def duo_s():
    sc, area = setup()
    carrier, carrier_objs = load("balance_carrier")
    beitlab_mask(carrier_objs)
    duo, duo_objs = load("duo_s")
    # RJ45 and upright USB-A in their keep-outs from Robotics_board generate_pcb.py (x from the Duo S
    # left edge at 101.51 mm: RJ45 17.8..34, 16.3 mm deep; USB-A 9..15, 11.7 mm deep)
    fit_part(duo_objs, "J1", (119.31, 103.0, 1.6), (135.51, 119.71, 15.0))
    fit_part(duo_objs, "J2", (110.51, 103.0, 1.6), (116.51, 115.11, 15.6), turn=("Y", 90))
    recolor(duo_objs, "_soldermask", (0.008, 0.009, 0.012), 0.35, alpha=0.93)
    recolor(duo_objs, "_PCB", (0.08, 0.07, 0.05), 0.6)
    brass = mat("brass", (0.80, 0.62, 0.32), rough=0.3, metal=1.0)
    posts = [hexpost(f"post{i}", K(x, y), 0.0016, 0.0126, brass)
             for i, (x, y) in enumerate(((104.05, 105.95), (142.15, 105.95), (104.05, 144.05), (142.15, 144.05)))]
    lights(area, K(150, 133, 5))
    camera(sc, K(178, 300, 235), K(145, 128, 8), 62)

    Z_FINAL, Z_TOP = 0.0126, 0.050

    def state(f):
        slide = ease_out(phase(f, 0, 9))
        grow = ease_out(phase(f, 10, 18))
        drop = ease_out(phase(f, 20, 44))
        duo.location = (-0.07 * (1 - slide), 0, 0)
        for p in posts:
            set_post(p, grow)
        carrier.location = (0, 0, Z_FINAL + (Z_TOP - Z_FINAL) * (1 - drop))
        carrier.hide_render = f < 19
        for o in carrier.children_recursive:
            o.hide_render = f < 19
        step = 0 if f < 10 else 1 if f < 20 else 2 if f < 46 else 3
        z = carrier.location.z * 1000
        labels = []
        if step == 2 and 0.15 < drop < 1:
            labels = [(K(104.05, 125, z), "J9", "accent", -30, -16), (K(142.15, 125, z), "J8", "accent", 30, -18)]
        if step == 3:
            labels = [(K(127.4, 108, 15.0), "RJ45", "accent", 30, -28), (K(113.5, 106, 15.6), "USB-A", "accent", -34, -26),
                      (K(195.5, 104.5, z + 1.6), "H1", "muted", 26, -10), (K(195.5, 155.5, z + 1.6), "H2", "muted", 26, 10)]
        return step, f >= 52, labels

    render_all(sc, 60, state)


# ---------------------------------------------------------------------------------------------
# 2. UNO Q robot shield pressed onto an Arduino UNO Q
# ---------------------------------------------------------------------------------------------

def uno_q():
    sc, area = setup()
    shield, shield_objs = load("unoq_shield")
    beitlab_mask(shield_objs)
    uno, uno_objs = load("uno_q")
    gold = mat("pin_gold", (0.85, 0.62, 0.28), rough=0.25, metal=1.0)
    pins = json.loads((GLB / "unoq_stacking_pins.json").read_text())
    pins_mesh("stacking_pins", pins, -10.5, 1.0, gold, shield)   # under the shield, into the UNO Q
    recolor(uno_objs, "_soldermask", (0.010, 0.040, 0.060), 0.35, alpha=0.92)
    recolor(uno_objs, "_PCB", (0.08, 0.07, 0.05), 0.6)
    lights(area, K(55, 47, 5))
    camera(sc, K(75, 225, 200), K(55, 47, 9), 60)

    Z_FINAL, Z_TOP = 0.0126, 0.046

    def state(f):
        slide = ease_out(phase(f, 0, 8))
        drop = ease_out(phase(f, 20, 42))
        uno.location = (-0.06 * (1 - slide), 0, 0)
        shield.location = (0, 0, Z_FINAL + (Z_TOP - Z_FINAL) * (1 - drop))
        for o in [shield] + list(shield.children_recursive):
            o.hide_render = f < 10
        step = 0 if f < 10 else 1 if f < 20 else 2 if f < 44 else 3
        z = shield.location.z * 1000
        labels = []
        if step == 1:
            labels = [(K(58.1, 70.8, z - 10.5), "male pins", "accent", -60, 10), (K(84.91, 45.44, 8), "JSPI", "accent", 26, -18)]
        if step == 3:
            labels = [(K(25.95, 23.4, z + 11), "J1 battery", "accent", -10, -30),
                      (K(58.1, 70.8, z + 9), "5V pin", "ok", 22, 26)]
        return step, f >= 50, labels

    render_all(sc, 58, state)


# ---------------------------------------------------------------------------------------------
# 3. Jetson shield beside an Orin Nano developer kit: ribbon cable and power cable
# ---------------------------------------------------------------------------------------------

# The shield lies behind the kit, turned half a turn so that J30 faces the kit's 40-pin header: a
# straight ribbon then joins them. J30's centre (49.29, 14.49 in shield coordinates) goes to
# (50, SH_GAP) in kit coordinates.
SH_GAP = -26.0
SH_LOC = Vector((0.050 + 0.04929, -SH_GAP / 1000 - 0.01449, 0))


def shield_point(shield, x, y, z=0.0):
    """A point given in the shield's KiCad coordinates, where it is now in the world."""
    bpy.context.view_layer.update()
    return shield.matrix_world @ K(x, y, z)


def strip(name, pts, axis, w0, w1, material):
    """A flat band along pts, from w0 to w1 metres across it (axis is the across direction)."""
    bm = bmesh.new()
    rows = [(bm.verts.new(p + axis * w0), bm.verts.new(p + axis * w1)) for p in pts]
    for (a0, b0), (a1, b1) in zip(rows, rows[1:]):
        bm.faces.new((a0, b0, b1, a1))
    me = bpy.data.meshes.get(name) or bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if not me.materials:
        me.materials.append(material)
    o = bpy.data.objects.get(name)
    if o is None:
        o = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(o)
        mod = o.modifiers.new("thick", "SOLIDIFY")
        mod.thickness = 0.0009
    return o


def ribbon(pts, grey, red, visible):
    """The 40-way ribbon: grey, with the red pin-1 wire along the +x edge (J30's pin 1 side)."""
    axis = Vector((1, 0, 0))
    a = strip("ribbon", pts, axis, -0.0254, 0.0232, grey)
    b = strip("ribbon_pin1", pts, axis, 0.0232, 0.0254, red)
    a.hide_render = b.hide_render = not visible


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return p0 * u ** 3 + p1 * 3 * u * u * t + p2 * 3 * u * t * t + p3 * t ** 3


def jetson():
    sc, area = setup()
    kit, kit_objs = load("jetson_kit")
    recolor(kit_objs, "_soldermask", (0.010, 0.011, 0.014), 0.4, alpha=0.95)
    recolor(kit_objs, "_PCB", (0.08, 0.07, 0.05), 0.6)
    shield, shield_objs = load("jetson_shield")
    beitlab_mask(shield_objs)

    black = mat("anodised", (0.018, 0.019, 0.022), rough=0.42, metal=0.6)
    plastic = mat("plastic", (0.012, 0.012, 0.014), rough=0.55)
    module = mat("module", (0.02, 0.09, 0.05), rough=0.5)
    # module on its connector, heatsink with fins, fan on top
    box("module", K(15, 58, 3.2), K(85, 14, 4.6), module)
    box("sink_base", K(17, 56, 4.6), K(83, 15, 9), black, 0.0006)
    for i in range(22):
        x = 18 + i * 2.95
        box(f"fin{i}", K(x, 56, 9), K(x + 1.1, 15, 24), black)
    box("fan_frame", K(33, 52, 24), K(67, 19, 30), plastic, 0.002)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.0158, depth=0.0062, location=K(50, 35.5, 27.2))
    hole = bpy.context.object
    hole.data.materials.append(mat("hole", (0.004, 0.004, 0.005), rough=0.8))
    fan = bpy.data.objects.new("fan", None)
    sc.collection.objects.link(fan)
    fan.location = K(50, 35.5, 28.5)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.0062, depth=0.003, location=(0, 0, 0))
    hub = bpy.context.object
    hub.data.materials.append(plastic)
    hub.parent = fan
    for k in range(9):
        bpy.ops.mesh.primitive_cube_add(size=1)
        blade = bpy.context.object
        blade.scale = (0.0095, 0.0042, 0.0006)
        blade.location = (0.0105 * math.cos(k * 2 * math.pi / 9), 0.0105 * math.sin(k * 2 * math.pi / 9), 0)
        blade.rotation_euler = (0.35, 0, k * 2 * math.pi / 9)
        blade.data.materials.append(plastic)
        blade.parent = fan

    grey = mat("ribbon", (0.62, 0.63, 0.66), rough=0.55)
    red = mat("ribbon_red", (0.55, 0.04, 0.04), rough=0.55)
    cable = mat("cable", (0.015, 0.015, 0.017), rough=0.45)
    housing = mat("Micro-Fit 3.0", (0.035, 0.038, 0.045), rough=0.4)
    metal = mat("metal", (0.8, 0.8, 0.82), rough=0.25, metal=1.0)

    shield.rotation_euler.z = math.pi
    shield.location = SH_LOC
    hdr = K(50.0, 3.73, 0.0)                          # kit 40-pin header centre
    j30 = shield_point(shield, 49.29, 14.49)          # shield J30 centre
    j32 = shield_point(shield, 46.35, 22.7)
    jack = K(9.0, 81.0, 7.5)

    idc_kit = box("idc_kit", hdr + Vector((-0.0275, -0.0035, 0.0105)), hdr + Vector((0.0275, 0.0035, 0.0195)), plastic, 0.0004)
    idc_j30 = box("idc_j30", j30 + Vector((-0.0275, -0.0035, 0.0095)), j30 + Vector((0.0275, 0.0035, 0.0185)), plastic, 0.0004)
    # Some KiCad installations omit the 43650-0215 STEP model. Keep the
    # header and its keyed opening visible when the board export lacks it.
    if not any("43650-0215" in o.name or "43650-0215" in getattr(o.data, "name", "")
               for o in shield_objs):
        def j32_box(name, lo, hi, material=housing):
            part = box(name, j32 + K(*lo), j32 + K(*hi), material, 0.00012)
            part.parent = shield
            part.matrix_parent_inverse = shield.matrix_world.inverted()
        j32_box("J32 base", (-4.2, 2.8, 1.6), (4.2, -2.8, 3.1))
        for sign in (-1, 1):
            j32_box("J32 end", (sign * 4.2, 2.8, 3.1), (sign * 3.5, -2.8, 9.5))
            j32_box("J32 wall", (-3.5, sign * 2.8, 3.1), (3.5, sign * 2.2, 9.5))
            j32_box("J32 contact", (sign * 1.5 - 0.3, 0.3, 3.1), (sign * 1.5 + 0.3, -0.3, 8.4), metal)

    # The single-row two-circuit receptacle mates with J32. The shield
    # rotates 180 degrees, putting pin 1 (ground) on the positive x side.
    microfit = [
        box("Micro-Fit receptacle", j32 + K(-3.35, 2.1, 8.5), j32 + K(3.35, -2.1, 17.5), housing, 0.0003),
        box("locking tab", j32 + K(-1.5, 3.2, 6), j32 + K(1.5, 2.1, 17), housing, 0.0002),
    ]
    for x, material in ((-1.5, red), (1.5, cable)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.001, depth=0.005,
                                            location=j32 + K(x, 0, 20))
        wire = bpy.context.object
        wire.data.materials.append(material)
        microfit.append(wire)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.0045, depth=0.016, location=jack + Vector((0, -0.010, 0)),
                                        rotation=(math.pi / 2, 0, 0))
    plug = bpy.context.object
    plug.data.materials.append(plastic)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.0028, depth=0.010, location=jack + Vector((0, -0.0005, 0)),
                                        rotation=(math.pi / 2, 0, 0))
    barrel = bpy.context.object
    barrel.data.materials.append(metal)

    # power cable: from the Micro-Fit plug off the shield's side, along the kit's left edge to the jack
    curve = bpy.data.curves.new("power", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.0018
    curve.bevel_resolution = 4
    spl = curve.splines.new("BEZIER")
    path = [j32 + K(0, 0, 22), j32 + K(0, 0, 30), K(-8, -35, 14), K(-9, 20, 2), K(-9, 60, 2),
            K(-4, 92, 2), jack + Vector((0, -0.030, 0)), jack + Vector((0, -0.018, 0))]
    spl.bezier_points.add(len(path) - 1)
    for bp, p in zip(spl.bezier_points, path):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    power = bpy.data.objects.new("power", curve)
    sc.collection.objects.link(power)
    power.data.materials.append(cable)

    lights(area, K(40, 0, 5), behind=-1)
    camera(sc, K(-110, -225, 225), K(40, -14, 6), 45)

    def ribbon_points(t):
        p0 = hdr + Vector((0, 0, 0.0195))
        p3 = j30 + Vector((0, 0, 0.0185))
        p1 = p0 + Vector((0, 0, 0.028))
        p2 = p3 + Vector((0, 0, 0.028))
        n = 48
        m = max(2, int(n * t))
        return [bez(p0, p1, p2, p3, k / n) for k in range(m + 1)]

    def state(f):
        slide = ease_out(phase(f, 3, 16))
        rib = ease(phase(f, 20, 38))
        pw = ease(phase(f, 42, 58))
        shield.location = SH_LOC + Vector((0, 0.07 * (1 - slide), 0))
        fan.rotation_euler.z = max(0, f - 67) * 0.9
        idc_kit.hide_render = rib <= 0
        idc_j30.hide_render = rib < 1
        ribbon(ribbon_points(max(rib, 0.02)), grey, red, rib > 0)
        power.data.bevel_factor_end = max(0.001, pw)
        power.hide_render = pw <= 0
        for part in microfit:
            part.hide_render = pw <= 0
        plug.hide_render = barrel.hide_render = pw < 1
        step = 0 if f < 19 else 1 if f < 41 else 2 if f < 61 else 3
        labels = []
        if step == 0 and slide > 0.9:
            labels = [(K(50, 35.5, 30), "keep the fan clear", "muted", 34, -34)]
        if step == 1 and rib > 0.95:
            labels = [(j30 + Vector((0, 0, 0.0185)), "J30", "accent", -34, 24),
                      (ribbon_points(1.0)[24] + Vector((0.0243, 0, 0.001)), "red wire = pin 1", "red", 30, -26)]
        if step >= 2 and pw > 0.98:
            labels = [(j32 + Vector((0, 0, 0.0175)), "J32  Micro-Fit", "accent", -46, -34),
                      (jack, "DC jack", "accent", -30, 24)]
        if step == 3:
            labels += [(shield_point(shield, 20.95, 48.4, 10), "J1 battery", "ok", -40, 30),
                       (shield_point(shield, 17.55, 95.6, 6), "J26 rocker", "ok", 34, 20)]
        return step, f >= 67, labels

    render_all(sc, 74, state)


# ---------------------------------------------------------------------------------------------
# 4. Raspberry Pi 5 shield stacked on a Pi 5 with 22 mm standoffs
# ---------------------------------------------------------------------------------------------

def pi5():
    sc, area = setup()
    shield, shield_objs = load("pi5_shield")
    beitlab_mask(shield_objs)
    pi, pi_objs = load("pi5")
    recolor(pi_objs, "_soldermask", (0.012, 0.050, 0.020), 0.35, alpha=0.93)
    recolor(pi_objs, "_PCB", (0.08, 0.07, 0.05), 0.6)
    bpy.context.view_layer.update()
    # J30 is a Samtec ESQ-120-44-G-D with an 18.67 mm body (PI5.md). KiCad's socket model is 8.6 mm
    # tall, so extend it down to the real body length.
    j30_ext = box("J30 body", K(25.1, 14.54, -18.67), K(75.9, 9.46, -8.4),
                  mat("socket", (0.012, 0.012, 0.014), rough=0.55), 0.0002)
    j30_ext.parent = shield

    # Pi 5 active cooler (Blender boxes): heatsink over the SoC, fan on top, clear of the header
    x0, y0 = 18.0, 8.5
    alu = mat("cooler", (0.55, 0.56, 0.58), rough=0.35, metal=1.0)
    plastic = mat("plastic", (0.012, 0.012, 0.014), rough=0.55)
    cooler = [box("sink_base", K(x0 + 8, y0 + 46, 1.6), K(x0 + 56, y0 + 8, 4.0), alu, 0.0005)]
    for i in range(16):
        x = x0 + 9 + i * 2.95
        cooler.append(box(f"fin{i}", K(x, y0 + 46, 4.0), K(x + 1.0, y0 + 8, 10.5), alu))
    cooler.append(box("fan_frame", K(x0 + 14, y0 + 42, 10.5), K(x0 + 46, y0 + 12, 14.0), plastic, 0.0015))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.0135, depth=0.0036, location=K(x0 + 30, y0 + 27, 12.6))
    hole = bpy.context.object
    hole.data.materials.append(mat("hole", (0.004, 0.004, 0.005), rough=0.8))
    cooler.append(hole)
    for o in cooler:
        o.parent = pi

    brass = mat("brass", (0.80, 0.62, 0.32), rough=0.3, metal=1.0)
    posts = [hexpost(f"post{i}", K(x, y), 0.0016, 0.0236, brass)
             for i, (x, y) in enumerate(((21.5, 12.0), (79.5, 12.0), (21.5, 61.0), (79.5, 61.0)))]
    lights(area, K(60, 50, 8))
    camera(sc, K(195, -120, 135), K(62, 48, 20), 48)

    Z_FINAL, Z_TOP = 0.0236, 0.068

    def state(f):
        slide = ease_out(phase(f, 0, 9))
        grow = ease_out(phase(f, 10, 18))
        drop = ease_out(phase(f, 20, 44))
        pi.location = (0.07 * (1 - slide), 0, 0)
        for p in posts:
            set_post(p, grow)
        shield.location = (0, 0, Z_FINAL + (Z_TOP - Z_FINAL) * (1 - drop))
        for o in [shield] + list(shield.children_recursive):
            o.hide_render = f < 19
        step = 0 if f < 10 else 1 if f < 19 else 2 if f < 46 else 3
        z = shield.location.z * 1000
        labels = []
        if step == 1:
            labels = [(K(21.5, 12.0, 14.0), "22 mm standoff", "accent", -70, -34)]
        if step == 2 and 26 <= f:
            labels = [(K(50.5, 12.0, 8.5), "40-pin header", "accent", 34, 26),
                      (K(26.0, 12.0, z - 18.67), "J30 socket", "accent", -40, -26)]
        if step == 3:
            labels = [(K(18.45, 68.4, z + 11), "J1 battery", "ok", -40, -26),
                      (K(50.5, 12.0, z - 9), "J30: 5 V to the Pi", "ok", 30, -30)]
        return step, f >= 52, labels

    render_all(sc, 60, state)


{"duo_s": duo_s, "uno_q": uno_q, "jetson": jetson, "pi5": pi5}[SCENE]()
