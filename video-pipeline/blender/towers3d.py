"""Premium 3D scene for the Arabic channel: 'Tallest towers' (rendered with Blender/Cycles).

Run:  <blender-python> towers3d.py <outdir> [--frame N] [--samples S] [--res-scale P]
Writes PNG frames to <outdir>/frames/ and per-frame screen coords of tower tops to <outdir>/track.json.
Text/counters are composited afterwards (ar_overlay.py).
"""
import bpy, bmesh, math, json, os, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = sys.argv[1:]
OUT = args[0]
FRAME = int(args[args.index("--frame") + 1]) if "--frame" in args else None
SAMPLES = int(args[args.index("--samples") + 1]) if "--samples" in args else 24
RES = int(args[args.index("--res-scale") + 1]) if "--res-scale" in args else 100
FPS = 24

# rank order (#1 first): name, metres, profile, colour
TOWERS = [
    ("burj", 828, "burj", (1.0, 0.72, 0.25)),
    ("merdeka", 679, "facet", (0.45, 0.75, 1.0)),
    ("shanghai", 632, "twist", (0.55, 0.95, 0.85)),
    ("clock", 601, "clock", (0.95, 0.85, 0.6)),
    ("pingan", 599, "square", (0.75, 0.75, 0.85)),
    ("lotte", 555, "cone", (0.9, 0.9, 1.0)),
    ("wtc", 541, "octo", (0.6, 0.85, 1.0)),
]
T0, STEP = 1.6, 2.0
SPACING = 2.6
TOTAL = T0 + len(TOWERS) * STEP + 7.0          # final hero shot + CTA


def reveal_time(i):          # i = rank-1 ; last place first
    return T0 + (len(TOWERS) - 1 - i) * STEP


def xpos(i):
    return i * SPACING        # #1 at x=0 ... #7 at the right; camera travels right -> left


# ----------------------------------------------------------------------------- scene reset
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = os.environ.get("ENGINE", "CYCLES")
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.glossy_bounces = 6
sc.cycles.transmission_bounces = 4
sc.cycles.transparent_max_bounces = 4
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = RES
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 0, int(TOTAL * FPS) - 1
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Punchy"
sc.render.film_transparent = False
sc.render.use_persistent_data = True
sc.render.use_overwrite = False


# ----------------------------------------------------------------------------- materials
def mat_metal_glass(name, col, emit_col=None, rough=0.12):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*col, 1)
    bs.inputs["Metallic"].default_value = 0.85
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Coat Weight"].default_value = 0.6
    bs.inputs["Coat Roughness"].default_value = 0.03
    # window bands: emission from a wave texture along Z
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"; wave.bands_direction = "Z"
    wave.inputs["Scale"].default_value = 2.2
    wave.inputs["Distortion"].default_value = 0.0
    nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.93; ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 0.975; ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    bs.inputs["Emission Color"].default_value = (*(emit_col or col), 1)
    nt.links.new(ramp.outputs["Color"], bs.inputs["Emission Strength"])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 1.4
    nt.links.new(ramp.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs[0], bs.inputs["Emission Strength"])
    return m


def mat_floor():
    m = bpy.data.materials.new("floor")
    m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (0.006, 0.007, 0.012, 1)
    bs.inputs["Roughness"].default_value = 0.06
    bs.inputs["Specular IOR Level"].default_value = 0.8
    return m


def mat_emit(name, col, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == "BSDF_PRINCIPLED":
            nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*col, 1); em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    return m


# ----------------------------------------------------------------------------- geometry
def mix3(a, b, k):
    return tuple(a[j] + (b[j] - a[j]) * k for j in range(3))


def ring(bm, z, r, n, rot=0.0, sx=1.0):
    return [bm.verts.new((r * sx * math.cos(rot + k * math.tau / n), r * math.sin(rot + k * math.tau / n), z)) for k in range(n)]


