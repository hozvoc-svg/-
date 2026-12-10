"""НОЧНЫЕ ПРАВИЛА — ep03 «Дом за $5. Часть 3» (new shots only; the rest reuse ep01/ep02 stills). Dark miniature-diorama horror look, Blender Cycles (CPU).
Every shot is ONE still (motion, flicker, snow and grain are added in assemble.py), so a whole episode renders in minutes.
Run:  /opt/bpyenv/bin/python scenes.py -- <shot> [preview] [wide]
Out:  stills/<shot>.png (1242x2208, or 2208x1242 with 'wide')."""
import bpy, math, random, sys, os
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['window_figure']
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
sc.render.resolution_x, sc.render.resolution_y = R
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = -0.4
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

# ------------------------------------------------------------------ the creature («он»)
def creature(loc, height=2.7, arm_up=True, lean=0.0, scale=1.0):
    """Tall, thin, faceless silhouette with two pale glowing eyes. Faces -Y."""
    x, y, z = loc; s = scale; body = mat('void', (0.008, 0.008, 0.012), rough=0.9)
    eye = mat('eye', EYE, emit=18.0)
    h = height * s
    cyl((x, y, z + h * 0.40), 0.11 * s, h * 0.55, body, rot=(lean, 0, 0))                         # torso
    sphere((x, y, z + h * 0.72), 0.17 * s, (1.0, 0.9, 1.25), body)                               # chest/shoulders
    sphere((x, y - 0.02, z + h * 0.88), 0.16 * s, (0.85, 0.9, 1.45), body)                          # long head
    for sx in (-1, 1):
        sphere((x + sx * 0.055 * s, y - 0.15 * s, z + h * 0.89), 0.022 * s, (1.2, 0.6, 0.8), eye)  # eyes
        cyl((x + sx * 0.07 * s, y, z + h * 0.18), 0.045 * s, h * 0.42, body)                        # legs
    # arms: one hanging very low, one raised (fingers to the glass)
    cyl((x - 0.22 * s, y, z + h * 0.42), 0.035 * s, h * 0.55, body, rot=(0, math.radians(8), 0))
    for k in range(4):
        cyl((x - 0.27 * s + k * 0.015 * s, y - 0.01, z + h * 0.11 - k * 0.01), 0.012 * s, 0.22 * s, body, rot=(0, math.radians(4 + k * 3), 0))
    if arm_up:
        cyl((x + 0.22 * s, y - 0.18 * s, z + h * 0.78), 0.035 * s, h * 0.38, body, rot=(math.radians(-38), math.radians(-12), 0))
        for k in range(4):   # long fingers spread
            a = math.radians(-25 + k * 17)
            cyl((x + 0.27 * s + math.sin(a) * 0.1 * s, y - 0.36 * s, z + h * 0.94 + math.cos(a) * 0.1 * s), 0.012 * s, 0.24 * s, body, rot=(math.radians(-80), a, 0))
    else:
        cyl((x + 0.22 * s, y, z + h * 0.42), 0.035 * s, h * 0.55, body, rot=(0, math.radians(-8), 0))

# ------------------------------------------------------------------ interior set
RW, RD, RH = 3.0, 3.0, 2.8     # half width, half depth, height
WIN = (-0.65, 0.65, 1.0, 2.05)  # window x0,x1,z0,z1 on back wall (y=+RD)
DOOR = (0.4, 1.5, 0.0, 2.0)     # door y0,y1,z0,z1 on right wall (x=+RW)
def logs_wall(axis, fixed, span, hole=None):
    m = wood('log', LOG, scale=9.0, bump=0.8); r = 0.14; z = r
    while z < RH:
        segs = [span]
        if hole and hole[2] - r * 0.5 < z < hole[3] + r * 0.5:
            segs = [(span[0], hole[0]), (hole[1], span[1])]
        for a, b in segs:
            c = (a + b) / 2; L = b - a
            if L < 0.05: continue
            if axis == 'x': cyl((c, fixed, z), r, L, m, rot=(0, math.radians(90), 0))
            else: cyl((fixed, c, z), r, L, m, rot=(math.radians(90), 0, 0))
        z += r * 1.85
