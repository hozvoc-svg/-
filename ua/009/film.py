"""Reel ua/009 — the first Kerch railway bridge (1944-45): stood 3.5 months, destroyed by ice. No harmed people on screen.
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
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(he=t_of('І він'), y44=t_of("Тисяча дев'ятсот сорок четвертий"), ger=t_of('Ще раніше'), blew=t_of('Відступаючи'), sov=t_of('Радянська'),
         km=t_of('Чотири'), longest=t_of('Найдовший'), train=t_of('Третього'), feb=t_of('А в лютому'), wind=t_of('Вітер'), fall=t_of('За дві'),
         art=t_of('Кригу'), spring=t_of('Навесні'), dis=t_of('Його розбирають'), new=t_of('Новий міст'), ask=t_of('Ви знали'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; ICE = hx('DDEEF5'); SEA = hx('1E3A4A'); SEA2 = hx('2C5468')
S = F.S
WL, DECK, NP = 1250, 1000, 15            # water line, deck height, number of piers on screen

def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, WL); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def sea(c, t, winter=False):
    rrect(c, 0, WL, W, H - WL, 0); fill(c, hx('2E4A58') if winter else SEA)
    for k in range(12):
        y = WL + 30 + k * 55; line(c, 0, y + 6 * math.sin(t * 2 + k), W, y + 6 * math.sin(t * 2 + k + 1), 3, SEA2, 0.6)

def bridge(c, t, built=1.0, broken=(), tilt=0.0, burn=(), col=hx('2A2C30')):
    n_built = int(NP * built + 0.999)
    for k in range(NP):
        if k >= n_built: break
        x = 40 + k * (W - 80) / (NP - 1)
        if k in broken:
            c.save(); c.translate(x, WL + 40); c.rotate(0.5 * tilt * (1 if k % 2 else -1))
            rrect(c, -18, -(WL - DECK) * (1 - 0.6 * tilt), 36, (WL - DECK) * (1 - 0.6 * tilt), 4); fill(c, col); c.restore()
            continue
        rrect(c, x - 18, DECK, 36, WL - DECK + 60, 4); fill(c, col)
        if k + 1 < n_built and (k + 1) not in broken:
            x2 = 40 + (k + 1) * (W - 80) / (NP - 1)
            rrect(c, x, DECK - 30, x2 - x, 30, 0); fill(c, col)
            for j in range(4): line(c, x + j * (x2 - x) / 4, DECK - 30, x + (j + 1) * (x2 - x) / 4, DECK - 80, 5, col)
            line(c, x, DECK - 80, x2, DECK - 80, 5, col)
    for k in burn:
        x = 40 + k * (W - 80) / (NP - 1); F.flame(c, x, DECK - 30, 220, 110, t, seed=k); F.smoke(c, x, DECK - 250, t, n=5, a=0.5)

def floes(c, t, amount=1.0, drift=0.0):
    random.seed(13)
    for k in range(int(60 * amount)):
        x = (random.uniform(-200, W) + drift * random.uniform(200, 500)) % (W + 200) - 100
        y = random.uniform(WL + 10, H - 40); w = random.uniform(60, 180)
        c.save(); c.translate(x, y); c.rotate(random.uniform(-0.3, 0.3)); rrect(c, -w / 2, -18, w, 36, 10); fill(c, ICE, 0.95)
        line(c, -w / 2 + 6, -12, w / 2 - 6, -12, 3, WHITE); c.restore()

def train(c, x, t):
    c.save(); c.translate(x, DECK - 30)
    rrect(c, -180, -120, 170, 100, 10); fill(c, hx('1A1A1E')); rrect(c, -230, -80, 60, 60, 6); fill(c, hx('1A1A1E'))
    rrect(c, -150, -160, 40, 50, 4); fill(c, hx('1A1A1E'))
    for k in range(3): rrect(c, k * 190, -110, 170, 90, 6); fill(c, hx('3A2A20'))
    c.restore()
    for k in range(6):
        ph = (t * 0.8 + k / 6) % 1; circle(c, x - 130 - ph * 300, DECK - 200 - ph * 250, 40 + ph * 70, hx('DDDDDD'), 0.5 * (1 - ph))

def scene0(c, t):                 # hook: the long bridge, 3.5 months
    sky(c, hx('1A2236'), hx('C9785A')); sea(c, t); bridge(c, t)
    F.typewriter(c, '3,5 МІСЯЦЯ', W / 2, 330, 130, WHITE, t, 0.2, cps=12)
    if t > T['he']: F.stamp(c, W / 2, 520, pop(t, T['he'] + 1.4, 0.25), 'СТІЛЬКИ ВІН СТОЯВ', RED, 64, -0.05, True)

def scene1(c, t):                 # 1944, war
    c.set_source_rgb(*hx('0B0A09')); c.paint()
    F.typewriter(c, '1944', W / 2, 860, 220, F.FIRE2, t, T['y44'] + 0.1, cps=8)
    F.label(c, W / 2, 1100, 'ІДЕ ВІЙНА', pop(t, T['y44'] + 1.8, 0.3), 70)

def strait_map(c, t, frac=1.0, dashed=False):
    c.set_source_rgb(*hx('1E3A4A')); c.paint()
    c.move_to(0, 0); c.line_to(560, 0); c.curve_to(520, 600, 470, 1100, 430, H); c.line_to(0, H); c.close_path(); fill(c, hx('6E7A4A'))
    c.move_to(W, 0); c.line_to(680, 0); c.curve_to(650, 600, 640, 1100, 660, H); c.line_to(W, H); c.close_path(); fill(c, hx('7E8A56'))
    text_c(c, 'КРИМ', 230, 700, 60, WHITE); text_c(c, 'КУБАНЬ', 880, 700, 54, WHITE)
    x0, x1, y = 500, 670, 1000
    c.set_dash([20, 12] if dashed else []); line(c, x0, y, lerp(x0, x1, frac), y, 14, RED if dashed else F.FIRE2); c.set_dash([])

def scene2(c, t):                 # the Germans started it
    strait_map(c, t, frac=0.6 * eo((t - T['ger']) / 1.5), dashed=True)
    F.label(c, W / 2, 330, 'ПОЧАЛИ НІМЦІ · 1943', pop(t, T['ger'] + 0.6, 0.3), 60)

def scene3(c, t):                 # ...and blew it up when retreating
    sky(c, hx('2A1A16'), hx('6A3A24')); sea(c, t)
    bridge(c, t, built=0.6, burn=(2, 5, 7) if t > T['blew'] + 0.6 else ())
    F.stamp(c, W / 2, 420, pop(t, T['blew'] + 0.6, 0.22), 'ПІДІРВАЛИ', RED, 90, -0.06, True)

def scene4(c, t):                 # Soviets finish it in a rush: 4.5 km, longest in the USSR
    sky(c, hx('6F8796'), hx('D8D0B8')); sea(c, t)
    bridge(c, t, built=lerp(0.3, 1.0, eo((t - T['sov']) / 3.0)))
    if t > T['km']:
        v = lerp(0, 4.5, eo((t - T['km']) / 1.5))
        rrect(c, W / 2 - 260, 280, 520, 150, 20); fill(c, (0, 0, 0), 0.7); text_c(c, f'{v:.1f} КМ'.replace('.', ','), W / 2, 355, 110, F.FIRE2)
    if t > T['longest']: F.label(c, W / 2, 530, 'НАЙДОВШИЙ У СРСР', pop(t, T['longest'] + 0.3, 0.3), 60)

def scene5(c, t):                 # first train, 3 Nov 1944
    sky(c, hx('8A9AA6'), hx('D8D0B8')); sea(c, t); bridge(c, t)
    train(c, lerp(-300, W + 700, (t - T['train']) / 3.5), t)
    F.label(c, W / 2, 330, '3 ЛИСТОПАДА 1944', pop(t, T['train'] + 0.3, 0.3), 64, F.FIRE2)

def scene6(c, t):                 # February 1945, the ice comes
    sky(c, hx('8C98A2'), hx('C9D2D8')); sea(c, t, True); bridge(c, t)
    floes(c, t, amount=eo((t - T['feb'] - 1.0) / 2.5))
    F.typewriter(c, 'ЛЮТИЙ 1945', W / 2, 360, 110, WHITE, t, T['feb'] + 0.3, cps=12)

def scene7(c, t):                 # wind drives floes onto the piers
    sky(c, hx('6E7A86'), hx('B9C4CA')); sea(c, t, True); bridge(c, t)
    floes(c, t, 1.0, drift=(t - T['wind']) * 0.8)
    for k in range(4):
        y = 400 + k * 110; x = ((t - T['wind']) * 600 + k * 300) % (W + 400) - 200
        line(c, x - 160, y, x, y, 10, WHITE, 0.8); c.move_to(x + 30, y); c.line_to(x - 20, y - 26); c.line_to(x - 20, y + 26); fill(c, WHITE, 0.8)
    F.label(c, W / 2, 280, 'ВІТЕР ЖЕНЕ КРИГУ', pop(t, T['wind'] + 0.3, 0.3), 60)

def scene8(c, t):                 # tens of piers fall in two days
    sky(c, hx('5E6A76'), hx('A9B4BA')); sea(c, t, True)
    k = clamp((t - T['fall'] - 0.3) / 1.2)
    bridge(c, t, broken=tuple(range(3, 3 + int(9 * k))), tilt=k)
    floes(c, t, 1.0, drift=(t - T['fall']) * 0.8)
    F.stamp(c, W / 2, 400, pop(t, T['fall'] + 0.6, 0.22), 'ДЕСЯТКИ ОПОР', RED, 80, -0.05, True)

def scene9(c, t):                 # artillery against the ice: no use
    sky(c, hx('5E6A76'), hx('A9B4BA')); sea(c, t, True)
    bridge(c, t, broken=tuple(range(3, 12)), tilt=1.0); floes(c, t, 1.0, drift=(t - T['art']) * 0.5)
    for k in range(3):
        ph = ((t - T['art']) * 1.3 + k * 0.33) % 1
        if ph < 0.3:
            x = 250 + k * 300; circle(c, x, 1450, 160 * ph / 0.3, F.FIRE2, 0.8 * (1 - ph / 0.3)); circle(c, x, 1450, 60, WHITE, 0.6 * (1 - ph / 0.3))
    F.label(c, W / 2, 330, 'АРТИЛЕРІЯ', pop(t, T['art'] + 0.2, 0.3), 64)
    if t > T['art'] + 2.2: F.stamp(c, W / 2, 470, pop(t, T['art'] + 2.2, 0.22), 'НЕ ДОПОМОГЛА', RED, 66, -0.05, True)

def scene10(c, t):                # decision: do not rebuild, dismantle
    c.set_source_rgb(*hx('15110D')); c.paint()
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'КЕРЧЕНСЬКИЙ МІСТ', 210, 620, 50, INK, t, T['spring'] + 0.2, cps=22, align='left')
    for k in range(3): rrect(c, 210, 690 + k * 70, 620 - k * 110, 30, 4); fill(c, hx('B9AE96'))
    F.stamp(c, W / 2, 1080, pop(t, T['spring'] + 1.6, 0.22), 'НЕ ВІДНОВЛЮВАТИ', RED, 70, -0.08)
    if t > T['dis']: F.label(c, W / 2, 1400, 'МІСТ РОЗІБРАЛИ', pop(t, T['dis'] + 0.2, 0.3), 60, F.FIRE2)

def scene11(c, t):                # 70+ years without a bridge
    sky(c, hx('1A2236'), hx('C9785A')); sea(c, t)
    for k in range(NP): rrect(c, 40 + k * (W - 80) / (NP - 1) - 14, WL - 10, 28, 30, 4); fill(c, hx('2A2C30'), 0.6)
    yr = int(lerp(1945, 2018, eo((t - T['new'] - 0.5) / 2.5)))
    rrect(c, W / 2 - 260, 360, 520, 200, 20); fill(c, (0, 0, 0), 0.7); text_c(c, str(yr), W / 2, 460, 150, F.FIRE2)
    F.label(c, W / 2, 680, '70+ РОКІВ БЕЗ МОСТУ', pop(t, T['new'] + 2.6, 0.3), 60)

def scene12(c, t):
    scene0(c, t)
    c.set_source_rgba(0, 0, 0, 0.62 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
SCENES = [0, T['y44'], T['ger'], T['blew'], T['sov'], T['train'], T['feb'], T['wind'], T['fall'], T['art'], T['spring'], T['new'], T['ask'], DUR + 1]
HITS = [T['he'] + 1.4, T['blew'] + 0.6, T['fall'] + 0.6, T['spring'] + 1.6]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5); shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * 3, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * 3)
    c.scale(z, z); c.translate(-W / 2, -H / 2); SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32) * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1; img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.45 * (1 - lt / 0.16) if (idx > 0 and lt < 0.16) else 0.0
    if fl > 0: img = img * (1 - fl) + 255 * fl
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); captions(pil, t)
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 10, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        N = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