def loft(name, rings_spec, n, cap_top=True):
    """rings_spec: list of (z, radius, rot). Builds a closed lofted solid."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = [ring(bm, z, r, n, rot) for (z, r, rot) in rings_spec]
    for a, b in zip(rings, rings[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    bm.faces.new(list(reversed(rings[0])))
    if cap_top:
        bm.faces.new(rings[-1])
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = n > 12
    return ob


def tower_profile(kind, h):
    """Return list of (z, r, rot) rings + polygon count for a stylised tower of height h."""
    if kind == "burj":          # stepped Y-shaped setbacks + long spire
        spec, n = [], 3 * 6
        tiers = [(0.0, 0.55), (0.18, 0.47), (0.33, 0.40), (0.47, 0.33), (0.60, 0.26), (0.71, 0.19), (0.80, 0.12)]
        for (z, r), (z2, _) in zip(tiers, tiers[1:] + [(0.86, 0)]):
            spec += [(z * h, r, 0), (z2 * h - 0.02, r, 0)]
        spec += [(0.86 * h, 0.07, 0), (h, 0.008, 0)]
        return spec, n
    if kind == "facet":
        return [(0, 0.5, 0), (0.55 * h, 0.36, 0.0), (0.80 * h, 0.18, 0.0), (0.84 * h, 0.05, 0), (h, 0.008, 0)], 8
    if kind == "twist":
        return [(z * h, 0.52 * (1 - 0.55 * z), z * math.radians(120)) for z in [i / 12 for i in range(13)]], 3
    if kind == "clock":
        return [(0, 0.62, math.pi / 4), (0.45 * h, 0.62, math.pi / 4), (0.45 * h, 0.40, math.pi / 4), (0.76 * h, 0.38, math.pi / 4),
                (0.80 * h, 0.26, math.pi / 4), (0.86 * h, 0.12, math.pi / 4), (h, 0.01, math.pi / 4)], 4
    if kind == "square":
        return [(0, 0.5, math.pi / 4), (0.70 * h, 0.40, math.pi / 4), (0.88 * h, 0.22, math.pi / 4), (0.90 * h, 0.04, 0), (h, 0.006, 0)], 4
    if kind == "cone":
        return [(z * h, 0.5 * (1 - z) ** 0.7 + 0.01, 0) for z in [i / 10 for i in range(11)]], 32
    if kind == "octo":
        return [(0, 0.5, math.pi / 4), (0.84 * h, 0.27, 0), (0.86 * h, 0.05, 0), (h, 0.006, 0)], 4
    return [(0, 0.5, 0), (h, 0.3, 0)], 4


def prof_at(spec, z):
    """Interpolate (radius, rot) of a profile at height z."""
    for (z0, r0, a0), (z1, r1, a1) in zip(spec, spec[1:]):
        if z0 <= z <= z1 and z1 > z0:
            k = (z - z0) / (z1 - z0)
            return r0 + (r1 - r0) * k, a0 + (a1 - a0) * k
    return spec[-1][1], spec[-1][2]


def add_box(bm, cx, cy, cz, sx, sy, sz, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    vs = []
    for dx, dy, dz in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)):
        x, y = dx * sx / 2, dy * sy / 2
        vs.append(bm.verts.new((cx + x * ca - y * sa, cy + x * sa + y * ca, cz + dz * sz / 2)))
    for f in ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
        bm.faces.new([vs[k] for k in f])


def tower_details(name, spec, n, h, floor_gap=0.11):
    """~1000+ repeated elements: a slab at every floor + vertical metal fins between floors."""
    me = bpy.data.meshes.new(name + "_det"); bm = bmesh.new()
    zmax = spec[-1][0] * 0.0 + max(z for z, r, a in spec if r > 0.06)
    nfins = max(16, (n if n < 12 else 6) * 6) if n < 12 else 28
    count = 0
    z = floor_gap
    while z < zmax:
        r, a = prof_at(spec, z)
        if r < 0.06:
            break
        # floor slab ring (polygonal, follows the tower outline)
        m = n if n < 12 else 40
        ring_pts = []
        for k in range(m):
            ang = a + k * math.tau / m
            ring_pts.append((ang, r * 1.025))
        for k in range(m):
            a0, rr = ring_pts[k]; a1, _ = ring_pts[(k + 1) % m]
            x0, y0 = rr * math.cos(a0), rr * math.sin(a0); x1, y1 = rr * math.cos(a1), rr * math.sin(a1)
            cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
            ln = math.hypot(x1 - x0, y1 - y0)
            add_box(bm, cxm, cym, z, ln * 1.02, 0.03, 0.014, math.atan2(y1 - y0, x1 - x0)); count += 1
        # vertical fins up to the next floor
        r2, a2 = prof_at(spec, min(z + floor_gap, zmax))
        for k in range(nfins):
            ang = a + k * math.tau / nfins
            rr = (r + r2) / 2 * (1.03 if n >= 12 else 1.0) / (math.cos(math.pi / n) if n < 12 else 1)
            if n < 12:   # place fins on the flat faces of polygon towers
                side = int(k * n / nfins); frac = (k * n / nfins) - side + 0.5 / (nfins / n)
                aa = a + side * math.tau / n; ab = a + (side + 1) * math.tau / n
                pa = (r * math.cos(aa), r * math.sin(aa)); pb = (r * math.cos(ab), r * math.sin(ab))
                fx, fy = pa[0] + (pb[0] - pa[0]) * frac, pa[1] + (pb[1] - pa[1]) * frac
                nx, ny = math.cos((aa + ab) / 2), math.sin((aa + ab) / 2)
                add_box(bm, fx + nx * 0.012, fy + ny * 0.012, z + floor_gap / 2, 0.012, 0.028, floor_gap, (aa + ab) / 2)
            else:
                add_box(bm, rr * math.cos(ang), rr * math.sin(ang), z + floor_gap / 2, 0.028, 0.012, floor_gap, ang)
            count += 1
        z += floor_gap
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name + "_det", me); bpy.context.collection.objects.link(ob)
    print(name, "details:", count)
    return ob



LIGHT_ON0, LIGHT_ON1 = 0.6, 5.0        # seconds: the city switches on during this window


def anim_value(nt, keys, label="anim"):
    """Value node animated through (seconds, value) keys (Bezier)."""
    v = nt.nodes.new("ShaderNodeValue"); v.label = label
    for t, val in keys:
        v.outputs[0].default_value = val
        v.outputs[0].keyframe_insert("default_value", frame=int(t * FPS))
    return v


def switch_on(nt, factor_socket, strength_socket, strength, mode="random", t0=None, t1=None, xr=(-14, 34)):
    """Multiply an emission strength by a 0->1 'switch-on' mask that turns on over time.
    mode='random': each object (Object Info random) turns on at its own moment.
    mode='sweep' : turns on as a wave travelling along -X (right to left)."""
    t0 = LIGHT_ON0 if t0 is None else t0; t1 = LIGHT_ON1 if t1 is None else t1
    lvl = anim_value(nt, [(0, 0.0), (t0, 0.0), (t1, 1.0)])
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    if mode == "sweep":
        sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(oi.outputs["Location"], sep.inputs[0])
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = xr[1]; mr.inputs["From Max"].default_value = xr[0]
        nt.links.new(sep.outputs["X"], mr.inputs["Value"]); key = mr.outputs["Result"]
    else:
        key = oi.outputs["Random"]
    gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "LESS_THAN"
    nt.links.new(key, gt.inputs[0]); nt.links.new(lvl.outputs[0], gt.inputs[1])
    m = nt.nodes.new("ShaderNodeMath"); m.operation = "MULTIPLY"; m.inputs[1].default_value = strength
    nt.links.new(gt.outputs[0], m.inputs[0])
    if factor_socket is not None:
        m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
        nt.links.new(m.outputs[0], m2.inputs[0]); nt.links.new(factor_socket, m2.inputs[1]); m = m2
    nt.links.new(m.outputs[0], strength_socket)


def mat_emit_switch(name, col, strength, mode="random", t0=None, t1=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == "BSDF_PRINCIPLED": nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*col, 1)
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    switch_on(nt, None, em.inputs["Strength"], strength, mode, t0, t1)
    return m

def mat_windows(name, col, warm):
    """Dark glass body with randomly lit window panels (brick texture as a window grid)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*[c * 0.25 for c in col], 1)
    bs.inputs["Metallic"].default_value = 0.8; bs.inputs["Roughness"].default_value = 0.02
    bs.inputs["Coat Weight"].default_value = 1.0; bs.inputs["Coat Roughness"].default_value = 0.02
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 4.0
    br.inputs["Color1"].default_value = (1, 1, 1, 1); br.inputs["Color2"].default_value = (0.0, 0.0, 0.0, 1)
    br.inputs["Mortar"].default_value = (0, 0, 0, 1); br.inputs["Mortar Size"].default_value = 0.08
    br.offset = 0.0; br.squash = 1.0
    br.inputs["Brick Width"].default_value = 0.25; br.inputs["Row Height"].default_value = 0.11
    br.inputs["Bias"].default_value = 0.0
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    mp_ = nt.nodes.new("ShaderNodeMapping"); mp_.inputs["Scale"].default_value = (4, 4, 4)
    nt.links.new(tc.outputs["Object"], mp_.inputs["Vector"])
    sn = nt.nodes.new("ShaderNodeVectorMath"); sn.operation = "SNAP"; sn.inputs[1].default_value = (0.25, 0.25, 0.11)
    nt.links.new(mp_.outputs["Vector"], sn.inputs[0])
    wn_ = nt.nodes.new("ShaderNodeTexWhiteNoise"); wn_.noise_dimensions = "3D"
    nt.links.new(sn.outputs["Vector"], wn_.inputs["Vector"])
    lvl = anim_value(nt, [(0, 0.0), (LIGHT_ON0, 0.0), (LIGHT_ON1 + 1.5, 0.38)], "windows_on")
    wn2 = nt.nodes.new("ShaderNodeTexWhiteNoise"); wn2.noise_dimensions = "4D"; wn2.inputs["W"].default_value = 3.7
    nt.links.new(sn.outputs["Vector"], wn2.inputs["Vector"])
    temp = nt.nodes.new("ShaderNodeValToRGB")
    temp.color_ramp.elements[0].position = 0.0; temp.color_ramp.elements[0].color = (1.0, 0.62, 0.30, 1)
    temp.color_ramp.elements[1].position = 1.0; temp.color_ramp.elements[1].color = (0.75, 0.88, 1.0, 1)
    mid_ = temp.color_ramp.elements.new(0.55); mid_.color = (1.0, 0.86, 0.66, 1)
    nt.links.new(wn2.outputs["Value"], temp.inputs["Fac"])
    nt.links.new(temp.outputs["Color"], bs.inputs["Emission Color"])
    gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "LESS_THAN"
    nt.links.new(wn_.outputs["Value"], gt.inputs[0]); nt.links.new(lvl.outputs[0], gt.inputs[1])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(br.outputs["Fac"], inv.inputs[1])
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; nt.links.new(gt.outputs[0], m1.inputs[0]); nt.links.new(br.outputs["Fac"], m1.inputs[1])
    m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = 1.6; nt.links.new(m1.outputs[0], m2.inputs[0])
    br2 = nt.nodes.new("ShaderNodeMath"); br2.operation = "MULTIPLY_ADD"
    br2.inputs[1].default_value = 1.6; br2.inputs[2].default_value = 0.5
    nt.links.new(wn2.outputs["Value"], br2.inputs[0])                       # per-window brightness 0.5..2.1
    m3 = nt.nodes.new("ShaderNodeMath"); m3.operation = "MULTIPLY"
    nt.links.new(m2.outputs[0], m3.inputs[0]); nt.links.new(br2.outputs[0], m3.inputs[1])
    nt.links.new(m3.outputs[0], bs.inputs["Emission Strength"])
    return m