def interior(phone=None, match=False, fire=True, moon=1.0, lamp=True, door_glow=False, figure=False, figure_inside=False, note='note_a', lamp_power=1.0, clock=True):
    # floor planks
    pm = wood('plank', PLANK, scale=1.5, bump=0.3)
    x = -RW
    while x < RW:
        cube((x + 0.125, 0, -0.03), (0.245, RD * 2, 0.06), pm, bevel=0.01); x += 0.25
    cube((0, 0, RH + 0.05), (RW * 2, RD * 2, 0.1), wood('ceil', DARKW, 2))
    logs_wall('x', RD, (-RW, RW), WIN)                                  # back wall with window
    logs_wall('y', -RW, (-RD, RD))                                      # left
    logs_wall('y', RW, (-RD, RD), DOOR)                                 # right with door
    # window frame + frost + sill
    fm = wood('frame', (0.55, 0.45, 0.35), 4, 0.2)
    x0, x1, z0, z1 = WIN; cx = (x0 + x1) / 2; cz = (z0 + z1) / 2
    for (lx, lz, sx, sz) in [(x0, cz, 0.08, z1 - z0 + 0.1), (x1, cz, 0.08, z1 - z0 + 0.1), (cx, z0, x1 - x0 + 0.1, 0.08),
                             (cx, z1, x1 - x0 + 0.1, 0.08), (cx, cz, 0.05, z1 - z0), (cx, cz + 0.12, x1 - x0, 0.05)]:
        cube((lx, RD - 0.02, lz), (sx, 0.12, sz), fm, bevel=0.01)
    cube((cx, RD - 0.16, z0 - 0.06), (x1 - x0 + 0.4, 0.3, 0.06), fm)
    plane((cx, RD + 0.02, cz), (x1 - x0, z1 - z0), frost_mat(), rot=(math.radians(90), 0, 0))
    # outside the window: snow, dark firs, moon, sky
    plane((0, RD + 8, 0.0), (40, 16), snow_mat())
    sky = mat('sky', (0.05, 0.09, 0.2), emit=0.6); plane((0, RD + 16, 6), (60, 14), sky, rot=(math.radians(90), 0, 0))
    mat('moon', (1, 0.97, 0.85), emit=12.0); sphere((2.2, RD + 15, 5.3), 0.9, m=MATS['moon'])
    fir = mat('fir', (0.01, 0.025, 0.02), rough=0.9)
    for i in range(16):
        fx = -9 + i * 1.2 + random.uniform(-0.4, 0.4); fy = RD + random.uniform(5, 11); hgt = random.uniform(3, 6)
        for k in range(4): cone((fx, fy, hgt * (0.25 + k * 0.2)), hgt * (0.28 - k * 0.05), 0.0, hgt * 0.45, fir)
    if moon:
        light('SUN', (0, RD + 6, 6), 1.6 * moon, (0.55, 0.68, 1.0), size=0.02, target=(0.1, 0.5, 0.0))
        light('AREA', (cx, RD + 0.25, cz), 14 * moon, (0.5, 0.65, 1.0), size=1.3, target=(cx, 0, 0.6))
    if figure:
        creature((0.15, RD + 1.3, 0.0), height=2.45, arm_up=True)
        light('POINT', (0.15, RD + 1.0, 2.2), 0.6, EYE, size=0.05)
    # table + note + oil lamp
    tm = wood('table', (0.36, 0.22, 0.12), 3, 0.2)
    cube((cx, RD - 0.55, 0.78), (1.5, 0.75, 0.06), tm)
    for lx in (-0.65, 0.65):
        for ly in (-0.28, 0.28): cube((cx + lx, RD - 0.55 + ly, 0.38), (0.07, 0.07, 0.76), tm)
    if note:
        nm = image_mat('note', os.path.join(HERE, '..', 'ep01', 'tex', note + '.png') if note != 'note_back' else os.path.join(HERE, 'tex', 'note_back.png'), emit=0.0)
        plane((cx + 0.15, RD - 0.6, 0.815), (0.33, 0.44), nm, rot=(0, 0, math.radians(-8)))
    lx, ly = cx - 0.48, RD - 0.48
    brass = mat('brass', (0.6, 0.42, 0.16), rough=0.35, metal=1.0)
    cyl((lx, ly, 0.86), 0.08, 0.1, brass); cyl((lx, ly, 0.93), 0.03, 0.06, brass)
    glass = mat('glass', (1, 0.95, 0.88), rough=0.05, trans=1.0); cyl((lx, ly, 1.04), 0.045, 0.18, glass)
    if lamp:
        sphere((lx, ly, 1.0), 0.016, (1, 1, 2.0), mat('flame', (1.0, 0.55, 0.15), emit=25.0))
        light('POINT', (lx, ly, 1.02), 9 * lamp_power, (1.0, 0.55, 0.22), size=0.05)
    # wall clock with hands at 3:07
    if clock:
        cxk, czk = x1 + 0.42, 1.95
        cyl((cxk, RD - 0.17, czk), 0.2, 0.05, wood('clockw', (0.3, 0.17, 0.08)), rot=(math.radians(90), 0, 0))
        cyl((cxk, RD - 0.2, czk), 0.17, 0.02, mat('face', (0.85, 0.80, 0.68), rough=0.7), rot=(math.radians(90), 0, 0))
        ink = mat('ink', (0.02, 0.02, 0.02))
        for k in range(12):
            a = k * math.pi / 6; cube((cxk + math.sin(a) * 0.14, RD - 0.215, czk + math.cos(a) * 0.14), (0.012, 0.005, 0.03), ink, bevel=0, rot=(0, -a, 0))
        for ang, L, w in ((math.radians(3 * 30 + 3.5), 0.09, 0.022), (math.radians(42), 0.14, 0.014)):
            cube((cxk + math.sin(ang) * L / 2, RD - 0.225, czk + math.cos(ang) * L / 2), (w, 0.008, L), ink, bevel=0, rot=(0, ang, 0))
    # door
    dm = wood('door', (0.33, 0.21, 0.12), 2, 0.4)
    y0, y1, _, dz = DOOR; dcy = (y0 + y1) / 2
    for k in range(5): cube((RW - 0.06, y0 + 0.11 + k * 0.22, dz / 2 + 0.03), (0.06, 0.21, dz - 0.04), dm, bevel=0.008)
    for zz in (0.4, 1.6): cube((RW - 0.1, dcy, zz), (0.03, y1 - y0, 0.1), dm)
    cyl((RW - 0.14, y0 + 0.15, 1.0), 0.03, 0.06, mat('iron', (0.1, 0.1, 0.1), 0.4, metal=1), rot=(0, math.radians(90), 0))
    for (yy, zz, sy, sz) in [(y0 - 0.05, dz / 2, 0.1, dz), (y1 + 0.05, dz / 2, 0.1, dz), (dcy, dz + 0.05, y1 - y0 + 0.2, 0.1)]:
        cube((RW - 0.08, yy, zz), (0.16, sy, sz), fm)
    if door_glow:   # light leaking under the door, two dark gaps = feet standing outside
        g = mat('gap', (1.0, 0.75, 0.45), emit=25.0)
        segs = [(y0, y0 + 0.33), (y0 + 0.43, y0 + 0.6), (y0 + 0.72, y1)]
        for a, b in segs: plane((RW - 0.03, (a + b) / 2, 0.02), (0.03, b - a), g, rot=(0, math.radians(90), 0))
        light('AREA', (RW - 0.1, dcy, 0.02), 6, (1.0, 0.7, 0.4), size=0.9, target=(0, dcy, 0))
    # Russian stove on the left wall
    st = mat('stove', (0.72, 0.70, 0.66), rough=0.85)
    sx_, sy_ = -RW + 0.85, 0.9
    body = cube((sx_, sy_, 0.85), (1.5, 1.7, 1.7), st, bevel=0.06)
    cut = cube((sx_ + 0.6, sy_, 0.92), (0.6, 0.8, 0.5), None, bevel=0); cut2 = cyl((sx_ + 0.6, sy_, 1.17), 0.4, 0.6, None, rot=(0, math.radians(90), 0))
    cut2.scale = (0.45, 1, 1)
    for c in (cut, cut2):
        bm = body.modifiers.new('cut', 'BOOLEAN'); bm.operation = 'DIFFERENCE'; bm.object = c; c.hide_render = True; c.hide_viewport = True
    body.modifiers.move(len(body.modifiers) - 1, 0); body.modifiers.move(len(body.modifiers) - 1, 0)
    cube((sx_ + 0.3, sy_, 0.95), (0.05, 0.9, 0.7), mat('soot', (0.02, 0.015, 0.012), rough=1.0), bevel=0)
    cube((sx_, sy_, 1.95), (1.0, 1.1, 0.5), st, bevel=0.05)
    cube((sx_ + 0.15, sy_ + 0.7, 2.4), (0.45, 0.45, 0.9), st, bevel=0.04)          # chimney
    cube((sx_ + 0.77, sy_, 0.62), (0.1, 1.1, 0.06), st, bevel=0.02)                   # shelf
    if fire:
        fl = mat('fire', (1.0, 0.35, 0.05), emit=40.0, ecol=(1.0, 0.38, 0.06))
        for k in range(9): cone((sx_ + 0.48 + random.uniform(-0.05, 0.05), sy_ - 0.28 + k * 0.07, 0.8 + random.uniform(0, 0.04)), 0.045, 0.0, random.uniform(0.12, 0.26), fl, rot=(random.uniform(-0.25, 0.25), random.uniform(-0.2, 0.2), 0))
        for k in range(3): cyl((sx_ + 0.5, sy_ - 0.2 + k * 0.2, 0.74), 0.035, 0.5, mat('char', (0.03, 0.02, 0.015)), rot=(0, math.radians(90), math.radians(20 * (k - 1))))
        cube((sx_ + 0.5, sy_, 0.7), (0.3, 0.7, 0.04), mat('ember', (1.0, 0.2, 0.02), emit=8.0), bevel=0)
        light('POINT', (sx_ + 0.75, sy_, 0.9), 45, (1.0, 0.45, 0.15), size=0.2)
    else:
        cube((sx_ + 0.5, sy_, 0.7), (0.3, 0.7, 0.04), mat('ash', (0.12, 0.11, 0.1)), bevel=0)
        sphere((sx_ + 0.55, sy_ + 0.1, 0.73), 0.02, m=mat('lastember', (1.0, 0.15, 0.02), emit=6.0))
    if match:
        mx, my, mz = sx_ + 0.95, sy_ - 0.05, 0.95
        cyl((mx, my, mz - 0.06), 0.004, 0.12, mat('stick', (0.8, 0.65, 0.4)), rot=(0, math.radians(-25), 0))
        cone((mx + 0.03, my, mz + 0.02), 0.012, 0.0, 0.05, mat('mflame', (1.0, 0.6, 0.2), emit=60.0), rot=(0, math.radians(-10), 0))
        light('POINT', (mx + 0.05, my, mz + 0.03), 3.5, (1.0, 0.55, 0.2), size=0.01)
    if phone:   # smartphone lying on the table, screen up and glowing
        px, py = cx - 0.2, RD - 0.72
        cube((px, py, 0.818), (0.075, 0.155, 0.008), mat('phonebody', (0.02, 0.02, 0.025), rough=0.25), bevel=0.004)
        plane((px, py, 0.8225), (0.069, 0.149), image_mat('screen_' + phone, os.path.join(HERE, 'tex', phone + '.png'), emit=2.2))
        light('AREA', (px, py, 0.9), 2.0, (0.75, 0.8, 1.0), size=0.12, target=(px, py, 2.0))
    # bench, bucket, rug, red-corner shelf
    cube((-RW + 0.3, -1.4, 0.45), (0.4, 1.8, 0.07), tm); cube((-RW + 0.3, -2.2, 0.22), (0.35, 0.07, 0.44), tm); cube((-RW + 0.3, -0.6, 0.22), (0.35, 0.07, 0.44), tm)
    cyl((RW - 0.45, RD - 0.5, 0.2), 0.18, 0.4, wood('bucket', (0.4, 0.27, 0.14), 4))
    rug = mat('rug', (0.42, 0.08, 0.06), rough=0.95)
    cube((0.2, 0.3, 0.005), (1.6, 2.2, 0.01), rug, bevel=0)
    if figure_inside:
        creature((-0.32, 0.6, 0.0), height=2.7, arm_up=False, scale=1.0)
        light('POINT', (-0.32, 0.3, 2.45), 0.5, EYE, size=0.05)
    light('POINT', (0, -RD + 0.4, RH - 0.3), 3, (0.35, 0.45, 0.8), size=1.0)     # faint fill so blacks are not dead

