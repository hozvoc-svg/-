"""Procedural house build, start to finish (Blender Workbench, stylized 3D, 16:9).

The whole build is one timeline of events (stakes, excavation, rebar, concrete, every wall block, joists,
trusses, every roof tile, windows, plaster, landscaping). Each piece drops into place at its time.
Rendered as a time-lapse at RFPS frames per second of video with static "tripod" cameras that cut every
few minutes, then held to 30 fps in ffmpeg.

Usage (EGL_PLATFORM=surfaceless /opt/bpyenv/bin/python house.py ...):
  house.py info                      -> event counts and phase times
  house.py preview t=SEC[,SEC]       -> preview/t_<sec>.png
  house.py render a=SEC b=SEC        -> frames/######.jpg for that time span (resumable)
"""
import bpy, sys, os, math, random, json
from math import radians

TOTAL = float(os.environ.get('TOTAL', 7200))  # seconds of video
RFPS = 5                                       # rendered frames per video second
RES = (1920, 1080)
HERE = os.path.dirname(os.path.abspath(__file__))
rnd = random.Random(42)

# ---------------- palette ----------------
GRASS = (0.45, 0.68, 0.32); SOD = (0.40, 0.60, 0.28); DIRT = (0.42, 0.30, 0.20); DIRT2 = (0.34, 0.24, 0.16)
GRAVEL = (0.55, 0.55, 0.52); CONC = (0.68, 0.68, 0.66); WOOD = (0.66, 0.48, 0.28)
WOOD2 = (0.52, 0.36, 0.20); REBAR = (0.45, 0.22, 0.12); BLOCK = (0.80, 0.76, 0.68)
BLOCK2 = (0.74, 0.70, 0.62); TILE = (0.62, 0.20, 0.12); TILE2 = (0.55, 0.17, 0.10)
FRAME = (0.18, 0.19, 0.21); GLASS = (0.55, 0.75, 0.88); PLASTER = (0.95, 0.93, 0.88)
ACCENT = (0.32, 0.34, 0.38); STAKE = (0.85, 0.55, 0.15); STRING = (0.95, 0.20, 0.15)
LEAF = (0.22, 0.45, 0.20); LEAF2 = (0.30, 0.55, 0.25); TRUNK = (0.40, 0.28, 0.18)
STONE = (0.62, 0.60, 0.56); DOOR = (0.30, 0.20, 0.12); WARM = (1.0, 0.82, 0.45)
SKY_DAY = (0.55, 0.74, 0.92); SKY_DUSK = (0.16, 0.18, 0.32)
_mats = {}

def mat(rgb, metal=0.0, rough=0.6):
    k = (tuple(round(c, 3) for c in rgb), metal, rough)
    if k not in _mats:
        m = bpy.data.materials.new('m%d' % len(_mats)); m.diffuse_color = (*rgb, 1); m.metallic = metal; m.roughness = rough
        _mats[k] = m
    return _mats[k]

_meshes = {}
def unit_cube():
    if 'cube' not in _meshes:
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
        _meshes['cube'] = o.data; bpy.data.objects.remove(o)
    return _meshes['cube']

def unit_cyl(v=12):
    k = 'cyl%d' % v
    if k not in _meshes:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=1, vertices=v); o = bpy.context.object
        bpy.ops.object.shade_smooth(); _meshes[k] = o.data; bpy.data.objects.remove(o)
    return _meshes[k]

def unit_cone():
    if 'cone' not in _meshes:
        bpy.ops.mesh.primitive_cone_add(radius1=0.5, radius2=0, depth=1, vertices=16); o = bpy.context.object
        bpy.ops.object.shade_smooth(); _meshes['cone'] = o.data; bpy.data.objects.remove(o)
    return _meshes['cone']

def box(c, s, rgb, rot=(0, 0, 0), name='b', **kw):
    """Box by centre and size; one material per object (shared mesh data needs per-object material)."""
    o = bpy.data.objects.new(name, unit_cube()); bpy.context.collection.objects.link(o)
    o.location = c; o.scale = s; o.rotation_euler = [radians(a) for a in rot]
    _setmat(o, rgb, **kw); return o

def _setmat(o, rgb, **kw):
    if len(o.data.materials) == 0: o.data.materials.append(mat((1, 1, 1)))
    o.material_slots[0].link = 'OBJECT'
    o.material_slots[0].material = mat(rgb, **kw)

