"""Reel ua/023 — "Chernivtsi chemical disease", 1988: children losing hair, thallium suspected, cause never officially named.
Classic vector style. No harmed people on screen. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(aut=t_of('Осінь'), week=t_of('За тиждень'), kids=t_of('Хворіли'), cough=t_of('Спершу'), hair=t_of('А потім'),
         doc=t_of('Лікарі'), city=t_of('У місто'), name=t_of('Хворобу'), tl=t_of('Головною'), tests=t_of('Але аналізи'),
         off=t_of('Офіційної'), where=t_of('Звідки взялася'), today=t_of('Сьогодні'), who=t_of('Але ніхто'),
         ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
TLC = hx('7FD3C8')

def table(c, col=hx('5A4230')):
    sky(c, hx('2A2018'), hx('15100C')); c.rectangle(0, 1100, W, H); fill(c, col)
    c.set_line_width(3); c.set_source_rgba(0, 0, 0, 0.18)
    for k in range(8): c.move_to(0, 1140 + k * 90); c.curve_to(300, 1130 + k * 90, 700, 1160 + k * 90, W, 1145 + k * 90); c.stroke()

def comb(c, x, y, s, t, strands=0.0):
    c.save(); c.translate(x, y); S(c, s); c.rotate(-0.12)
    rrect(c, -330, -60, 660, 60, 14); fill(c, hx('C8913A'))
    for k in range(40): c.rectangle(-315 + k * 16, 0, 8, 120); fill(c, hx('B07C2C'))
    if strands > 0:
        c.set_line_width(3); c.set_source_rgba(*hx('6B4A2A'), 0.95)
        for k in range(int(26 * strands)):
            x0 = -280 + k * 21; c.move_to(x0, 40)
            c.curve_to(x0 + 30, 160 + 10 * math.sin(t + k), x0 - 40, 240, x0 + 10 * math.sin(t * 1.3 + k), 320 + 20 * math.sin(k)); c.stroke()
    c.restore()

def citymap(c, t, x, y, s, pins):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -460, -560, 920, 1120, 16); fill(c, hx('E3D8BC'))
    c.set_line_width(2); c.set_source_rgba(0.45, 0.4, 0.3, 0.5)
    for k in range(-5, 6):
        c.move_to(-460, k * 100 + 20 * math.sin(k)); c.line_to(460, k * 100 - 30); c.move_to(k * 90, -560); c.line_to(k * 90 + 40, 560)
    c.stroke()
    c.set_line_width(26); c.set_source_rgba(0.3, 0.5, 0.8, 0.9); c.move_to(-460, -380); c.curve_to(-120, -300, 100, -520, 460, -420); c.stroke()
    text_c(c, 'Прут', 280, -480, 34, hx('2A4A7A'))
    text_c(c, 'ЧЕРНІВЦІ', 0, 480, 56, hx('3A3020'))
    rnd = np.random.RandomState(7)
    pts = [(rnd.rand() * 760 - 380, rnd.rand() * 760 - 260) for _ in range(18)]
    for i, (px, py) in enumerate(pts[:int(pins)]):
        p = min(1, pins - i)
        circle(c, px, py, 46 * p, RED, 0.18 + 0.1 * math.sin(t * 4 + i)); circle(c, px, py, 16 * p, RED)
    c.restore()

def bear(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); col = hx('9A6A3A')
    circle(c, -70, -250, 40, col); circle(c, 70, -250, 40, col); circle(c, 0, -190, 100, col)
    c.save(); c.scale(1.1, 1); circle(c, 0, 20, 140, col); c.restore()
    circle(c, -120, 140, 55, col); circle(c, 120, 140, 55, col); circle(c, 0, -160, 40, hx('C8A27A'))
    circle(c, -35, -215, 10, hx('111111')); circle(c, 35, -215, 10, hx('111111')); circle(c, 0, -170, 12, hx('3A2210'))
    c.restore()

def blocks(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    for i, (dx, dy, col, ch) in enumerate([(-130, 0, 'C8302C', 'А'), (0, 0, '2E6BB0', 'Б'), (130, 0, 'E0B030', 'В'), (-65, -130, '3A9A4A', 'Г')]):
        rrect(c, dx - 60, dy - 120, 120, 120, 10); fill(c, hx(col)); text_c(c, ch, dx, dy - 60, 70, WHITE)
    c.restore()

def thermo(c, x, y, s, t, k):
    c.save(); c.translate(x, y); S(c, s); c.rotate(0.5)
    rrect(c, -22, -300, 44, 330, 22); fill(c, hx('E8EEF2')); circle(c, 0, 40, 40, hx('E8EEF2')); circle(c, 0, 40, 28, RED)
    c.rectangle(-10, 30 - 260 * k, 20, 260 * k); fill(c, RED)
    c.restore()

def lab(c, t, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -500, 160, 1000, 40, 8); fill(c, hx('C8C0B0'))
    c.rectangle(-80, 120, 260, 40); fill(c, hx('2A2E34')); c.rectangle(40, -220, 50, 340); fill(c, hx('2A2E34'))
    c.save(); c.translate(65, -230); c.rotate(-0.5); rrect(c, -40, -160, 80, 200, 20); fill(c, hx('3A3E44')); c.restore()
    rrect(c, -40, 20, 220, 30, 6); fill(c, hx('5A5E64'))
    for i in range(5):
        xx = -420 + i * 60; h = 160 + 10 * i; lvl = 0.4 + 0.3 * math.sin(t * 1.5 + i)
        rrect(c, xx - 18, 160 - h, 36, h, 16); fill(c, hx('DDE8EE'), 0.7)
        c.rectangle(xx - 14, 160 - h * lvl, 28, h * lvl - 10); fill(c, [TLC, ORANGE, hx('9AD07A'), TLC, RED][i], 0.8)
    c.restore()

def element(c, x, y, s, glow=1.0):
    c.save(); c.translate(x, y); S(c, s)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 400); g.add_color_stop_rgba(0, *TLC, 0.35 * glow); g.add_color_stop_rgba(1, *TLC, 0); c.set_source(g); c.paint()
    rrect(c, -220, -260, 440, 520, 24); fill(c, hx('15302C')); c.set_line_width(8); c.set_source_rgb(*TLC); rrect(c, -220, -260, 440, 520, 24); c.stroke()
    text_c(c, '81', -140, -190, 56, TLC); text_c(c, 'Tl', 0, -10, 230, WHITE); text_c(c, 'ТАЛІЙ', 0, 180, 64, TLC)
    c.restore()

def scene0(c, t):                 # comb with hair strands -> city map with spreading pins
    lt = t - SCENES[0]
    if t < T['week']:
        table(c); comb(c, W / 2, 980, 1.25, t, clamp((t - 2.4) / 3.0)); topshade(c)
        F.typewriter(c, 'ЧЕРНІВЦІ · ОСІНЬ 1988', W / 2, 300, 64, WHITE, t, 0.2, 14)
        F.label(c, W / 2, 420, 'ЦІЛІ ПАСМА ВОЛОССЯ', pop(t, 3.6), 58, ORANGE)
    else:
        sky(c, hx('201A14'), hx('0E0B08')); citymap(c, t, W / 2, 1060, 1.0 + 0.05 * eio((t - T['week']) / 5), 1 + (t - T['week']) * 3.2)
        F.label(c, W / 2, 330, 'СКАРГИ З УСЬОГО МІСТА', pop(t, T['week'] + 0.4), 58, ORANGE)

def scene1(c, t):                 # small kids: cold first, then hair loss
    table(c, hx('3A5A6A')); sky(c, hx('E8D9B8'), hx('C9B48A'), 1100); c.rectangle(0, 1100, W, H); fill(c, hx('6A8A5A'))
    bear(c, 330, 1250, 1.1, t); blocks(c, 760, 1330, 1.0)
    if t > T['cough']: thermo(c, 820, 900, 1.0, t, clamp(0.3 + (t - T['cough']) / 3, 0, 0.85))
    if t > T['hair']: c.set_source_rgba(0, 0, 0, 0.35 * clamp((t - T['hair']) / 0.6)); c.paint(); comb(c, W / 2, 680, 0.9, t, 1.0)
    topshade(c)
    F.label(c, W / 2, 300, 'МАЛЕНЬКІ ДІТИ', pop(t, T['kids'] + 0.6), 66)
    F.label(c, W / 2, 420, 'КАШЕЛЬ · НЕЖИТЬ', pop(t, T['cough'] + 0.3), 56, ORANGE)
    if t > T['hair']: F.label(c, W / 2, 540, 'А ПОТІМ — ВОЛОССЯ', pop(t, T['hair'] + 0.3), 58, WHITE, RED)

def scene2(c, t):                 # doctors from Kyiv and Moscow
    lt = t - SCENES[2]; sky(c, hx('1C2A30'), hx('0E1418')); lab(c, t, W / 2, 1150, 1.0 + 0.05 * eio(lt / 6)); topshade(c)
    F.label(c, W / 2, 300, 'ЛІКАРІ НЕ РОЗУМІЮТЬ', pop(t, T['doc'] + 0.3), 60)
    F.label(c, W / 2, 420, 'ФАХІВЦІ З КИЄВА І МОСКВИ', pop(t, T['city'] + 0.6), 52, ORANGE)
    if t > T['name']: F.label(c, W / 2, 1520 - 900, '«ЧЕРНІВЕЦЬКА ХІМІЧНА»', pop(t, T['name'] + 1.0), 56, WHITE, RED)

def scene3(c, t):                 # thallium: tests yes / no
    lt = t - SCENES[3]; sky(c, hx('081A18'), hx('020807'))
    element(c, W / 2, 860, pop(t, T['tl'] + 0.8, 0.4) * (1 + 0.04 * math.sin(t * 2)), 0.7 + 0.3 * math.sin(t * 3))
    if t > T['tests']:
        k = int((t - T['tests']) * 2.5)
        for i in range(min(k, 6)):
            ok = i % 2 == 0; xx = 200 + (i % 3) * 340; yy = 1270 + (i // 3) * 120
            F.label(c, xx, yy - 950 + 560 if False else yy, 'ТАК' if ok else 'НІ', 1.0, 56, WHITE, hx('2E7A3A') if ok else RED)
    topshade(c)
    F.label(c, W / 2, 300, 'ГОЛОВНА ВЕРСІЯ', pop(t, T['tl'] + 0.2), 60)
    F.label(c, W / 2, 420, 'ОТРУЙНИЙ МЕТАЛ', pop(t, T['tl'] + 1.8), 56, ORANGE)

def scene4(c, t):                 # no official cause
    lt = t - SCENES[4]; sky(c, hx('201A14'), hx('0E0B08')); M.folder(c, W / 2, 1050, 1.0 + 0.05 * eio(lt / 5), t)
    F.label(c, W / 2, 330, 'ОФІЦІЙНА ПРИЧИНА', pop(t, T['off'] + 0.2), 60)
    F.stamp(c, W / 2, 1000, pop(t, T['off'] + 1.4, 0.3), 'НЕ ВСТАНОВЛЕНО', RED, 66)
    if t > T['where']: F.label(c, W / 2, 560, 'ЗВІДКИ ОТРУТА?', pop(t, T['where'] + 0.2), 62, ORANGE)

def scene5(c, t):                 # today: doctors write mass thallium poisoning; who is guilty?
    lt = t - SCENES[5]; sky(c, hx('1A1612'), hx('0A0806'))
    for i, (col, ttl) in enumerate([('6A2A2A', 'ТАЛОТОКСИКОЗИ'), ('2A4A6A', 'ЧЕРНІВЕЦЬКА ХІМІЧНА ХВОРОБА'), ('3A5A3A', '1988 · 30 РОКІВ ПОТОМУ')]):
        y = 1380 - i * 150; rrect(c, 160 + i * 20, y, 760 - i * 40, 130, 8); fill(c, hx(col)); text_c(c, ttl, W / 2, y + 65, 38 - i * 2, hx('E8DFC6'))
    element(c, W / 2, 900, 0.55, 0.6)
    if t > T['who']:
        c.set_source_rgba(0, 0, 0, 0.55 * clamp((t - T['who']) / 0.4)); c.paint()
        text_c(c, 'ХТО ВИННИЙ?', W / 2, 1000, 120 * min(1, pop(t, T['who'] + 2.0, 0.35)) + 1, ORANGE)
    topshade(c)
    F.label(c, W / 2, 300, 'СЬОГОДНІ ЛІКАРІ ПИШУТЬ', pop(t, T['today'] + 0.2), 56)
    F.label(c, W / 2, 420, 'МАСОВЕ ОТРУЄННЯ ТАЛІЄМ', pop(t, T['today'] + 2.6), 56, ORANGE)

def scene6(c, t):                 # question + subscribe
    sky(c, hx('201A14'), hx('0E0B08')); citymap(c, t, W / 2, 1060, 1.0, 18); c.set_source_rgba(0, 0, 0, 0.65); c.paint()
    F.label(c, W / 2, 500, 'ЧЕРНІВЦІ · 1988', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЗВІДКИ ОТРУТА?', W / 2, 640, 92 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.6), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6]
SCENES = [0, T['kids'], T['doc'], T['tl'], T['off'], T['today'], T['ask'], DUR + 1]
HITS = [T['hair'] + 0.3, T['name'] + 1.0, T['off'] + 1.4, T['who'] + 2.0]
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
