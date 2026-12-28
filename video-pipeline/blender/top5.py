"""Top-5 tallest buildings (completed, 2026) side by side at real scale, night city, blue hour.  Cycles CPU.

usage: <bpy python> top5.py <outdir> [--fps 12|24] [--frame N | --frames A-B] [--res W] [--samples S]
Reuses materials / sky / render setup from city_v2.py (same look).  15 s:
  shot A 0-11.5 s : lateral truck along the row, #5 -> #1, each tower centred at t = 2, 4, 6, 8, 10 s
  shot B 11.5-15 s: wide reveal of all five, slow pull-back, smooth stop
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "city_v2.py")).read()
def part(a, b=None):
    i = SRC.index(a); j = SRC.index(b, i) if b else len(SRC); return SRC[i:j]

exec(SRC[:SRC.index("HERO = bc(-1, 5)")], globals())          # imports, materials, geometry helpers, hero_tower
import bmesh, mathutils
from math import sin, cos, pi, radians, exp
TOTAL_S = 15.0; NF = int(TOTAL_S * FPS)
T_SPLIT = 11.5
small_objs, cars = [], []

GOLD = mat_emit("gold_glow", (1.0, 0.72, 0.32), 6.0)
CLOCK = mat_emit("clockface", (0.92, 0.97, 1.0), 3.5)
CLOCKG = mat_emit("clockgreen", (0.15, 1.0, 0.45), 5.0)
HANDS = mat_simple("hands", (0.02, 0.02, 0.025), 0.6)
TOPW = mat_emit("crown_warm", (1.0, 0.78, 0.5), 2.2)
WARM = mat_emit("warm_band", (1.0, 0.7, 0.38), 7.0)

ROW_Y = bc(0, 5)[1]
XS = [bc(i, 5)[0] for i in (-2, -1, 0, 1, 2)]              # #5 .. #1, one block (130 m) apart
TOWER_BLOCKS = {(i, j) for i in range(-2, 3) for j in (4, 5, 6)}


def loft(name, mat, params, plan, levels, cap=True):
    """plan(t) -> closed polygon at height fraction t; levels = list of (z, t)."""
    bm = bmesh.new()
    rings = [[bm.verts.new((x, y, z)) for x, y in plan(t)] for z, t in levels]
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap: bm.faces.new(rings[-1])
    return obj(name, mesh_from_bm(name, bm), mat, params)


def spire(name, x, y, z0, z1, r0, r1, mat):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, segments=16, radius1=r0, radius2=r1, depth=z1 - z0, cap_ends=True,
                          matrix=mathutils.Matrix.Translation((x, y, (z0 + z1) / 2)))
    obj(name, mesh_from_bm(name, bm), mat)


# ---------------------------------------------------------------- #5 Ping An Finance Centre, Shenzhen (599 m)
def ping_an(cx, cy):
    H = 555.0
    def plan(t, s0=1.0):
        s = (1.0 - 0.22 * t) * s0
        return chamfer_rect(cx, cy, 62 * s, 62 * s, 11 * s)
    lv = [(H * k / 40, k / 40) for k in range(41)]
    loft("pingan", FACADE, (0.5, 0.25, 0.55, 0.0), plan, lv)
    # crown: tapering steps to the tip
    bm = bmesh.new(); z = H
    for k, s in enumerate((0.74, 0.62, 0.5, 0.38, 0.27)):
        bm_prism(bm, chamfer_rect(cx, cy, 62 * s, 62 * s, 10 * s), z, z + 7); z += 7
    obj("pingan_crown", mesh_from_bm("pingan_crown", bm), FIN)
    spire("pingan_tip", cx, cy, z, 599.0, 6.0, 2.0, SPIRE)
    # 8 stainless corner piers running the full height
    bmf = bmesh.new()
    for k in range(40):
        z0, z1 = H * k / 40, H * (k + 1) / 40; s = 1.0 - 0.22 * (k + 0.5) / 40
        hw = 31 * s
        for sx in (-1, 1):
            for sy in (-1, 1):
                for ax in (0, 1):
                    px = cx + sx * (hw - (5.5 * s if ax else 0)); py = cy + sy * (hw - (0 if ax else 5.5 * s))
                    bm_box(bmf, px - 1.4, py - 1.4, z0, px + 1.4, py + 1.4, z1)
    obj("pingan_piers", mesh_from_bm("pingan_piers", bmf), FIN)
    aviation([(cx, cy, 600.0), (cx + 20, cy + 20, H + 1), (cx - 20, cy - 20, H + 1)])


# ---------------------------------------------------------------- #4 Abraj Al-Bait Clock Tower, Makkah (601 m)
def abraj(cx, cy):
    bm = bmesh.new()
    bm_box(bm, cx - 58, cy - 62, 0, cx + 58, cy + 62, 80)                       # podium
    obj("abraj_podium", mesh_from_bm("abraj_podium", bm), FACADE, (0.75, 0.4, 0.4, 1.0))
    for i, (ox, oy, h) in enumerate([(-42, 44, 240), (42, 44, 250), (-42, -46, 230), (42, -46, 236), (0, 50, 270)]):
        tiered_tower(f"abraj_side{i}", cx + ox, cy + oy, h,
                     lambda s, x=cx + ox, y=cy + oy: chamfer_rect(x, y, 30 * s, 28 * s, 3 * s), [(0, 1), (0.9, 0.85)], (0.7, 0.35, 0.45, 1.0), 12)
    # main shaft + clock block
    bm = bmesh.new()
    bm_box(bm, cx - 34, cy - 34, 0, cx + 34, cy + 34, 383)
    obj("abraj_shaft", mesh_from_bm("abraj_shaft", bm), FACADE, (0.65, 0.35, 0.45, 1.0))
    bm = bmesh.new()
    bm_box(bm, cx - 40, cy - 40, 383, cx + 40, cy + 40, 452)
    obj("abraj_clockblock", mesh_from_bm("abraj_clockblock", bm), MECH)
    zc = 417.5; R = 21.5
    for k in range(4):                                                           # 4 faces, 43 m diameter
        a = k * pi / 2; nx_, ny_ = cos(a), sin(a); tx, ty = -ny_, nx_
        c = mathutils.Vector((cx + nx_ * 40.3, cy + ny_ * 40.3, zc))
        rot = mathutils.Matrix.Rotation(pi / 2, 4, "Y") if abs(nx_) > 0.5 else mathutils.Matrix.Rotation(pi / 2, 4, "X")
        for rad, mat, off in ((R + 2.2, CLOCKG, 0.0), (R, CLOCK, 0.15)):
            bm = bmesh.new()
            bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=rad,
                                    matrix=mathutils.Matrix.Translation(c + mathutils.Vector((nx_, ny_, 0)) * off) @ rot)
            obj("clock", mesh_from_bm("clock", bm), mat)
        bm = bmesh.new()                                                         # hands (10:10)
        for ang, L, w in ((radians(60), 15, 1.6), (radians(-60), 19, 1.1)):
            ux, uz = sin(ang), cos(ang)
            p0 = c + mathutils.Vector((nx_ * 0.4, ny_ * 0.4, 0))
            perp = mathutils.Vector((tx * uz, ty * uz, -ux)) * (w / 2)
            dirv = mathutils.Vector((tx * ux, ty * ux, uz)) * L
            vs = [bm.verts.new(p0 - perp), bm.verts.new(p0 + perp), bm.verts.new(p0 + perp + dirv), bm.verts.new(p0 - perp + dirv)]
            bm.faces.new(vs)
        obj("hands", mesh_from_bm("hands", bm), HANDS)
    # crown: stepped octagonal tiers (stone) with ribs, warm-lit bands and a balcony ring under each step
    bm = bmesh.new(); bmr = bmesh.new(); bml = bmesh.new(); z = 452.0
    for s_, h_ in ((36, 16), (31, 15), (26, 15), (20, 14), (14, 12), (9, 10)):
        bm_prism(bm, ngon(cx, cy, s_, 8, pi / 8), z, z + h_)
        bm_prism(bml, ngon(cx, cy, s_ + 0.6, 8, pi / 8), z + h_ - 1.6, z + h_ - 0.4)          # lit band
        bm_prism(bmr, ngon(cx, cy, s_ + 1.4, 8, pi / 8), z - 0.2, z + 0.9)                    # balcony slab
        for x_, y_ in ngon(cx, cy, s_ + 0.5, 8, pi / 8):                                      # corner ribs
            bm_box(bmr, x_ - 0.7, y_ - 0.7, z, x_ + 0.7, y_ + 0.7, z + h_ - 1.6)
        z += h_
    obj("abraj_crown", mesh_from_bm("abraj_crown", bm), TOPW)
    obj("abraj_ribs", mesh_from_bm("abraj_ribs", bmr), FIN)
    obj("abraj_bands", mesh_from_bm("abraj_bands", bml), WARM)
    # crescent (gold, horns up, 1.5x), sits on the spire; horn tips at 601 m
    RO, WD, C = 11.0, 3.9, 595.5
    spire("abraj_spire", cx, cy, z, C - RO + 1.2, 4.5, 2.4, GOLD)
    bm = bmesh.new()
    for k in range(40):
        a0 = radians(60 + 240 * k / 40); a1 = radians(60 + 240 * (k + 1) / 40)
        w0 = WD * sin((a0 - radians(60)) / 240 * 180 / 180 * pi * 0 + (a0 - radians(60)) * 180 / 240); w1 = WD * sin((a1 - radians(60)) * 180 / 240)
        w0 = max(w0, 0.35); w1 = max(w1, 0.35)
        q = [(cx + RO * sin(a0), C + RO * cos(a0)), (cx + RO * sin(a1), C + RO * cos(a1)),
             (cx + (RO - w1) * sin(a1), C + (RO - w1) * cos(a1)), (cx + (RO - w0) * sin(a0), C + (RO - w0) * cos(a0))]
        ring = [bm.verts.new((x, cy - 1.2, z_)) for x, z_ in q] + [bm.verts.new((x, cy + 1.2, z_)) for x, z_ in q]
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
            bm.faces.new([ring[i] for i in f])
    obj("crescent", mesh_from_bm("crescent", bm), GOLD)
    aviation([(cx - 34, cy - 34, 384), (cx + 34, cy + 34, 384)])


# ---------------------------------------------------------------- #3 Shanghai Tower (632 m)
def shanghai(cx, cy):
    H = 632.0; n = 72
    def plan(t):
        R = 40.0 * (1 - 0.42 * t) - 6.0 * max(0.0, t - 0.9) / 0.1
        tw = radians(120) * t
        pts = []
        for k in range(n):
            th = 2 * pi * k / n
            r = R * (1 + 0.075 * cos(3 * (th - tw)))
            d = (th - tw - pi / 3 + pi) % (2 * pi) - pi                         # notch
            r *= 1 - 0.06 * exp(-(d / 0.09) ** 2)
            pts.append((cx + r * cos(th), cy + r * sin(th)))
        return pts
    lv = [(H * k / 60, k / 60) for k in range(61)]
    loft("shanghai", FACADE, (0.45, 0.15, 0.6, 0.0), plan, lv)
    aviation([(cx, cy, H + 1.5)])


# ---------------------------------------------------------------- #2 Merdeka 118, Kuala Lumpur (679 m)
def merdeka(cx, cy):
    H = 519.0
    def plan(t):
        s = 1 - 0.5 * t ** 2.4
        pts = []
        for k in range(16):                                                      # faceted 'diamond' plan
            th = 2 * pi * k / 16 + pi / 16
            r = 46.0 * s * (1.0 if k % 2 == 0 else 0.9)
            pts.append((cx + r * cos(th), cy + r * sin(th)))
        return pts
    lv = [(H * k / 50, k / 50) for k in range(51)]
    loft("merdeka", FACADE, (0.5, 0.3, 0.5, 0.0), plan, lv)
    spire("merdeka_spire", cx, cy, H, 679.0, 7.0, 2.2, SPIRE)
    aviation([(cx, cy, 680.0), (cx, cy, H + 60), (cx, cy, H + 1)])


# ---------------------------------------------------------------- build row + low surrounding city
ping_an(XS[0], ROW_Y); abraj(XS[1], ROW_Y); shanghai(XS[2], ROW_Y); merdeka(XS[3], ROW_Y); hero_tower(XS[4], ROW_Y)
_hs = bpy.data.objects["hero_spire"]; _z0 = min((_hs.matrix_world @ v.co).z for v in _hs.data.vertices)
bpy.data.objects.remove(_hs, do_unlink=True)
spire("hero_spire", XS[4], ROW_Y, _z0, 828.0, 6.5, 2.2, SPIRE)

bm = bmesh.new(); bm_box(bm, -0.5, -0.5, 0, 0.5, 0.5, 1); CUBE = mesh_from_bm("bld", bm); CUBE.materials.append(FACADE)
nb = 0
for j in range(-30, 40):
    for i in range(-36, 42):
        if (i, j) in TOWER_BLOCKS: continue
        cx, cy = bc(i, j)
        r = math.dist((cx, cy), (XS[2], ROW_Y))
        if r > 5200 and rng.random() < 0.45: continue
        near_row = abs(cy - ROW_Y) < 700
        hm = 14 + (55 if near_row else 110) * exp(-(r / 1500) ** 2)
        for ox, oy in ((-24, -24), (24, -24), (-24, 24), (24, 24)):
            if rng.random() < 0.15: continue
            h = max(9.0, hm * (0.3 + 1.2 * rng.random() ** 1.7))
            prm = (rng.random(), rng.random(), rng.random(), 1.0 if (h < 60 and rng.random() < 0.6) else 0.0)
            Hf = 3.5 + prm[2] * 0.5; h = Hf * max(3, round(h / Hf)) + 1.0
            ob = obj("b", CUBE, params=prm, loc=(cx + ox, cy + oy, 0)); ob.scale = (42 * rng.uniform(0.7, 0.95), 42 * rng.uniform(0.7, 0.95), h); nb += 1
print("buildings", nb)
bm = bmesh.new(); bm_box(bm, -800000, -800000, -0.2, 800000, 800000, 0); obj("ground", mesh_from_bm("ground", bm), GROUND)

exec(part("# ============================================================================ world: blue hour",
          "# ============================================================================ cameras"), globals())
TOP5_SKY = [(0.0, (0.18, 0.098, 0.07)), (0.005, (0.17, 0.094, 0.071)), (0.018, (0.075, 0.064, 0.105)),
            (0.06, (0.04, 0.048, 0.115)), (0.2, (0.018, 0.032, 0.095)), (0.55, (0.007, 0.014, 0.05))]
for e_, (p_, c_) in zip(sorted(cr.elements, key=lambda e: e.position), TOP5_SKY):
    e_.position = p_; e_.color = (*c_, 1)


# ---------------------------------------------------------------- cameras
def cam_obj(name, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36.0
    cd.clip_start = 1.0; cd.clip_end = 2000000.0
    cam = bpy.data.objects.new(name, cd); col.objects.link(cam); return cam


V = (XS[1] - XS[0]) / 2.0                     # m/s: one tower every 2 s
RAMP = 0.8
def xA(t):                                     # constant speed after a smooth start (integral of a smoothstep ramp)
    def integ(t):
        if t < RAMP:
            u = t / RAMP; return V * RAMP * (u ** 3 - u ** 4 / 2)
        return V * RAMP * 0.5 + V * (t - RAMP)
    return XS[0] + integ(t) - integ(2.0)       # #5 centred at t = 2 s

camA = cam_obj("shotA_row", 50); fA = int(T_SPLIT * FPS)
DA = 1250.0; zA = 300.0
for f in range(-1, fA + 1):
    t = f / FPS
    camA.location = (xA(max(t, 0.0)), ROW_Y - DA, zA); camA.rotation_euler = (radians(90), 0, 0)
    camA.data.shift_y = (420 - zA) / (DA * 0.72)
    camA.keyframe_insert("location", frame=f); camA.data.keyframe_insert("shift_y", frame=f)
camA.keyframe_insert("rotation_euler", frame=0)
sc.timeline_markers.new("A", frame=0).camera = camA

camB = cam_obj("shotB_reveal", 50)
xc = (XS[0] + XS[4]) / 2 + 16
for f in range(fA - 1, NF + 1):
    s = min(max((f - fA) / (NF - 1 - fA), 0.0), 1.0)
    e = 1 - (1 - s) ** 2                        # moving at the cut, smooth stop at the end
    D = 1600 + 300 * e; z = 380.0
    camB.location = (xc, ROW_Y - D, z); camB.rotation_euler = (radians(90), 0, 0)
    camB.data.shift_y = (640 - z) / (D * 0.72)
    camB.keyframe_insert("location", frame=f); camB.keyframe_insert("rotation_euler", frame=f); camB.data.keyframe_insert("shift_y", frame=f)
camB.keyframe_insert("rotation_euler", frame=fA)
sc.timeline_markers.new("B", frame=fA).camera = camB
sc.camera = camA

if "--res" not in A: A += ["--res", "720"]
exec(part("# ============================================================================ render settings", "os.makedirs(OUT, exist_ok=True)"), globals())
sc.render.film_transparent = True                  # true coverage alpha for the sky / geometry edge
sc.view_layers[0].use_pass_environment = True      # the sky itself, composited back in post (under the alpha)
cy_.pixel_filter_type = "BLACKMAN_HARRIS"; cy_.filter_width = 1.5
cy_.adaptive_min_samples = int(arg("--minspp", "8"))
exec(part("os.makedirs(OUT, exist_ok=True)"), globals())
