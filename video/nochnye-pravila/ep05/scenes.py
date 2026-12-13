"""НОЧНЫЕ ПРАВИЛА — ep05 «Правила бани». Часть 2 (new shots only; the rest reuse ep04 stills). Dark miniature-diorama horror look, Blender Cycles (CPU).
Every shot is ONE still (motion, flicker, snow and grain are added in assemble.py), so a whole episode renders in minutes.
Run:  /opt/bpyenv/bin/python scenes.py -- <shot> [preview] [wide]
Out:  stills/<shot>.png (1242x2208, or 2208x1242 with 'wide')."""
import bpy, math, random, sys, os
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['banya_shelf']
SHOT = ARGS[0]; PREVIEW = 'preview' in ARGS; WIDE = 'wide' in ARGS
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(11)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = 24 if PREVIEW else 32; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.03
sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 4
R = (1242, 2208) if not WIDE else (2208, 1242)
if PREVIEW: R = (R[0] // 2, R[1] // 2)
if 'tiny' in ARGS: R = (R[0] // 4, R[1] // 4); PREVIEW = True; sc.cycles.samples = 12
sc.render.resolution_x, sc.render.resolution_y = R
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = -0.1
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.02, 0.035, 0.08, 1); bg.inputs[1].default_value = 0.25

# ------------------------------------------------------------------ materials
MATS = {}
def P(b, names, v):
    for n in ([names] if isinstance(names, str) else names):
        if n in b.inputs: b.inputs[n].default_value = v; return
def mat(name, rgb, rough=0.6, emit=0.0, sss=0.0, metal=0.0, trans=0.0, ecol=None):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    P(b, 'Base Color', (*rgb, 1)); P(b, 'Roughness', rough); P(b, 'Metallic', metal)
    P(b, ['Subsurface Weight', 'Subsurface'], sss); P(b, ['Transmission Weight', 'Transmission'], trans)
    if emit: P(b, ['Emission Color', 'Emission'], (*(ecol or rgb), 1)); P(b, 'Emission Strength', emit)
    MATS[name] = m; return m
def wood(name, rgb, scale=6.0, bump=0.4):
    """Wood: wave texture grain + noise variation + bump."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = scale; wv.inputs['Distortion'].default_value = 6
    wv.inputs['Detail'].default_value = 4; nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (rgb[0] * 0.45, rgb[1] * 0.45, rgb[2] * 0.45, 1)
    ramp.color_ramp.elements[1].color = (*rgb, 1); nt.links.new(wv.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], b.inputs['Base Color']); P(b, 'Roughness', 0.75)
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
    nt.links.new(wv.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    MATS[name] = m; return m
def image_mat(name, path, rough=0.85, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(path)
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); P(b, 'Roughness', rough)
    if emit:
        nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); P(b, 'Emission Strength', emit)
    return m
def frost_mat():
    """Frosted window glass: mostly clear, icy white patterns toward the edges."""
    if 'frost' in MATS: return MATS['frost']
    m = bpy.data.materials.new('frost'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ice = nt.nodes.new('ShaderNodeBsdfPrincipled')
    ice.inputs['Base Color'].default_value = (0.75, 0.85, 1.0, 1); ice.inputs['Roughness'].default_value = 0.4
    P(ice, ['Emission Color', 'Emission'], (0.4, 0.55, 0.9, 1)); P(ice, 'Emission Strength', 0.15)
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 9
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 8
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    # radial mask: frost grows from the frame edges
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    def edge(ch):
        a = nt.nodes.new('ShaderNodeMath'); a.operation = 'SUBTRACT'; a.inputs[1].default_value = 0.5
        nt.links.new(sep.outputs[ch], a.inputs[0])
        b_ = nt.nodes.new('ShaderNodeMath'); b_.operation = 'ABSOLUTE'; nt.links.new(a.outputs[0], b_.inputs[0]); return b_
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; nt.links.new(edge(0).outputs[0], mx.inputs[0]); nt.links.new(edge(2).outputs[0], mx.inputs[1])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 1.0
    nt.links.new(mx.outputs[0], ad.inputs[0]); nt.links.new(nz.outputs['Fac'], ad.inputs[2])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.82; ramp.color_ramp.elements[1].position = 0.98
    nt.links.new(ad.outputs[0], ramp.inputs['Fac'])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; nt.links.new(ramp.outputs['Color'], mul.inputs[0]); nt.links.new(vo.outputs['Distance'], mul.inputs[1])
    mul2 = nt.nodes.new('ShaderNodeMath'); mul2.operation = 'MULTIPLY'; mul2.inputs[1].default_value = 2.2; mul2.use_clamp = True
    nt.links.new(mul.outputs[0], mul2.inputs[0])
    nt.links.new(mul2.outputs[0], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(ice.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    MATS['frost'] = m; return m
def snow_mat():
    if 'snow' in MATS: return MATS['snow']
    m = mat('snow', (0.80, 0.86, 1.0), rough=0.55, sss=0.3); b = m.node_tree.nodes['Principled BSDF']; nt = m.node_tree
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15
    nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

LOG = (0.20, 0.12, 0.07); PLANK = (0.17, 0.11, 0.07); DARKW = (0.08, 0.05, 0.03)
EYE = (1.0, 0.92, 0.70)

# ------------------------------------------------------------------ helpers
def _fin(o, m, smooth=True):
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o
def cube(loc, size, m=None, bevel=0.02, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size
    if bevel: md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3
    return _fin(o, m)
def cyl(loc, r, depth, m=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    return _fin(bpy.context.object, m)
def sphere(loc, r, s=(1, 1, 1), m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = s; return _fin(o, m)
def cone(loc, r1, r2, depth, m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    return _fin(bpy.context.object, m)
def plane(loc, size, m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (*size, 1)
    return _fin(o, m, smooth=False)
def empty(loc):
    o = bpy.data.objects.new('e', None); sc.collection.objects.link(o); o.location = loc; return o
def light(kind, loc, energy, color=(1, 1, 1), size=0.2, target=None, spot=None):
    d = bpy.data.lights.new(kind, kind); d.energy = energy; d.color = color
    if kind in ('AREA',): d.size = size
    if kind in ('POINT', 'SPOT'): d.shadow_soft_size = size
    if kind == 'SUN': d.angle = size
    if kind == 'SPOT' and spot: d.spot_size = math.radians(spot); d.spot_blend = 0.6
    o = bpy.data.objects.new(kind, d); sc.collection.objects.link(o); o.location = loc
    if target is not None:
        tr = o.constraints.new('TRACK_TO'); tr.target = empty(target); tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    return o
def camera(loc, target, lens=30, fstop=2.0, focus=None):
    d = bpy.data.cameras.new('cam'); d.lens = lens; d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    d.sensor_fit = 'VERTICAL' if not WIDE else 'HORIZONTAL'
    o = bpy.data.objects.new('cam', d); sc.collection.objects.link(o); o.location = loc; sc.camera = o
    t = empty(target); tr = o.constraints.new('TRACK_TO'); tr.target = t; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    d.dof.focus_object = empty(focus) if focus else t
    return o

def rod(a, b, r, m):
    """Cylinder from point a to point b."""
    a, b = Vector(a), Vector(b); v = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=v.length, location=(a + b) / 2)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'Y'); return _fin(o, m)

# ------------------------------------------------------------------ «он» in the banya (банник)
def creature_sit(loc, s=1.0, reach=None):
    """Thin black figure sitting on the upper shelf, knees up, long arms. Faces -Y. reach=(x,y,z): one arm stretched to that point."""
    x, y, z = loc; body = mat('void', (0.008, 0.008, 0.012), rough=0.9); eye = mat('eye', EYE, emit=22.0)
    rod((x, y + 0.05, z + 0.05), (x, y - 0.02, z + 0.62 * s), 0.12 * s, body)                     # torso, slight hunch
    sphere((x, y - 0.03, z + 0.66 * s), 0.17 * s, (1.1, 0.85, 0.7), body)                         # shoulders
    hx, hy, hz = x, y - 0.1 * s, z + 0.86 * s
    rod((x, y - 0.03, z + 0.66 * s), (hx, hy, hz - 0.08 * s), 0.05 * s, body)                     # neck
    sphere((hx, hy, hz), 0.14 * s, (0.85, 0.9, 1.4), body)                                        # long head, tilted down
    for sx in (-1, 1):
        sphere((hx + sx * 0.05 * s, hy - 0.125 * s, hz - 0.01 * s), 0.02 * s, (1.2, 0.6, 0.8), eye)
        kx = x + sx * 0.11 * s
        rod((kx, y, z + 0.05), (kx, y - 0.42 * s, z + 0.32 * s), 0.055 * s, body)                 # thigh up to the knee
        rod((kx, y - 0.42 * s, z + 0.32 * s), (kx, y - 0.5 * s, z - 0.48 * s), 0.045 * s, body)   # shin hanging over the edge
        sh = (x + sx * 0.2 * s, y - 0.03, z + 0.62 * s)
        if reach and sx == 1:
            rx, ry, rz = reach; el = ((sh[0] + rx) / 2 + 0.05, (sh[1] + ry) / 2, (sh[2] + rz) / 2 + 0.08)
            rod(sh, el, 0.035 * s, body); rod(el, reach, 0.03 * s, body)
            d = (Vector(reach) - Vector(el)).normalized()
            for k in range(5):   # long fingers, spread like a fan, palm up
                a = math.radians(-40 + k * 20)
                side = Vector((math.cos(a), 0, math.sin(a))) * 0.5
                tip = Vector(reach) + (d + side).normalized() * 0.2 * s
                rod(reach, tip, 0.011 * s, body)
            sphere(reach, 0.045 * s, (1.2, 1.2, 0.5), body)
        else:   # arm hangs down past the knee, fingers dangling
            el = (x + sx * 0.24 * s, y - 0.25 * s, z + 0.38 * s); hd = (x + sx * 0.2 * s, y - 0.5 * s, z + 0.05 * s)
            rod(sh, el, 0.035 * s, body); rod(el, hd, 0.03 * s, body)
            for k in range(4):
                rod(hd, (hd[0] + (k - 1.5) * 0.025 * s, hd[1] - 0.03, hd[2] - 0.22 * s), 0.01 * s, body)

# ------------------------------------------------------------------ banya interior (парная)
BW, BD, BH = 1.6, 1.6, 2.3
BWIN = (-0.35, 0.15, 1.25, 1.6)   # small window on the left wall (y0, y1, z0, z1)
BDOOR = (0.1, 0.8, 0.0, 1.8)      # door on the front wall (x0, x1, z0, z1)
NOTE = (0.45, -BD + 0.09, 1.3)
def steam_mat(dens):
    m = bpy.data.materials.new('steam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); pv = nt.nodes.new('ShaderNodeVolumePrincipled')
    pv.inputs['Color'].default_value = (0.95, 0.93, 0.9, 1); pv.inputs['Anisotropy'].default_value = 0.3
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 3
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[1].position = 0.75
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac'])
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    hz = nt.nodes.new('ShaderNodeMath'); hz.operation = 'MULTIPLY_ADD'; hz.inputs[1].default_value = 1.0; hz.inputs[2].default_value = 0.25
    nt.links.new(sep.outputs[2], hz.inputs[0])                                  # more steam toward the ceiling
    m1 = nt.nodes.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'; nt.links.new(ramp.outputs['Color'], m1.inputs[0]); nt.links.new(hz.outputs[0], m1.inputs[1])
    m2 = nt.nodes.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = dens; nt.links.new(m1.outputs[0], m2.inputs[0])
    nt.links.new(m2.outputs[0], pv.inputs['Density']); nt.links.new(pv.outputs[0], out.inputs['Volume'])
    return m
def boards_wall(axis, fixed, span, hole=None):
    m = wood('lipa', (0.42, 0.27, 0.15), scale=3.0, bump=0.35); h = 0.13; z = h / 2
    while z < BH:
        segs = [span]
        if hole and hole[2] - h / 2 < z < hole[3] + h / 2: segs = [(span[0], hole[0]), (hole[1], span[1])]
        for a, b in segs:
            c = (a + b) / 2; L = b - a
            if L < 0.03: continue
            if axis == 'x': cube((c, fixed, z), (L, 0.04, h - 0.008), m, bevel=0.006)
            else: cube((fixed, c, z), (0.04, L, h - 0.008), m, bevel=0.006)
        z += h
def broom(base, tip, m_twig, m_leaf):
    """Birch broom (веник): tied handle of twigs + a fan of dried leaves."""
    base, tip = Vector(base), Vector(tip); d = (tip - base)
    for k in range(10):
        off = Vector((random.uniform(-0.02, 0.02), random.uniform(-0.02, 0.02), random.uniform(-0.02, 0.02)))
        rod(base + off, base + d * 0.45 + off * 1.5, 0.006, m_twig)
    rod(base + d * 0.3, base + d * 0.36, 0.03, mat('twine', (0.5, 0.42, 0.3)))
    for k in range(160):
        u = random.uniform(0.35, 1.0); spread = 0.03 + 0.12 * u
        p = base + d * u + Vector((random.uniform(-spread, spread), random.uniform(-spread * 0.5, spread * 0.5), random.uniform(-spread, spread)))
        sphere(p, 0.03, (1.0, 0.25, 0.6), m_leaf, rot=(random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)))
def banya(figure=False, reach=None, lamp=1.0, stones=1.0, steam=0.0, note=True, door_crack=False, scrap=False):
    bg.inputs[0].default_value = (0.01, 0.015, 0.03, 1); bg.inputs[1].default_value = 0.1
    dark = wood('floor', (0.25, 0.15, 0.08), 1.5, 0.3)
    x = -BW
    while x < BW: cube((x + 0.09, 0, -0.03), (0.175, BD * 2, 0.06), dark, bevel=0.01); x += 0.18
    cube((0, 0, BH + 0.05), (BW * 2, BD * 2, 0.1), wood('bceil', (0.2, 0.12, 0.06), 2))
    boards_wall('x', BD, (-BW, BW)); boards_wall('y', -BW, (-BD, BD), BWIN); boards_wall('y', BW, (-BD, BD)); boards_wall('x', -BD, (-BW, BW), BDOOR)
    sw = wood('shelf', (0.52, 0.34, 0.19), 3.0, 0.3)
    # two-tier shelf (полок) along the back wall: slats with gaps, skirt boards in front
    for (y0, y1, zz) in ((0.55, 1.05, 0.48), (1.05, BD, 1.02)):
        y = y0
        while y < y1 - 0.01: cube((0.1, y + 0.05, zz), (2.9, 0.085, 0.045), sw, bevel=0.008); y += 0.105
        cube((0.1, y0 + 0.01, zz / 2), (2.9, 0.03, zz - 0.02), sw, bevel=0.008)
    for xx in (-1.3, 0.1, 1.5): cube((xx, 0.8, 0.24), (0.06, 0.5, 0.48), sw)
    # small window (left wall): steamed glass, cold moon outside
    y0, y1, z0, z1 = BWIN; cy, cz = (y0 + y1) / 2, (z0 + z1) / 2
    fm = wood('frame', (0.5, 0.4, 0.3), 4, 0.2)
    for (ly, lz, sy, sz) in [(y0, cz, 0.06, z1 - z0 + 0.06), (y1, cz, 0.06, z1 - z0 + 0.06), (cy, z0, y1 - y0 + 0.06, 0.06), (cy, z1, y1 - y0 + 0.06, 0.06)]:
        cube((-BW + 0.03, ly, lz), (0.08, sy, sz), fm, bevel=0.005)
    plane((-BW - 0.01, cy, cz), (y1 - y0, z1 - z0), frost_mat(), rot=(math.radians(90), 0, math.radians(90)))
    plane((-BW - 3, cy, cz), (6, 4), mat('night', (0.05, 0.09, 0.2), emit=0.8), rot=(math.radians(90), 0, math.radians(90)))
    light('AREA', (-BW + 0.05, cy, cz), 6, (0.5, 0.65, 1.0), size=0.4, target=(0.5, cy, 0.6))
    # iron stove with a cage of stones, front-left corner
    iron = mat('iron', (0.05, 0.045, 0.04), 0.5, metal=0.8)
    sx_, sy_ = -1.12, -0.25
    cube((sx_, sy_, 0.42), (0.6, 0.6, 0.84), iron, bevel=0.02)
    cube((sx_ + 0.305, sy_, 0.3), (0.01, 0.3, 0.2), mat('firedoor', (1.0, 0.4, 0.08), emit=1.5 * stones), bevel=0)
    cube((sx_, sy_, 0.88), (0.64, 0.64, 0.06), iron, bevel=0.01)
    for k in range(16):   # cage bars
        a = k / 16 * 2 * math.pi; cyl((sx_ + math.cos(a) * 0.3, sy_ + math.sin(a) * 0.3, 1.1), 0.008, 0.42, iron)
    hot = mat('hotstone', (0.25, 0.2, 0.18), 0.8, emit=1.1 * stones, ecol=(1.0, 0.25, 0.05))
    cold = mat('stone', (0.2, 0.19, 0.18), 0.85)
    for k in range(60):
        r = random.uniform(0.045, 0.075); a = random.uniform(0, 2 * math.pi); d = random.uniform(0, 0.24)
        sphere((sx_ + math.cos(a) * d, sy_ + math.sin(a) * d, 0.95 + random.uniform(0, 0.33) * (1 - d * 2)), r,
               (1, random.uniform(0.7, 1), random.uniform(0.6, 0.9)), hot if random.random() < 0.35 else cold, rot=(random.uniform(0, 3), 0, random.uniform(0, 3)))
    cyl((sx_ - 0.1, sy_ + 0.1, 1.75), 0.09, 1.2, iron)   # chimney pipe
    light('POINT', (sx_, sy_, 1.15), 70 * stones, (1.0, 0.38, 0.12), size=0.25)
    # bucket + ladle by the stove, broom laid over it
    bw = wood('bucket', (0.45, 0.29, 0.15), 4)
    bx, by = -0.68, -0.05
    cyl((bx, by, 0.17), 0.17, 0.34, bw); cyl((bx, by, 0.33), 0.155, 0.01, mat('water', (0.02, 0.03, 0.04), 0.05))
    for zz in (0.07, 0.27): cyl((bx, by, zz), 0.176, 0.025, mat('hoop', (0.15, 0.13, 0.1), 0.4, metal=0.8))
    cyl((bx + 0.06, by - 0.04, 0.37), 0.05, 0.06, bw); rod((bx + 0.06, by - 0.04, 0.38), (bx + 0.3, by - 0.25, 0.52), 0.012, bw)
    broom((bx - 0.25, by + 0.3, 0.36), (bx + 0.25, by - 0.05, 0.40), mat('twig', (0.25, 0.16, 0.1)), mat('leaf', (0.16, 0.18, 0.05), 0.7, sss=0.2))
    if scrap:   # torn-off bottom of the note, lying damp under the bucket's edge
        sm = image_mat('scrap', os.path.join(HERE, 'tex', 'scrap.png')); nt = sm.node_tree
        nt.links.new([n for n in nt.nodes if n.type == 'TEX_IMAGE'][0].outputs['Alpha'], nt.nodes['Principled BSDF'].inputs['Alpha'])
        plane((bx + 0.12, by - 0.3, 0.004), (0.3, 0.173), sm, rot=(0, 0, math.radians(14)))
        light('SPOT', (bx + 0.1, by - 0.6, 0.9), 6, (1.0, 0.7, 0.45), size=0.05, target=(bx + 0.12, by - 0.3, 0), spot=35)
    # door (front wall) + the note
    x0, x1, _, dz = BDOOR; dcx = (x0 + x1) / 2
    dm = wood('bdoor', (0.36, 0.23, 0.12), 2, 0.4)
    for k in range(4): cube((x0 + 0.09 + k * 0.175, -BD + 0.03, dz / 2), (0.17, 0.05, dz - 0.02), dm, bevel=0.006)
    for zz in (0.3, 1.62): cube((dcx, -BD + 0.065, zz), (x1 - x0, 0.03, 0.09), dm)
    rod((x1 - 0.1, -BD + 0.06, 1.0), (x1 - 0.1, -BD + 0.14, 1.0), 0.015, iron); rod((x1 - 0.1, -BD + 0.14, 0.9), (x1 - 0.1, -BD + 0.14, 1.1), 0.015, iron)
    if door_crack:
        plane((x0 + 0.005, -BD + 0.04, dz / 2), (0.012, dz - 0.05), mat('crack', (0.5, 0.65, 1.0), emit=6.0), rot=(math.radians(90), 0, 0))
    if note:
        nm = image_mat('bnote', os.path.join(HERE, '..', 'ep04', 'tex', 'banya_note.png'))
        nt = nm.node_tree; b = nt.nodes['Principled BSDF']; tx = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
        nt.links.new(tx.outputs['Alpha'], b.inputs['Alpha'])
        plane(NOTE, (-0.3, 0.277), nm, rot=(math.radians(90), math.radians(-3), 0))
        sphere((NOTE[0], NOTE[1] - 0.005, NOTE[2] + 0.125), 0.008, m=iron)
    # small lamp in a wooden shade, back-right top corner
    if lamp:
        sphere((1.35, 1.35, 2.05), 0.05, m=mat('bulb', (1.0, 0.7, 0.4), emit=12 * lamp))
        light('POINT', (1.3, 1.3, 2.0), 30 * lamp, (1.0, 0.62, 0.32), size=0.1)
    for k in range(5): cube((1.35, 1.35 - 0.08 + k * 0.04, 2.05), (0.2, 0.012, 0.2), sw, bevel=0)
    if figure: creature_sit((0.38, 1.33, 1.045), 0.85, reach)
    if reach: light('POINT', (-0.35, -0.3, 1.0), 8, (1.0, 0.45, 0.15), size=0.2); light('POINT', (0.6, 0.9, 1.9), 3, (0.5, 0.6, 1.0), size=0.3)
    if figure:
        light('POINT', (0.38, 1.0, 1.85), 0.4, EYE, size=0.05)
    light('POINT', (0, -1.2, 2.0), 5, (0.35, 0.45, 0.8), size=0.8)   # faint cold fill
    if steam:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, BH / 2)); v = bpy.context.object; v.scale = (BW * 2 - 0.1, BD * 2 - 0.1, BH - 0.05)
        v.data.materials.append(steam_mat(steam))
    sc.cycles.volume_step_rate = 4.0; sc.cycles.volume_bounces = 1

# ------------------------------------------------------------------ banya exterior
def banya_ext(eyes=False):
    bg.inputs[0].default_value = (0.03, 0.05, 0.12, 1); bg.inputs[1].default_value = 0.5
    sn = snow_mat()
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=100, y_subdivisions=100, size=50, location=(0, 10, 0)); g = bpy.context.object
    tx = bpy.data.textures.new('drift', 'CLOUDS'); tx.noise_scale = 2.5
    md = g.modifiers.new('d', 'DISPLACE'); md.texture = tx; md.strength = 0.45; _fin(g, sn)
    lm = wood('log', LOG, scale=9.0, bump=0.8); r = 0.13
    hx, hy = 0.0, 6.0; W2, D2, H = 1.5, 1.3, 1.9
    z = r
    while z < H:
        cyl((hx, hy - D2, z), r, W2 * 2 + 0.5, lm, rot=(0, math.radians(90), 0)); cyl((hx, hy + D2, z), r, W2 * 2 + 0.5, lm, rot=(0, math.radians(90), 0))
        cyl((hx - W2, hy, z + r * 0.9), r, D2 * 2 + 0.5, lm, rot=(math.radians(90), 0, 0)); cyl((hx + W2, hy, z + r * 0.9), r, D2 * 2 + 0.5, lm, rot=(math.radians(90), 0, 0))
        z += r * 1.85
    for sx in (-1, 1):   # roof slopes along X (gable faces the camera)
        ang = math.radians(30) * sx
        cube((hx + sx * 0.88, hy, H + 0.5), (2.1, D2 * 2 + 0.8, 0.1), wood('roof', DARKW, 2), rot=(0, ang, 0))
        cube((hx + sx * 0.88, hy, H + 0.6), (2.1, D2 * 2 + 0.9, 0.12), sn, bevel=0.05, rot=(0, ang, 0))
    tri = wood('gable', LOG, 3)
    for gy in (hy - D2 - 0.05, hy + D2 + 0.05):
        me = bpy.data.meshes.new('gable'); me.from_pydata([(hx - W2 - 0.2, gy, H), (hx + W2 + 0.2, gy, H), (hx, gy, H + 1.05)], [], [(0, 1, 2)])
        o = bpy.data.objects.new('gable', me); sc.collection.objects.link(o); o.data.materials.append(tri)
    iron = mat('iron', (0.05, 0.045, 0.04), 0.5, metal=0.8)
    cyl((hx - 0.7, hy + 0.3, H + 1.3), 0.1, 1.4, iron)
    smoke = bpy.data.materials.new('smoke'); smoke.use_nodes = True; nt = smoke.node_tree; nt.nodes.clear()
    o_ = nt.nodes.new('ShaderNodeOutputMaterial'); pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 1.2
    pv.inputs['Color'].default_value = (0.7, 0.72, 0.8, 1); nt.links.new(pv.outputs[0], o_.inputs['Volume'])
    for k in range(7):
        sphere((hx - 0.7 + k * 0.12 + random.uniform(-0.05, 0.05), hy + 0.3, H + 2.05 + k * 0.32), 0.12 + k * 0.06, m=smoke)
    # small low window, warm and steamed; door with a lit gap
    if eyes:
        plane((hx - 0.6, hy - D2 - 0.14, 1.15), (0.5, 0.38), mat('windark', (0.01, 0.01, 0.02), rough=0.1), rot=(math.radians(90), 0, 0))
        for ex in (-0.05, 0.05): sphere((hx - 0.6 + ex, hy - D2 - 0.17, 1.2), 0.022, (1.2, 0.6, 0.8), mat('eye', EYE, emit=60.0))
        light('POINT', (hx - 0.6, hy - D2 - 0.4, 1.2), 0.6, EYE, size=0.05)
    else:
        plane((hx - 0.6, hy - D2 - 0.14, 1.15), (0.5, 0.38), mat('winlit', (1.0, 0.55, 0.22), emit=10.0), rot=(math.radians(90), 0, 0))
    fm = wood('frame', (0.5, 0.4, 0.3), 4, 0.2)
    for (dx, dz, sx, sz) in [(-0.27, 0, 0.06, 0.46), (0.27, 0, 0.06, 0.46), (0, 0.22, 0.6, 0.06), (0, -0.22, 0.6, 0.06)]:
        cube((hx - 0.6 + dx, hy - D2 - 0.17, 1.15 + dz), (sx, 0.06, sz), fm, bevel=0.005)
    if not eyes: light('POINT', (hx - 0.6, hy - D2 - 0.6, 1.15), 7, (1.0, 0.55, 0.2), size=0.3)
    cube((hx + 0.65, hy - D2 - 0.16, 0.85), (0.7, 0.05, 1.65), wood('bdoor', (0.36, 0.23, 0.12), 2, 0.4))
    if not eyes: plane((hx + 0.65, hy - D2 - 0.2, 0.03), (0.66, 0.02), mat('gap', (1.0, 0.6, 0.3), emit=20.0), rot=(math.radians(90), 0, 0))
    fir = mat('fir', (0.015, 0.04, 0.03), rough=0.9)
    for i in range(24):
        fx = random.choice([-1, 1]) * random.uniform(3, 14); fy = random.uniform(7, 20); hgt = random.uniform(4, 9)
        for k in range(5): cone((fx, fy, hgt * (0.2 + k * 0.16)), hgt * (0.26 - k * 0.045), 0.0, hgt * 0.38, fir)
        for k in range(3): cone((fx, fy, hgt * (0.3 + k * 0.2) + 0.08), hgt * (0.2 - k * 0.05), 0.0, hgt * 0.15, sn)
    mat('moon', (1, 0.97, 0.85), emit=14.0); sphere((4, 35, 11), 1.8, m=MATS['moon'])
    plane((0, 45, 10), (160, 50), mat('sky', (0.04, 0.07, 0.17), emit=0.7), rot=(math.radians(90), 0, 0))
    light('SUN', (4, 30, 11), 1.8, (0.55, 0.68, 1.0), size=0.03, target=(0, 0, 0))
    fp = mat('footprint', (0.35, 0.42, 0.6), rough=0.8)   # a single line of footprints to the door, none coming back
    for k in range(8): cube((hx + 0.65 + 0.14 * (-1) ** k, hy - D2 - 0.6 - k * 0.5, 0.05), (0.13, 0.26, 0.02), fp, bevel=0.03)

# ------------------------------------------------------------------ shots
HAND = (0.18, 0.05, 1.32)
SHOTS = {
    'scrap':          dict(set='in', kw=dict(lamp=0.6, scrap=True), cam=((-0.3, -0.85, 0.85), (-0.56, -0.35, 0.02), 26)),
    'scrap_close':    dict(set='in', kw=dict(lamp=0.6, scrap=True), cam=((-0.56, -0.5, 0.6), (-0.56, -0.35, 0.0), 30)),
    'banya_ext_eyes': dict(set='out', mode='eyes', cam=((1.6, -1.5, 1.2), (0.0, 6.0, 1.6), 22)),
}
spec = SHOTS[SHOT]
if spec['set'] == 'in': banya(**spec['kw'])
else: banya_ext(eyes=spec.get('mode') == 'eyes')
loc, tgt, lens = spec['cam']
if WIDE: lens = lens * 0.8
camera(loc, tgt, lens, fstop=2.4)
out = os.path.join(HERE, 'stills' if not PREVIEW else 'preview', ('W_' if WIDE else '') + SHOT + '.png')
os.makedirs(os.path.dirname(out), exist_ok=True)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print('saved', out)
