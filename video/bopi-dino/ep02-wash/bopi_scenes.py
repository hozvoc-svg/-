"""Bopi Dino - ep02 'Wash Your Hands' (+ HI / BYE shots for the long-form compilation). Stylized glossy 3D (Pixar / nursery-3D look), Blender Cycles on CPU.
Run:  /opt/bpyenv/bin/python bopi_scenes.py -- S1 [preview] [frames=a-b]
Frames go to frames/S1/f_0001.png ...  Shot timings follow song.json (120 bpm, song starts at 2.5 s)."""
import bpy, math, random, sys, os
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['S1']
SHOT = ARGS[0]; PREVIEW = 'preview' in ARGS; WIDE = 'wide' in ARGS   # wide: 16:9 render for the long-form video
FR = [a for a in ARGS if a.startswith('frames=')]
FPS = 12
# shot: (start s, end s) in the final timeline
SHOTS = {'S1': (0.0, 2.5), 'S2': (2.5, 6.5), 'S3': (6.5, 10.5), 'S4': (10.5, 14.5), 'S5': (14.5, 18.5),
         'S6': (18.5, 22.5), 'S7': (22.5, 26.5), 'S8': (26.5, 30.5), 'S9': (30.5, 36.5),
         'HI': (0.0, 5.0), 'BYE': (0.0, 6.0)}
T0, T1 = SHOTS[SHOT]; NF = int(round((T1 - T0) * FPS))
BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(hash(SHOT) % 1000)
def F(t):  # seconds inside the shot -> frame number
    return 1 + t * FPS
def beat_t(b):  # absolute song beat -> seconds inside this shot
    return 2.5 + b * BEAT - T0

# ------------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = 10; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.06
sc.render.use_persistent_data = True; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
sc.cycles.transmission_bounces = 6; sc.cycles.transparent_max_bounces = 8; sc.cycles.volume_bounces = 0
sc.render.resolution_x, sc.render.resolution_y = (960, 540) if WIDE else (540, 960)
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -0.3
try: sc.view_settings.look = 'None'
except Exception: pass
sc.render.film_transparent = False
world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.75, 0.88, 1.0, 1); bg.inputs[1].default_value = 0.2

# ------------------------------------------------------------------ materials
MATS = {}
def P(b, names, v):
    for n in ([names] if isinstance(names, str) else names):
        if n in b.inputs: b.inputs[n].default_value = v; return
