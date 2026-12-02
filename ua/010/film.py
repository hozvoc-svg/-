"""Reel ua/010 — Sergei Krikalev: left the USSR for space in 1991, came back 311 days later to a different country. No harmed people.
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
R = _load('film003', os.path.join(HERE, '..', '003', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(back=t_of('А повернувся'), may=t_of('Травень'), cosmo=t_of('Космонавт'), plan=t_of('Політ'), while_=t_of('Але поки'),
         aug=t_of('Двадцять четвертого'), dec=t_of('А в грудні'), shift=t_of('Його зміну'), days=t_of('Він провів'), twice=t_of('Удвічі'),
         rocket=t_of('Ракета'), land=t_of('А приземлився'), last=t_of('Його називають'), ask=t_of('А ви б'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; BLUE = hx('0057B7'); YEL = hx('FFD500')
S = F.S
UA = [(22.1, 48.4), (22.9, 49.0), (22.6, 49.6), (23.9, 50.4), (24.1, 50.9), (23.6, 51.5), (25.3, 51.9), (27.2, 51.6), (28.6, 51.4), (30.2, 51.5),
      (30.6, 51.3), (31.8, 52.1), (33.2, 52.3), (34.4, 51.8), (34.2, 51.2), (35.3, 51.0), (35.6, 50.4), (37.4, 50.4), (38.2, 50.0), (40.0, 49.6),
      (40.2, 48.9), (39.7, 48.0), (38.8, 47.8), (38.2, 47.1), (37.4, 46.9), (35.9, 46.6), (35.0, 46.1), (35.5, 45.4), (36.6, 45.4), (35.3, 44.6),
      (33.6, 44.4), (32.5, 45.4), (33.5, 45.9), (31.7, 46.3), (30.8, 46.5), (30.0, 45.8), (29.6, 45.3), (28.2, 45.5), (28.9, 46.5), (30.1, 46.4),
      (29.6, 47.0), (29.1, 47.9), (27.5, 48.5), (26.6, 48.3), (24.9, 47.7), (23.1, 48.0)]

def space(c, t):
    c.set_source_rgb(*hx('04050B')); c.paint()
    random.seed(1)
    for k in range(160): circle(c, random.uniform(0, W), random.uniform(0, H), random.uniform(1, 3), WHITE, 0.3 + 0.4 * abs(math.sin(t + k)))

def earth(c, t, y=2350, r=1250, tint=None):
    g = cairo.RadialGradient(W / 2 - 300, y - r * 0.8, 100, W / 2, y, r)
    g.add_color_stop_rgb(0, *hx('5FA8E0')); g.add_color_stop_rgb(1, *hx('0E3A6A')); c.set_source(g); c.arc(W / 2, y, r, 0, 2 * math.pi); c.fill()
    random.seed(5)
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.18 + t * 0.02; x = W / 2 + math.cos(a) * r * 0.8; yy = y + math.sin(a) * r * 0.8
        c.save(); c.translate(x, yy); c.scale(1, 0.5); circle(c, 0, 0, random.uniform(60, 140), tint if tint else hx('4E8A4A'), 0.9); c.restore()
    c.set_line_width(30); c.set_source_rgba(0.6, 0.85, 1, 0.25); c.arc(W / 2, y, r + 10, 0, 2 * math.pi); c.stroke()

def station(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(0.15 * math.sin(t * 0.3)); S(c, s)
    for dx in (-330, 330):
        rrect(c, dx - 110, -40, 220, 80, 6); fill(c, hx('1E3A7A'))
        for k in range(5): line(c, dx - 110 + k * 44, -40, dx - 110 + k * 44, 40, 2, hx('5A7AC0'))
    rrect(c, -220, -45, 440, 90, 40); fill(c, hx('D9D9D2')); rrect(c, -60, -150, 120, 300, 40); fill(c, hx('C9C9C2'))
    for k in range(3): circle(c, -150 + k * 150, 0, 14, hx('5A7AC0'))
    c.restore()

def ua_map(c, cx, cy, k, s, flag=True):
    def P(lon, lat): return cx + (lon - 31) * k * s, cy + (48.5 - lat) * k * 1.45 * s
    c.move_to(*P(*UA[0]))
    for p in UA[1:]: c.line_to(*P(*p))
    c.close_path(); c.save(); c.clip_preserve()
    rrect(c, 0, 0, W, cy, 0); fill(c, BLUE); rrect(c, 0, cy, W, H - cy, 0); fill(c, YEL); c.restore()
    c.move_to(*P(*UA[0]))
    for p in UA[1:]: c.line_to(*P(*p))
    c.close_path(); c.set_line_width(6); c.set_source_rgb(*WHITE); c.stroke()

def scene0(c, t):                 # hook: station above the Earth
    space(c, t); earth(c, t); station(c, W / 2, 900, 1.0, t)
    F.label(c, W / 2, 300, 'ПОЛЕТІВ З ОДНІЄЇ КРАЇНИ', pop(t, 0.4, 0.3), 56)
    if t > T['back']: F.stamp(c, W / 2, 470, pop(t, T['back'] + 0.5, 0.25), 'ПОВЕРНУВСЯ В ІНШУ', RED, 66, -0.05, True)

def scene1(c, t):                 # May 1991
    c.set_source_rgb(*hx('0B0A09')); c.paint()
    F.typewriter(c, 'ТРАВЕНЬ', W / 2, 760, 120, WHITE, t, T['may'] + 0.1, cps=14)
    F.typewriter(c, '1991', W / 2, 960, 220, F.FIRE2, t, T['may'] + 1.0, cps=8)

def scene2(c, t):                 # launch, Krikalev to Mir
    R.steppe_night(c, t, glow=0.5)
    k = clamp((t - T['cosmo'] - 0.8) / 2.5)
    c.save(); c.translate(0, -1000 * k * k); R.rocket(c, W / 2, 1440, 1050, t, ignite=min(1, max(0, t - T['cosmo']) / 0.6)); c.restore()
    F.label(c, W / 2, 300, 'СЕРГІЙ КРИКАЛЬОВ', pop(t, T['cosmo'] + 0.6, 0.3), 64, F.FIRE2)
    F.label(c, W / 2, 420, 'СТАНЦІЯ «МИР»', pop(t, T['cosmo'] + 2.0, 0.3), 56)

def scene3(c, t):                 # planned: a few months
    space(c, t); earth(c, t); station(c, W / 2, 1000, 0.8, t)
    rrect(c, W / 2 - 280, 300, 560, 300, 20); fill(c, PAPER); rrect(c, W / 2 - 280, 300, 560, 90, 20); fill(c, RED)
    text_c(c, 'ПЛАН', W / 2, 350, 50, WHITE); text_c(c, 'КІЛЬКА МІСЯЦІВ', W / 2, 500, 56, INK)

def scene4(c, t):                 # the country below starts to break apart
    space(c, t)
    k = clamp((t - T['while_'] - 1.0) / 2.5)
    earth(c, t, tint=hx('B3121B'))
    random.seed(3)
    for j in range(10):
        a = random.uniform(-math.pi, 0); L = random.uniform(200, 700) * k
        x0, y0 = W / 2 + random.uniform(-300, 300), 1300
        line(c, x0, y0, x0 + math.cos(a) * L, y0 + math.sin(a) * L * 0.3 + 80, 8, hx('0B0A09'), 0.9)
    station(c, W / 2, 600, 0.6, t)
    F.label(c, W / 2, 300, 'КРАЇНА РОЗПАДАЄТЬСЯ', pop(t, T['while_'] + 1.2, 0.3), 60, F.FIRE2)

def scene5(c, t):                 # 24 August 1991: Ukraine declares independence
    c.set_source_rgb(*hx('0E1116')); c.paint()
    ua_map(c, W / 2 - 40, 950, 40, min(1, pop(t, T['aug'] + 0.2, 0.4)))
    F.label(c, W / 2, 380, '24 СЕРПНЯ 1991', pop(t, T['aug'] + 0.6, 0.3), 70, YEL)
    F.label(c, W / 2, 1400, 'НЕЗАЛЕЖНІСТЬ', pop(t, T['aug'] + 2.0, 0.3), 76, WHITE, BLUE)

def scene6(c, t):                 # December: the USSR is gone
    c.set_source_rgb(*hx('15110D')); c.paint()
    k = eo((t - T['dec'] - 0.3) / 2.0)
    line(c, 300, 1500, 300, 400, 14, hx('8A8A8A'))
    c.save(); c.translate(300, lerp(420, 1250, k)); rrect(c, 0, 0, 480, 300, 4); fill(c, RED); c.restore()
    F.stamp(c, W / 2, 1650 - 200, pop(t, T['dec'] + 1.6, 0.22), 'СРСР БІЛЬШЕ НЕМАЄ', RED, 70, -0.06, True)
    F.typewriter(c, 'ГРУДЕНЬ 1991', W / 2, 300, 90, WHITE, t, T['dec'] + 0.1, cps=14)

def scene7(c, t):                 # his relief keeps being postponed
    space(c, t); earth(c, t)
    a = (t - T['shift']) * 0.6; station(c, W / 2 + math.cos(a) * 300, 900 + math.sin(a) * 120, 0.8, t)
    mo = ['ВЕРЕСЕНЬ', 'ЖОВТЕНЬ', 'ЛИСТОПАД', 'ГРУДЕНЬ', 'СІЧЕНЬ', 'ЛЮТИЙ'][min(5, int((t - T['shift']) * 2.4))]
    rrect(c, W / 2 - 260, 260, 520, 170, 16); fill(c, PAPER); text_c(c, mo, W / 2, 350, 70, INK)
    F.label(c, W / 2, 560, 'ЗМІНУ ВІДКЛАДАЮТЬ', pop(t, T['shift'] + 0.4, 0.3), 58, F.FIRE2)

def scene8(c, t):                 # 311 days, twice as long
    space(c, t)
    v = int(311 * eo((t - T['days'] - 0.3) / 2.5))
    text_c(c, str(v), W / 2, 820, 300, F.FIRE2); text_c(c, 'ДНІВ НА ОРБІТІ', W / 2, 1040, 70, WHITE)
    if t > T['twice']: F.stamp(c, W / 2, 1300, pop(t, T['twice'] + 0.2, 0.22), 'УДВІЧІ ДОВШЕ', RED, 80, -0.05, True)

def scene9(c, t):                 # launched from the USSR, landed in independent Kazakhstan
    if t < T['land']:
        R.steppe_night(c, t, glow=0.3); R.rocket(c, W / 2, 1440, 1000, t, ignite=1.0)
        F.label(c, W / 2, 200, 'СТАРТ: СРСР', pop(t, T['rocket'] + 0.3, 0.3), 70, RED)
    else:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('7FB3D9')); g.add_color_stop_rgb(1, *hx('E0D8B0')); c.set_source(g); c.paint()
        rrect(c, 0, 1500, W, 420, 0); fill(c, hx('C9B07A'))
        y = lerp(500, 1380, eo((t - T['land']) / 2.5))
        c.move_to(W / 2 - 200, y - 380); c.curve_to(W / 2 - 200, y - 560, W / 2 + 200, y - 560, W / 2 + 200, y - 380); c.close_path(); fill(c, hx('F08A24'))
        for dx in (-200, -70, 70, 200): line(c, W / 2 + dx, y - 380, W / 2, y - 60, 3, INK)
        circle(c, W / 2, y, 90, hx('5A4A3A'))
        F.label(c, W / 2, 330, 'ПОСАДКА: КАЗАХСТАН', pop(t, T['land'] + 0.6, 0.3), 64, hx('00AFCA'))

def scene10(c, t):                # the last citizen of the USSR
    c.set_source_rgb(*hx('15110D')); c.paint()
    s = pop(t, T['last'] + 0.1, 0.35)
    c.save(); c.translate(W / 2, 900); S(c, s); c.rotate(-0.04)
    rrect(c, -300, -400, 600, 800, 20); fill(c, hx('8A1A1A'))
    text_c(c, 'ПАСПОРТ', 0, -200, 70, hx('E0B04A')); text_c(c, 'СРСР', 0, -90, 90, hx('E0B04A'))
    c.restore()
    F.label(c, W / 2, 1450, 'ОСТАННІЙ ГРОМАДЯНИН', pop(t, T['last'] + 1.2, 0.3), 70, F.FIRE2)

def scene11(c, t):                # question + profile call
    scene0(c, t)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ Б ВИТРИМАЛИ?', W / 2, 700, 80 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['may'], T['cosmo'], T['plan'], T['while_'], T['aug'], T['dec'], T['shift'], T['days'], T['rocket'], T['last'], T['ask'], DUR + 1]
HITS = [T['back'] + 0.5, T['dec'] + 1.6, T['twice'] + 0.2]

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