def mat_chrome(name, col, rough=0.06):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*col, 1); bs.inputs["Metallic"].default_value = 1.0
    bs.inputs["Roughness"].default_value = rough
    return m


objs = []
for i, (key, m, prof, col) in enumerate(TOWERS):
    h = m / 100.0
    spec, n = tower_profile(prof, h)
    ob = loft(key, spec, n)
    ob.location = (xpos(i), 0, 0)
    ob.data.materials.append(mat_windows(key + "_m", col, (1.0, 0.78, 0.45) if i == 0 else mix3(col, (1, 1, 1), 0.5)))
    det = tower_details(key, spec, n, h)
    det.data.materials.append(mat_chrome(key + "_c", (1.0, 0.78, 0.38) if i == 0 else mix3(col, (0.9, 0.92, 0.95), 0.6), 0.05))
    det.parent = ob
    # plinth with glowing edge
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.95, depth=0.08, location=(xpos(i), 0, 0.04))
    pl = bpy.context.object
    pl.data.materials.append(mat_metal_glass(key + "_p", (0.05, 0.05, 0.07), rough=0.2))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.012, location=(xpos(i), 0, 0.08))
    tr = bpy.context.object
    tr.data.materials.append(mat_emit(key + "_glow", col, 18.0))
    # rise animation (scale Z) + plinth glow appears
    t = reveal_time(i)
    f0, f1, f2 = int(t * FPS), int((t + 0.9) * FPS), int((t + 1.25) * FPS)
    for o in (ob,):
        o.scale = (1, 1, 0.001); o.keyframe_insert("scale", frame=f0 - 1)
        o.scale = (1, 1, 1.04); o.keyframe_insert("scale", frame=f1)
        o.scale = (1, 1, 1.0); o.keyframe_insert("scale", frame=f2)
    for o in (pl, tr):
        o.scale = (0.001, 0.001, 0.001); o.keyframe_insert("scale", frame=f0 - 8)
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f0 + 6)
    objs.append((ob, h))