def cyl(c, r, h, rgb, rot=(0, 0, 0), v=12, **kw):
    o = bpy.data.objects.new('c', unit_cyl(v)); bpy.context.collection.objects.link(o)
    o.location = c; o.scale = (2 * r, 2 * r, h); o.rotation_euler = [radians(a) for a in rot]
    _setmat(o, rgb, **kw); return o

def cone(c, r, h, rgb, **kw):
    o = bpy.data.objects.new('k', unit_cone()); bpy.context.collection.objects.link(o)
    o.location = c; o.scale = (2 * r, 2 * r, h); _setmat(o, rgb, **kw); return o

def beam(p0, p1, w, h, rgb):
    """Rectangular beam between two points (x-z plane or any), w = width across, h = thickness."""
    import mathutils
    a, b = mathutils.Vector(p0), mathutils.Vector(p1); d = b - a
    o = box(tuple((a + b) / 2), (d.length, w, h), rgb)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = mathutils.Vector((1, 0, 0)).rotation_difference(d)
    return o

# ---------------- events ----------------
EV = []          # (weight, kind, payload)
def ev(weight, objs, mode='drop', **kw):
    EV.append(dict(w=weight, objs=objs if isinstance(objs, list) else [objs], mode=mode, **kw))

def build_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear(); _meshes.clear()
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.resolution_x, sc.render.resolution_y = RES
    sc.view_settings.view_transform = 'Standard'
    d = sc.display; d.render_aa = 'FXAA'; s = d.shading
    s.light = 'STUDIO'; s.color_type = 'MATERIAL'; s.show_shadows = True; s.shadow_intensity = 0.5
    s.show_cavity = True; s.cavity_type = 'BOTH'; s.cavity_ridge_factor = 0.8; s.cavity_valley_factor = 1.2
    s.show_specular_highlight = True; d.light_direction = (0.55, -0.45, 0.70); d.shadow_shift = 0.05; d.shadow_focus = 0.4
    w = bpy.data.worlds.new('w'); sc.world = w; w.color = SKY_DAY

    # ---- static world: lawn, distant trees, neighbour fence ----
    for i in range(60):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(28, 55); x, y = r * math.cos(a), r * math.sin(a)
        h = rnd.uniform(4, 9); cyl((x, y, h * 0.2), 0.25, h * 0.4, TRUNK); cone((x, y, h * 0.6), rnd.uniform(1.4, 2.4), h * 0.8, rnd.choice([LEAF, LEAF2]))

    W, D = 10.0, 8.0          # house footprint (outer)
    X0, Y0 = -W / 2, -D / 2
    T = 0.30                  # wall thickness
    FH = 2.75                 # floor height
    BL, BH = 0.50, 0.25       # block length/height

    # ---- P0: stakes + string lines ----
    stakes = [(X0 - 0.6, Y0 - 0.6), (X0 + W + 0.6, Y0 - 0.6), (X0 + W + 0.6, Y0 + D + 0.6), (X0 - 0.6, Y0 + D + 0.6)]
    for x, y in stakes: ev(6, box((x, y, 0.35), (0.06, 0.06, 0.7), STAKE))
    for i in range(4):
        (xa, ya), (xb, yb) = stakes[i], stakes[(i + 1) % 4]
        ev(5, beam((xa, ya, 0.6), (xb, yb, 0.6), 0.012, 0.012, STRING), 'grow', remove_at='P3')

    EV.append(dict(w=0, objs=[], mode='marker', name='C_EXCAVATION'))
    # ---- P1: excavation (pit 0.6 m deep in 6 layers) + spoil piles ----
    PW, PD = W + 1.2, D + 1.2
    # lawn with a hole where the pit goes
    for c, s_ in (((0, PD / 2 + 30, -0.05), (120, 60, 0.1)), ((0, -PD / 2 - 30, -0.05), (120, 60, 0.1)),
                  ((PW / 2 + 30, 0, -0.05), (60, PD, 0.1)), ((-PW / 2 - 30, 0, -0.05), (60, PD, 0.1))):
        box(c, s_, GRASS, name='lawn')
    layers = []
    for k in range(6):
        z = -0.05 - 0.1 * k
        layers.append(box((0, 0, z), (PW, PD, 0.1), SOD if k == 0 else (DIRT if k % 2 else DIRT2)))
    pit = box((0, 0, -0.62), (PW, PD, 0.04), DIRT2)          # pit floor (always there under the layers)
    for o in layers: o.location.z += 0.0
    for k, o in enumerate(layers): ev(30, o, 'remove')
    for i in range(10):
        ev(4, cone((X0 + W + 4.5 + rnd.uniform(-1, 1), Y0 + rnd.uniform(0, D), 0.0), rnd.uniform(1.0, 1.6), rnd.uniform(0.6, 1.1), DIRT), 'rise')
    # pit walls (dirt sides visible)
    for (c, s) in (((0, -PD / 2, -0.3), (PW, 0.02, 0.6)), ((0, PD / 2, -0.3), (PW, 0.02, 0.6)),
                   ((-PW / 2, 0, -0.3), (0.02, PD, 0.6)), ((PW / 2, 0, -0.3), (0.02, PD, 0.6))):
        box(c, s, DIRT2)

    EV.append(dict(w=0, objs=[], mode='marker', name='C_FOUNDATION'))
    # ---- P2: gravel bed + formwork boards ----
    ev(40, box((0, 0, -0.55), (PW - 0.1, PD - 0.1, 0.12), GRAVEL), 'rise')
    boards = []
    for side in range(4):
        n = 12 if side % 2 == 0 else 9
        for i in range(n):
            if side % 2 == 0:
                L = (W + 0.4) / n; x = X0 - 0.2 + L * (i + 0.5); y = Y0 - 0.22 if side == 0 else Y0 + D + 0.22
                o = box((x, y, -0.3), (L - 0.02, 0.04, 0.4), WOOD)
            else:
                L = (D + 0.4) / n; y = Y0 - 0.2 + L * (i + 0.5); x = X0 + W + 0.22 if side == 1 else X0 - 0.22
                o = box((x, y, -0.3), (0.04, L - 0.02, 0.4), WOOD)
            boards.append(o); ev(3, o, remove_at='P5')
    EV.append(dict(w=0, objs=[], mode='marker', name='P3'))

    # ---- P3: rebar grid ----
    for i in range(int(W / 0.4) + 1):
        x = X0 + 0.1 + i * (W - 0.2) / int(W / 0.4)
        ev(2, cyl((x, 0, -0.38), 0.012, D - 0.2, REBAR, rot=(90, 0, 0), v=6, metal=0.5))
    for j in range(int(D / 0.4) + 1):
        y = Y0 + 0.1 + j * (D - 0.2) / int(D / 0.4)
        ev(2, cyl((0, y, -0.36), 0.012, W - 0.2, REBAR, rot=(0, 90, 0), v=6, metal=0.5))

    # ---- P4: concrete pour ----
    slab = box((0, 0, -0.29), (W + 0.4, D + 0.4, 0.42), CONC)
    ev(70, slab, 'rise')
    EV.append(dict(w=0, objs=[], mode='marker', name='P5'))
    gx, gy = (PW - (W + 0.4)) / 2, (PD - (D + 0.4)) / 2
    for c, s_ in (((0, -(D + 0.4) / 2 - gy / 2, -0.3), (PW, gy, 0.6)), ((0, (D + 0.4) / 2 + gy / 2, -0.3), (PW, gy, 0.6)),
                  ((-(W + 0.4) / 2 - gx / 2, 0, -0.3), (gx, D + 0.4, 0.6)), (((W + 0.4) / 2 + gx / 2, 0, -0.3), (gx, D + 0.4, 0.6))):
        ev(8, box(c, s_, DIRT), 'rise')
    ev(10, [], 'wait')

    # ---- tower crane (appears after the slab, slowly slewing, leaves before landscaping) ----
    CR = (-W / 2 - 4.5, D / 2 + 3.5); YEL = (0.95, 0.72, 0.10)
    crane = [box((CR[0], CR[1], 0.3), (2.0, 2.0, 0.6), CONC)]
    for k in range(9):
        crane.append(box((CR[0], CR[1], 0.6 + k * 1.4 + 0.7), (0.9, 0.9, 1.38), YEL if k % 2 == 0 else (0.88, 0.64, 0.08)))
    top = 0.6 + 9 * 1.4
    jib = bpy.data.objects.new('jib', None); bpy.context.collection.objects.link(jib); jib.location = (CR[0], CR[1], top)
    parts = [box((CR[0], CR[1], top + 0.4), (1.2, 1.2, 0.8), (0.25, 0.27, 0.30)),
             box((CR[0] - 6.5, CR[1], top + 1.0), (14.0, 0.6, 0.6), YEL),
             box((CR[0] + 3.0, CR[1], top + 1.0), (5.0, 0.6, 0.6), YEL),
             box((CR[0] + 4.8, CR[1], top + 0.5), (1.4, 1.0, 1.0), CONC),
             cyl((CR[0] - 9.0, CR[1], top - 3.0), 0.02, 7.6, (0.1, 0.1, 0.1)),
             box((CR[0] - 9.0, CR[1], top - 6.9), (0.5, 0.5, 0.3), (0.85, 0.2, 0.1))]
    for p in parts:
        p.parent = jib; p.matrix_parent_inverse = jib.matrix_world.inverted()
    crane += parts
    ev(30, crane, 'show', remove_at='P9')
    EV.append(dict(w=0, objs=[], mode='crane', jib=jib))

    # ---- walls: running bond blocks with openings ----
    openings = {  # side: list of (u0, u1, z0, z1) along the side, measured from the side start
        0: [(4.4, 5.6, 0.0, 2.1), (1.2, 2.8, 0.9, 2.1), (7.2, 8.8, 0.9, 2.1),
            (1.2, 2.8, FH + 0.9, FH + 2.1), (4.2, 5.8, FH + 0.9, FH + 2.1), (7.2, 8.8, FH + 0.9, FH + 2.1)],
        1: [(2.5, 4.0, 0.9, 2.1), (2.5, 4.0, FH + 0.9, FH + 2.1)],
        2: [(1.5, 3.0, 0.9, 2.1), (6.0, 8.5, 0.0, 2.1), (1.5, 3.0, FH + 0.9, FH + 2.1), (6.5, 8.0, FH + 0.9, FH + 2.1)],
        3: [(3.0, 5.0, 0.9, 2.1), (3.0, 5.0, FH + 0.9, FH + 2.1)],
    }
    sides = [((X0, Y0), (1, 0), W), ((X0 + W, Y0), (0, 1), D), ((X0 + W, Y0 + D), (-1, 0), W), ((X0, Y0 + D), (0, -1), D)]
    Z0 = -0.08

    def in_open(side, u0, u1, z0, z1):
        for a, b, c, d2 in openings[side]:
            if u1 > a + 0.01 and u0 < b - 0.01 and z1 > c + 0.01 and z0 < d2 - 0.01: return True
        return False

    def course(k, floor):
        z0 = floor * FH + k * BH; zc = Z0 + z0 + BH / 2
        for si, ((sx, sy), (dx, dy), L) in enumerate(sides):
            off = (BL / 2 if (k + si) % 2 else 0.0)
            u = -off
            while u < L - 0.001:
                u0, u1 = max(u, 0.0), min(u + BL, L)
                if u1 - u0 > 0.05 and not in_open(si, u0, u1, z0, z0 + BH):
                    um = (u0 + u1) / 2; nx, ny = dy, -dx   # inward normal is (-dy, dx); centre half a wall inside
                    cx = sx + dx * um - nx * T / 2; cy = sy + dy * um - ny * T / 2
                    if dx: s = (u1 - u0 - 0.012, T, BH - 0.012)
                    else: s = (T, u1 - u0 - 0.012, BH - 0.012)
                    ev(1, box((cx, cy, zc), s, BLOCK if rnd.random() < 0.6 else BLOCK2))
                u += BL

    def lintels(floor):
        for si, ((sx, sy), (dx, dy), L) in enumerate(sides):
            for a, b, c, d2 in openings[si]:
                if not (floor * FH <= c < (floor + 1) * FH): continue
                um = (a + b) / 2; nx, ny = dy, -dx
                cx = sx + dx * um - nx * T / 2; cy = sy + dy * um - ny * T / 2
                s = (b - a + 0.5, T, 0.2) if dx else (T, b - a + 0.5, 0.2)
                ev(6, box((cx, cy, Z0 + d2 + 0.1), s, CONC))

    ncourse = int(FH / BH)
    EV.append(dict(w=0, objs=[], mode='marker', name='C_WALLS1'))
    for k in range(ncourse):
        course(k, 0)
        if k == int(2.1 / BH): lintels(0)
    EV.append(dict(w=0, objs=[], mode='marker', name='C_FLOOR'))
    # floor joists + slab
    for i in range(17):
        x = X0 + 0.3 + i * (W - 0.6) / 16
        ev(5, box((x, 0, Z0 + FH - 0.12), (0.12, D - 0.2, 0.24), WOOD))
    ev(40, box((0, 0, Z0 + FH - 0.02), (W - 2 * T - 0.02, D - 2 * T - 0.02, 0.06), WOOD2), 'rise')
    for k in range(ncourse):
        course(k, 1)
        if k == int(2.1 / BH): lintels(1)
    EV.append(dict(w=0, objs=[], mode='marker', name='C_GABLES'))
    # gables (blocks stepping in towards the ridge, along x-ends)
    RH = 2.4; ztop = Z0 + 2 * FH
    gk = int(RH / BH)
    for k in range(gk):
        half = (D / 2) * (1 - (k + 0.5) / gk)
        if half < 0.2: break
        for x in (X0 + T / 2, X0 + W - T / 2):
            u = -half
            while u < half - 0.05:
                u1 = min(u + BL, half)
                ev(1, box((x, (u + u1) / 2, ztop + k * BH + BH / 2), (T, u1 - u - 0.012, BH - 0.012), BLOCK))
                u += BL

    EV.append(dict(w=0, objs=[], mode='marker', name='C_ROOF'))
    # ---- roof: trusses, battens, tiles ----
    ov = 0.45  # overhang
    ridge = ztop + RH
    for i in range(17):
        x = X0 + 0.15 + i * (W - 0.3) / 16
        objs = [beam((x, -D / 2 - ov, ztop - 0.05), (x, D / 2 + ov, ztop - 0.05), 0.08, 0.16, WOOD),
                beam((x, -D / 2 - ov, ztop + 0.0), (x, 0, ridge), 0.08, 0.16, WOOD),
                beam((x, D / 2 + ov, ztop + 0.0), (x, 0, ridge), 0.08, 0.16, WOOD),
                beam((x, 0, ztop), (x, 0, ridge), 0.06, 0.1, WOOD)]
        ev(8, objs)
    slope = math.atan2(RH, D / 2 + ov); rl = math.hypot(RH, D / 2 + ov)
    for sgn in (-1, 1):
        for j in range(12):
            f = (j + 0.5) / 12; y = sgn * (D / 2 + ov) * (1 - f); z = ztop + RH * f + 0.12
            ev(3, box((0, y, z), (W + 2 * ov, 0.05, 0.03), WOOD2, rot=(sgn * -math.degrees(slope) * 0 , 0, 0)))
    tw, tl = 0.32, 0.42
    rows = int(rl / (tl * 0.8)); cols = int((W + 2 * ov) / tw)
    for sgn in (-1, 1):
        for j in range(rows):
            f = (j + 0.5) / rows
            y = sgn * (D / 2 + ov) * (1 - f); z = ztop + RH * f + 0.2
            for i in range(cols):
                x = -(W + 2 * ov) / 2 + tw * (i + 0.5)
                ev(0.6, box((x, y, z), (tw - 0.02, tl, 0.05), TILE if rnd.random() < 0.7 else TILE2,
                            rot=(sgn * math.degrees(slope), 0, 0)))
    ev(20, box((0, 0, ridge + 0.2), (W + 2 * ov, 0.3, 0.12), TILE2))

    EV.append(dict(w=0, objs=[], mode='marker', name='C_WINDOWS'))
    # ---- windows, doors ----
    for si, ((sx, sy), (dx, dy), L) in enumerate(sides):
        for a, b, c, d2 in openings[si]:
            um = (a + b) / 2; nx, ny = dy, -dx
            cx = sx + dx * um - nx * T / 2; cy = sy + dy * um - ny * T / 2
            zc = Z0 + (c + d2) / 2
            door = c < 0.1
            s_fr = (b - a, T * 0.5, d2 - c) if dx else (T * 0.5, b - a, d2 - c)
            s_gl = (b - a - 0.16, T * 0.3, d2 - c - 0.16) if dx else (T * 0.3, b - a - 0.16, d2 - c - 0.16)
            ev(6, [box((cx, cy, zc), s_fr, FRAME), box((cx, cy, zc), s_gl, DOOR if door else GLASS, rough=0.1)])

    EV.append(dict(w=0, objs=[], mode='marker', name='C_PLASTER'))
    # ---- plaster (each wall face, both floors) ----
    for si, ((sx, sy), (dx, dy), L) in enumerate(sides):
        for fl in (0, 1):
            nx, ny = dy, -dx
            cx = sx + dx * L / 2 + nx * 0.012; cy = sy + dy * L / 2 + ny * 0.012
            s = (L, 0.02, FH) if dx else (0.02, L, FH)
            o = box((cx, cy, Z0 + fl * FH + FH / 2), s, PLASTER)
            # cut window holes out of the plaster
            for a, b, c, d2 in openings[si]:
                if not (fl * FH <= c < (fl + 1) * FH): continue
                um = (a + b) / 2
                hc = (sx + dx * um, sy + dy * um, Z0 + (c + d2) / 2)
                hs = (b - a, 1.0, d2 - c) if dx else (1.0, b - a, d2 - c)
                h = box(hc, hs, PLASTER); h.hide_render = True; h.hide_viewport = True
                m = o.modifiers.new('h', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = h; m.solver = 'FLOAT'
            ev(25, o, 'paint')
    ev(10, box((0, Y0 - 0.02, Z0 + FH + 0.04), (W + 0.06, 0.04, 0.2), ACCENT))   # floor band

    EV.append(dict(w=0, objs=[], mode='marker', name='P9'))
    # ---- landscaping ----
    EV.append(dict(w=0, objs=[], mode='marker', name='C_LANDSCAPE'))

    for i in range(14):
        ev(3, box((0, Y0 - 0.8 - i * 0.55, 0.01), (1.1, 0.45, 0.06), STONE))
    for i in range(36):
        x = -14 + i * 0.8
        ev(1.5, box((x, Y0 - 9, 0.5), (0.08, 0.08, 1.0), WOOD))
    ev(8, box((0, Y0 - 9, 0.8), (28.8, 0.04, 0.12), WOOD))
    ev(8, box((0, Y0 - 9, 0.35), (28.8, 0.04, 0.12), WOOD))
    for (x, y) in ((-8, -6), (8, -7), (-9, 5), (9, 6), (-4, -8), (5, 9)):
        ev(6, [cyl((x, y, 0.8), 0.15, 1.6, TRUNK), cone((x, y, 2.6), 1.1, 2.6, LEAF2)], 'rise')
    for (x, y) in ((-1.0, Y0 - 1.2), (1.0, Y0 - 1.2)):
        ev(4, [cyl((x, y, 0.5), 0.05, 1.0, FRAME), box((x, y, 1.05), (0.18, 0.18, 0.18), WARM)])
    ev(20, [], 'wait')
    return sc

# ---------------- timeline ----------------
def schedule(total=TOTAL):
    """Scale event weights to the video length; continuous events keep their weight share."""
    intro, outro = 25.0, 60.0
    work = total - intro - outro
    W = sum(e['w'] for e in EV)
    t = intro; times = {}
    for e in EV:
        dur = work * e['w'] / W
        e['t0'] = t; e['t1'] = t + dur; t += dur
        if e['mode'] == 'marker': times[e['name']] = t
    return times

def frame(t): return int(round(t * RFPS)) + 1

def animate(sc):
    times = schedule()
    for e in EV:
        f0, f1 = frame(e['t0']), max(frame(e['t0']) + 1, frame(e['t1']))
        for o in e['objs']:
            m = e['mode']
            if m == 'show':
                o.hide_render = True; o.keyframe_insert('hide_render', frame=f0 - 1)
                o.hide_render = False; o.keyframe_insert('hide_render', frame=f0)
            if m in ('drop', 'grow', 'rise', 'paint'):
                o.hide_render = True; o.keyframe_insert('hide_render', frame=f0 - 1)
                o.hide_render = False; o.keyframe_insert('hide_render', frame=f0)
                if m == 'drop':
                    z = o.location.z; o.location.z = z + 0.5; o.keyframe_insert('location', index=2, frame=f0)
                    o.location.z = z; o.keyframe_insert('location', index=2, frame=min(f0 + 2, f1))
                elif m in ('rise', 'grow', 'paint'):
                    s = tuple(o.scale); ax = 2 if m in ('rise', 'paint') else 0
                    o.scale[ax] = s[ax] * 0.02; o.keyframe_insert('scale', index=ax, frame=f0)
                    o.scale[ax] = s[ax]; o.keyframe_insert('scale', index=ax, frame=f1)
                    if m in ('rise', 'paint'):
                        z = o.location.z; h = s[2]; o.location.z = z - h / 2 * 0.98; o.keyframe_insert('location', index=2, frame=f0)
                        o.location.z = z; o.keyframe_insert('location', index=2, frame=f1)
            elif m == 'remove':
                s = o.scale[2]; z = o.location.z
                o.keyframe_insert('scale', index=2, frame=f0); o.keyframe_insert('location', index=2, frame=f0)
                o.scale[2] = s * 0.01; o.location.z = z + s / 2; o.keyframe_insert('scale', index=2, frame=f1)
                o.keyframe_insert('location', index=2, frame=f1)
                o.hide_render = False; o.keyframe_insert('hide_render', frame=f1 - 1)
                o.hide_render = True; o.keyframe_insert('hide_render', frame=f1)
            if e.get('remove_at') in times:
                fr = frame(times[e['remove_at']] + 20)
                o.hide_render = False; o.keyframe_insert('hide_render', frame=fr - 1)
                o.hide_render = True; o.keyframe_insert('hide_render', frame=fr)
    for a in bpy.data.actions:
        for fc in _fc(a):
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT' if fc.data_path == 'hide_render' else 'LINEAR'
    for e in EV:
        if e['mode'] == 'crane':
            j = e['jib']; j.rotation_euler[2] = 0.0; j.keyframe_insert('rotation_euler', index=2, frame=1)
            for k in range(1, int(TOTAL / 40) + 1):
                j.rotation_euler[2] = radians(70 * math.sin(k * 0.9)); j.keyframe_insert('rotation_euler', index=2, frame=frame(k * 40))
    # dusk at the end
    w = sc.world; w.color = SKY_DAY; w.keyframe_insert('color', frame=frame(TOTAL - 60))
    w.color = SKY_DUSK; w.keyframe_insert('color', frame=frame(TOTAL - 15))
    return times

def _fc(a):
    try: return list(a.fcurves)
    except AttributeError:
        out = []
        for l in a.layers:
            for s in l.strips:
                for b in s.channelbags: out += list(b.fcurves)
        return out

# ---------------- cameras: static tripods, cut every few minutes, chosen by phase ----------------
CAMS = {
    'wide':   ((11, -12.5, 6.5), (0, 0, 2.0), 30),
    'wide2':  ((-12, -10, 5.5), (0, 0, 2.0), 30),
    'back':   ((10, 11.5, 6.0), (0, 0, 2.2), 30),
    'top':    ((0.5, -4, 19), (0, 0, 0), 28),
    'corner': ((8, -8, 3.0), (3, -2, 1.5), 30),
    'low':    ((-6, -10, 0.8), (0, 0, 2.8), 24),
    'pit':    ((7, -8, 4.5), (0, 0, -0.4), 28),
    'roof':   ((9, -8, 10), (0, 0, 6.0), 32),
    'street': ((0, -17, 1.8), (0, 0, 3.0), 32),
}

def cam_plan(times):
    """List of (t0, t1, cam) covering the whole video, ~150 s per shot, picked to suit the phase."""
    plan = []; t = 0.0; seq_by_phase = [
        (times.get('P3', 900), ['wide', 'pit', 'top', 'wide2']),
        (times.get('P5', 1800), ['corner', 'top', 'pit', 'wide']),
        (TOTAL * 0.70, ['wide', 'corner', 'low', 'wide2', 'back', 'top']),
        (TOTAL * 0.88, ['roof', 'wide', 'back', 'top', 'wide2']),
        (TOTAL, ['street', 'wide', 'low', 'wide2', 'back', 'street']),
    ]
    i = 0
    for end, seq in seq_by_phase:
        while t < end - 1:
            d = min(150.0, end - t); plan.append((t, t + d, seq[i % len(seq)])); t += d; i += 1
    return plan

def setup_cameras(sc, times):
    import mathutils
    plan = cam_plan(times)
    cams = {}
    for name, (loc, look, lens) in CAMS.items():
        cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 400
        c = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(c)
        c.location = loc; d = mathutils.Vector(look) - mathutils.Vector(loc)
        c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); cams[name] = c
    for t0, t1, name in plan:
        m = sc.timeline_markers.new(name, frame=frame(t0)); m.camera = cams[name]
    sc.camera = cams[plan[0][2]]
    return plan

