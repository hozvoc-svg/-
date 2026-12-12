"""Reel ua/020 — An-10 "Ukraina" crash near Kharkiv, 18 May 1972; whole fleet grounded. Classic vector style. No harmed people on screen.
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
T = dict(may=t_of('Вісімнадцятого'), km=t_of('До аеропорту'), news=t_of('І саме'), hall=t_of('У залі'), an10=t_of('Літак Ан'),
         nosat=t_of('Але він'), wings=t_of('У повітрі'), died=t_of('Загинули'), kom=t_of('Комісія'), crack=t_of('Тонка'), fat=t_of('Втома'),
         worse=t_of('Найстрашніше'), many=t_of('І на багатьох'), daily=t_of('Тобто'), concl=t_of('Висновок'), aug=t_of('А в серпні'),
         forever=t_of('Назавжди'), tens=t_of('Десятки'), one=t_of('І ще одна'), name=t_of('У цього'), ukr=t_of('Ан-десять називався'),
         ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); GREEN = hx('7CFF6B')
SILVER = hx('B9C0C8'); DARK = hx('0A0C10')

def sky(c, top, bot, h=H):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def clouds(c, t, y, col=(1, 1, 1), a=0.10, sp=40, seed=1, n=7):
    rnd = np.random.RandomState(seed)
    for i in range(n):
        x = (rnd.rand() * (W + 800) - t * sp * (0.6 + rnd.rand())) % (W + 800) - 400; yy = y + rnd.rand() * 500 - 250; r = 160 + rnd.rand() * 200
        g = cairo.RadialGradient(x, yy, 0, x, yy, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()

def topshade(c, h=700, a=0.55):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, h); c.fill()

def an10(c, x, y, s, t, col=SILVER, a=1.0, name=False, lights=True, props=True, stripe=True):
    """side view of a four-engine high-wing turboprop, facing right; ~900 units long"""
    c.save(); c.translate(x, y); S(c, s)
    # tail fin
    c.move_to(-430, -20); c.line_to(-470, -230); c.line_to(-390, -230); c.line_to(-300, -30); c.close_path(); fill(c, col, a)
    c.move_to(-460, -10); c.line_to(-520, 10); c.line_to(-380, 10); c.close_path(); fill(c, tuple(v * 0.8 for v in col), a)
    # fuselage
    c.move_to(-450, -30); c.line_to(330, -45); c.curve_to(420, -45, 470, -10, 470, 10); c.curve_to(470, 35, 420, 45, 330, 45)
    c.line_to(-380, 35); c.curve_to(-420, 30, -450, 10, -450, -30); c.close_path(); fill(c, col, a)
    if stripe:
        c.move_to(-430, 0); c.line_to(440, -2); c.line_to(440, 12); c.line_to(-430, 14); c.close_path(); fill(c, hx('1F4E9A'), a)
    for k in range(16): rrect(c, -300 + k * 38, -25, 18, 22, 6); fill(c, hx('1A2230'), a)
    c.move_to(400, -30); c.curve_to(430, -28, 455, -15, 462, 0); c.line_to(410, -5); c.close_path(); fill(c, hx('1A2230'), a)
    # wing (high, seen edge-on) + engines
    rrect(c, -40, -62, 260, 18, 9); fill(c, tuple(v * 0.85 for v in col), a)
    for ex in (-10, 60, 130, 200):
        rrect(c, ex - 10, -58, 80, 26, 12); fill(c, tuple(v * 0.75 for v in col), a)
        if props:
            for b in range(3):
                ang = t * 40 + b * 2.094
                c.save(); c.translate(ex + 72, -45); c.scale(0.18, 1)
                c.set_source_rgba(0.85, 0.85, 0.9, 0.35 * a); c.arc(0, 0, 70, ang, ang + 0.8); c.line_to(0, 0); c.close_path(); c.fill(); c.restore()
    # landing gear
    c.set_line_width(8); c.set_source_rgba(*hx('2A2E34'), a); c.move_to(60, 40); c.line_to(60, 80); c.stroke(); circle(c, 60, 86, 14, hx('15171A'), a)
    if name: text_c(c, 'УКРАЇНА', 347, -18, 24, hx('C61D1D'), a=a)
    if lights:
        on = (t * 1.2) % 1 < 0.15
        circle(c, -470, -232, 7, (1, 0.2, 0.15), a * (1 if on else 0.3))
    c.restore()

def silhouette(c, x, y, s, col, flowers=False, t=0, kid=False):
    c.save(); c.translate(x, y); S(c, s * (0.7 if kid else 1.0))
    circle(c, 0, -230, 38, col); rrect(c, -55, -190, 110, 190, 40); fill(c, col)
    c.rectangle(-45, -20, 35, 20); fill(c, col); c.rectangle(10, -20, 35, 20); fill(c, col)
    if flowers:
        sw = math.sin(t * 2 + x) * 0.05
        c.save(); c.translate(55, -120); c.rotate(-0.3 + sw)
        c.set_line_width(5); c.set_source_rgb(*hx('2E5A2E'))
        for k in (-14, 0, 14): c.move_to(0, 0); c.line_to(k, -80); c.stroke()
        for k, cc in ((-14, 'C8203A'), (0, 'E8D23A'), (14, 'C8203A')): circle(c, k, -88, 16, hx(cc))
        c.restore()
    c.restore()

def radar(c, x, y, r, t, blip=True, lost=0.0):
    circle(c, x, y, r + 16, hx('1A1E1A')); circle(c, x, y, r, hx('041208'))
    c.set_line_width(2)
    for k in (0.33, 0.66, 1.0): c.set_source_rgba(*GREEN, 0.3); c.arc(x, y, r * k, 0, 2 * math.pi); c.stroke()
    c.move_to(x - r, y); c.line_to(x + r, y); c.move_to(x, y - r); c.line_to(x, y + r); c.stroke()
    ang = t * 2.2
    for k in range(30):
        a2 = ang - k * 0.02; c.set_source_rgba(*GREEN, 0.25 * (1 - k / 30)); c.move_to(x, y); c.arc(x, y, r, a2 - 0.02, a2); c.close_path(); c.fill()
    if blip and lost < 1:
        bx, by = x + r * 0.45, y - r * 0.3; ph = ((ang - math.atan2(by - y, bx - x)) % (2 * math.pi)) / (2 * math.pi)
        circle(c, bx, by, 12, GREEN, (1 - ph) * (1 - lost)); text_c(c, '1491', bx + 60, by - 20, 30, GREEN, a=(1 - lost) * 0.9)
    text_c(c, 'ХАРКІВ', x, y + 40, 26, GREEN, a=0.6); circle(c, x, y, 6, GREEN)

def board(c, x, y, w, rows, t):
    rrect(c, x - w / 2, y, w, 90 * len(rows) + 40, 16); fill(c, hx('101418'))
    for i, (a_, b_, col) in enumerate(rows):
        yy = y + 70 + i * 90
        text_c(c, a_, x - w / 2 + 230, yy, 44, hx('E8E2C8')); text_c(c, b_, x + w / 2 - 210, yy, 40, col)

def wing_plate(c, t, crack=0.0, glow=True):
    sky(c, hx('2A2F36'), hx('15181C'))
    c.save(); c.translate(W / 2, H / 2 + 60); c.rotate(-0.12)
    rrect(c, -700, -420, 1400, 840, 20); fill(c, hx('8E969F'))
    for j in range(-3, 4):
        c.rectangle(-700, j * 120 - 3, 1400, 6); fill(c, hx('6E767F'))
        for i in range(-14, 15): circle(c, i * 48, j * 120, 7, hx('B8C0C8')); circle(c, i * 48 + 2, j * 120 + 2, 7, hx('5E666E'), 0.5)
    if crack > 0:
        pts = [(x * 1.9, y * 2.2) for x, y in [(-300, 0), (-230, 18), (-180, -6), (-120, 22), (-60, 4), (0, 30), (60, 8), (130, 34), (200, 12), (280, 40)]]
        m = crack * (len(pts) - 1)
        for w, a, col in ((40, 0.18, (1, 0.35, 0.1)), (16, 0.45, (1, 0.45, 0.1)), (6, 1.0, (0.1, 0.05, 0.05))):
            if not glow and w > 5: continue
            c.set_line_width(w); c.set_source_rgba(*col, a * (0.85 + 0.15 * math.sin(t * 12))); c.move_to(*pts[0])
            for j in range(1, len(pts)):
                if j <= m: c.line_to(*pts[j])
                else:
                    f = m - (j - 1); c.line_to(pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * f, pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * f); break
            c.stroke()
    c.restore()

def folder(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(0.04)
    rrect(c, -360, -470, 720, 940, 16); fill(c, hx('B89B5E')); rrect(c, -330, -440, 660, 880, 10); fill(c, hx('E8DFC6'))
    text_c(c, 'АКТ', 0, -350, 54, hx('2A2A2A')); text_c(c, 'комісії з розслідування', 0, -290, 30, hx('3A3A3A'))
    for k in range(10):
        c.rectangle(-270, -200 + k * 50, 540 - (k % 3) * 90, 12); fill(c, hx('3A3A3A'), 0.55)
    c.restore()

def grass(c, y, t, col, seed=1, h=60, n=140):
    rnd = np.random.RandomState(seed); c.rectangle(0, y, W, H - y); fill(c, col)
    c.set_line_width(4); c.set_source_rgb(*col)
    for i in range(n):
        x = rnd.rand() * W; hh = h * (0.5 + rnd.rand()); sw = math.sin(t * 1.5 + x * 0.02) * 10
        c.move_to(x, y + 4); c.curve_to(x, y - hh * 0.5, x + sw, y - hh * 0.8, x + sw * 1.5, y - hh); c.stroke()

def rain(c, t, n=150, a=0.2, seed=3):
    rnd = np.random.RandomState(seed); xs = rnd.rand(n) * W; ys = rnd.rand(n) * H; sp = 0.7 + rnd.rand(n) * 0.6
    c.set_line_width(2)
    for i in range(n):
        y = (ys[i] + t * 1500 * sp[i]) % (H + 100) - 50; x = (xs[i] - y * 0.12) % W
        c.set_source_rgba(0.8, 0.85, 0.95, a); c.move_to(x, y); c.line_to(x - 7, y + 46); c.stroke()

def scene0(c, t):                 # 18 May 1972, approach to Kharkiv
    lt = t - SCENES[0]; sky(c, hx('1E2A44'), hx('C9875A')); clouds(c, t, 1200, (1, 0.85, 0.7), 0.12)
    # city lights on the horizon
    rnd = np.random.RandomState(4); c.rectangle(0, 1560, W, H); fill(c, hx('0C0E12'))
    for i in range(40):
        bx = rnd.rand() * W; bh = 40 + rnd.rand() * 140; c.rectangle(bx, 1560 - bh, 40 + rnd.rand() * 40, bh); fill(c, hx('101318'))
        if rnd.rand() < 0.6: circle(c, bx + 15, 1560 - bh + 20, 4, (1, 0.8, 0.4), 0.5 + 0.5 * math.sin(t * 3 + i))
    k = eio(lt / (SCENES[1] - SCENES[0]))
    an10(c, 260 + 520 * k, 1000 + 220 * k + math.sin(t * 1.3) * 10, 1.0, t)
    topshade(c)
    F.label(c, W / 2, 300, '18 ТРАВНЯ 1972', pop(t, T['may'] + 0.2), 70, ORANGE)
    F.label(c, W / 2, 420, 'МОСКВА → ХАРКІВ · 22 КМ', pop(t, T['km'] + 0.2), 54)
    F.stamp(c, W / 2, 620, pop(t, T['news'] + 1.2, 0.3), 'НЕ НАПИСАЛИ', RED, 62)

def scene1(c, t):                 # waiting hall with flowers
    lt = t - SCENES[1]; sky(c, hx('2A3448'), hx('1A1E28'))
    rrect(c, 60, 520, W - 120, 540, 10); fill(c, hx('6E86A8'), 0.35)          # big window
    for i in range(1, 5): c.rectangle(60 + i * (W - 120) / 5 - 4, 520, 8, 540); fill(c, hx('20242C'))
    an10(c, 1300 - lt * 70, 860, 0.5, t, a=0.7, lights=True)
    board(c, W / 2, 1090, 900, [('МОСКВА', 'ОЧІКУЄТЬСЯ' if t < T['an10'] + 2 else 'ПОСАДКА', ORANGE)], t)
    c.rectangle(0, 1420, W, H); fill(c, hx('15181E'))
    for i, (x, kid, fl) in enumerate([(140, False, True), (290, True, False), (420, False, True), (640, False, False), (790, True, True), (930, False, True)]):
        silhouette(c, x, 1560 + (i % 2) * 20, 1.1, hx('07080A'), fl, t, kid)
    topshade(c)
    F.label(c, W / 2, 300, 'ЗАЛ ЧЕКАННЯ · КВІТИ', pop(t, T['hall'] + 0.3), 60)
    F.label(c, W / 2, 420, 'АН-10 · ЗА КІЛЬКА ХВИЛИН', pop(t, T['an10'] + 0.4), 54, ORANGE)

def scene2(c, t):                 # it never landed — radar blip disappears
    lt = t - SCENES[2]; sky(c, hx('08100C'), hx('020604'))
    lost = clamp((t - T['wings'] - 0.4) / 0.8)
    radar(c, W / 2, 1080, 400, t, True, lost)
    if lost > 0: c.set_source_rgba(0.6, 0.05, 0.02, (0.18 + 0.1 * math.sin(t * 9)) * lost); c.paint()
    c.set_source_rgba(0, 0, 0, 0.35 * clamp((t - T['died']) / 1.5)); c.paint(); topshade(c)
    F.label(c, W / 2, 300, 'ВІН НЕ СІВ', pop(t, T['nosat'] + 0.2), 72)
    F.label(c, W / 2, 420, 'ОБИДВА КРИЛА', pop(t, T['wings'] + 0.6), 70, ORANGE)
    n = round(122 * clamp((t - T['died'] - 0.3) / 1.4))
    if t > T['died']: F.label(c, W / 2, 560, f'ЗАГИНУЛИ: {n}', pop(t, T['died'] + 0.2), 64, WHITE, RED)

def scene3(c, t):                 # fatigue crack
    lt = t - SCENES[3]
    if t < T['crack']:
        sky(c, hx('201A14'), hx('0E0B08')); folder(c, W / 2, 1050, 1.0 + 0.06 * eio(lt / 6), t)
        F.label(c, W / 2, 300, 'КОМІСІЯ', pop(t, T['kom'] + 0.2), 66)
        F.label(c, W / 2, 420, 'ПРИЧИНА — ВСЕРЕДИНІ КРИЛА', pop(t, T['kom'] + 2.0), 52, ORANGE)
    else:
        c.save(); z = 1.0 + 0.25 * eio((t - T['crack']) / 6); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        wing_plate(c, t, clamp((t - T['crack']) / 3.0)); c.restore(); topshade(c)
        F.label(c, W / 2, 300, 'ТРІЩИНА МІЖ ЗАКЛЕПКАМИ', pop(t, T['crack'] + 0.4), 52)
        F.label(c, W / 2, 420, 'ВТОМА МЕТАЛУ', pop(t, T['fat'] + 0.1), 76, ORANGE)

def scene4(c, t):                 # other An-10s checked
    lt = t - SCENES[4]; sky(c, hx('14181E'), hx('22282E'))
    c.move_to(0, 700); c.curve_to(W / 3, 520, 2 * W / 3, 520, W, 700); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('1A1E24'))
    for k in range(9): c.move_to(k * W / 8, 560); c.line_to(k * W / 8, 1500); c.set_line_width(4); c.set_source_rgba(0.3, 0.33, 0.38, 0.5); c.stroke()
    c.rectangle(0, 1500, W, H); fill(c, hx('2A2E34'))
    off = -lt * 18
    for i, (x, y, s) in enumerate([(470, 860, 0.55), (740, 1110, 0.62), (560, 1380, 0.72)]):
        an10(c, x + off * (0.5 + i * 0.3), y, s, t, hx('8E969F'), props=False, lights=False)
        if t > T['many'] + 0.3 + i * 0.4:
            xx = x + off * (0.5 + i * 0.3) + 50 * s; yy = y - 55 * s
            c.set_line_width(5); c.set_source_rgba(*RED, 0.95); c.arc(xx, yy, 60 * s * pop(t, T['many'] + 0.3 + i * 0.4), 0, 2 * math.pi); c.stroke()
    bx = W / 2 + 300 * math.sin(t * 0.9); g = cairo.RadialGradient(bx, 1150, 0, bx, 1150, 260)
    g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.28); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0); c.set_source(g); c.paint()
    topshade(c)
    F.label(c, W / 2, 300, 'ПЕРЕВІРИЛИ ІНШІ АН-10', pop(t, T['worse'] + 1.6), 56)
    F.label(c, W / 2, 420, 'СХОЖІ ТРІЩИНИ', pop(t, T['many'] + 0.4), 70, ORANGE)
    F.label(c, W / 2, 540, 'І ВОНИ ЛІТАЛИ ЩОДНЯ', pop(t, T['daily'] + 0.6), 56, WHITE, RED)

def scene5(c, t):                 # conclusions closed
    lt = t - SCENES[5]; sky(c, hx('201A14'), hx('0E0B08'))
    folder(c, W / 2, 1050, 1.05 + 0.05 * eio(lt / 5), t)
    F.stamp(c, W / 2, 1000, pop(t, T['concl'] + 1.0, 0.3), 'ЦІЛКОМ ТАЄМНО', RED, 74)
    F.label(c, W / 2, 360, 'ПАСАЖИРАМ — НІЧОГО', pop(t, T['concl'] + 2.6), 56)

def scene6(c, t):                 # fleet grounded forever
    lt = t - SCENES[6]; sky(c, hx('2A3038'), hx('5E646C')); clouds(c, t, 600, (0.8, 0.82, 0.86), 0.12, 20)
    c.rectangle(0, 1250, W, H); fill(c, hx('3A3E3A'))
    off = -lt * 25
    for i, (x, y, s) in enumerate([(200, 1180, 0.5), (640, 1215, 0.55), (1060, 1250, 0.6), (430, 1400, 0.85)]):
        an10(c, x + off, y, s, t, hx('7E868F'), props=False, lights=False)
    grass(c, 1470, t, hx('23301E'), 2, 90)
    if t > T['tens']:
        g = clamp((t - T['tens']) / 4); grass(c, 1470 - 120 * g, t, hx('2C3A24'), 5, 110 * (0.5 + g), 80)
    rain(c, t, 110, 0.14); topshade(c)
    F.label(c, W / 2, 300, 'СЕРПЕНЬ 1972', pop(t, T['aug'] + 0.2), 66)
    F.label(c, W / 2, 420, 'ВСІ АН-10 — НАЗАВЖДИ', pop(t, T['forever'] + 0.1), 60, WHITE, RED)

def scene7(c, t):                 # the plane had a name
    lt = t - SCENES[7]; sky(c, hx('1E2A44'), hx('C9875A')); clouds(c, t, 1100, (1, 0.85, 0.7), 0.12)
    s = 1.0 + 0.9 * eio((t - T['ukr']) / 2.5) if t > T['ukr'] else 1.0
    an10(c, W / 2 - 60 * s + math.sin(t) * 6, 1150 + math.sin(t * 1.3) * 8, s, t, name=t > T['ukr'] + 0.6)
    rain(c, t, 90, 0.1, 9); topshade(c)
    F.label(c, W / 2, 300, 'У ЛІТАКА БУЛО ІМ\'Я', pop(t, T['name'] + 0.3), 60)
    p = pop(t, T['ukr'] + 0.8, 0.4)
    if p > 0:
        c.save(); c.translate(W / 2, 470); S(c, p); text_c(c, '«УКРАЇНА»', 0, 0, 120, ORANGE); c.restore()

def scene8(c, t):                 # question + subscribe
    sky(c, hx('2A3038'), hx('5E646C')); c.rectangle(0, 1250, W, H); fill(c, hx('3A3E3A'))
    an10(c, 540, 1380, 0.8, t, hx('7E868F'), props=False, lights=False, name=True); grass(c, 1470, t, hx('23301E'), 2, 120)
    c.set_source_rgba(0, 0, 0, 0.6); c.paint(); rain(c, t, 100, 0.12, 11)
    F.label(c, W / 2, 500, 'АН-10 «УКРАЇНА»', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧОМУ МОВЧАЛИ?', W / 2, 640, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.5), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['hall'], T['nosat'], T['kom'], T['worse'], T['concl'], T['aug'], T['one'], T['ask'], DUR + 1]
HITS = [T['news'] + 1.2, T['wings'] + 0.6, T['concl'] + 1.0, T['forever'] + 0.1]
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