# ------------------------------------------------------------------ exterior set
def exterior(mode='night'):
    bg.inputs[0].default_value = (0.03, 0.05, 0.12, 1) if mode != 'morning' else (0.45, 0.42, 0.48, 1); bg.inputs[1].default_value = 0.5 if mode != 'morning' else 0.7
    sn = snow_mat()
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=60, location=(0, 10, 0)); g = bpy.context.object
    tx = bpy.data.textures.new('drift', 'CLOUDS'); tx.noise_scale = 2.5
    md = g.modifiers.new('d', 'DISPLACE'); md.texture = tx; md.strength = 0.5
    _fin(g, sn)
    lm = wood('log', LOG, scale=9.0, bump=0.8); r = 0.16
    hx, hy = 0.0, 8.0; W2, D2, H = 2.6, 2.2, 2.4
    z = r
    while z < H:   # log box with crossing corners
        cyl((hx, hy - D2, z), r, W2 * 2 + 0.6, lm, rot=(0, math.radians(90), 0)); cyl((hx, hy + D2, z), r, W2 * 2 + 0.6, lm, rot=(0, math.radians(90), 0))
        cyl((hx - W2, hy, z + r * 0.9), r, D2 * 2 + 0.6, lm, rot=(math.radians(90), 0, 0)); cyl((hx + W2, hy, z + r * 0.9), r, D2 * 2 + 0.6, lm, rot=(math.radians(90), 0, 0))
        z += r * 1.85
    # gable roof covered with snow
    for sx in (-1, 1):
        ang = math.radians(38) * sx
        cube((hx + sx * 1.45, hy, H + 1.05), (3.5, D2 * 2 + 1.0, 0.12), wood('roof', DARKW, 2), rot=(0, ang, 0))
        cube((hx + sx * 1.45, hy, H + 1.17), (3.5, D2 * 2 + 1.1, 0.14), sn, bevel=0.06, rot=(0, ang, 0))
    tri = wood('gable', LOG, 3)
    for gy in (hy - D2 - 0.05, hy + D2 + 0.05):
        me = bpy.data.meshes.new('gable'); me.from_pydata([(hx - W2 - 0.2, gy, H), (hx + W2 + 0.2, gy, H), (hx, gy, H + 2.15)], [], [(0, 1, 2)])
        o = bpy.data.objects.new('gable', me); sc.collection.objects.link(o); o.data.materials.append(tri)
    cube((hx + 1.2, hy + 0.6, H + 2.1), (0.4, 0.4, 1.2), mat('brick', (0.3, 0.12, 0.08)))
    # windows: one warm lit, one dark
    win = mat('winlit', (1.0, 0.6, 0.25), emit=14.0) if mode == 'night' else mat('windark', (0.01, 0.01, 0.02), rough=0.1)
    plane((hx - 1.1, hy - D2 - 0.17, 1.35), (0.8, 0.9), win, rot=(math.radians(90), 0, 0))
    if mode == 'eyes':
        for ex in (-0.06, 0.06): sphere((hx + 1.1 + ex, hy - D2 - 0.215, 1.5), 0.024, (1.2, 0.6, 0.8), mat('eye', EYE, emit=60.0))
        light('POINT', (hx + 1.1, hy - D2 - 0.4, 1.5), 0.8, EYE, size=0.05)
    plane((hx + 1.1, hy - D2 - 0.17, 1.35), (0.8, 0.9), mat('windark', (0.01, 0.01, 0.02), rough=0.1), rot=(math.radians(90), 0, 0))
    fm = wood('frame', (0.55, 0.45, 0.35), 4, 0.2)
    for wx in (-1.1, 1.1):
        for (dx, dz, sx, sz) in [(-0.43, 0, 0.08, 1.0), (0.43, 0, 0.08, 1.0), (0, 0.5, 0.95, 0.08), (0, -0.5, 1.0, 0.1), (0, 0, 0.05, 0.9)]:
            cube((hx + wx + dx, hy - D2 - 0.2, 1.35 + dz), (sx, 0.08, sz), fm, bevel=0.01)
    if mode == 'night': light('POINT', (hx - 1.1, hy - D2 - 0.8, 1.35), 12, (1.0, 0.55, 0.2), size=0.4)
    # porch and door
    cube((hx, hy - D2 - 0.05, 1.0), (0.9, 0.05, 1.9), wood('door', (0.33, 0.21, 0.12), 2, 0.4))
    # fence
    pm = wood('plank', PLANK, 1.5)
    for i in range(22):
        fx = -7 + i * 0.65
        if -1.0 < fx < 1.0: continue
        cube((fx, hy - 4.2, 0.6), (0.12, 0.06, 1.2 + random.uniform(-0.2, 0.15)), pm, rot=(random.uniform(-0.08, 0.08), random.uniform(-0.1, 0.1), 0))
    cube((0, hy - 4.2, 0.8), (14, 0.05, 0.08), pm); cube((0, hy - 4.2, 0.35), (14, 0.05, 0.08), pm)
    # firs and bare birches
    fir = mat('fir', (0.015, 0.04, 0.03), rough=0.9)
    for i in range(26):
        fx = random.choice([-1, 1]) * random.uniform(4, 16); fy = random.uniform(9, 22); hgt = random.uniform(4, 9)
        for k in range(5): cone((fx, fy, hgt * (0.2 + k * 0.16)), hgt * (0.26 - k * 0.045), 0.0, hgt * 0.38, fir)
        for k in range(3): cone((fx, fy, hgt * (0.3 + k * 0.2) + 0.08), hgt * (0.2 - k * 0.05), 0.0, hgt * 0.15, sn)
    # moon + sky + moonlight
    if mode == 'morning':
        plane((0, 50, 10), (160, 50), mat('skym', (0.75, 0.62, 0.62), emit=1.2), rot=(math.radians(90), 0, 0))
        light('SUN', (-20, 40, 3), 2.2, (1.0, 0.72, 0.55), size=0.05, target=(0, 0, 0))
    else:
        mat('moon', (1, 0.97, 0.85), emit=14.0); sphere((-6, 40, 14), 2.2, m=MATS['moon'])
        plane((0, 50, 10), (160, 50), mat('sky', (0.04, 0.07, 0.17), emit=0.7), rot=(math.radians(90), 0, 0))
        light('SUN', (-6, 30, 14), 1.8 if mode == 'night' else 3.0, (0.55, 0.68, 1.0), size=0.03, target=(0, 0, 0))
    # footprints leading to the door
    fp = mat('footprint', (0.35, 0.42, 0.6), rough=0.8)
    for k in range(9):
        cube((0.2 * (-1) ** k, hy - D2 - 0.8 - k * 0.55, 0.06), (0.14, 0.28, 0.02), fp, bevel=0.03)