def build():
    sc = build_scene(); times = animate(sc); plan = setup_cameras(sc, times)
    sc.frame_start, sc.frame_end = 1, frame(TOTAL)
    return sc, times, plan

if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    cmd = args[0]; opts = dict(a.split('=') for a in args[1:])
    sc, times, plan = build()
    if cmd == 'info':
        n = sum(len(e['objs']) for e in EV)
        print('events', len(EV), 'objects', n, 'phases', {k: round(v) for k, v in times.items()})
        print('frames', frame(TOTAL), 'shots', len(plan))
        json.dump([(round(a), round(b), c) for a, b, c in plan], open(f'{HERE}/cam_plan.json', 'w'))
        json.dump({k: round(v, 1) for k, v in times.items()}, open(f'{HERE}/phases.json', 'w'), indent=1)
    elif cmd == 'preview':
        os.makedirs(f'{HERE}/preview', exist_ok=True)
        for t in opts['t'].split(','):
            sc.frame_set(frame(float(t))); sc.render.filepath = f'{HERE}/preview/t_{int(float(t)):05d}.png'
            bpy.ops.render.render(write_still=True)
    elif cmd == 'stills':
        # Showcase stills of the finished house (day, golden hour, night with lit windows), 2560x1440.
        import mathutils
        os.makedirs(f'{HERE}/stills', exist_ok=True)
        sc.frame_set(frame(TOTAL - 62)); w = sc.world; w.animation_data_clear()
        sc.render.resolution_x, sc.render.resolution_y = 2560, 1440
        sc.display.render_aa = '8'; sc.render.image_settings.file_format = 'PNG'
        objs = [o for o in sc.objects if o.type == 'MESH' and o.material_slots and o.material_slots[0].material]
        def is_col(m, rgb): return all(abs(a - b) < 0.01 for a, b in zip(m.diffuse_color[:3], rgb))
        for o in objs:   # glass sat hidden inside the frame box: bring it forward so the panes show
            if is_col(o.material_slots[0].material, GLASS):
                i = 0 if o.scale[0] < o.scale[1] else 1; o.scale[i] *= 1.9
        mats = {m: tuple(m.diffuse_color) for m in bpy.data.materials}
        def mood(name):
            for m, c in mats.items():
                r, g, b, a = c
                glow = any(all(abs(x - y) < 0.01 for x, y in zip(c[:3], k)) for k in (GLASS, WARM))
                if name == 'day': m.diffuse_color = c
                elif name == 'golden': m.diffuse_color = (min(1, r * 1.06), g * 0.93, b * 0.78, a)
                elif glow: m.diffuse_color = (1.0, 0.80, 0.42, a)
                else: m.diffuse_color = (r * 0.03, g * 0.035, b * 0.06, a)
            w.color = {'day': SKY_DAY, 'golden': (0.96, 0.70, 0.50), 'night': (0.025, 0.035, 0.09)}[name]
            sc.display.shading.cavity_type = 'BOTH'
        cd = bpy.data.cameras.new('show'); cam = bpy.data.objects.new('show', cd); sc.collection.objects.link(cam)
        sc.timeline_markers.clear(); sc.camera = cam
        SHOTS = [('day', (0, -17, 1.8), (0, 0, 3.2), 32), ('day', (11, -12.5, 6.5), (0, 0, 2.6), 30),
                 ('day', (-13, -9, 4.5), (0, 0, 2.8), 30), ('day', (10, 11.5, 6.0), (0, 0, 2.6), 30),
                 ('day', (15, -15, 14), (0, 0, 2.0), 28), ('day', (5, -8.5, 1.0), (0, 0, 3.6), 22),
                 ('golden', (-15, -3, 3.5), (0, 0, 3.0), 30), ('golden', (13, -7, 3.2), (0, 0, 3.0), 30),
                 ('golden', (0, -17, 1.8), (0, 0, 3.2), 32), ('night', (0, -17, 1.8), (0, 0, 3.2), 32),
                 ('night', (11, -12.5, 6.5), (0, 0, 2.6), 30), ('night', (-13, -9, 4.5), (0, 0, 2.8), 30)]
        only = opts.get('only')
        for i, (md, loc, look, lens) in enumerate(SHOTS):
            if only is not None and str(i) not in only.split(','): continue
            mood(md); cd.lens = lens; cd.clip_end = 400; cam.location = loc
            cam.rotation_euler = (mathutils.Vector(look) - mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
            sc.render.filepath = f'{HERE}/stills/{i:02d}_{md}.png'; bpy.ops.render.render(write_still=True)
    elif cmd == 'render':
        os.makedirs(f'{HERE}/frames', exist_ok=True)
        # JPEG q95 (~150 KB) instead of PNG (~2.5 MB): the disk allowance cannot hold 36k PNGs
        sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95
        a, b = frame(float(opts['a'])), min(frame(float(opts['b'])), frame(TOTAL))
        for f in range(a, b + 1):
            out = f'{HERE}/frames/{f:06d}.jpg'
            if os.path.exists(out) or os.path.exists(out[:-3] + 'png') or os.path.exists(f'{HERE}/chunks/{(f - 1) // 1000:03d}.mp4'): continue
            sc.frame_set(f); sc.render.filepath = out; bpy.ops.render.render(write_still=True)
        print('DONE', a, b)
