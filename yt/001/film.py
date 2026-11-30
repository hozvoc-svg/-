"""Long video yt/001 — Operation «Fakel» (1972), full story. HORIZONTAL 1920x1080, documentary illustration in code.
Usage: python3 film.py render I N   -> part_I.mp4 (chunk I of N)    |  PREVIEW_DIR=d python3 film.py 1.0 5.2 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
import engine
engine.W, engine.H = 1920, 1080
from engine import *
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '..', 'ua', '001', 'film.py'))
D = _load('film002', os.path.join(HERE, '..', '..', 'ua', '002', 'film.py'))
os.chdir(HERE)
t_raw, DUR = load_timing('align.json')
_text = None
def t_of(p):
    global _text
    if _text is None:
        a = json.load(open('align.json')); _text = ''.join(a['characters'])
    assert p in _text, p
    return t_raw(p)

WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; FIRE = F.FIRE; FIRE2 = F.FIRE2; EMBER = F.EMBER
S = F.S; GY = 760
SAND = [hx('C9A56B'), hx('B08A52'), hx('94713F'), hx('7A5C33'), hx('5E4627')]
GAS = hx('8C8478')

# ---------------- backgrounds ----------------
def sky_l(c, t, top=F.NIGHT_T, bot=F.NIGHT_B, stars=True, glow=0.0, gx=960):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()
    if stars:
        random.seed(3)
        for k in range(110):
            circle(c, random.uniform(0, W), random.uniform(0, GY - 60), random.uniform(1, 2.6), WHITE, (0.2 + 0.35 * abs(math.sin(t * 1.3 + k))) * (1 - glow * 0.7))
    if glow > 0:
        rg = cairo.RadialGradient(gx, GY, 0, gx, GY, 900); rg.add_color_stop_rgba(0, *EMBER, 0.5 * glow); rg.add_color_stop_rgba(1, *EMBER, 0)
        c.set_source(rg); c.paint()

def day_sky(c, warm=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *[lerp(a, b, warm) for a, b in zip(hx('6F8796'), hx('C77A3A'))])
    g.add_color_stop_rgb(1, *[lerp(a, b, warm) for a, b in zip(hx('D8D0B8'), hx('F2C27A'))]); c.set_source(g); c.paint()

def ground(c, y=GY, col=F.STEPPE, amp=14):
    c.move_to(0, y)
    for k in range(0, W + 60, 60): c.line_to(k, y - amp * math.sin(k * 0.004) - amp * 0.5 * math.sin(k * 0.017))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, col)

def wheat(c, t, y=GY, col=hx('B8963E')):
    ground(c, y, hx('8A7232'))
    random.seed(8)
    for k in range(260):
        x = random.uniform(0, W); yy = random.uniform(y, H); h = 30 + (yy - y) * 0.12
        sw = math.sin(t * 1.6 + x * 0.01) * 6
        line(c, x, yy, x + sw, yy - h, 3, col, 0.8)

def dark(c, col=hx('0A0908')): c.set_source_rgb(*col); c.paint()

def title(c, txt, s, y=120, col=WHITE, size=56):
    F.label(c, W / 2, y, txt, s, size, col)

# ---------------- world pieces ----------------
def fire_rig(c, t, x=960, h=520, wdt=230, a=1.0, rig=True):
    F.smoke(c, x, GY - 120, t, n=8, spread=1.3, a=0.45 * a)
    F.flame(c, x, GY + 4, h + 30 * math.sin(t * 2), wdt, t, a=a)
    if rig: F.derrick(c, x, GY + 8, 240)

def night_fire(c, t, lt, label=None, x=960, h=520, rig=True, zoom_out=False):
    sky_l(c, t, glow=0.8, gx=x); ground(c)
    fire_rig(c, t, x, h, rig=rig)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def derricks(c, t, n=6, day=True, drill=True):
    for k in range(n):
        x = 160 + k * (W - 320) / max(1, n - 1); hh = 180 + (k % 3) * 40
        F.derrick(c, x, GY + 6, hh, hx('2A2A2E') if day else hx('0A0A0E'))
        if drill: line(c, x, GY - hh + 20, x, GY + 6, 4, hx('5A5A60'), 0.8)

def figure(c, x, y, s, t, col=hx('0B0B0E')):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -40, -230, 80, 150, 30); fill(c, col); rrect(c, -36, -90, 30, 100, 12); fill(c, col); rrect(c, 6, -90, 30, 100, 12); fill(c, col)
    circle(c, 0, -270, 36, col); c.restore()

def house_row(c, t, n=7, lit=True, y=GY + 10):
    for k in range(n): F.house(c, 180 + k * 260, y + (k % 2) * 6, 170, lit and k % 3 != 1, t)

def truck(c, x, y, s=1.0, col=hx('2F3A2A')):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -160, -110, 220, 90, 8); fill(c, col); rrect(c, 60, -90, 90, 70, 10); fill(c, hx('3A4632'))
    for xx in (-110, 10, 105): circle(c, xx, -10, 26, hx('111111'))
    c.restore()

def gauge(c, x, y, r, frac, txt):
    circle(c, x, y, r + 14, hx('2A2A2E')); circle(c, x, y, r, PAPER)
    for k in range(11):
        a = math.pi * 0.75 + k / 10 * math.pi * 1.5
        line(c, x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, 5, INK)
    a = math.pi * 0.75 + clamp(frac) * math.pi * 1.5
    line(c, x, y, x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78, 9, RED); circle(c, x, y, 16, INK)
    text_c(c, txt, x, y + r * 0.45, r * 0.22, INK)

def paper(c, t, lt, lines, stamp_txt=None, stamp_t=1.6, head='СЕКРЕТНО', col=RED):
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, H / 2); c.rotate(-0.02)
    rrect(c, -520, -440, 1040, 880, 6); fill(c, PAPER)
    F.font(c, 30); c.set_source_rgb(*RED); e = c.text_extents(head); c.move_to(420 - e.width, -380); c.show_text(head)
    c.restore()
    for k, s in enumerate(lines):
        F.typewriter(c, s, 480, 330 + k * 80, 44, INK, t, t - lt + 0.2 + k * 0.7, cps=24, align='left')
    if stamp_txt: F.stamp(c, W / 2 + 150, 820, pop(t, t - lt + stamp_t, 0.22), stamp_txt, col, 74, -0.1)

def chapter(c, t, lt, n, name):
    dark(c, hx('0B0A09'))
    a = clamp(lt / 0.6)
    text_c(c, f'РОЗДІЛ {n}', W / 2, 430, 54, RED); c.set_source_rgba(0, 0, 0, 1 - a)
    line(c, W / 2 - 300 * a, 490, W / 2 + 300 * a, 490, 4, FIRE)
    F.typewriter(c, name, W / 2, 600, 76, WHITE, t, t - lt + 0.4, cps=22)

def date_card(c, t, lt, a, b):
    dark(c)
    F.typewriter(c, a, W / 2, 500, 120, WHITE, t, t - lt + 0.1, cps=14)
    F.typewriter(c, b, W / 2, 640, 64, FIRE2, t, t - lt + 1.1, cps=18)

UA = [(22.1, 48.4), (22.9, 49.0), (22.6, 49.6), (23.9, 50.4), (24.1, 50.9), (23.6, 51.5), (25.3, 51.9), (27.2, 51.6), (28.6, 51.4), (30.2, 51.5),
      (30.6, 51.3), (31.8, 52.1), (33.2, 52.3), (34.4, 51.8), (34.2, 51.2), (35.3, 51.0), (35.6, 50.4), (37.4, 50.4), (38.2, 50.0), (40.0, 49.6),
      (40.2, 48.9), (39.7, 48.0), (38.8, 47.8), (38.2, 47.1), (37.4, 46.9), (35.9, 46.6), (35.0, 46.1), (35.5, 45.4), (36.6, 45.4), (35.3, 44.6),
      (33.6, 44.4), (32.5, 45.4), (33.5, 45.9), (31.7, 46.3), (30.8, 46.5), (30.0, 45.8), (29.6, 45.3), (28.2, 45.5), (28.9, 46.5), (30.1, 46.4),
      (29.6, 47.0), (29.1, 47.9), (27.5, 48.5), (26.6, 48.3), (24.9, 47.7), (23.1, 48.0)]
def proj(lon, lat, k=75, ox=300, oy=70): return ox + (lon - 22) * k, oy + (52.6 - lat) * k * 1.45
def map_ua(c, t, lt, pins, k=75, ox=300, oy=70):
    dark(c, hx('0E1116'))
    for gx in range(0, W, 80): line(c, gx, 0, gx, H, 1, hx('1A2028'))
    for gy in range(0, H, 80): line(c, 0, gy, W, gy, 1, hx('1A2028'))
    c.move_to(*proj(*UA[0], k, ox, oy))
    for p in UA[1:]: c.line_to(*proj(*p, k, ox, oy))
    c.close_path(); c.set_source_rgb(*hx('2A3340')); c.fill_preserve(); c.set_line_width(4); c.set_source_rgb(*hx('8FA0B4')); c.stroke()
    for i, (lon, lat, txt) in enumerate(pins):
        x, y = proj(lon, lat, k, ox, oy); s = pop(t, t - lt + 0.4 + i * 0.8, 0.35)
        r = 30 + 40 * ((t * 0.8) % 1); circle(c, x, y, r, RED, 0.5 * (1 - (t * 0.8) % 1) * min(1, s))
        F.pin(c, x, y, s, txt)

def map_far(c, t, lt, txt, year):
    dark(c, hx('0E1116'))
    for gx in range(0, W, 80): line(c, gx, 0, gx, H, 1, hx('1A2028'))
    c.move_to(*proj(*UA[0], 30, 140, 420))
    for p in UA[1:]: c.line_to(*proj(*p, 30, 140, 420))
    c.close_path(); fill(c, hx('2A3340'))
    text_c(c, 'УКРАЇНА', 400, 640, 34, hx('8FA0B4'))
    f = eo((lt - 0.3) / 1.6); x0, y0, x1, y1 = 560, 560, 1500, 700
    c.set_dash([22, 14]); line(c, x0, y0, lerp(x0, x1, f), lerp(y0, y1, f) - math.sin(f * math.pi) * 200, 6, FIRE2); c.set_dash([])
    if f > 0.95: F.pin(c, x1, y1, pop(t, t - lt + 1.9, 0.3), txt)
    F.typewriter(c, year, W / 2, 880, 64, FIRE2, t, t - lt + 0.5, cps=10)

def cutaway(c, t, lt, drill=1.0, charge=0.0, boom=0.0, sand=False, crack=0.0, trace=0.0, fire=True, fire_a=1.0):
    gy = 300
    if sand: day_sky(c, 0.6)
    else: sky_l(c, t, glow=0.3, gx=1450)
    cols = SAND if sand else F.EARTH
    for k, col in enumerate(cols):
        y0 = gy + k * 120; c.move_to(0, y0)
        for x in range(0, W + 60, 60): c.line_to(x, y0 + 14 * math.sin(x * 0.006 + k))
        c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, col)
    salt_y = gy + 4 * 120 - 30
    if not sand:
        rrect(c, 0, salt_y, W, 120, 0); fill(c, hx('B9B2A6'), 0.25)
        F.label(c, 300, salt_y + 60, "КАМ'ЯНА СІЛЬ", 1, 34, hx('E8E2D6'))
    wx = 1450
    c.set_dash([18, 10]); line(c, wx, gy, wx, H, 8, hx('0A0A0A'), 0.9); c.set_dash([])
    if fire: F.flame(c, wx, gy + 4, 220, 100, t, seed=3, a=fire_a)
    x0, y0, x1, y1 = 900, gy, 1380, salt_y + 60
    F.derrick(c, x0, gy + 4, 140)
    f = clamp(drill)
    c.set_dash([24, 12]); line(c, x0, y0, lerp(x0, x1, f), lerp(y0, y1, f), 10, FIRE2, 0.9); c.set_dash([])
    if 0 < f < 1 or lt < 4:
        m = int(2483 * f); F.label(c, lerp(x0, x1, f) - 220, lerp(y0, y1, f), f'{m:,} м'.replace(',', ' '), 1, 50, FIRE2)
    if charge > 0:
        rg = cairo.RadialGradient(x1, y1, 0, x1, y1, 200); rg.add_color_stop_rgba(0, *FIRE, 0.5 * charge); rg.add_color_stop_rgba(1, *FIRE, 0)
        c.set_source(rg); c.arc(x1, y1, 200, 0, 2 * math.pi); c.fill(); F.trefoil(c, x1, y1, 44 * charge, 1.0)
    if boom > 0:
        r = 40 + boom * 900
        c.set_line_width(36 * (1 - boom) + 4); c.set_source_rgba(*FIRE2, 1 - boom); c.arc(x1, y1, r, 0, 2 * math.pi); c.stroke()
        circle(c, x1, y1, 160 * (1 - boom * 0.7), WHITE, (1 - boom) * 0.9)
    if crack > 0:
        random.seed(21)
        for k in range(14):
            a = random.uniform(-math.pi, 0); L = random.uniform(120, 380) * crack
            line(c, x1, y1, x1 + math.cos(a) * L, y1 + math.sin(a) * L, 5, hx('0A0A0A'))
        for k in range(10):
            ph = (t * 0.5 + k / 10) % 1; circle(c, lerp(x1, wx, 0.6) + math.sin(k) * 30, lerp(y1, gy, ph), 14 + 20 * ph, GAS, 0.6 * (1 - ph) * crack)
    if trace > 0:
        rg = cairo.RadialGradient(x1, y1, 0, x1, y1, 160); rg.add_color_stop_rgba(0, 0.5, 1.0, 0.4, 0.45 * trace * (0.7 + 0.3 * math.sin(t * 3)))
        rg.add_color_stop_rgba(1, 0.5, 1.0, 0.4, 0); c.set_source(rg); c.arc(x1, y1, 160, 0, 2 * math.pi); c.fill()

def desert(c, t, lt, fire_k=1.0, label=None, counter=None):
    day_sky(c, 0.5)
    ground(c, GY, SAND[1], 24)
    for k in range(5): c.move_to(k * 450 - 100, GY + 60); c.curve_to(k * 450 + 100, GY - 20, k * 450 + 200, GY - 20, k * 450 + 400, GY + 60); fill(c, SAND[0], 0.6)
    if fire_k > 0.02:
        F.smoke(c, 960, GY - 150, t, n=8, spread=1.2, a=0.4 * fire_k)
        F.flame(c, 960, GY + 4, 520 * fire_k, 240 * fire_k, t)
    F.derrick(c, 960, GY + 8, 220, hx('2A2016'))
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3), col=INK if False else WHITE)
    if counter:
        n0, n1, sub = counter; v = int(lerp(n0, n1, eo(lt / 3.5)))
        rrect(c, W / 2 - 300, 40, 600, 170, 20); fill(c, (0, 0, 0), 0.7)
        text_c(c, f'{v}', W / 2, 110, 96, FIRE2); text_c(c, sub, W / 2, 185, 34, WHITE)

def big_number(c, t, lt, val, sub, col=FIRE2, sym=False):
    dark(c, hx('0C0B0A'))
    s = pop(t, t - lt + 0.2, 0.35)
    if sym: F.trefoil(c, W / 2, 330, 120 * min(1, s), 0.9)
    c.save(); c.translate(W / 2, 600); S(c, s); text_c(c, val, 0, 0, 210, col); c.restore()
    F.typewriter(c, sub, W / 2, 800, 52, WHITE, t, t - lt + 0.8, cps=20)

def explosion(c, t, lt, cloud=False, label=None):
    day_sky(c, 0.15); ground(c, GY, hx('5E6B3A'))
    k = eo(lt / 1.2)
    if not cloud:
        h = 700 * k
        for w_, col, a in ((260, GAS, 0.9), (170, hx('6E6458'), 0.9), (90, hx('B8A890'), 0.8)):
            c.move_to(960 - w_ * 0.3, GY); c.curve_to(960 - w_ * 0.6, GY - h * 0.5, 960 - w_, GY - h, 960, GY - h - 40)
            c.curve_to(960 + w_, GY - h, 960 + w_ * 0.6, GY - h * 0.5, 960 + w_ * 0.3, GY); fill(c, col, a)
        F.rocks(c, 960, GY - 60, t - lt + 0.1, t, 34)
        F.flame(c, 960, GY + 4, 300 * k, 160, t, a=0.8)
    else:
        sh = 120 + 520 * k
        rrect(c, 960 - 70, GY - sh, 140, sh, 40); fill(c, GAS, 0.95)
        random.seed(4)
        for j in range(26):
            a = random.uniform(0, 2 * math.pi); rr = random.uniform(40, 260) * k
            circle(c, 960 + math.cos(a) * rr * 1.6, GY - sh + math.sin(a) * rr * 0.6, 90 * k + 20, random.choice([GAS, hx('6E6458'), hx('A89A84')]), 0.95)
    if label: title(c, label, pop(t, t - lt + 0.6, 0.3))

def bars(c, t, lt):
    dark(c, hx('0C0B0A'))
    k = eo((lt - 0.3) / 1.5)
    for i, (v, txt, col) in enumerate(((3.8, '«ФАКЕЛ» · 3,8 КТ', FIRE), (15, 'ХІРОСІМА · ~15 КТ', RED))):
        y = 380 + i * 260; w = 1300 * v / 15 * k
        rrect(c, 300, y, max(10, w), 140, 12); fill(c, col)
        F.font(c, 46); c.set_source_rgb(*WHITE); c.move_to(300, y - 30); c.show_text(txt)
    title(c, 'У ЧОТИРИ РАЗИ СЛАБШЕ', pop(t, t - lt + 1.8, 0.3), 160, FIRE2)

def village(c, t, lt, evac=False, ring=False, label=None, day=True):
    if day: day_sky(c, 0.2); ground(c, GY, hx('4F5B32'))
    else: sky_l(c, t, glow=0.5, gx=1700); ground(c)
    house_row(c, t, lit=not day)
    if evac:
        for k in range(3): truck(c, lerp(300 + k * 380, -500 + k * 380, eio((lt - 0.4 - k * 0.3) / 4)), GY + 220, 1.1)
    if ring:
        r = 900 * eo((lt - 0.5) / 1.5)
        c.set_dash([30, 18]); c.set_line_width(8); c.set_source_rgba(*RED, 0.9); c.arc(1500, GY + 100, r, 0, 2 * math.pi); c.stroke(); c.set_dash([])
        F.label(c, 1500, 180, '8 КМ', pop(t, t - lt + 1.6, 0.3), 70, FIRE2)
    if not day: fire_rig(c, t, 1720, 160, 70, rig=False)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def bunker(c, t, lt):
    dark(c, hx('12100D'))
    rg = cairo.RadialGradient(960, 240, 0, 960, 240, 700); rg.add_color_stop_rgba(0, *FIRE2, 0.35); rg.add_color_stop_rgba(1, *FIRE2, 0); c.set_source(rg); c.paint()
    line(c, 960, 0, 960, 200, 4, hx('333333')); c.move_to(880, 260); c.line_to(1040, 260); c.line_to(990, 200); c.line_to(930, 200); c.close_path(); fill(c, hx('2A2A2A'))
    rrect(c, 380, 700, 1160, 40, 6); fill(c, hx('3A2C20'))
    for k, x in enumerate((560, 960, 1360)): figure(c, x, 700, 1.6, t)
    for k in range(5): c.save(); c.translate(560 + k * 200, 690); c.rotate(0.05 * k - 0.1); rrect(c, -70, -20, 140, 20, 2); fill(c, PAPER); c.restore()
    title(c, 'РОЗРАХУНКИ ПЕРЕВІРЕНО', pop(t, t - lt + 1.0, 0.3))

def clock(c, t, lt):
    dark(c)
    s = 9 * 3600 + 59 * 60 + 52 + min(8, lt * 2.2)
    hh, mm, ss = int(s // 3600), int(s % 3600 // 60), int(s % 60)
    rrect(c, W / 2 - 420, 400, 840, 260, 26); fill(c, hx('161212'))
    text_c(c, f'{hh:02d}:{mm:02d}:{ss:02d}', W / 2, 530, 170, RED if ss < 59 and mm == 59 else FIRE2)
    F.typewriter(c, '9 ЛИПНЯ 1972', W / 2, 800, 56, WHITE, t, t - lt + 0.2, cps=16)

def dots(c, t, lt, n=124, label='ПОНАД 120 ВИБУХІВ'):
    dark(c, hx('0E1116'))
    random.seed(7); k = int(n * eo(lt / 3))
    for i in range(n):
        x = random.uniform(150, W - 150); y = random.uniform(180, H - 200)
        if i < k: circle(c, x, y, 9, FIRE, 0.6 + 0.4 * math.sin(t * 4 + i)); circle(c, x, y, 22, FIRE, 0.15)
    title(c, label, pop(t, t - lt + 0.8, 0.3), 110, FIRE2, 60)

def lake(c, t, lt):
    day_sky(c, 0.1); ground(c, GY - 140, hx('7D7A5A'))
    c.save(); c.translate(960, GY + 80); c.scale(1, 0.32)
    circle(c, 0, 0, 720, hx('5D5440')); circle(c, 0, 0, 560, hx('2E5A66')); circle(c, -80, -60, 200, hx('4A8090'), 0.4); c.restore()
    title(c, 'ЧАГАН · «АТОМНЕ ОЗЕРО» · 1965', pop(t, t - lt + 0.3, 0.3))

def craters(c, t, lt):
    day_sky(c, 0.0); ground(c, GY - 120, hx('4A5A3E'))
    for k in range(3):
        s = pop(t, t - lt + 0.5 + k * 0.5, 0.3)
        c.save(); c.translate(500 + k * 460, GY + 120); c.scale(1, 0.35); S(c, min(1, s))
        circle(c, 0, 0, 260, hx('3A3226')); circle(c, 0, 0, 180, hx('2E4A54')); c.restore()
    title(c, '«ТАЙГА» · 3 ЗАРЯДИ · 1971', pop(t, t - lt + 0.3, 0.3))

def atom_all(c, t, lt):
    dark(c, hx('0C0B0A'))
    F.trefoil(c, W / 2, 470, 200 * min(1, pop(t, t - lt + 0.1, 0.4)), 0.95)
    for i, w in enumerate(('КАНАЛИ', 'ОЗЕРА', 'ПОЖЕЖІ')):
        F.label(c, 420 + i * 540, 820, w, pop(t, t - lt + 0.8 + i * 0.5, 0.3), 58)
    title(c, 'АТОМ МОЖЕ ВСЕ?', pop(t, t - lt + 2.4, 0.3), 140, FIRE2, 70)

def comment_card(c, t, lt):
    dark(c, hx('0F0F10'))
    s = pop(t, t - lt + 0.2, 0.35)
    c.save(); c.translate(W / 2, 520); S(c, s)
    rrect(c, -640, -150, 1280, 300, 30); fill(c, hx('212124'))
    circle(c, -540, -40, 50, hx('5B6B8C'))
    F.font(c, 34); c.set_source_rgb(0.7, 0.7, 0.7); c.move_to(-460, -70); c.show_text('Глядач · коментар')
    F.font(c, 52); c.set_source_rgb(1, 1, 1); c.move_to(-460, 10); c.show_text('А як в ітогі затушили вогонь?')
    c.restore()

def months(c, t, lt):
    sky_l(c, t, glow=0.6, gx=1300); ground(c)
    k = clamp(lt / 5)
    fire_rig(c, t, 1300, 420 * (1 - 0.85 * k), 200 * (1 - 0.6 * k))
    for i in range(5): figure(c, 300 + i * 120, GY + 40, 1.0, t)
    m = ['ЛИПЕНЬ', 'СЕРПЕНЬ', 'ВЕРЕСЕНЬ', 'ЖОВТЕНЬ', '...'][min(4, int(lt / 1.2))]
    rrect(c, 120, 110, 460, 150, 16); fill(c, PAPER); text_c(c, m, 350, 190, 62, INK)

def workers(c, t, lt, label=None):
    sky_l(c, t, glow=0.75, gx=1200); ground(c)
    fire_rig(c, t, 1200, 480)
    for i in range(4): figure(c, 260 + i * 150, GY + 60, 1.1, t)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def memorial(c, t, lt):
    dark(c, hx('0A0908'))
    for i, x in enumerate((760, 1160)):
        rrect(c, x - 90, 460, 180, 260, 10); fill(c, hx('2A2622'))
        F.flame(c, x, 780, 70, 26, t, seed=i); rrect(c, x - 14, 780, 28, 60, 4); fill(c, PAPER)
    title(c, 'ЗАГИНУЛИ ДВОЄ БУРОВИКІВ', pop(t, t - lt + 0.4, 0.3), 220)
    F.typewriter(c, 'за деякими даними', W / 2, 330, 38, hx('AAAAAA'), t, t - lt + 0.9, cps=20)

def pipes(c, t, lt):
    day_sky(c, 0.1); ground(c, GY, hx('4F5B32'))
    for k in range(4): rrect(c, 1100 + k * 180, GY - 140 - k * 70, 120, 140 + k * 70, 4); fill(c, hx('3D4048'))
    rrect(c, 0, GY + 60, W, 40, 20); fill(c, hx('7C7F86')); line(c, 0, GY + 70, W, GY + 70, 6, hx('A8ABB2'))
    ph = (t * 0.4) % 1
    for k in range(6): circle(c, ((k / 6 + ph) % 1) * W, GY + 80, 10, FIRE2)
    derricks(c, t, 3)
    title(c, 'ПЛАН · ПРЕМІЇ · ЗВІТИ', pop(t, t - lt + 0.8, 0.3))

def shake_rig(c, t, lt):
    day_sky(c, 0.2); ground(c, GY, hx('4F5B32'))
    sh = 10 * math.sin(t * 50) * clamp(lt / 1.5)
    c.save(); c.translate(sh, 0); F.derrick(c, 960, GY + 8, 360, hx('1A1A1E')); c.restore()
    for k in range(int(clamp(lt / 3) * 12)):
        ph = (t * 0.7 + k / 12) % 1; circle(c, 960 + math.sin(k * 3) * 80 * ph, GY - 360 * ph, 30 + 120 * ph, GAS, 0.5 * (1 - ph))
    F.stamp(c, W / 2, 200, pop(t, t - lt + 1.4, 0.22), 'АВАРІЯ', RED, 80, -0.06, True)

def rumors(c, t, lt):
    sky_l(c, t); ground(c)
    random.seed(6)
    for k in range(9):
        x = 200 + k * 190; y = GY + 120 + (k % 3) * 50
        c.save(); c.translate(x, y); c.scale(1, 0.7); circle(c, 0, 0, 52, hx('4A4A55')); c.restore(); circle(c, x + 55, y - 20, 22, hx('4A4A55'))
    title(c, 'ЧУТКИ', pop(t, t - lt + 0.6, 0.3), 160, FIRE2, 70)

def mine(c, t, lt, charge=0.0, water=0.0, label=None):
    dark(c, hx('120F0C'))
    ground(c, 220, F.EARTH[0], 6)
    for k, col in enumerate(F.EARTH[1:]): rrect(c, 0, 360 + k * 180, W, 180, 0); fill(c, col)
    rrect(c, 900, 220, 120, 820, 0); fill(c, hx('0A0908'))
    for k in range(4): rrect(c, 1020, 420 + k * 160, 640, 70, 0); fill(c, hx('0A0908'))
    F.derrick(c, 960, 228, 160, hx('2A2A2E'))
    for k in range(4):
        for j in range(2): circle(c, 1200 + j * 200 + math.sin(t + k) * 20, 455 + k * 160, 10, FIRE2, 0.9)
    if water > 0:
        wy = 1040 - 700 * water
        rrect(c, 900, wy, 120, 1040 - wy, 0); fill(c, hx('2E5A66'), 0.9)
        for k in range(4):
            if 455 + k * 160 > wy: rrect(c, 1020, 420 + k * 160, 640, 70, 0); fill(c, hx('2E5A66'), 0.9)
    if charge > 0:
        line(c, 1020, 900, 600, 900, 8, FIRE2); F.trefoil(c, 600, 900, 40 * charge, 1.0)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def calm(c, t, lt, trace=0.0, night=False):
    if night: sky_l(c, t); ground(c)
    else: day_sky(c, 0.0); wheat(c, t, GY, hx('9AA05A'))
    if trace > 0:
        rg = cairo.RadialGradient(960, 1100, 0, 960, 1100, 500); rg.add_color_stop_rgba(0, 0.5, 1.0, 0.4, 0.25 * trace); rg.add_color_stop_rgba(1, 0.5, 1.0, 0.4, 0)
        c.set_source(rg); c.paint()

def outro(c, t, lt, sub=False):
    sky_l(c, t, glow=0.6); ground(c); fire_rig(c, t, 960, 360)
    c.set_source_rgba(0, 0, 0, 0.55); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 420, 130 * min(1, pop(t, t - lt + 0.2, 0.35)) + 1, FIRE2)
    F.label(c, W / 2, 600, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, t - lt + 1.0), 60)
    if sub: F.stamp(c, W / 2, 820, pop(t, t - lt + 1.2, 0.22), 'ПІДПИСУЙТЕСЯ · ЗАСЕКРЕЧЕНО', RED, 60, -0.04, True)

def main_title(c, t, lt):
    sky_l(c, t, glow=0.9); ground(c); fire_rig(c, t, 960, 600, 260)
    c.set_source_rgba(0, 0, 0, 0.35); c.paint()
    text_c(c, 'ОПЕРАЦІЯ', W / 2, 330, 70, WHITE)
    s = pop(t, t - lt + 0.5, 0.4); c.save(); c.translate(W / 2, 470); S(c, s); text_c(c, '«ФАКЕЛ»', 0, 0, 190, FIRE2); c.restore()

def telegram(c, t, lt):
    paper(c, t, lt, ['МОСКВА. ТЕРМІНОВО.', 'ФОНТАН НЕ ЗУПИНЕНО.', 'ПІДГОТУВАТИ СПЕЦЗАРЯД.'], 'РІШЕННЯ', 2.6)

def derricks_scene(c, t, lt, label=None, depth=False):
    day_sky(c, 0.15); ground(c, GY, hx('4F5B32')); derricks(c, t, 6)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))
    if depth:
        v = int(2000 * eo(lt / 2.5)); F.label(c, W / 2, 160, f'> {v:,} М'.replace(',', ' '), 1, 70, FIRE2)

def gauge_scene(c, t, lt):
    dark(c, hx('0C0B0A')); gauge(c, W / 2, 500, 300, eo((lt - 0.3) / 2.0) * 0.92, 'АТМ')
    v = int(400 * eo((lt - 0.3) / 2.0)); text_c(c, f'{v}', W / 2, 640, 120, RED)
    F.typewriter(c, 'ДО 400 АТМОСФЕР', W / 2, 880, 56, WHITE, t, t - lt + 1.2, cps=18)

def ignite(c, t, lt):
    k = eo(lt / 1.5); sky_l(c, t, glow=0.8 * k); ground(c); fire_rig(c, t, 960, 560 * k + 10, 240 * k + 10)

def glow_village(c, t, lt): village(c, t, lt, day=False, label='ЗАГРАВА НАД СТЕПОМ')

def wait_people(c, t, lt):
    day_sky(c, 0.8); wheat(c, t)
    for i in range(7): figure(c, 300 + i * 200, GY + 100, 0.9, t, hx('2A1E14'))
    title(c, 'ВИВЕЗЕНІ З ДОМІВОК', pop(t, t - lt + 0.5, 0.3))

def geiger_scene(c, t, lt):
    dark(c, hx('0C0B0A')); D.geiger(c, W / 2, 480, pop(t, t - lt + 0.2, 0.35) * 1.4, 0.15 + 0.1 * math.sin(t * 3))
    title(c, 'НА ПОВЕРХНІ «В МЕЖАХ ФОНУ»', pop(t, t - lt + 1.2, 0.3), 850, WHITE)

def desert_cut(c, t, lt): cutaway(c, t, lt, drill=eo((lt - 0.3) / 2.2), charge=clamp((lt - 2.5) / 0.6), sand=True)
def desert_out(c, t, lt): desert(c, t, lt, fire_k=1 - eo((lt - 1.5) / 1.2), label='~20 СЕКУНД — І ВОГОНЬ ЗГАС')
def boom_cut(c, t, lt): cutaway(c, t, lt, drill=1.0, charge=1.0 if lt < 0.4 else 0, boom=clamp((lt - 0.4) / 1.2) if lt > 0.4 else 0)
def crack_cut(c, t, lt): cutaway(c, t, lt, drill=1.0, crack=clamp(lt / 2), fire_a=1.0)
def trace_cut(c, t, lt): cutaway(c, t, lt, drill=1.0, trace=1.0, fire=False)
def fail(c, t, lt):
    night_fire(c, t, lt, h=640); F.stamp(c, W / 2, 200, pop(t, t - lt + 0.6, 0.22), 'ПРОВАЛ', RED, 110, -0.08, True)
def shrink(c, t, lt): workers(c, t, lt, label='ЗВИЧАЙНИМИ МЕТОДАМИ') if lt < 2 else months(c, t, lt)
def flood(c, t, lt): mine(c, t, lt, water=eo(lt / 4) * 0.8, label='2018 · ШАХТУ ЗАТОПЛЮЮТЬ')
def flood_tre(c, t, lt):
    mine(c, t, lt, water=0.8); F.trefoil(c, 600, 900, 60, 0.9 * (0.6 + 0.4 * math.sin(t * 4)))
    title(c, 'РАДІОАКТИВНІ РЕЧОВИНИ → ПІДЗЕМНІ ВОДИ?', pop(t, t - lt + 0.5, 0.3), 120, FIRE2, 48)

# ---------------- shot list: (anchor phrase in narration, function, kwargs) ----------------
SHOTS = [
 ("Дев'ятого липня тисяча", date_card, dict(a='9 ЛИПНЯ 1972', b='ХАРКІВЩИНА · 10:00')),
 ('Глибоко під землею, майже', cutaway, dict(drill='anim', charge='late')),
 ('Не на війні', village, dict(label='КІЛЬКА КІЛОМЕТРІВ ВІД СЕЛА')),
 ('Його підірвали', night_fire, dict(label='ЩОБ ЗАГАСИТИ ПОЖЕЖУ')),
 ('А через двадцять секунд', explosion, {}),
 ('Що пішло не так', paper, dict(lines=['ОПЕРАЦІЯ «ФАКЕЛ»', 'ХАРКІВСЬКА ОБЛ., 1972', 'РЕЗУЛЬТАТ: ███████'], stamp_txt='ЗАСЕКРЕЧЕНО')),
 ('Це операція', main_title, {}),
 ('Розділ перший', chapter, dict(n=1, name='ФОНТАН, ЯКИЙ НЕ МОГЛИ ЗУПИНИТИ')),
 ('Південь Харківщини', map_ua, dict(pins=[(35.45, 49.37, 'КРАСНОГРАДСЬКИЙ Р-Н')])),
 ('Харківщина тоді', derricks_scene, dict(label='ГАЗОВИЙ КРАЙ СРСР')),
 ("Ще у п'ятдесятих", map_ua, dict(pins=[(36.4, 49.45, 'ШЕБЕЛИНКА · 1950-ті')])),
 ('Газ звідси', pipes, {}),
 ('На початку сімдесятих', derricks_scene, dict(depth=True)),
 ('І одна з них', shake_rig, {}),
 ('Газ під величезним', gauge_scene, {}),
 ('З-під землі б', ignite, {}),
 ('За деякими даними, аварія', memorial, {}),
 ('Вогонь реве', night_fire, dict(label='ДЕНЬ І НІЧ', h=640)),
 ('Бурові бригади пробують', workers, dict(label='ТИСК ЗАНАДТО ВЕЛИКИЙ')),
 ('Місяць за місяцем', glow_village, {}),
 ('І тоді з Москви', telegram, {}),
 ('Розділ другий', chapter, dict(n=2, name='БОМБА ПРОТИ ВОГНЮ')),
 ('Щоб зрозуміти', map_far, dict(txt='УЗБЕКИСТАН', year='1966')),
 ('Там, на родовищі', desert, dict(label='УРТАБУЛАК · 1963')),
 ('Палав більше', desert, dict(counter=(0, 1064, 'ДНІВ У ВОГНІ'))),
 ('Восени тисяча', date_card, dict(a='ОСІНЬ 1966', b='НЕЧУВАНЕ РІШЕННЯ')),
 ('Поруч із палаючою', desert_cut, {}),
 ('Вибух стиснув', desert_out, {}),
 ('Через два роки', desert, dict(label='ПАМУК · 1968')),
 ('У Москві вирішили', paper, dict(lines=['УРТАБУЛАК — ПОГАШЕНО', 'ПАМУК — ПОГАШЕНО', 'ВИСНОВОК:'], stamp_txt='МЕТОД ПРАЦЮЄ', stamp_t=2.4, col=hx('1F8A4C'))),
 ('Для цього навіть', paper, dict(lines=['ПРОГРАМА', '«ЯДЕРНІ ВИБУХИ', 'ДЛЯ НАРОДНОГО ГОСПОДАРСТВА»'], stamp_txt='ЦІЛКОМ ТАЄМНО', stamp_t=2.6)),
 ('Тож коли запалало', night_fire, dict(label='ВІДПОВІДЬ ЗДАВАЛАСЯ ОЧЕВИДНОЮ')),
 ('Варто розуміти', dots, dict(label='ЕПОХА МИРНОГО АТОМА')),
 ("У тисяча дев'ятсот шістдесят п'ятому", lake, {}),
 ("У тисяча дев'ятсот сімдесят першому", craters, {}),
 ('І це робив', derricks_scene, dict(label='США · «PLOWSHARE» · 1967')),
 ('Тоді здавалося', atom_all, {}),
 ('Розділ третій', chapter, dict(n=3, name='ПІДГОТОВКА')),
 ('Поруч з аварійною', cutaway, dict(drill='anim')),
 ('Вона має підійти', cutaway, dict(drill=1.0)),
 ('Туди опускають', big_number, dict(val='3,8 КТ', sub='ПОТУЖНІСТЬ ЗАРЯДУ', sym=True)),
 ('Це приблизно', bars, {}),
 ('Але це все одно', village, dict(label='ПОРУЧ ІЗ ХАТАМИ І ПОЛЯМИ')),
 ('Людей вивозять', village, dict(evac=True, ring=True)),
 ('Село Хрестище', map_ua, dict(pins=[(35.45, 49.37, 'ХРЕСТИЩЕ')], k=300, ox=-3300, oy=-500)),
 ('Офіційно нічого', paper, dict(lines=['НОВИНИ: —', 'ГАЗЕТИ: —', 'ПОВІДОМЛЕНЬ: —'], stamp_txt='НЕ РОЗГОЛОШУВАТИ', head='ДСК')),
 ('Липень. Спека', calm, {}),
 ('Люди, яких', wait_people, {}),
 ('А в бункері', bunker, {}),
 ('Усе готове', clock, {}),
 ('Розділ четвертий', chapter, dict(n=4, name='ДВАДЦЯТЬ СЕКУНД')),
 ('Вибух. Земля', boom_cut, {}),
 ('Земля здригається', shake_rig, {}),
 ('А потім з аварійної', explosion, {}),
 ('Газ, змішаний', explosion, dict(label='ДО КІЛОМЕТРА ВГОРУ')),
 ('Над степом', explosion, dict(cloud=True)),
 ('Те, що мало закрити', crack_cut, {}),
 ('Операція «Факел» провалилася', fail, {}),
 ('Чому так сталося', paper, dict(lines=['ПРИЧИНИ ПРОВАЛУ:', '???', 'ПОЯСНЕНЬ НЕ НАДАНО'], stamp_txt='ЗАСЕКРЕЧЕНО')),
 ('Одна з версій', desert, dict(label='ПУСТЕЛЯ ≠ ХАРКІВЩИНА')),
 ('І тепер питання', comment_card, {}),
 ("Розділ п'ятий", chapter, dict(n=5, name='ЯК УСЕ Ж ЗУПИНИЛИ ФОНТАН')),
 ('Відповідь звучить', night_fire, dict(h=420)),
 ('Фонтан приборкали', months, {}),
 ('Тими самими', workers, dict(label='ЯК ПО ВСЬОМУ СВІТУ')),
 ('Тобто ядерний вибух нічого', trace_cut, {}),
 ('А що з радіацією', geiger_scene, {}),
 ('Але незалежних', paper, dict(lines=['НЕЗАЛЕЖНІ ВИМІРИ: —', 'ДАНІ ПРО НАСЛІДКИ:'], stamp_txt='ЗАСЕКРЕЧЕНО', stamp_t=1.8)),
 ('А серед місцевих', rumors, {}),
 ('Розділ шостий', chapter, dict(n=6, name='НЕ ЄДИНИЙ ВИБУХ')),
 ('був не єдиним', map_ua, dict(pins=[(35.45, 49.37, '«ФАКЕЛ» · 1972'), (38.2, 48.23, '?')])),
 ('Сім років потому', map_ua, dict(pins=[(38.2, 48.23, 'ЄНАКІЄВЕ · 1979')])),
 ('Операція «Кливаж»', mine, dict(charge=1.0, label='«КЛИВАЖ» · ШАХТА «ЮНКОМ»')),
 ('Через кілька десятиліть', mine, {}),
 ('У дві тисячі', flood, {}),
 ('Екологи попереджали', flood_tre, {}),
 ('Тобто слід тих', trace_cut, {}),
 ('А вся радянська', dots, {}),
 ('Деякі з них спрацювали', paper, dict(lines=['СПРАЦЮВАЛИ: ...', 'НЕ СПРАЦЮВАЛИ: ...', 'ЛЮДИ ДІЗНАЛИСЯ: ПІСЛЯ 1991'], stamp_txt='ЗАСЕКРЕЧЕНО', stamp_t=2.8)),
 ('Сьогодні на місці', calm, {}),
 ('Ніщо не нагадує', calm, dict(trace=1.0)),
 ('Ця історія не про', calm, dict(night=True)),
 ('І про державу', paper, dict(lines=['ЖИТЕЛЯМ — НЕ ПОВІДОМЛЯТИ.'], stamp_txt='ЗАСЕКРЕЧЕНО', stamp_t=1.4)),
 ('А тепер питання до вас', outro, {}),
 ('Підписуйтеся', outro, dict(sub=True)),
]
STARTS = [0.0] + [t_of(a) - 0.1 for a, _, _ in SHOTS[1:]]
assert all(b > a for a, b in zip(STARTS, STARTS[1:])), [(SHOTS[i][0], STARTS[i]) for i in range(len(STARTS))]
STARTS.append(DUR + 1)
CHAPTERS = [STARTS[i] for i, s in enumerate(SHOTS) if s[1] is chapter]
HITS = [t_of('Вибух. Земля') + 0.3, t_of('А потім з аварійної') + 0.1, t_of('Операція «Факел» провалилася') + 0.5, t_of('А через двадцять секунд') + 0.1]

def draw_shot(c, t, i):
    a, fn, kw = SHOTS[i]; lt = t - STARTS[i]; ln = STARTS[i + 1] - STARTS[i]; kw = dict(kw)
    if kw.get('drill') == 'anim': kw['drill'] = eo((lt - 0.3) / max(1.0, ln * 0.6))
    if kw.get('charge') == 'late': kw['charge'] = clamp((lt - ln * 0.6) / 0.5)
    fn(c, t, lt, **kw)

fCapL = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 50)
def captions_l(img, t):
    ck = [c for c in engine.chunks if c[0][1] - 0.05 <= t]
    if not ck or t > ck[-1][-1][2] + 0.5: return
    c = ck[-1]; d = ImageDraw.Draw(img)
    spoken = [w for w in c if w[1] <= t]; cur = spoken[-1][0] if spoken else None
    parts = [w[0] for w in c]; s = ' '.join(parts); x = (W - d.textlength(s, font=fCapL)) / 2
    for w in parts:
        d.text((x, H - 120), w, font=fCapL, fill=(255, 210, 63) if w == cur else (255, 255, 255), stroke_width=6, stroke_fill=(10, 8, 14))
        x += d.textlength(w + ' ', font=fCapL)

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    i = max(k for k in range(len(SHOTS)) if STARTS[k] <= t); lt = t - STARTS[i]
    z = 1.0 + 0.05 * eio(lt / 8); px = (1 if i % 2 else -1) * 20 * eio(lt / 8)
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.6: shake = 16 * (1 - (t - h) / 0.6)
    c.save(); c.translate(W / 2 + px + math.sin(t * 61) * shake, H / 2 + math.cos(t * 53) * shake); c.scale(z, z); c.translate(-W / 2, -H / 2)
    draw_shot(c, t, i); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32) * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS:
        if 0 <= t - h < 0.25:
            s_ = int(8 * (1 - (t - h) / 0.25)) + 1; img[:, s_:, 0] = img[:, :-s_, 0]; img[:, :-s_, 2] = img[:, s_:, 2]
    if SHOTS[i][1] is chapter and lt < 0.5: img *= lt / 0.5
    elif i > 0 and lt < 0.12: img = img * (1 - 0.35 * (1 - lt / 0.12)) + 255 * 0.35 * (1 - lt / 0.12)
    if t > DUR - 1.2: img *= max(0, (DUR - t) / 1.2)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    captions_l(pil, t)
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render':
        I, N = int(sys.argv[2]), int(sys.argv[3]); NF = int(DUR * FPS); a, b = NF * I // N, NF * (I + 1) // N
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', f'part_{I}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done', I, a, b)
    elif len(sys.argv) > 1 and sys.argv[1] == 'chapters':
        for st, (a, fn, kw) in zip(STARTS, SHOTS):
            if fn is chapter: print(f'{int(st // 60):02d}:{int(st % 60):02d}', kw['name'])
    else:
        for s in sys.argv[1:]:
            frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'y_{s}.png'))