import random
rnd = random.Random(7)
# ----------------------------------------------------------------------------- city ground: asphalt, roads, sidewalks, lamps, cars, low-rise
def mat_asphalt():
    m = bpy.data.materials.new("asphalt"); m.use_nodes = True; nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; nz.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB")                       # wet puddles: mirror-like where noise is high
    rp.color_ramp.elements[0].position = 0.35; rp.color_ramp.elements[0].color = (0.30, 0.30, 0.30, 1)
    rp.color_ramp.elements[1].position = 0.5; rp.color_ramp.elements[1].color = (0.015, 0.015, 0.015, 1)
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bs.inputs["Roughness"])
    gr = nt.nodes.new("ShaderNodeTexNoise"); gr.inputs["Scale"].default_value = 60; gr.inputs["Detail"].default_value = 2
    nt.links.new(tc.outputs["Object"], gr.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08
    nt.links.new(gr.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bs.inputs["Normal"])
    bs.inputs["Base Color"].default_value = (0.012, 0.013, 0.016, 1)
    bs.inputs["Specular IOR Level"].default_value = 1.0
    bs.inputs["Coat Weight"].default_value = 0.7; bs.inputs["Coat Roughness"].default_value = 0.01
    return m


def mat_concrete():
    m = bpy.data.materials.new("concrete"); m.use_nodes = True; nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (0.09, 0.09, 0.10, 1); bs.inputs["Roughness"].default_value = 0.12
    bs.inputs["Coat Weight"].default_value = 0.8; bs.inputs["Coat Roughness"].default_value = 0.03
    tc = nt.nodes.new("ShaderNodeTexCoord"); br = nt.nodes.new("ShaderNodeTexBrick")   # paving tiles
    br.inputs["Scale"].default_value = 18; br.inputs["Mortar Size"].default_value = 0.03
    br.inputs["Color1"].default_value = (0.11, 0.11, 0.12, 1); br.inputs["Color2"].default_value = (0.08, 0.08, 0.09, 1)
    br.inputs["Mortar"].default_value = (0.03, 0.03, 0.03, 1)
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], bs.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.3
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bs.inputs["Normal"])
    return m


