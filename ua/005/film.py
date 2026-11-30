"""Reel ua/005 — Chornobyl 'biorobots' (roof of unit 3, autumn 1986). Robots failed from radiation; people went.
Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
D = _load('film002', os.path.join(HERE, '..', '002', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(real=t_of('Бо справжні'), sep=t_of('Вересень'), chnpp=t_of('Чорнобиль'), roof=t_of('На даху'), rover=t_of('Туди'),
         german=t_of('Потом'), rad=t_of('Радіація'), then=t_of('І тоді'), thousands=t_of('Тисячі'), shovel=t_of('Лопата'),
         broke=t_of('Машини'), held=t_of('А люди'), ask=t_of('Ви знали'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
GREEN = hx('7CFF6B')
S = F.S

def roof_bg(c, t, glow=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('1A1E22')); g.add_color_stop_rgb(1, *hx('3A3F3A'))
    c.set_source(g); c.paint()
    # striped ventilation stack in the background
    for k in range(10):
        rrect(c, 820, 200 + k * 80, 110, 80, 0); fill(c, RED if k % 2 == 0 else (0.85, 0.85, 0.85), 0.75)
    # roof surface in perspective
    c.move_to(-100, 1050); c.line_to(W + 100, 1000); c.line_to(W + 100, H); c.line_to(-100, H); c.close_path(); fill(c, hx('2B2E2C'))
    for k in range(6): line(c, -100, 1100 + k * 140, W + 100, 1060 + k * 150, 4, hx('3D413E'))
    graphite(c, t, glow)

def graphite(c, t, glow=1.0):
    random.seed(12)
    for k in range(16):
        x = random.uniform(40, W - 40); y = random.uniform(1150, 1750); r = random.uniform(30, 70)
        c.save(); c.translate(x, y); c.rotate(random.uniform(0, 3))
        rrect(c, -r, -r * 0.6, 2 * r, 1.2 * r, 8); fill(c, hx('141516'))
        c.restore()
        if glow > 0:
            a = (0.18 + 0.12 * math.sin(t * 6 + k)) * glow
            rg = cairo.RadialGradient(x, y, 0, x, y, r * 2.2); rg.add_color_stop_rgba(0, *GREEN, a); rg.add_color_stop_rgba(1, *GREEN, 0)
            c.set_source(rg); c.arc(x, y, r * 2.2, 0, 2 * math.pi); c.fill()

def soldier(c, x, y, s, t, shovel_a=0.0):
    c.save(); c.translate(x, y); S(c, s)
    col = hx('2F3A2A')
    rrect(c, -80, -420, 160, 260, 50); fill(c, col)
    rrect(c, -72, -390, 144, 200, 30); fill(c, hx('5C5F63'))          # lead apron
    rrect(c, -70, -170, 60, 220, 25); fill(c, col); rrect(c, 10, -170, 60, 220, 25); fill(c, col)
    circle(c, 0, -480, 62, hx('C9B08F'))
    rrect(c, -55, -470, 110, 45, 18); fill(c, hx('E8E6E0'))           # respirator
    c.move_to(-90, -500); c.curve_to(-80, -600, 80, -600, 90, -500); c.close_path(); fill(c, hx('3A4632'))   # helmet
    c.save(); c.translate(60, -300); c.rotate(-0.6 + shovel_a)
    line(c, 0, 0, 0, 320, 12, hx('8A6A44')); rrect(c, -40, 300, 80, 90, 10); fill(c, hx('9AA0A6'))
    c.restore(); c.restore()

def rover(c, x, y, s, t, sparks=0.0, dead=False):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -230, -170, 460, 150, 30); fill(c, hx('B8B4A6'))
    rrect(c, -200, -260, 400, 100, 40); fill(c, hx('8E8A7C'))
    for k in range(4): circle(c, -165 + k * 110, 0, 55, INK); circle(c, -165 + k * 110, 0, 22, hx('4A4A4A'))
    c.save(); c.translate(150, -230); c.rotate(-0.5 if not dead else 0.4)
    line(c, 0, 0, 0, -150, 18, hx('6E6A5E')); line(c, 0, -150, 90, -190, 14, hx('6E6A5E')); c.restore()
    circle(c, -120, -215, 22, (0.3, 0.9, 1.0) if not dead else (0.2, 0.2, 0.2))
    if sparks > 0:
        random.seed(int(t * 20))
        for k in range(14):
            a = random.uniform(0, 2 * math.pi); r = random.uniform(30, 140) * sparks
            line(c, -120, -215, -120 + math.cos(a) * r, -215 + math.sin(a) * r, 4, F.FIRE2, 0.9)
        F.smoke(c, 0, -280, t, n=6, spread=0.5, a=0.5 * sparks)
    c.restore()

def scene0(c, t):                 # hook: soldiers next to a dead robot
    roof_bg(c, t)
    rover(c, 790, 1560, 0.8, t, sparks=0.6, dead=True)
    for k, x in enumerate((170, 420)): soldier(c, x, 1650 + k * 20, 0.75, t + k, 0.3 * math.sin(t * 3 + k))
    F.typewriter(c, 'БІОРОБОТИ', W / 2, 380, 110, GREEN, t, 0.3, cps=14)
    if t > T['real']: F.stamp(c, W / 2, 560, pop(t, T['real'] + 0.3, 0.25), 'РОБОТИ НЕ ВИЖИЛИ', RED, 60, -0.05, True)

def scene1(c, t):                 # date + plant
    if t < T['chnpp']:
        c.set_source_rgb(*hx('0A0908')); c.paint()
        F.typewriter(c, 'ВЕРЕСЕНЬ', W / 2, 820, 116, WHITE, t, T['sep'] + 0.05, cps=14)
        F.typewriter(c, '1986', W / 2, 1010, 210, F.FIRE2, t, T['sep'] + 0.8, cps=8)
    else:
        D.chnpp(c, t)
        F.label(c, W / 2, 340, 'ЧОРНОБИЛЬСЬКА АЕС', pop(t, T['chnpp'] + 0.05, 0.3), 62, F.FIRE2)

def scene2(c, t):                 # graphite on the roof
    roof_bg(c, t)
    F.label(c, W / 2, 330, 'ДАХ 3-ГО ЕНЕРГОБЛОКУ', pop(t, T['roof'] + 0.1, 0.3), 58)
    F.label(c, W / 2, 900, 'ГРАФІТ З РЕАКТОРА', pop(t, T['roof'] + 1.8, 0.3), 56, GREEN)
    D.geiger(c, 840, 640, pop(t, T['roof'] + 0.6, 0.3) * 0.8, 0.95)

def scene3(c, t):                 # robots
    roof_bg(c, t, 0.7)
    x = lerp(-300, 560, eo((t - T['rover']) / 1.6))
    rover(c, x, 1520, 1.0, t)
    if t < T['german']:
        F.label(c, W / 2, 340, 'РОБОТ НА ОСНОВІ МІСЯХОДА', pop(t, T['rover'] + 0.5, 0.3), 52, F.FIRE2)
    else:
        rover(c, lerp(W + 300, 880, eo((t - T['german']) / 1.0)), 1200, 0.6, t + 1)
        F.label(c, W / 2, 340, 'РОБОТ ІЗ ФРН', pop(t, T['german'] + 0.2, 0.3), 58, F.FIRE2)

def scene4(c, t):                 # radiation fries the electronics
    roof_bg(c, t)
    k = clamp((t - T['rad'] - 0.3) / 1.0)
    rover(c, 560, 1520, 1.0, t, sparks=k, dead=k > 0.6)
    c.set_source_rgba(*GREEN, 0.10 * (0.5 + 0.5 * math.sin(t * 10))); c.paint()
    F.stamp(c, W / 2, 400, pop(t, T['rad'] + 1.0, 0.22), 'ЕЛЕКТРОНІКА ЗГОРІЛА', RED, 60, -0.05, True)

def scene5(c, t):                 # people go up
    roof_bg(c, t)
    n = 1 if t < T['thousands'] else 5
    for k in range(n):
        x = 540 if n == 1 else 130 + k * 205
        soldier(c, x, 1650 + (k % 2) * 25, 0.85 if n == 1 else 0.62, t + k, 0.5 * math.sin(t * 4 + k))
    if t < T['thousands']:
        F.label(c, W / 2, 360, 'І ТОДІ НА ДАХ ПІШЛИ ЛЮДИ', pop(t, T['then'] + 0.2, 0.3), 54)
    else:
        F.label(c, W / 2, 330, 'ТИСЯЧІ СОЛДАТІВ', pop(t, T['thousands'] + 0.1, 0.3), 64, F.FIRE2)
        if t > T['shovel']:
            secs = max(0, 40 - int((t - T['shovel']) * 12))
            rrect(c, W / 2 - 160, 460, 320, 130, 20); fill(c, (0.04, 0.03, 0.05), 0.9)
            text_c(c, f'00:{secs:02d}', W / 2, 525, 90, RED if secs < 10 else WHITE)

def scene6(c, t):                 # machines broke, people held
    roof_bg(c, t, 0.5)
    rover(c, 820, 1580, 0.7, t, dead=True)
    for k, x in enumerate((140, 360)): soldier(c, x, 1650, 0.72, t + k, 0.2)
    F.stamp(c, W / 2, 420, pop(t, T['broke'] + 0.4, 0.22), 'МАШИНИ ЗЛАМАЛИСЯ', RED, 62, -0.05, True)
    if t > T['held']: F.stamp(c, W / 2, 600, pop(t, T['held'] + 0.4, 0.22), 'ЛЮДИ ВИТРИМАЛИ', hx('1F8A4C'), 66, 0.04, True)

def scene7(c, t):
    scene6(c, t)
    c.set_source_rgba(0, 0, 0, 0.6 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШИ В КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['sep'], T['roof'], T['rover'], T['rad'], T['then'], T['broke'], T['ask'], DUR + 1]
HITS = [T['real'] + 0.3, T['rad'] + 1.0, T['broke'] + 0.4, T['held'] + 0.4]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t)
    lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5)
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * 3, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * 3)
    c.scale(z, z); c.translate(-W / 2, -H / 2)
    SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32)
    img = img * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1
            img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.45 * (1 - lt / 0.16) if (idx > 0 and lt < 0.16) else 0.0
    if fl > 0: img = img * (1 - fl) + 255 * fl
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    captions(pil, t)
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 10, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]:
            frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        N = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
