"""Reel ua/027 — Pervomaisk missile division / Pobuzke command post: nuclear button under a field, Ukraine 3rd arsenal, disarmament.
Classic vector style. No people harmed. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
M = _load('film020', os.path.join(HERE, '..', '020', 'film.py'))
R = _load('film024', os.path.join(HERE, '..', '024', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(und=t_of('А під ним'), kir=t_of('Кіровоградщина'), polk=t_of('Тут стояв'), nav=t_of('Навколо'), zg=t_of('Згори'),
         gl=t_of('А глибоко'), of=t_of('Офіцери'), btn=t_of('Їхнє'), each=t_of('Кожна'), usr=t_of('Після розпаду'), third=t_of('І наша'),
         gave=t_of('А потім'), mine=t_of('Шахти'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); SOIL = hx('5A4632'); SOIL2 = hx('3E3022'); GREEN = hx('6A8A3A')

def field(c, t, y, fence=True):
    c.rectangle(0, y, W, H - y); fill(c, GREEN)
    M.grass(c, y, t, hx('4A6A2A'), seed=2, h=40)
    if fence:
        for k in range(0, W + 1, 120): c.rectangle(k, y - 140, 8, 150); fill(c, hx('5A5A5A'))
        c.set_line_width(2); c.set_source_rgba(0.3, 0.3, 0.3, 0.8)
        for j in range(5): c.move_to(0, y - 130 + j * 26); c.line_to(W, y - 130 + j * 26)
        c.stroke()

def underground(c, y, k=1.0):
    c.rectangle(0, y, W, H - y); fill(c, SOIL, k)
    for j in range(6): c.rectangle(0, y + 80 + j * 120, W, 3); fill(c, SOIL2, 0.6 * k)

def blast_door(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); S(c, s)
    circle(c, 0, 0, 200, hx('3A3E44'), a); circle(c, 0, 0, 170, hx('6A7078'), a)
    for k in range(8): c.save(); c.rotate(k * math.pi / 4); c.rectangle(-12, -165, 24, 40); fill(c, hx('2A2E34'), a); c.restore()
    c.save(); c.rotate(t * 0.3); c.set_line_width(14); c.set_source_rgba(*hx('C8302C'), a); c.arc(0, 0, 70, 0, 2 * math.pi); c.stroke()
    for k in range(4): c.rotate(math.pi / 2); c.rectangle(-6, 0, 12, 70); fill(c, hx('C8302C'), a)
    c.restore(); c.restore()

def silo(c, x, y, s, t, open_k=0.0, a=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-110, 0, 220, 760); fill(c, hx('2A2A2E'), a); c.rectangle(-90, 0, 180, 760); fill(c, hx('1A1C20'), a)
    c.restore()
    R.rocket(c, x, y + 700 * s, 1.15 * s, t)
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-150 + 300 * open_k, -30, 300, 40); fill(c, hx('7A7A72'), a)
    c.restore()

def console(c, t, glow=0.0):
    c.set_source_rgb(*hx('2A3430')); c.paint()
    c.rectangle(0, 1200, W, 720); fill(c, hx('3A4440'))
    rrect(c, 80, 700, 920, 520, 20); fill(c, hx('6A7A70')); rrect(c, 110, 730, 860, 200, 12); fill(c, hx('1A221E'))
    for k in range(12):
        circle(c, 160 + k * 70, 800, 14, (1, 0.8, 0.2) if (int(t * 3 + k) % 4) else (0.3, 1, 0.4), 0.9)
        circle(c, 160 + k * 70, 870, 10, (1, 0.2, 0.15), 0.4 + 0.5 * ((int(t * 2) + k) % 2))
    rrect(c, 380, 990, 320, 180, 16); fill(c, hx('2A2A2A'))
    circle(c, 540, 1080, 70 + 6 * glow * math.sin(t * 8), RED); circle(c, 540, 1070, 50, hx('E84A3A'))
    if glow > 0: circle(c, 540, 1080, 140, (1, 0.2, 0.15), 0.25 * glow)
    rrect(c, 160, 1010, 140, 120, 10); fill(c, hx('2A2A2A')); rrect(c, 200, 1040, 60, 70, 6); fill(c, hx('C8A040'))
    rrect(c, 780, 1010, 140, 120, 10); fill(c, hx('2A2A2A')); rrect(c, 820, 1040, 60, 70, 6); fill(c, hx('C8A040'))
    circle(c, 900, 620, 70, WHITE); c.set_line_width(6); c.set_source_rgb(*INKC); c.arc(900, 620, 70, 0, 2 * math.pi); c.stroke()
    a1 = t * 0.5; c.move_to(900, 620); c.line_to(900 + 55 * math.sin(a1), 620 - 55 * math.cos(a1)); c.stroke()

def regmap(c, t, n_silos, hl=0.0):
    c.set_source_rgb(*hx('D8D0B0')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    c.set_line_width(16); c.set_source_rgb(*hx('4A80B0')); c.move_to(100, 600); c.curve_to(400, 800, 600, 900, 560, 1200); c.curve_to(520, 1400, 800, 1500, 1000, 1700); c.stroke()
    circle(c, 560, 1180, 22, INKC); text_c(c, 'ПЕРВОМАЙСЬК', 560, 1240, 40, INKC)
    circle(c, 380, 820, 14, INKC); text_c(c, 'ПОБУЗЬКЕ', 380, 780, 34, INKC)
    rnd = np.random.RandomState(11)
    for i in range(n_silos):
        a = rnd.rand() * 2 * math.pi; r = 140 + rnd.rand() * 330
        x = 560 + r * math.cos(a); y = 1150 + r * math.sin(a) * 0.9
        c.move_to(x, y - 22); c.line_to(x + 18, y + 14); c.line_to(x - 18, y + 14); c.close_path(); fill(c, RED)
    if hl > 0: c.set_line_width(6); c.set_source_rgba(*RED, hl); c.arc(380, 820, 50 + 10 * math.sin(t * 5), 0, 2 * math.pi); c.stroke()

def globe(c, t, k):
    c.set_source_rgb(*hx('050A14')); c.paint(); R.stars(c, t, 90)
    circle(c, 540, 1300, 520, hx('1A4A7A')); circle(c, 540, 1300, 520, hx('3A7AB0'), 0.25)
    for (x, y, rx, ry) in ((330, 1050, 140, 90), (700, 1000, 180, 110), (520, 1380, 120, 160), (820, 1360, 90, 70)):
        c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, hx('4A7A3A'))
    c.set_line_width(7); c.set_source_rgba(*ORANGE, 0.95); n = int(60 * k)
    for i in range(n + 1):
        u = i / 60; x = 300 + 520 * u; y = 1080 - 560 * math.sin(math.pi * u)
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.stroke()
    if k > 0: circle(c, 300, 1080, 14, RED)
    if k >= 1: circle(c, 820, 1080, 30 + 10 * math.sin(t * 8), (1, 0.6, 0.2), 0.8)

def bars(c, t, k):
    c.set_source_rgb(*hx('1A1E26')); c.paint()
    data = [('США', 1.0, hx('6A7A8A')), ('РОСІЯ', 0.95, hx('6A7A8A')), ('УКРАЇНА', 0.35, hx('E0B030'))]
    for i, (nm, v, col) in enumerate(data):
        x = 170 + i * 300; h = 700 * v * eio(clamp(k * 3 - i * 0.6))
        rrect(c, x, 1450 - h, 200, h, 14); fill(c, col)
        text_c(c, nm, x + 100, 1510, 40, WHITE); text_c(c, f'{i + 1}', x + 100, 1400 - h, 70, col)

def treaty(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(-0.04)
    rrect(c, -340, -440, 680, 880, 12); fill(c, hx('EFE8D2'))
    text_c(c, 'МЕМОРАНДУМ', 0, -340, 50, INKC); text_c(c, 'гарантії безпеки', 0, -280, 34, hx('3A3A3A')); text_c(c, '1994', 0, -210, 54, RED)
    for k in range(8): c.rectangle(-260, -130 + k * 50, 520 - (k % 3) * 80, 12); fill(c, hx('3A3A3A'), 0.5)
    c.set_line_width(4); c.set_source_rgb(*hx('1A3A8A')); c.move_to(-200, 340); c.curve_to(-140, 280, -80, 380, 0, 320); c.curve_to(60, 280, 120, 360, 200, 330); c.stroke()
    c.restore()

def dust(c, t, x, y, k):
    for i in range(16):
        a = i / 16 * math.pi; r = 80 + 340 * k
        circle(c, x + r * math.cos(a) * 1.2, y - r * math.sin(a) * 0.8, 90 * (1 - 0.4 * k), hx('A89070'), 0.7 * (1 - k * 0.6))

def scene0(c, t):                 # ordinary field → x-ray: blast door below
    lt = t - SCENES[0]; sky(c, hx('8AB0D0'), hx('F0E0B0')); M.clouds(c, t, 500, (1, 1, 1), 0.35, 30)
    xr = eio((t - T['und']) / 1.0) if t > T['und'] else 0
    field(c, t, 1000)
    if xr > 0: underground(c, 1060, xr); blast_door(c, W / 2, 1450, 1.1, t, xr)
    topshade(c)
    F.label(c, W / 2, 300, 'ЗВИЧАЙНЕ ПОЛЕ', pop(t, 0.3), 66)
    if xr > 0: F.label(c, W / 2, 420, 'А ПІД НИМ…', pop(t, T['und'] + 0.4), 64, WHITE, RED)

def scene1(c, t):                 # map: Pobuzke, Pervomaisk, silos around
    n = int(40 * eio(clamp((t - T['nav']) / 3.0))) if t > T['nav'] else 0
    regmap(c, t, n, 1.0 if t < T['nav'] else 0.0); topshade(c, 600, 0.45)
    F.label(c, W / 2, 300, 'КІРОВОГРАДЩИНА', pop(t, T['kir'] + 0.1), 62)
    F.label(c, W / 2, 420, '46-ТА РАКЕТНА ДИВІЗІЯ', pop(t, T['polk'] + 2.2), 54, ORANGE)
    if n: F.label(c, W / 2, 540, f'РАКЕТНИХ ШАХТ: {n}', pop(t, T['nav'] + 0.6), 54, WHITE, RED)

def scene2(c, t):                 # silo under grass
    lt = t - SCENES[2]; sky(c, hx('8AB0D0'), hx('F0E0B0'))
    field(c, t, 860, True); underground(c, 900); silo(c, W / 2, 900, 0.95, t)
    c.rectangle(0, 900, W, 30); fill(c, SOIL2)
    topshade(c)
    F.label(c, W / 2, 300, 'ЗГОРИ — ЛИШЕ ТРАВА', pop(t, T['zg'] + 0.3), 60)
    F.label(c, W / 2, 420, 'А ПІД НЕЮ — РАКЕТА', pop(t, T['zg'] + 1.6), 58, WHITE, RED)

def scene3(c, t):                 # command post
    lt = t - SCENES[3]; console(c, t, clamp((t - T['btn'] - 1.0) / 1.0))
    topshade(c, 600, 0.5)
    F.label(c, W / 2, 300, 'КОМАНДНИЙ ПУНКТ', pop(t, T['gl'] + 0.6), 62)
    if t > T['of']: F.label(c, W / 2, 420, 'ЧЕРГУВАННЯ 24/7', pop(t, T['of'] + 0.6), 56, ORANGE)
    if t > T['btn']: F.label(c, W / 2, 540, 'ЧЕКАЛИ НА НАКАЗ', pop(t, T['btn'] + 1.6), 56, WHITE, RED)

def scene4(c, t):                 # intercontinental
    globe(c, t, clamp((t - T['each'] - 0.5) / 2.5)); topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ДО ІНШОГО КОНТИНЕНТУ', pop(t, T['each'] + 1.4), 58, ORANGE)

def scene5(c, t):                 # Ukraine third
    bars(c, t, clamp((t - T['third']) / 2.5)); topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ПІСЛЯ 1991 РОКУ', pop(t, T['usr'] + 0.3), 62)
    if t > T['third']: F.label(c, W / 2, 420, 'ТРЕТІЙ ЯДЕРНИЙ АРСЕНАЛ', pop(t, T['third'] + 1.4), 56, WHITE, RED)

def scene6(c, t):                 # memorandum → silos blown → museum
    lt = t - SCENES[6]
    if t < T['mine']:
        c.set_source_rgb(*hx('2A241C')); c.paint(); treaty(c, W / 2, 1050, 0.95, t); topshade(c, 500, 0.5)
        F.label(c, W / 2, 300, 'ВІДМОВА ВІД ЗБРОЇ', pop(t, T['gave'] + 0.8), 60)
        F.stamp(c, W / 2, 1400, pop(t, T['gave'] + 2.6, 0.3), 'ГАРАНТІЇ', RED, 80)
    else:
        k = clamp((t - T['mine']) / 2.0); sky(c, hx('8AB0D0'), hx('F0E0B0')); field(c, t, 1100, False)
        if k < 1: dust(c, t, W / 2, 1100, k)
        if t > T['mine'] + 2.2:
            c.save(); c.translate(W / 2, 1100); rrect(c, -260, -330, 520, 160, 10); fill(c, WHITE); c.set_line_width(8); c.set_source_rgb(*INKC); rrect(c, -250, -320, 500, 140, 8); c.stroke()
            text_c(c, 'МУЗЕЙ · 2001', 0, -250, 54, INKC); c.rectangle(-8, -170, 16, 170); fill(c, hx('3A3A3A')); c.restore()
        topshade(c)
        F.label(c, W / 2, 300, 'ШАХТИ ПІДІРВАЛИ', pop(t, T['mine'] + 0.3), 62, WHITE, RED)

def scene7(c, t):                 # question + subscribe
    console(c, t, 0.5); c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    F.label(c, W / 2, 500, 'ЯДЕРНА ЗБРОЯ', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧИ ПРАВИЛЬНО?', W / 2, 640, 92 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 3.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['kir'], T['zg'], T['gl'], T['each'], T['usr'], T['gave'], T['ask'], DUR + 1]
HITS = [T['und'] + 0.4, T['nav'] + 0.6, T['btn'] + 1.6, T['third'] + 1.4, T['gave'] + 2.6, T['mine'] + 0.3]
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