def box(name, loc, size, mat, data=None):
    if data is None:
        bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
        o = bpy.context.object; o.name = name
        if mat: o.data.materials.append(mat)
    else:
        o = bpy.data.objects.new(name, data); bpy.context.collection.objects.link(o); o.location = loc
    o.scale = size
    return o


bpy.ops.mesh.primitive_plane_add(size=300, location=(8, 30, 0))
bpy.context.object.data.materials.append(mat_asphalt())
CONC = mat_concrete()
LANE = mat_emit_switch("lane", (1.0, 0.95, 0.85), 3.0, "sweep", 0.4, 3.2)
LANE_Y = mat_emit("laneY", (1.0, 0.7, 0.2), 3.0)
X0, X1 = -14, 34
# sidewalks: one raised plot per tower + a long promenade between the towers and the boulevard
for i in range(len(TOWERS)):
    box(f"plot{i}", (xpos(i), 0.2, 0.02), (2.0, 2.4, 0.04), CONC)
box("promenade", ((X0 + X1) / 2, -1.05, 0.02), (X1 - X0, 0.5, 0.04), CONC)
box("curb", ((X0 + X1) / 2, -1.31, 0.03), (X1 - X0, 0.03, 0.06), mat_chrome("curb", (0.5, 0.5, 0.52), 0.4))
# boulevard markings (dashed white centre + solid yellow edges)
dash = None
for k in range(int((X1 - X0) / 0.5)):
    x = X0 + k * 0.5
    o = box(f"dash{k}", (x, -1.95, 0.003), (0.22, 0.025, 0.002), LANE, dash); dash = dash or o.data
for yy in (-1.38, -2.55):
    box(f"edge{yy}", ((X0 + X1) / 2, yy, 0.003), (X1 - X0, 0.02, 0.002), LANE_Y)
box("promenade_far", ((X0 + X1) / 2, -2.85, 0.02), (X1 - X0, 0.55, 0.04), CONC)
# cross streets between plots, with zebra crossings
zebra = None
for i in range(len(TOWERS) + 1):
    x = xpos(i) - SPACING / 2
    for k in range(6):
        o = box(f"zb{i}_{k}", (x - 0.25 + k * 0.1, -1.95, 0.004), (0.05, 0.5, 0.002), LANE, zebra); zebra = zebra or o.data
# street lamps (instanced): chrome pole + warm emissive head, both sides of the boulevard
pole = bpy.data.meshes.new("pole"); bmp = bmesh.new()
bmesh.ops.create_cone(bmp, segments=10, radius1=0.012, radius2=0.008, depth=0.55, cap_ends=True)
bmesh.ops.translate(bmp, vec=(0, 0, 0.275), verts=bmp.verts); bmp.to_mesh(pole); bmp.free()
pole.materials.append(mat_chrome("pole", (0.7, 0.7, 0.72), 0.25))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.028, location=(0, 0, -50)); head = bpy.context.object.data
head.materials.append(mat_emit_switch("lamp", (1.0, 0.78, 0.45), 40.0, "sweep", 0.4, 3.2))
for k in range(int((X1 - X0) / 1.3)):
    x = X0 + k * 1.3
    for yy in (-1.25, -2.7):
        o = bpy.data.objects.new(f"pl{k}{yy}", pole); bpy.context.collection.objects.link(o); o.location = (x, yy, 0)
        h_ = bpy.data.objects.new(f"lh{k}{yy}", head); bpy.context.collection.objects.link(h_); h_.location = (x, yy, 0.56)
