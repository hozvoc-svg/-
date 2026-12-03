"""Reel ua/013 — Chornobyl warned 4 years earlier: 9 Sept 1982 fuel channel rupture at unit 1, classified by the KGB. No harmed people.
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
T = dict(but=t_of('Але про'), date=t_of('Дев'), plant=t_of('Чорнобильська'), unit=t_of('Перший'), p20=t_of('Реактор запускають'),
         rupt=t_of('І раптом'), shut=t_of('Реактор глушать'), kgb=t_of('Звіт'), secret=t_of('І його'), work=t_of('Працівники'),
         goes=t_of('Блок'), none=t_of('Висновків'), later=t_of('А через'), boom=t_of('вибухає'), arch=t_of('Про аварію'),
         ask=t_of('Як думаєте'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; CYAN = hx('5EC8FF')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def reactor_grid(c, t, glow=0.3, bad=0.0, rods=0.0):
    dark(c, hx('101418'))
    circle(c, W / 2, 1000, 480, hx('2A3036')); circle(c, W / 2, 1000, 450, hx('1A1E22'))
    r = 30; n = 0
    for gy in range(-7, 8):
        for gx in range(-7, 8):
            x = W / 2 + gx * 60 + (gy % 2) * 30; y = 1000 + gy * 52
            if (x - W / 2) ** 2 + (y - 1000) ** 2 > 420 ** 2: continue
            n += 1
            is_bad = (gx, gy) == (2, -1)
            col = RED if (is_bad and bad > 0) else CYAN
            a = (glow * (0.6 + 0.4 * math.sin(t * 3 + gx + gy))) * (1 - rods) + 0.05
            if is_bad and bad > 0: a = 0.4 + 0.6 * abs(math.sin(t * 10));
            circle(c, x, y, r * 0.55, col, a)
            circle(c, x, y, r * 0.55 + 6, col, 0.15 * a)
    if bad > 0:
        x, y = W / 2 + 2 * 60 + 30, 1000 - 52
        random.seed(3)
        for k in range(8):
            a = random.uniform(0, 2 * math.pi); L = random.uniform(40, 140) * bad
            line(c, x, y, x + math.cos(a) * L, y + math.sin(a) * L, 5, hx('FF6040'))
        c.set_source_rgba(*RED, 0.15 * bad * (0.5 + 0.5 * math.sin(t * 12))); c.paint()
    if rods > 0:
        for k in range(9):
            x = W / 2 - 400 + k * 100; yb = lerp(300, 900, eo(rods))
            rrect(c, x - 10, 300, 20, yb - 300, 4); fill(c, hx('8C9096'))

def scene0(c, t):                 # hook: the plant at night, 1982
    D.chnpp(c, t, smoke_k=0.0)
    circle(c, 300, 1150, 18, RED, 0.5 + 0.5 * math.sin(t * 6))
    F.label(c, W / 2, 330, 'ЗА 4 РОКИ ДО ВИБУХУ', pop(t, 0.3, 0.3), 64, F.FIRE2)
    if t > T['but']: F.stamp(c, W / 2, 500, pop(t, T['but'] + 0.8, 0.25), 'ПРО ЦЕ МОВЧАЛИ', RED, 80, -0.05, True)

def scene1(c, t):                 # date, ChNPP
    if t < T['plant']:
        dark(c)
        F.typewriter(c, '9 ВЕРЕСНЯ', W / 2, 780, 120, WHITE, t, T['date'] + 0.05, cps=14)
        F.typewriter(c, '1982', W / 2, 980, 220, F.FIRE2, t, T['date'] + 1.0, cps=8)
    else:
        D.chnpp(c, t, smoke_k=0.0)
        F.label(c, W / 2, 330, 'ЧОРНОБИЛЬСЬКА АЕС', pop(t, T['plant'] + 0.1, 0.3), 62, F.FIRE2)

def scene2(c, t):                 # unit 1 after repairs, started at 20% power
    reactor_grid(c, t, glow=0.25)
    F.label(c, W / 2, 330, 'ЕНЕРГОБЛОК №1', pop(t, T['unit'] + 0.3, 0.3), 64)
    if t > T['p20']:
        v = int(20 * eo((t - T['p20'] - 0.3) / 1.5))
        rrect(c, W / 2 - 220, 420, 440, 130, 20); fill(c, (0, 0, 0), 0.75); text_c(c, f'{v}%', W / 2, 487, 96, CYAN)

def scene3(c, t):                 # a channel ruptures
    reactor_grid(c, t, glow=0.25, bad=clamp((t - T['rupt'] - 1.0) / 0.6))
    F.stamp(c, W / 2, 380, pop(t, T['rupt'] + 1.3, 0.22), 'РОЗРИВ КАНАЛУ', RED, 80, -0.05, True)

def scene4(c, t):                 # reactor shut down
    reactor_grid(c, t, glow=0.25, bad=0.4, rods=clamp((t - T['shut']) / 1.0))
    F.label(c, W / 2, 230, 'РЕАКТОР ЗАГЛУШЕНО', pop(t, T['shut'] + 0.3, 0.3), 60)

def scene5(c, t):                 # KGB report, classified
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'КДБ УРСР', 220, 620, 54, INK, t, T['kgb'] + 0.2, cps=20, align='left')
    F.typewriter(c, 'Про аварію на ЧАЕС', 220, 700, 44, INK, t, T['kgb'] + 0.9, cps=24, align='left')
    for k in range(4): rrect(c, 220, 760 + k * 60, 600 - k * 90, 26, 4); fill(c, hx('B9AE96'))
    F.stamp(c, W / 2, 1120, pop(t, T['secret'] + 0.5, 0.22), 'ТАЄМНО', RED, 100, -0.1)

def scene6(c, t):                 # workers clean up, block repaired, the plant keeps working
    D.chnpp(c, t, smoke_k=0.0)
    for k in range(5): D.figure(c, 180 + k * 180, 1560, 0.6, t + k)
    F.label(c, W / 2, 330, 'БЛОК РЕМОНТУЮТЬ', pop(t, T['work'] + 0.5, 0.3), 60)
    if t > T['goes']: F.label(c, W / 2, 450, 'СТАНЦІЯ ПРАЦЮЄ ДАЛІ', pop(t, T['goes'] + 1.5, 0.3), 56, F.FIRE2)

def scene7(c, t):                 # no conclusions
    dark(c, hx('121010'))
    F.stamp(c, W / 2, 900, pop(t, T['none'] + 0.3, 0.22), 'ВИСНОВКІВ НЕМАЄ', RED, 86, -0.05, True)

def scene8(c, t):                 # four years later: 26 April 1986
    if t < T['boom']:
        dark(c)
        yr = 1982 + min(4, int((t - T['later']) * 1.4))
        rrect(c, W / 2 - 300, 560, 600, 520, 20); fill(c, PAPER); rrect(c, W / 2 - 300, 560, 600, 130, 20); fill(c, RED)
        text_c(c, str(yr), W / 2, 880, 190, INK)
        if yr == 1986: F.label(c, W / 2, 1250, '26 КВІТНЯ', pop(t, T['later'] + 2.9, 0.3), 80, F.FIRE2)
    else:
        D.chnpp(c, t, smoke_k=1.0)
        F.stamp(c, W / 2, 380, pop(t, T['boom'] + 0.3, 0.22), 'ЕНЕРГОБЛОК №4', RED, 80, -0.05, True)

def scene9(c, t):                 # people learned about 1982 only from declassified archives
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 950); c.rotate(0.03)
    rrect(c, -380, -300, 760, 600, 10); fill(c, hx('B9925A')); rrect(c, -380, -360, 260, 80, 10); fill(c, hx('B9925A'))
    text_c(c, 'СПРАВА · 1982', 0, -120, 60, INK); c.restore()
    F.stamp(c, W / 2, 1120, pop(t, T['arch'] + 1.6, 0.22), 'РОЗСЕКРЕЧЕНО', hx('1F8A4C'), 80, -0.08)
    F.label(c, W / 2, 380, 'АРХІВИ', pop(t, T['arch'] + 0.6, 0.3), 70)

def scene10(c, t):
    D.chnpp(c, t, smoke_k=0.0)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'МОЖНА БУЛО ЗУПИНИТИ?', W / 2, 700, 62 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['date'], T['unit'], T['rupt'], T['shut'], T['kgb'], T['work'], T['none'], T['later'], T['arch'], T['ask'], DUR + 1]
HITS = [T['but'] + 0.8, T['rupt'] + 1.3, T['secret'] + 0.5, T['boom'] + 0.3]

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