# ------------------------------------------------------------------ shots
RDf = RD
SHOTS = {
    'phone':       dict(set='in', kw=dict(phone='screen_rec', note=None, fire=True, lamp=False, moon=0.8), cam=((-0.5, RDf - 1.25, 1.3), (-0.2, RDf - 0.72, 0.82), 55)),
    'phone_close': dict(set='in', kw=dict(phone='screen_rec', note=None, fire=True, lamp=False, moon=0.6), cam=((-0.2, RDf - 0.735, 1.16), (-0.2, RDf - 0.72, 0.82), 40)),
    'phone_dark':  dict(set='in', kw=dict(phone='screen_off', note=None, fire=False, lamp=False, moon=0.5), cam=((-0.2, RDf - 0.735, 1.16), (-0.2, RDf - 0.72, 0.82), 40)),
}
spec = SHOTS[SHOT]
if spec['set'] == 'in': interior(**spec['kw'])
else: exterior(spec.get('mode', 'night'))
loc, tgt, lens = spec['cam']
if WIDE: lens = lens * 0.8
camera(loc, tgt, lens, fstop=2.4)
os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
out = os.path.join(HERE, 'stills' if not PREVIEW else 'preview', ('W_' if WIDE else '') + SHOT + '.png')
os.makedirs(os.path.dirname(out), exist_ok=True)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print('saved', out)