# cars: dark glossy bodies with headlights / tail-lights, driving both ways along the boulevard
paint = bpy.data.materials.new("paint"); paint.use_nodes = True
pb = paint.node_tree.nodes["Principled BSDF"]
pb.inputs["Base Color"].default_value = (0.02, 0.02, 0.025, 1); pb.inputs["Metallic"].default_value = 0.8
pb.inputs["Roughness"].default_value = 0.2; pb.inputs["Coat Weight"].default_value = 1.0
HEAD = mat_emit_switch("headlight", (1.0, 0.95, 0.85), 60.0, "random", 0.8, 4.0); TAIL = mat_emit_switch("tail", (1.0, 0.08, 0.05), 40.0, "random", 0.8, 4.0)
car_parts = []
for nm, loc, sz, mt in (("body", (0, 0, 0.045), (0.30, 0.13, 0.05), paint), ("cabin", (-0.02, 0, 0.09), (0.16, 0.11, 0.04), paint),
                        ("hl1", (0.151, 0.045, 0.05), (0.004, 0.025, 0.012), HEAD), ("hl2", (0.151, -0.045, 0.05), (0.004, 0.025, 0.012), HEAD),
                        ("tl1", (-0.151, 0.045, 0.05), (0.004, 0.03, 0.01), TAIL), ("tl2", (-0.151, -0.045, 0.05), (0.004, 0.03, 0.01), TAIL)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sz
    bpy.ops.object.transform_apply(scale=True, location=True); o.data.materials.append(mt); car_parts.append(o)
bpy.ops.object.select_all(action="DESELECT")
for o in car_parts: o.select_set(True)
bpy.context.view_layer.objects.active = car_parts[0]; bpy.ops.object.join()
car_mesh = car_parts[0].data; car_parts[0].location = (0, 0, -50)
END = int(TOTAL * FPS)
for k in range(26):
    lane = k % 2
    y = -1.65 if lane == 0 else -2.25
    spd = rnd.uniform(1.4, 2.4) * (-1 if lane == 0 else 1)      # units per second
    x0 = rnd.uniform(X0, X1)
    o = bpy.data.objects.new(f"car{k}", car_mesh); bpy.context.collection.objects.link(o)
    o.rotation_euler = (0, 0, math.pi if lane == 0 else 0)
    o.location = (x0, y, 0); o.keyframe_insert("location", frame=0)
    o.location = (x0 + spd * TOTAL, y, 0); o.keyframe_insert("location", frame=END)
    for fc in (o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
# low-rise district behind the towers (instanced boxes with lit windows)
lr_mats = [mat_windows(f"lr{k}", c, w) for k, (c, w) in enumerate([((0.3, 0.35, 0.45), (1.0, 0.8, 0.5)), ((0.4, 0.3, 0.3), (0.9, 0.9, 1.0)), ((0.25, 0.3, 0.3), (1.0, 0.7, 0.4))])]
lr_meshes = []
for k, mt in enumerate(lr_mats):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -60)); mm = bpy.context.object.data; mm.materials.append(mt); lr_meshes.append(mm)
for k in range(140):
    x = rnd.uniform(X0, X1); y = rnd.uniform(1.8, 16)
    if any(abs(x - xpos(i)) < 1.2 and y < 3.0 for i in range(len(TOWERS))):
        continue
    hh = rnd.uniform(0.25, 1.8) * (1 + y / 12)
    o = bpy.data.objects.new(f"lr{k}", lr_meshes[k % 3]); bpy.context.collection.objects.link(o)
    o.location = (x, y, hh / 2); o.scale = (rnd.uniform(0.4, 1.0), rnd.uniform(0.4, 1.0), hh)