def toon(name, rgb, rough=0.35, sss=0.15, coat=0.4, emit=0.0, metal=0.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    P(b, 'Base Color', (*rgb, 1)); P(b, 'Roughness', rough); P(b, 'Metallic', metal)
    P(b, ['Subsurface Weight', 'Subsurface'], sss); P(b, 'Subsurface Radius', (0.4, 0.25, 0.2)); P(b, 'Subsurface Scale', 0.05)
    P(b, ['Coat Weight', 'Clearcoat'], coat); P(b, ['Coat Roughness', 'Clearcoat Roughness'], 0.15)
    P(b, ['Sheen Weight', 'Sheen'], 0.2)
    if emit: P(b, ['Emission Color', 'Emission'], (*rgb, 1)); P(b, 'Emission Strength', emit)
    MATS[name] = m; return m
def bubble_mat():
    if 'bubble' in MATS: return MATS['bubble']
    m = bpy.data.materials.new('bubble'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    P(b, 'Base Color', (1, 1, 1, 1)); P(b, 'Roughness', 0.0); P(b, ['Transmission Weight', 'Transmission'], 1.0); P(b, 'IOR', 1.02)
    P(b, 'Thin Film Thickness', 480.0); P(b, 'Thin Film IOR', 1.33)
    MATS['bubble'] = m; return m
def tiles_mat():
    m = bpy.data.materials.new('tiles'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 24.0
    ck.inputs['Color1'].default_value = (0.30, 0.66, 0.95, 1); ck.inputs['Color2'].default_value = (0.45, 0.78, 1.0, 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    nt.links.new(ck.outputs['Color'], b.inputs['Base Color']); P(b, 'Roughness', 0.3)
    return m

MINT = (0.12, 0.62, 0.30); BELLY = (1.0, 0.80, 0.35); SPIKE = (1.0, 0.32, 0.05); PINK = (1.0, 0.35, 0.45)
WHITE = (0.97, 0.97, 0.97); BLACK = (0.01, 0.01, 0.015); MOUTH = (0.35, 0.03, 0.06); TONGUE = (1.0, 0.35, 0.42)
BRUSH = (0.15, 0.45, 1.0); GERM = (0.55, 0.20, 0.85); WOOD = (0.95, 0.75, 0.55); DUCK = (1.0, 0.82, 0.1)

# ------------------------------------------------------------------ helpers
def _fin(o, mat, parent, smooth=True):
    if mat: o.data.materials.append(mat)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o
def sphere(loc, r=1, s=(1, 1, 1), mat=None, parent=None, seg=48, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = s; return _fin(o, mat, parent)
def cube(loc, size, mat=None, parent=None, bevel=0.05, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 4
    return _fin(o, mat, parent, smooth=True)
def cone(loc, r1, r2, depth, mat=None, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    return _fin(bpy.context.object, mat, parent)
def cyl(loc, r, depth, mat=None, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; md = o.modifiers.new('b', 'BEVEL'); md.width = min(r, depth) * 0.3; md.segments = 4; md.limit_method = 'ANGLE'
    return _fin(o, mat, parent)
def torus(loc, R, r, mat=None, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=48, minor_segments=16)
    return _fin(bpy.context.object, mat, parent)
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o
def K(o, path, t, v, interp=None):
    setattr(o, path, v); o.keyframe_insert(path, frame=F(t))
def light(kind, loc, energy, color=(1, 1, 1), size=3, target=(0, 0, 1)):
    d = bpy.data.lights.new(kind, kind); d.energy = energy; d.color = color
    if kind == 'AREA': d.size = size
    o = bpy.data.objects.new(kind, d); sc.collection.objects.link(o); o.location = loc
    tr = o.constraints.new('TRACK_TO'); tr.target = empty('lt', target); tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    return o
def camera(loc, target, lens=50, fstop=2.8):
    d = bpy.data.cameras.new('cam'); d.lens = lens; d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    if WIDE: d.sensor_fit = 'VERTICAL'; d.sensor_height = 36   # same vertical framing as the 9:16 version, wider view
    o = bpy.data.objects.new('cam', d); sc.collection.objects.link(o); o.location = loc; sc.camera = o
    t = empty('camtarget', target); tr = o.constraints.new('TRACK_TO'); tr.target = t
    tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'; d.dof.focus_object = t
    return o, t

# ------------------------------------------------------------------ Bopi
class Bopi:
    """Chubby baby dinosaur. Faces -Y (towards the camera). Rig = empties that shots animate."""
    def __init__(self, loc=(0, 0, 0)):
        mint = toon('mint', MINT); belly = toon('belly', BELLY); spike = toon('spike', SPIKE, coat=0.6)
        white = toon('white', WHITE, rough=0.15, sss=0.0, coat=0.8); black = toon('black', BLACK, rough=0.1, sss=0, coat=1.0)
        pink = toon('pink', PINK, rough=0.6); mouthm = toon('mouth', MOUTH, rough=0.6, sss=0); tongue = toon('tongue', TONGUE, rough=0.4)
        hl = toon('hl', WHITE, emit=6.0)
        self.root = empty('bopi', loc)
        self.body = empty('body', (0, 0, 0), self.root)            # squash / stretch pivot at the feet
        b = self.body
        sphere((0, 0, 0.62), 0.55, (1.0, 0.92, 1.05), mint, b)                       # torso
        sphere((0, -0.33, 0.56), 0.40, (0.85, 0.48, 0.95), belly, b)                 # belly
        for x in (-0.26, 0.26):                                                      # feet
            sphere((x, -0.12, 0.12), 0.2, (1, 1.25, 0.65), mint, b)
            for k in (-1, 0, 1): sphere((x + k * 0.07, -0.35, 0.1), 0.045, (1, 1, 0.8), white, b)   # toe claws
        tail = cone((0, 0.55, 0.35), 0.26, 0.02, 0.75, mint, b, rot=(math.radians(-70), 0, 0))
        for i, (y, z, s) in enumerate([(0.35, 1.0, 0.13), (0.5, 0.78, 0.12), (0.6, 0.55, 0.1), (0.75, 0.38, 0.08)]):
            cone((0, y, z), s, 0.0, s * 1.6, spike, b, rot=(math.radians(-40 - i * 12), 0, 0))
        # arms (shoulder empties rotate)
        self.armL = empty('armL', (0.44, -0.08, 0.85), b); self.armR = empty('armR', (-0.44, -0.08, 0.85), b)
        for a, sx in ((self.armL, 1), (self.armR, -1)):
            sphere((sx * 0.07, -0.02, -0.14), 0.13, (0.8, 0.8, 1.55), mint, a, rot=(0, math.radians(sx * 20), 0))
        self.handR = empty('handR', (-0.2, -0.1, -0.3), self.armR)
        # head
        self.head = empty('head', (0, 0, 1.05), b)
        h = self.head
        sphere((0, 0, 0.42), 0.5, (1.05, 0.95, 0.92), mint, h)                       # skull
        sphere((0, -0.33, 0.30), 0.34, (1.05, 0.75, 0.62), mint, h)                  # snout
        for i, (y, z, s) in enumerate([(-0.1, 0.93, 0.11), (0.12, 0.93, 0.14), (0.32, 0.82, 0.13), (0.45, 0.62, 0.11)]):
            cone((0, y, z), s, 0.0, s * 2.0, spike, h, rot=(math.radians(-5 - i * 28), 0, 0))
        for x in (-0.07, 0.07): sphere((x, -0.6, 0.36), 0.025, (1, 0.6, 1), toon('nostril', (0.12, 0.4, 0.2)), h)
        for x in (-0.36, 0.36): sphere((x, -0.38, 0.22), 0.09, (1, 0.4, 0.7), pink, h)   # cheeks (blush)
        self.cheeks = []
        for x in (-0.27, 0.27):   # puffable cheeks for swishing (hidden inside until puffed)
            c = sphere((x, -0.35, 0.22), 0.15, (0.4, 0.4, 0.4), mint, h); self.cheeks.append(c)
        # eyes
        self.eyes = []
        for x in (-0.19, 0.19):
            e = empty('eye', (x, -0.33, 0.58), h)
            sphere((0, 0, 0), 0.16, (1, 0.8, 1.1), white, e)
            sphere((0, -0.1, -0.01), 0.1, (1, 0.6, 1.1), toon('iris', (0.35, 0.18, 0.06), rough=0.1, sss=0, coat=1.0), e)
            sphere((0, -0.135, -0.01), 0.062, (1, 0.6, 1.1), black, e)
            sphere((-0.035, -0.17, 0.05), 0.03, (1, 0.6, 1), hl, e)
            sphere((0.03, -0.17, -0.04), 0.015, (1, 0.6, 1), hl, e)
            self.eyes.append(e)
        for x, rz in ((-0.19, 12), (0.19, -12)):   # eyebrows
            self.brow = cube((x, -0.36, 0.8), (0.12, 0.03, 0.025), toon('brow', (0.12, 0.45, 0.25)), h, bevel=0.012, rot=(0, math.radians(rz), 0))
        # mouth: the empty sits on the upper lip line, so scaling it in Z opens the mouth downwards like a jaw
        self.mouth = empty('mouth', (0, -0.6, 0.2), h)
        sphere((0, 0, -0.085), 0.17, (1.25, 0.3, 0.5), mouthm, self.mouth)
        sphere((0, -0.02, -0.125), 0.1, (1.2, 0.3, 0.35), tongue, self.mouth)
        # upper teeth: small rounded teeth hanging from the lip line along the curve of the mouth (parented to the head, never stretched)
        self.teeth = []
        for k in range(6):
            x = -0.13 + k * 0.052; big = 1.12 if k in (2, 3) else 1.0
            y = -0.6 - 0.051 * math.sqrt(max(0.0, 1 - (x / 0.2125) ** 2)) - 0.006
            t = sphere((x, y, 0.166), 0.027 * big, (1.0, 0.42, 1.3), toon('tooth', (0.98, 0.97, 0.92), rough=0.4, sss=0.1, coat=0.25), h, seg=24, rot=(0, 0, -math.asin(x / 0.2125) * 0.6))
            self.teeth.append(t)
        self.mouth.scale = (1, 1, 0.35)
        self.sparkle_pt = (0.0, -0.7, 0.2)

    def bounce(self, t0, t1, every=0.5, h=0.06, sway=4):
        t = t0; i = 0
        while t <= t1 + 1e-6:
            K(self.body, 'location', t, (0, 0, 0)); K(self.body, 'scale', t, (1.05, 1.05, 0.93))
            if t + every / 2 <= t1:
                K(self.body, 'location', t + every / 2, (0, 0, h)); K(self.body, 'scale', t + every / 2, (0.97, 0.97, 1.04))
            K(self.head, 'rotation_euler', t, (0, math.radians(sway * (1 if i % 2 else -1)), 0))
            t += every; i += 1
    def blink(self, t):
        for e in self.eyes:
            K(e, 'scale', t - 0.05, (1, 1, 1)); K(e, 'scale', t + 0.03, (1, 1, 0.08)); K(e, 'scale', t + 0.12, (1, 1, 1))
    def mouth_open(self, t, amt):
        K(self.mouth, 'scale', t, (1 + amt * 0.1, 1, 0.35 + amt * 0.9))
    def sing(self, t0, t1, rate=0.25):
        t = t0; k = 0
        while t < t1:
            self.mouth_open(t, 0.65 if k % 2 == 0 else 0.15); t += rate; k += 1
        self.mouth_open(t1, 0.1)

def toothbrush(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    e = empty('brush', loc, parent); e.rotation_euler = rot
    cyl((0, 0, 0), 0.045, 0.8, toon('brushh', BRUSH, coat=0.9), e)
    cube((0, -0.03, 0.38), (0.07, 0.06, 0.12), toon('brushhead', BRUSH, coat=0.9), e, bevel=0.02)
    for k in range(3):
        for j in range(2):
            cyl((-0.02 + j * 0.04, -0.08, 0.34 + k * 0.035), 0.012, 0.06, toon('bristle', WHITE), e, rot=(math.radians(90), 0, 0))
    cube((0, -0.1, 0.38), (0.06, 0.04, 0.09), toon('paste', (0.4, 0.85, 1.0), rough=0.6), e, bevel=0.02)   # toothpaste blob
    return e
def germ(loc, parent=None, s=1.0, glow=0.0):
    e = empty('germ', loc, parent); e.scale = (s, s, s)
    gm = toon('germglow', GERM, rough=0.5, emit=glow) if glow else toon('germ', GERM, rough=0.5)
    sphere((0, 0, 0), 0.05, (1, 1, 1), gm, e, seg=24)
    for k in range(6):
        a = k * math.pi / 3
        cone((0.055 * math.cos(a), 0, 0.055 * math.sin(a)), 0.015, 0.0, 0.03, gm, e, rot=(0, -a + math.pi / 2, 0))
    for x in (-0.017, 0.017):
        sphere((x, -0.042, 0.012), 0.014, (1, 1, 1), toon('white', WHITE), e, seg=16)
        sphere((x, -0.054, 0.012), 0.007, (1, 1, 1), toon('black', BLACK), e, seg=12)
    return e
def bubble(loc, r, parent=None):
    return sphere(loc, r, (1, 1, 1), bubble_mat(), parent, seg=32)

def bathroom(mirror=True):
    wall = cube((0, 2.0, 2.5), (12, 0.2, 8), tiles_mat(), bevel=0); wall.data.materials.clear(); wall.data.materials.append(tiles_mat())
    floor = cube((0, 0, -0.05), (12, 8, 0.1), toon('floor', (0.95, 0.6, 0.7), rough=0.3), bevel=0)
    cube((2.2, 1.4, 0.55), (1.6, 1.0, 1.1), toon('cabinet', (1.0, 1.0, 1.0), rough=0.3), bevel=0.08)   # sink cabinet
    cube((2.2, 1.4, 1.13), (1.8, 1.1, 0.08), toon('counter', (0.98, 0.7, 0.75), rough=0.25), bevel=0.03)
    sphere((2.2, 1.35, 1.17), 0.4, (1.2, 0.9, 0.25), toon('basin', WHITE, rough=0.1), None)
    cyl((2.2, 1.85, 1.35), 0.04, 0.4, toon('chrome', (0.9, 0.9, 0.95), rough=0.1, metal=1.0))
    sphere((1.65, 1.2, 1.25), 0.12, (1, 1, 1.1), toon('duck', DUCK), None)                   # rubber duck
    sphere((1.65, 1.1, 1.37), 0.08, (1, 1, 1), toon('duck', DUCK), None)
    cone((1.65, 1.0, 1.36), 0.035, 0.0, 0.07, toon('beak', (1, 0.5, 0.1)), None, rot=(math.radians(90), 0, 0))
    cyl((2.7, 1.2, 1.3), 0.1, 0.25, toon('cup', (1.0, 0.55, 0.75), coat=0.8))                # cup
    if mirror:
        torus((2.2, 1.88, 2.3), 0.6, 0.06, toon('frame', (1.0, 0.8, 0.3), coat=0.8), None, rot=(math.radians(90), 0, 0))
        cyl((2.2, 1.9, 2.3), 0.58, 0.02, toon('mirror', (0.8, 0.9, 0.95), rough=0.02, metal=1.0), None, rot=(math.radians(90), 0, 0))
    # bath mat + towel ring for colour accents
    cyl((0, -0.1, 0.005), 0.9, 0.02, toon('mat', (1.0, 0.65, 0.3), rough=0.9), None)
    torus((-2.0, 1.88, 2.0), 0.25, 0.03, toon('chrome', (0.9, 0.9, 0.95), rough=0.1, metal=1.0), None, rot=(math.radians(90), 0, 0))
    cube((-2.0, 1.8, 1.55), (0.5, 0.06, 0.7), toon('towel', (1.0, 0.85, 0.3), rough=0.9), bevel=0.05)
    for x, z, c in ((-3.0, 3.2, (1, 0.6, 0.7)), (-1.2, 3.6, (1, 0.9, 0.4)), (3.6, 3.4, (0.6, 1, 0.7))):   # wall stars (stickers)
        cone((x, 1.88, z), 0.2, 0.2, 0.02, toon(f'st{x}', c, rough=0.5), None, rot=(math.radians(90), 0, 0))

def lights(key=220, warm=(1, 0.92, 0.82)):
    light('AREA', (-2.5, -4.0, 4.0), key, warm, 4, (0, 0, 1.2))
    light('AREA', (3.5, -3.0, 2.0), key * 0.35, (0.8, 0.9, 1.0), 4, (0, 0, 1.2))
    light('AREA', (0.5, 1.2, 3.2), key * 0.7, (1.0, 0.95, 0.9), 2, (0, 0, 1.4))    # rim light: glossy outline


# ------------------------------------------------------------------ ep02 props
WATER = (0.75, 0.9, 1.0)
def water_mat():
    if 'water' in MATS: return MATS['water']
    m = bpy.data.materials.new('water'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    P(b, 'Base Color', (0.8, 0.93, 1.0, 1)); P(b, 'Roughness', 0.02); P(b, ['Transmission Weight', 'Transmission'], 1.0); P(b, 'IOR', 1.33)
    P(b, ['Emission Color', 'Emission'], (0.6, 0.85, 1.0, 1)); P(b, 'Emission Strength', 0.25)
    MATS['water'] = m; return m
def sink(y=-0.95, top=0.62):
    """Small sink right in front of Bopi (he stands behind it). Returns (spout location, water-stream empty)."""
    cube((0, y + 0.02, top / 2 - 0.03), (1.5, 0.55, top - 0.06), toon('cabinet', (1.0, 1.0, 1.0), rough=0.3), bevel=0.06)
    cube((0, y, top - 0.04), (1.7, 0.7, 0.08), toon('counter', (0.98, 0.7, 0.75), rough=0.25), bevel=0.03)
    torus((0, y, top + 0.01), 0.36, 0.045, toon('basin', WHITE, rough=0.1), None).scale = (1, 0.62, 1)
    cyl((0, y, top + 0.004), 0.35, 0.01, toon('basinin', (0.82, 0.9, 0.97), rough=0.15), None).scale = (1, 0.6, 1)
    cyl((0, y, top + 0.012), 0.045, 0.006, toon('drain', (0.5, 0.55, 0.6), rough=0.2, metal=1.0), None).scale = (1, 0.6, 1)
    chrome = toon('chrome', (0.9, 0.9, 0.95), rough=0.1, metal=1.0)
    cyl((0.5, y + 0.05, top + 0.18), 0.04, 0.36, chrome)                                     # faucet post (right side)
    cyl((0.36, y + 0.05, top + 0.36), 0.035, 0.32, chrome, rot=(0, math.radians(90), 0))      # arm reaching over the basin
    sphere((0.5, y + 0.05, top + 0.36), 0.05, (1, 1, 1), chrome)
    cyl((0.2, y + 0.05, top + 0.33), 0.04, 0.08, chrome)                                      # spout
    sphere((0.5, y - 0.12, top + 0.1), 0.06, (1, 1, 1), toon('knob', (0.3, 0.6, 1.0), coat=0.9))
    st = empty('stream', (0.2, y + 0.05, top + 0.29))
    c = cyl((0, 0, -0.14), 0.024, 0.28, water_mat(), st); c.modifiers.clear()
    st.scale = (1, 1, 0.001)
    # soap pump bottle on the counter (left)
    sb = empty('soap', (-0.55, y - 0.05, top))
    cyl((0, 0, 0.14), 0.09, 0.28, toon('soapb', (1.0, 0.45, 0.7), coat=0.9, rough=0.15), sb)
    cyl((0, 0, 0.31), 0.025, 0.06, WHITE and toon('pump', WHITE, rough=0.2), sb)
    cyl((0, -0.04, 0.34), 0.018, 0.08, toon('pump', WHITE), sb, rot=(math.radians(90), 0, 0))
    return st, sb
def water_on(st, t, on=True):
    K(st, 'scale', t, (1, 1, 0.001 if on else 1)); K(st, 'scale', t + 0.15, (1, 1, 1 if on else 0.001))
def cookie(loc, parent=None, s=1.0):
    e = empty('cookie', loc, parent); e.scale = (s, s, s)
    cyl((0, 0, 0), 0.13, 0.035, toon('cookie', (0.85, 0.55, 0.25), rough=0.7, coat=0.1), e, rot=(math.radians(90), 0, 0))
    for x, z in ((-0.05, 0.04), (0.04, 0.06), (0.06, -0.04), (-0.03, -0.06), (0.0, 0.0)):
        sphere((x, -0.02, z), 0.022, (1, 0.6, 1), toon('choc', (0.25, 0.12, 0.05), rough=0.4), e, seg=16)
    return e
def plate(loc):
    cyl(loc, 0.22, 0.025, toon('plate', (1.0, 0.95, 0.6), coat=0.8, rough=0.2))
def paw_germs(bopi, n=3, glow=1.2, s=0.75):
    """purple sugar-bugs stuck on the tips of both paws"""
    out = []
    for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
        for k in range(n):
            ang = (k - (n - 1) / 2) * 0.9
            g = germ((sx * 0.07 + 0.09 * math.sin(ang), -0.12 - 0.03 * math.cos(ang), -0.32 + 0.04 * k), a, s, glow)
            out.append((g, a))
    return out
def foam_ball(loc, r=0.06, parent=None):
    return sphere(loc, r, (1, 1, 1), toon('foam', (1, 1, 1), rough=0.7, sss=0.5, coat=0), parent, seg=20)
def star_burst(loc, parent=None, size=0.22):
    st = empty('star', loc, parent)
    for k in range(4):
        cone((0, 0, 0), 0.03 * size / 0.22, 0.0, size, toon('hl', WHITE, emit=6.0), st, rot=(math.radians(90), math.radians(k * 90), 0))
    return st
def flash(st, t, dur=0.75, s=1.3):
    K(st, 'scale', 0, (0, 0, 0)); K(st, 'scale', t - 0.01, (0, 0, 0)); K(st, 'scale', t + 0.15, (s, s, s)); K(st, 'scale', t + dur * 0.7, (s * 0.6,) * 3); K(st, 'scale', t + dur, (0, 0, 0))
    K(st, 'rotation_euler', t, (0, 0, 0)); K(st, 'rotation_euler', t + dur, (0, math.radians(90), 0))
def hands_front(bopi, t, spread=0.0, lift=0.0, fwd=0.30):
    """both paws held together in front of the belly (shoulders slide forward a bit so the short arms reach)"""
    for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
        K(a, 'location', t, (sx * 0.44, -0.08 - fwd, 0.85))
        K(a, 'rotation_euler', t, (math.radians(-95 - lift), 0, math.radians(-sx * (52 - spread))))
def hands_rub(bopi, t0, t1, rate=0.25, fwd=0.30):
    t = t0; i = 0
    while t <= t1 + 1e-6:
        for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
            ph = 1 if (i % 2 == 0) == (sx > 0) else -1
            K(a, 'location', t, (sx * 0.44, -0.08 - fwd - 0.04 * ph, 0.85 + 0.04 * ph))
            K(a, 'rotation_euler', t, (math.radians(-95 + 8 * ph), 0, math.radians(-sx * 50)))
        t += rate; i += 1

# ------------------------------------------------------------------ shots
bathroom(mirror=SHOT not in ('S2', 'S3', 'S4', 'S5', 'S6', 'S7')); lights()
bopi = Bopi((0, 0, 0))
if SHOT in ('S2', 'S3', 'S4', 'S5', 'S6', 'S7'):
    stream, soap = sink()

if SHOT == 'S1':   # HOOK: Bopi holds up sticky paws covered in glowing sugar bugs, a cookie on a plate in front. "Eww! Sticky paws!"
    cam, tgt = camera((0.15, -3.1, 1.35), (0.05, -0.3, 1.2), lens=45, fstop=4)
    K(cam, 'location', 0, (0.2, -3.3, 1.35)); K(cam, 'location', 2.5, (0.05, -2.75, 1.32))
    cube((0.15, -1.05, 0.3), (0.9, 0.6, 0.6), toon('table', (0.4, 0.75, 1.0), coat=0.6), bevel=0.06)
    plate((0.25, -1.05, 0.62)); ck = cookie((0.25, -1.05, 0.66), None, 1.0); ck.rotation_euler = (math.radians(-90), 0, 0)
    for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
        K(a, 'location', 0, (sx * 0.44, -0.2, 0.85)); K(a, 'rotation_euler', 0, (math.radians(-60), 0, math.radians(sx * 10)))   # reaching to the cookie
        K(a, 'location', 0.35, (sx * 0.44, -0.3, 0.9)); K(a, 'rotation_euler', 0.35, (math.radians(-118), 0, math.radians(-sx * 38)))  # "eww!" paws up in front
        for j in range(5):
            t = 0.6 + j * 0.38
            K(a, 'rotation_euler', t, (math.radians(-118 + (6 if j % 2 else -6)), 0, math.radians(-sx * (38 + (6 if j % 2 else -6)))))
    for g, a in paw_germs(bopi, 3, 0.9, 1.25):
        x, y, z = g.location
        for j in range(6):
            t = j * 0.42; K(g, 'location', t, (x, y, z)); K(g, 'location', t + 0.2, (x, y - 0.015, z + 0.03))
            K(g, 'rotation_euler', t, (0, math.radians(20 * (1 if j % 2 else -1)), 0))
    K(bopi.head, 'rotation_euler', 0, (math.radians(10), 0, 0)); K(bopi.head, 'rotation_euler', 0.35, (math.radians(-8), 0, 0))
    K(bopi.head, 'rotation_euler', 1.2, (math.radians(-6), math.radians(6), 0)); K(bopi.head, 'rotation_euler', 2.5, (math.radians(-8), math.radians(-4), 0))
    K(bopi.body, 'scale', 0.3, (1, 1, 1)); K(bopi.body, 'scale', 0.4, (1.06, 1.06, 0.92)); K(bopi.body, 'scale', 0.55, (1, 1, 1))
    bopi.mouth_open(0, 0.1); bopi.mouth_open(0.3, 1.0); bopi.mouth_open(0.6, 0.6); bopi.mouth_open(1.0, 0.9); bopi.mouth_open(1.5, 0.5); bopi.mouth_open(2.5, 0.8)
    for e in bopi.eyes: K(e, 'scale', 0, (1, 1, 1)); K(e, 'scale', 0.35, (1.25, 1.25, 1.35)); K(e, 'scale', 2.5, (1.2, 1.2, 1.3))

elif SHOT == 'S2':  # at the sink, water on, dancing. "Wash wash wash your hands, Bopi wash your hands!"
    cam, tgt = camera((0.3, -4.6, 1.45), (0, 0, 1.0), lens=45, fstop=4)
    K(cam, 'location', 0, (0.5, -4.8, 1.5)); K(cam, 'location', 4.0, (-0.2, -4.2, 1.4))
    water_on(stream, 0.25)
    for i in range(8):
        t = i * 0.5
        K(bopi.root, 'rotation_euler', t, (0, 0, math.radians(10 if i % 2 else -10)))
        if i < 4:
            for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
                K(a, 'rotation_euler', t, (math.radians(-150 if (i % 2 == 0) == (sx > 0) else -40), 0, math.radians(sx * -15)))
    hands_front(bopi, 2.0); hands_rub(bopi, 2.25, 4.0, 0.25)
    bopi.bounce(0, 4.0, 0.5, 0.07, 6); bopi.sing(0, 4.0, 0.25); bopi.blink(1.4)
    random.seed(2)
    for k in range(8):
        x = random.uniform(-0.6, 0.6); b = bubble((x, -0.95, 0.7), random.uniform(0.04, 0.09))
        t0 = 2.0 + random.uniform(0, 1.5); K(b, 'scale', 0, (0, 0, 0)); K(b, 'scale', t0, (0, 0, 0)); K(b, 'scale', t0 + 0.2, (1, 1, 1))
        K(b, 'location', t0, (x, -0.95, 0.7)); K(b, 'location', 4.0, (x * 1.5, -1.1, 0.7 + (4.0 - t0) * 0.5))

elif SHOT == 'S3':  # close-up: paws rub and scrub in a growing cloud of foam. "Rub and scrub and bubble bubble, make them nice and clean!"
    cam, tgt = camera((0.0, -3.0, 1.35), (0, -0.6, 1.05), lens=50, fstop=4)
    K(cam, 'location', 0, (0.25, -3.1, 1.4)); K(cam, 'location', 4.0, (-0.15, -2.7, 1.32))
    water_on(stream, -1)
    hands_front(bopi, 0); hands_rub(bopi, 0, 4.0, 0.25)
    for e in bopi.eyes: K(e, 'scale', 0, (1, 1, 0.75))
    bopi.sing(0, 4.0, 0.25)
    random.seed(3)
    for k in range(16):
        a = random.uniform(0, 2 * math.pi); r = random.uniform(0.12, 0.28)
        f = foam_ball((r * math.cos(a), -0.62 + random.uniform(-0.06, 0.06), 0.88 + 0.6 * r * math.sin(a)), random.uniform(0.04, 0.08))
        t0 = 0.2 + k * 0.12; K(f, 'scale', 0, (0, 0, 0)); K(f, 'scale', t0, (0, 0, 0)); K(f, 'scale', t0 + 0.15, (1.3, 1.3, 1.3)); K(f, 'scale', t0 + 0.3, (1, 1, 1))
    for k in range(10):   # "bubble bubble": bubbles float up out of the foam
        x = random.uniform(-0.35, 0.35); b = bubble((x, -0.65, 0.9), random.uniform(0.05, 0.1)); t0 = 1.2 + k * 0.12
        K(b, 'scale', 0, (0, 0, 0)); K(b, 'scale', t0, (0, 0, 0)); K(b, 'scale', t0 + 0.15, (1, 1, 1))
        K(b, 'location', t0, (x, -0.7, 0.9)); K(b, 'location', 4.0, (x * 2.2, -0.95, 0.9 + (4.0 - t0) * 0.55))
    st = star_burst((0, -0.75, 1.0)); flash(st, 3.0, 0.8, 1.4)

elif SHOT == 'S4':  # "Turn the water on" (knob, water splashes) / "Squeeze the soap, squish squish!" (pump squishes, soap blob on the paw)
    cam, tgt = camera((0.0, -3.6, 1.45), (0, -0.4, 1.05), lens=45, fstop=4)
    K(cam, 'location', 0, (0.35, -3.7, 1.5)); K(cam, 'location', 4.0, (-0.35, -3.4, 1.4))
    # right paw reaches to the knob (bopi's left side on screen-right is armL at +x)
    K(bopi.armL, 'rotation_euler', 0, (math.radians(-20), 0, 0)); K(bopi.armL, 'rotation_euler', 0.4, (math.radians(-80), 0, math.radians(-15)))
    K(bopi.armL, 'location', 0.4, (0.44, -0.3, 0.85)); K(bopi.armL, 'location', 0.0, (0.44, -0.08, 0.85))
    K(bopi.armL, 'rotation_euler', 0.9, (math.radians(-70), 0, math.radians(-15))); K(bopi.armL, 'rotation_euler', 1.2, (math.radians(-80), 0, math.radians(-15)))
    water_on(stream, 0.9)
    for k in range(6):   # splash droplets when the water hits the basin
        d = sphere((0.2, -0.9, 0.65), 0.025, (1, 1, 1), water_mat(), None, seg=16); a = k / 6 * 2 * math.pi
        K(d, 'scale', 0, (0, 0, 0)); K(d, 'scale', 1.0, (0, 0, 0)); K(d, 'scale', 1.05, (1, 1, 1)); K(d, 'scale', 1.5, (0, 0, 0))
        K(d, 'location', 1.05, (0.2, -0.9, 0.66)); K(d, 'location', 1.5, (0.2 + 0.2 * math.cos(a), -0.9 + 0.12 * math.sin(a), 0.85))
    # soap: left paw (armR, at -x) presses the pump twice on "squish squish" (2.0+1*0.5=3.0 s and 3.5 s)
    K(bopi.armR, 'rotation_euler', 1.6, (0, 0, 0)); K(bopi.armR, 'location', 1.6, (-0.44, -0.08, 0.85))
    K(bopi.armR, 'rotation_euler', 2.3, (math.radians(-85), 0, math.radians(-30))); K(bopi.armR, 'location', 2.3, (-0.44, -0.4, 0.95))
    for tp in (3.0, 3.5):
        K(bopi.armR, 'location', tp - 0.12, (-0.44, -0.4, 0.95)); K(bopi.armR, 'location', tp, (-0.44, -0.4, 0.85)); K(bopi.armR, 'location', tp + 0.15, (-0.44, -0.4, 0.95))
        K(soap, 'scale', tp - 0.06, (1, 1, 1)); K(soap, 'scale', tp, (1.15, 1.15, 0.8)); K(soap, 'scale', tp + 0.12, (0.95, 0.95, 1.05)); K(soap, 'scale', tp + 0.22, (1, 1, 1))
        blob = foam_ball((-0.55, -1.05, 0.98), 0.05); K(blob, 'scale', 0, (0, 0, 0)); K(blob, 'scale', tp, (0, 0, 0)); K(blob, 'scale', tp + 0.1, (1.4, 1.4, 1.0))
        K(blob, 'location', tp + 0.1, (-0.55, -1.08, 0.98)); K(blob, 'location', tp + 0.35, (-0.42, -0.75, 0.82))
    bopi.bounce(0, 4.0, 0.5, 0.05, 5); bopi.sing(0, 4.0, 0.25)
    for tp in (3.0, 3.5):
        for e in bopi.eyes: K(e, 'scale', tp - 0.05, (1, 1, 1)); K(e, 'scale', tp + 0.05, (1.15, 1.15, 0.5)); K(e, 'scale', tp + 0.3, (1, 1, 1))

elif SHOT == 'S5':  # "Front and back and in between" (paws flip, germs pop) / "Germs go down the drain" (last germs swirl into the drain)
    cam, tgt = camera((0.0, -3.0, 1.45), (0, -0.6, 1.0), lens=48, fstop=4)
    K(cam, 'location', 0, (-0.3, -3.0, 1.5)); K(cam, 'location', 4.0, (0.25, -2.8, 1.55))
    water_on(stream, -1)
    hands_front(bopi, 0)
    for i in range(8):   # front / back flips
        t = i * 0.25
        for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
            K(a, 'rotation_euler', t, (math.radians(-95 + (12 if i % 2 else -12)), math.radians(sx * (35 if i % 2 else -35)), math.radians(-sx * 50)))
    hands_rub(bopi, 2.1, 4.0, 0.25)
    gs = paw_germs(bopi, 2, 0.8, 0.5)
    for k, (g, a) in enumerate(gs[:3]):
        tp = 1.0 + k * 0.22
        K(g, 'scale', tp - 0.05, (0.5, 0.5, 0.5)); K(g, 'scale', tp + 0.04, (0.8, 0.8, 0.8)); K(g, 'scale', tp + 0.1, (0, 0, 0))
    for k, (g, a) in enumerate(gs[3:]):   # these fall into the basin and spin down the drain
        x0 = -0.2 + k * 0.2; tf = 2.0 + k * 0.08
        K(g, 'scale', tf - 0.01, (0.5, 0.5, 0.5)); K(g, 'scale', tf, (0, 0, 0))
        d = germ((x0, -0.95, 0.68), None, 0.55, 0.8); K(d, 'scale', 0, (0, 0, 0)); K(d, 'scale', tf, (0, 0, 0)); K(d, 'scale', tf + 0.05, (0.55, 0.55, 0.55))
        for j in range(9):
            t = tf + j * 0.2; r = (0.25 - j * 0.028) * (1 if k != 1 else 0.6); ang = j * 1.3 + k * 2.1
            K(d, 'location', t, (r * math.cos(ang), -0.95 + 0.6 * r * math.sin(ang), 0.68 - j * 0.003))
            K(d, 'rotation_euler', t, (0, j * 1.2, 0))
        K(d, 'scale', tf + 1.65, (0.4, 0.4, 0.4)); K(d, 'scale', tf + 1.85, (0, 0, 0))
    K(bopi.head, 'rotation_euler', 1.8, (0, 0, 0)); K(bopi.head, 'rotation_euler', 2.2, (math.radians(14), 0, 0))   # looks down at the drain
    K(bopi.head, 'rotation_euler', 3.6, (math.radians(12), 0, 0)); K(bopi.head, 'rotation_euler', 3.9, (0, 0, math.radians(8)))
    bopi.sing(0, 4.0, 0.25); bopi.blink(3.7)

elif SHOT == 'S6':  # "Rinse rinse, shake shake shake" (droplets fly) / "dry them with a towel" (towel swoops in and wipes)
    cam, tgt = camera((0.0, -3.7, 1.45), (0, -0.3, 1.1), lens=45, fstop=4)
    K(cam, 'location', 0, (0.0, -3.9, 1.45)); K(cam, 'location', 4.0, (0.0, -3.4, 1.45))
    water_on(stream, -1); water_on(stream, 0.9, on=False)
    hands_front(bopi, 0); hands_rub(bopi, 0, 0.9, 0.22)
    for j in range(3):   # shake on beats 1, 2, 3 (0.5, 1.0, 1.5 s)
        tp = 0.5 + j * 0.5
        for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
            K(a, 'location', tp - 0.12, (sx * 0.44, -0.3, 0.85)); K(a, 'rotation_euler', tp - 0.12, (math.radians(-120), 0, math.radians(sx * 20)))
            K(a, 'rotation_euler', tp, (math.radians(-60), 0, math.radians(sx * 35)))
        K(bopi.body, 'scale', tp - 0.1, (1, 1, 1)); K(bopi.body, 'scale', tp, (1.06, 1.06, 0.93)); K(bopi.body, 'scale', tp + 0.12, (1, 1, 1))
        random.seed(60 + j)
        for k in range(10):
            sx = 1 if k % 2 else -1
            d = sphere((sx * 0.55, -0.55, 0.9), 0.03, (1, 1, 1), water_mat(), None, seg=16); a = random.uniform(-0.6, 1.2)
            K(d, 'scale', 0, (0, 0, 0)); K(d, 'scale', tp - 0.02, (0, 0, 0)); K(d, 'scale', tp, (1, 1, 1)); K(d, 'scale', tp + 0.35, (0.6, 0.6, 0.6)); K(d, 'scale', tp + 0.4, (0, 0, 0))
            K(d, 'location', tp, (sx * 0.5, -0.6, 0.9)); K(d, 'location', tp + 0.4, (sx * (0.9 + random.uniform(0, 0.7)), -0.8 - random.uniform(0, 0.6), 0.9 + 0.7 * math.sin(a)))
    # towel swoops in from the left and wipes the paws (2.0 - 4.0 s)
    tw = empty('towel', (-2.2, -0.75, 1.3))
    cube((0, 0, 0), (0.55, 0.06, 0.42), toon('towel', (1.0, 0.85, 0.3), rough=0.9), tw, bevel=0.05)
    for k in range(3): cube((0, -0.035, -0.12 + k * 0.12), (0.56, 0.01, 0.03), toon('stripe', (1.0, 0.5, 0.6), rough=0.9), tw, bevel=0.0)
    K(tw, 'location', 1.8, (-2.2, -0.75, 1.3)); K(tw, 'rotation_euler', 1.8, (0, math.radians(-30), 0))
    for i in range(7):
        t = 2.1 + i * 0.3
        K(tw, 'location', t, (0.12 * (1 if i % 2 else -1), -0.78, 0.95 + 0.03 * (i % 2))); K(tw, 'rotation_euler', t, (0, math.radians(8 * (1 if i % 2 else -1)), 0))
    K(tw, 'location', 4.0, (2.2, -0.8, 1.4))
    hands_front(bopi, 2.0, lift=-5); hands_rub(bopi, 2.1, 4.0, 0.3)
    bopi.sing(0, 4.0, 0.25); bopi.blink(2.6)

elif SHOT == 'S7':  # "Now my paws are clean" (paws up, sparkle) / "cookie time for me!" (cookie pops into his paw, big grin)
    cam, tgt = camera((0.0, -3.3, 1.45), (0, -0.3, 1.3), lens=45, fstop=4)
    K(cam, 'location', 0, (0.0, -3.4, 1.45)); K(cam, 'location', 4.0, (0.0, -2.9, 1.45))
    for a, sx in ((bopi.armL, 1), (bopi.armR, -1)):
        K(a, 'rotation_euler', 0, (math.radians(-90), 0, math.radians(sx * 30)))
        K(a, 'rotation_euler', 0.5, (math.radians(-145), 0, math.radians(sx * -12)))
        K(a, 'rotation_euler', 1.6, (math.radians(-145), 0, math.radians(sx * -12)))
    for sx in (1, -1):
        st = star_burst((sx * 0.5, -0.45, 1.2), None, 0.16); flash(st, 1.0 + (0.1 if sx > 0 else 0), 0.8, 1.3)
    # cookie in the left paw (armR on screen-left) on "cookie" (2.0 s)
    K(bopi.armR, 'rotation_euler', 2.0, (math.radians(-145), 0, math.radians(12))); K(bopi.armR, 'rotation_euler', 2.3, (math.radians(-120), 0, math.radians(30)))
    K(bopi.armL, 'rotation_euler', 2.0, (math.radians(-145), 0, math.radians(-12))); K(bopi.armL, 'rotation_euler', 2.4, (math.radians(-20), 0, 0))
    ck = cookie((-0.1, -0.12, -0.38), bopi.armR, 1.0)
    K(ck, 'scale', 0, (0, 0, 0)); K(ck, 'scale', 1.95, (0, 0, 0)); K(ck, 'scale', 2.1, (1.4, 1.4, 1.4)); K(ck, 'scale', 2.25, (1, 1, 1))
    bopi.bounce(0, 4.0, 0.5, 0.06, 6); bopi.sing(0, 2.9, 0.25)
    bopi.mouth_open(3.0, 1.0); bopi.mouth_open(4.0, 0.9)    # "me!" - big open grin
    for e in bopi.eyes: K(e, 'scale', 2.9, (1, 1, 1)); K(e, 'scale', 3.05, (1.1, 1.1, 0.55)); K(e, 'scale', 4.0, (1.1, 1.1, 0.55))

elif SHOT == 'S8':  # wide dance, camera orbits, bubbles. Final chorus: "Wash wash wash your hands, Bopi wash your hands!"
    cam, tgt = camera((0, -5.0, 1.4), (0, 0, 1.0), lens=38, fstop=5)
    for i in range(5):
        a = math.radians(25 - i * 12.5); K(cam, 'location', i, (5.0 * math.sin(a), -5.0 * math.cos(a), 1.3 + 0.1 * (i % 2)))
    for i in range(9):
        t = i * 0.5
        if i < 5:
            K(bopi.armR, 'rotation_euler', t, (math.radians(-150 if i % 2 else -60), math.radians(-20), 0))
            K(bopi.armL, 'rotation_euler', t, (math.radians(-60 if i % 2 else -150), math.radians(20), 0))
        K(bopi.root, 'rotation_euler', t, (0, 0, math.radians(15 if i % 2 else -15)))
    hands_front(bopi, 2.4, fwd=0.2); hands_rub(bopi, 2.6, 4.0, 0.25, fwd=0.2)
    bopi.bounce(0, 4.0, 0.5, 0.15, 8); bopi.sing(0, 4.0, 0.25)
    random.seed(8)
    for k in range(14):
        x = random.uniform(-1.6, 1.6); y = random.uniform(-1.0, 0.8); b = bubble((x, y, 0), random.uniform(0.07, 0.16))
        K(b, 'location', 0, (x, y, random.uniform(0.2, 1.5))); K(b, 'location', 4.0, (x, y, random.uniform(2.2, 3.2)))

elif SHOT == 'S9':  # "Rub and scrub and bubble bubble, clean hands, yay!" jump + confetti; ends on the paws (loops back to the hook)
    cam, tgt = camera((0.0, -3.6, 1.4), (0, 0, 1.3), lens=42, fstop=4)
    K(cam, 'location', 0, (0.0, -3.8, 1.4)); K(cam, 'location', 3.6, (0.0, -3.4, 1.4)); K(cam, 'location', 6.0, (0.1, -2.8, 1.35))
    K(tgt, 'location', 0, (0, 0, 1.3)); K(tgt, 'location', 4.0, (0, -0.3, 1.25)); K(tgt, 'location', 6.0, (0.05, -0.3, 1.2))
    hands_front(bopi, 0, fwd=0.15); hands_rub(bopi, 0, 1.9, 0.25, fwd=0.15)
    bopi.bounce(0, 2.0, 0.5, 0.08, 6); bopi.sing(0, 2.0, 0.25)
    K(bopi.body, 'location', 2.0, (0, 0, 0)); K(bopi.body, 'scale', 2.0, (1.1, 1.1, 0.85))
    K(bopi.body, 'location', 2.35, (0, 0, 0.55)); K(bopi.body, 'scale', 2.35, (0.92, 0.92, 1.1))
    K(bopi.body, 'location', 2.75, (0, 0, 0)); K(bopi.body, 'scale', 2.75, (1.08, 1.08, 0.9)); K(bopi.body, 'scale', 2.95, (1, 1, 1))
    for a, s in ((bopi.armL, 1), (bopi.armR, -1)):
        K(a, 'location', 2.0, (s * 0.44, -0.23, 0.85)); K(a, 'location', 2.3, (s * 0.44, -0.08, 0.85))
        K(a, 'rotation_euler', 2.3, (math.radians(-160), 0, math.radians(s * -25))); K(a, 'rotation_euler', 3.5, (math.radians(-160), 0, math.radians(s * -25)))
        K(a, 'rotation_euler', 4.4, (math.radians(-145), 0, math.radians(s * -12)))     # paws up again = the hook pose
    bopi.mouth_open(2.0, 1.0); bopi.mouth_open(3.4, 0.6); bopi.mouth_open(4.5, 0.6)
    for e in bopi.eyes: K(e, 'scale', 2.0, (1, 1, 1)); K(e, 'scale', 2.2, (1.1, 1.1, 0.55)); K(e, 'scale', 3.5, (1.1, 1.1, 0.55)); K(e, 'scale', 3.8, (1, 1, 1))
    for sx in (1, -1):
        st = star_burst((sx * 0.5, -0.45, 1.2), None, 0.16); flash(st, 4.6 + (0.1 if sx > 0 else 0), 0.8, 1.2)
    random.seed(9)
    for k in range(16):
        c = sphere((0, -0.5, 1.6), 0.05, (1, 1, 0.3), toon(f'cf{k%4}', [(1, 0.4, 0.5), (1, 0.85, 0.2), (0.3, 0.7, 1), (0.5, 1, 0.5)][k % 4], emit=0.6), None, seg=16)
        a = random.uniform(0, 2 * math.pi); r = random.uniform(0.8, 1.6)
        K(c, 'scale', 2.0, (0, 0, 0)); K(c, 'scale', 2.1, (1, 1, 1))
        K(c, 'location', 2.0, (0, -0.5, 1.6)); K(c, 'location', 2.6, (r * math.cos(a), -0.6 - random.uniform(0, 0.6), 1.6 + r * math.sin(a)))
        K(c, 'location', 4.5, (r * math.cos(a) * 1.2, -0.8, 0.0)); K(c, 'rotation_euler', 4.5, (random.uniform(0, 9), random.uniform(0, 9), 0))
    bopi.blink(5.2)

elif SHOT == 'HI':   # long-form intro: Bopi pops up, waves. "Hi friends! I'm Bopi! Let's sing and wash, brush and play!"
    cam, tgt = camera((0.0, -4.4, 1.4), (0, 0, 1.15), lens=56, fstop=4)
    K(cam, 'location', 0, (-0.4, -4.8, 1.45)); K(cam, 'location', 5.0, (0.2, -4.0, 1.4))
    K(bopi.body, 'location', 0, (0, 0, -1.6)); K(bopi.body, 'location', 0.35, (0, 0, 0.35)); K(bopi.body, 'location', 0.6, (0, 0, 0))
    K(bopi.body, 'scale', 0.6, (1.1, 1.1, 0.88)); K(bopi.body, 'scale', 0.8, (1, 1, 1))
    for i in range(8):   # wave with the right paw (screen-left)
        t = 0.8 + i * 0.25
        K(bopi.armR, 'rotation_euler', t, (math.radians(-160), 0, math.radians(25 if i % 2 else -15)))
    K(bopi.armR, 'rotation_euler', 3.0, (math.radians(-40), 0, 0))
    K(bopi.armL, 'rotation_euler', 2.9, (0, 0, 0)); K(bopi.armL, 'rotation_euler', 3.2, (math.radians(-150), 0, math.radians(-25)))
    K(bopi.armR, 'rotation_euler', 3.2, (math.radians(-150), 0, math.radians(25)))
    bopi.bounce(3.0, 5.0, 0.5, 0.1, 6); bopi.sing(0.7, 4.6, 0.25); bopi.blink(2.7)
    random.seed(11)
    for k in range(12):
        x = random.uniform(-1.8, 1.8); b = bubble((x, -0.6, 0), random.uniform(0.07, 0.15))
        K(b, 'location', 0, (x, random.uniform(-1, 0.5), random.uniform(0.0, 1.0))); K(b, 'location', 5.0, (x, -0.4, random.uniform(2.5, 3.5)))

elif SHOT == 'BYE':  # long-form outro: waves bye-bye, blows a kiss (heart), wink. "Bye bye, friends! See you next time!"
    cam, tgt = camera((0.0, -4.2, 1.4), (0, 0, 1.15), lens=56, fstop=4)
    K(cam, 'location', 0, (0.3, -4.0, 1.4)); K(cam, 'location', 6.0, (-0.2, -4.6, 1.5))
    for i in range(10):
        t = 0.2 + i * 0.25
        K(bopi.armL, 'rotation_euler', t, (math.radians(-160), 0, math.radians(-25 if i % 2 else 15)))
    K(bopi.armL, 'rotation_euler', 2.8, (0, 0, 0))
    K(bopi.armR, 'rotation_euler', 2.6, (0, 0, 0)); K(bopi.armR, 'rotation_euler', 3.0, (math.radians(-130), 0, math.radians(40)))   # paw to mouth
    K(bopi.armR, 'rotation_euler', 3.4, (math.radians(-100), 0, math.radians(-10)))                                                  # kiss thrown
    heart = empty('heart', (0, -0.8, 1.6))
    hm = toon('heart', (1.0, 0.25, 0.4), coat=0.9, emit=0.4)
    sphere((-0.06, 0, 0.04), 0.08, (1, 0.6, 1), hm, heart); sphere((0.06, 0, 0.04), 0.08, (1, 0.6, 1), hm, heart)
    cone((0, 0, -0.06), 0.11, 0.0, 0.16, hm, heart, rot=(math.radians(180), 0, 0))
    K(heart, 'scale', 0, (0, 0, 0)); K(heart, 'scale', 3.3, (0, 0, 0)); K(heart, 'scale', 3.6, (1.5, 1.5, 1.5)); K(heart, 'scale', 5.5, (3.2, 3.2, 3.2))
    K(heart, 'location', 3.3, (0, -0.8, 1.6)); K(heart, 'location', 5.5, (0, -3.2, 1.45))
    e = bopi.eyes[1]; K(e, 'scale', 3.3, (1, 1, 1)); K(e, 'scale', 3.45, (1.05, 1, 0.08)); K(e, 'scale', 4.0, (1.05, 1, 0.08)); K(e, 'scale', 4.15, (1, 1, 1))
    bopi.bounce(0, 6.0, 0.5, 0.06, 6); bopi.sing(0.2, 2.6, 0.25); bopi.mouth_open(3.2, 0.4); bopi.mouth_open(3.4, 0.9); bopi.mouth_open(4.0, 0.5)
    bopi.blink(5.3)

# ------------------------------------------------------------------ render
TAG = ('W_' if WIDE else '') + SHOT
out = os.path.join(HERE, 'frames', TAG); os.makedirs(out, exist_ok=True)
if PREVIEW:
    fr = int(ARGS[ARGS.index('preview') + 1]) if len(ARGS) > ARGS.index('preview') + 1 and ARGS[ARGS.index('preview') + 1].isdigit() else NF // 2
    sc.frame_set(fr); sc.render.filepath = os.path.join(HERE, 'preview', f'{TAG}_{fr:04d}.png')
    os.makedirs(os.path.join(HERE, 'preview'), exist_ok=True); bpy.ops.render.render(write_still=True)
else:
    a, b = 1, NF
    if FR: a, b = map(int, FR[0].split('=')[1].split('-'))
    for f in range(a, b + 1):
        p = os.path.join(out, f'f_{f:04d}.png')
        if os.path.exists(p): continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