# ----------------------------------------------------------------------------- world + lights
world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True
wn = world.node_tree
bg = wn.nodes["Background"]
grad = None
bg.inputs["Color"].default_value = (0.004, 0.006, 0.018, 1)
_tc = wn.nodes.new("ShaderNodeTexCoord"); _sep = wn.nodes.new("ShaderNodeSeparateXYZ"); _rp = wn.nodes.new("ShaderNodeValToRGB")
_rp.color_ramp.elements[0].position = 0.0; _rp.color_ramp.elements[0].color = (0.22, 0.08, 0.03, 1)
_rp.color_ramp.elements[1].position = 0.25; _rp.color_ramp.elements[1].color = (0.003, 0.005, 0.02, 1)
_md = _rp.color_ramp.elements.new(0.08); _md.color = (0.06, 0.025, 0.06, 1)
wn.links.new(_tc.outputs["Generated"], _sep.inputs[0]); wn.links.new(_sep.outputs["Z"], _rp.inputs["Fac"])
wn.links.new(_rp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0
if False:
  grad = wn.nodes.new("ShaderNodeTexGradient")

# backdrop: huge curved horizon-glow plane far behind
bpy.ops.mesh.primitive_plane_add(size=1, location=(8, 70, 18), rotation=(math.radians(90), 0, 0))
bd = bpy.context.object; bd.scale = (600, 220, 1)
bm_ = bpy.data.materials.new("backdrop"); bm_.use_nodes = True; nt = bm_.node_tree
for n in list(nt.nodes):
    if n.type == "BSDF_PRINCIPLED": nt.nodes.remove(n)
em = nt.nodes.new("ShaderNodeEmission"); tco = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
rp = nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (0.55, 0.20, 0.06, 1)
rp.color_ramp.elements[1].position = 0.30; rp.color_ramp.elements[1].color = (0.004, 0.008, 0.03, 1)
mid = rp.color_ramp.elements.new(0.10); mid.color = (0.12, 0.05, 0.10, 1)
nt.links.new(tco.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Y"], rp.inputs["Fac"])
nt.links.new(rp.outputs["Color"], em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0
nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
bd.data.materials.append(bm_)
bpy.data.objects.remove(bd)
# distant city: instanced emissive blocks -> bokeh lights behind the towers
import random
rnd = random.Random(7)
city_cols = [(1.0, 0.72, 0.35), (0.45, 0.65, 1.0), (1.0, 0.45, 0.75), (1.0, 0.9, 0.7)]
proto = []
for k, cc in enumerate(city_cols):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -50))
    o = bpy.context.object; o.data.materials.append(mat_emit_switch(f"city{k}", cc, 5.0)); proto.append(o)
for k in range(420):
    x = rnd.uniform(-40, 55); y = rnd.uniform(30, 65); hh = rnd.uniform(0.05, 0.35)
    o = bpy.data.objects.new(f"cl{k}", proto[k % 4].data); bpy.context.collection.objects.link(o)
    o.location = (x, y, rnd.uniform(0.1, 3.5) ** 1.3); o.scale = (hh, hh, hh)

def area(name, loc, rot, size, power, col):
    d = bpy.data.lights.new(name, "AREA"); d.size = size; d.energy = power; d.color = col
    o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    bpy.context.collection.objects.link(o)
    return o


area("key", (6, -9, 12), (50, 0, 20), 10, 9000, (1.0, 0.88, 0.75))
area("rimL", (-6, 6, 6), (-70, 0, -40), 6, 8000, (0.25, 0.55, 1.0))
area("rimR", (22, 6, 6), (-70, 0, 40), 6, 8000, (1.0, 0.35, 0.7))
area("top", (8, 0, 18), (0, 0, 0), 30, 800, (0.8, 0.85, 1.0))


# ----------------------------------------------------------------------------- light beams
# light beams visible in the air: additive emissive cones with soft edges + height falloff
def mat_beam(name, col, strength, t_on):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n_ in list(nt.nodes):
        if n_.type == "BSDF_PRINCIPLED": nt.nodes.remove(n_)
    out = nt.nodes["Material Output"]
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*col, 1)
    tp = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.5
    nt.links.new(inv.outputs[0], pw.inputs[0])                       # soft edges: bright in the core, fades at the rim
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    fall = nt.nodes.new("ShaderNodeMath"); fall.operation = "POWER"; fall.inputs[1].default_value = 1.6
    one = nt.nodes.new("ShaderNodeMath"); one.operation = "SUBTRACT"; one.inputs[0].default_value = 1.0
    nt.links.new(sep.outputs["Z"], one.inputs[1]); nt.links.new(one.outputs[0], fall.inputs[0])   # fades with height
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    nt.links.new(pw.outputs[0], mul.inputs[0]); nt.links.new(fall.outputs[0], mul.inputs[1])
    lvl = anim_value(nt, [(0, 0.0), (t_on, 0.0), (t_on + 0.5, strength)], "beam_on")
    mul2 = nt.nodes.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"
    nt.links.new(mul.outputs[0], mul2.inputs[0]); nt.links.new(lvl.outputs[0], mul2.inputs[1])
    nt.links.new(mul2.outputs[0], em.inputs["Strength"])
    nt.links.new(em.outputs[0], add.inputs[0]); nt.links.new(tp.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    return m


for i, (key_, m_, prof_, col_) in enumerate(TOWERS):
    t = reveal_time(i)
    for side in ((-1,) if i % 2 else (1,)):
        me_ = bpy.data.meshes.new(f"beam{i}{side}"); bm_b = bmesh.new()
        bmesh.ops.create_cone(bm_b, segments=24, radius1=0.05, radius2=1.4, depth=22, cap_ends=False)
        bmesh.ops.translate(bm_b, vec=(0, 0, 11), verts=bm_b.verts); bm_b.to_mesh(me_); bm_b.free()
        for p_ in me_.polygons: p_.use_smooth = True
        o = bpy.data.objects.new(f"beam{i}{side}", me_); bpy.context.collection.objects.link(o)
        o.location = (xpos(i) + side * 0.75, -0.75, 0.08)
        o.rotation_euler = (math.radians(6), math.radians(side * 12), 0)
        o.data.materials.append(mat_beam(f"beam{i}{side}", (1.0, 0.82, 0.5) if i == 0 else col_, 0.55 if i == 0 else 0.3, t + 0.3))
        o.visible_shadow = False
        o.visible_diffuse = False

# ----------------------------------------------------------------------------- camera
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 32
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 1.8
cam = bpy.data.objects.new("cam", cam_d); bpy.context.collection.objects.link(cam); sc.camera = cam
tgt = bpy.data.objects.new("tgt", None); bpy.context.collection.objects.link(tgt)
cons = cam.constraints.new("TRACK_TO"); cons.target = tgt; cons.track_axis = "TRACK_NEGATIVE_Z"; cons.up_axis = "UP_Y"
cam_d.dof.focus_object = tgt
vfov = 2 * math.atan(36 / 2 / cam_d.lens * (1920 / 1080) / (1920 / 1080))   # sensor fit auto: vertical uses 36mm/aspect
cam_d.sensor_fit = "VERTICAL"; cam_d.sensor_height = 36
vfov = 2 * math.atan(18 / cam_d.lens)


def key(frame, cpos, tpos):
    cam.location = cpos; cam.keyframe_insert("location", frame=frame)
    tgt.location = tpos; tgt.keyframe_insert("location", frame=frame)


# opening: low glide in from the right side over the empty plinths
last = len(TOWERS) - 1
key(0, (xpos(last) + 4.5, -7.5, 1.2), (xpos(last), 0, 2.0))
for i in reversed(range(len(TOWERS))):
    ob, h = objs[i]
    t = reveal_time(i)
    dist = (h * 0.62) / math.tan(vfov / 2) * 0.95
    key(int((t + 0.15) * FPS), (xpos(i) + 1.6, -dist, h * 0.30), (xpos(i) - 0.2, 0, h * 0.55))
# hero shot: low dramatic angle at Burj, row receding to the right
tH = reveal_time(0) + 2.2
key(int(tH * FPS), (-3.4, -5.2, 0.7), (3.5, 0, 4.6))
key(int((TOTAL - 0.1) * FPS), (-3.9, -6.4, 0.9), (3.8, 0, 4.4))
for fc in (cam.animation_data.action.fcurves if hasattr(cam.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"

# ----------------------------------------------------------------------------- track export + render
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)


def track_frame(f):
    sc.frame_set(f)
    res = []
    for i, (ob, h) in enumerate(objs):
        top = Vector((xpos(i), 0, h * ob.scale.z + 0.25))
        p = world_to_camera_view(sc, cam, top)
        b = world_to_camera_view(sc, cam, Vector((xpos(i), -0.95, 0)))
        res.append([round(p.x, 4), round(1 - p.y, 4), round(p.z, 3), round(ob.scale.z, 4), round(b.x, 4), round(1 - b.y, 4)])
    return res


if FRAME is not None:
    sc.frame_set(FRAME)
    sc.render.filepath = os.path.join(OUT, f"test_{FRAME:04d}.png")
    bpy.ops.render.render(write_still=True)
else:
    track = {"fps": FPS, "total": TOTAL, "frames": [track_frame(f) for f in range(sc.frame_start, sc.frame_end + 1)]}
    with open(os.path.join(OUT, "track.json"), "w") as fh:
        json.dump(track, fh)
    sc.render.filepath = os.path.join(OUT, "frames", "f_")
    bpy.ops.render.render(animation=True)
