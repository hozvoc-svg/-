"""Reel ua/001 — Operation «Fakel» (1972). Documentary-illustration style, drawn entirely in code.
Template for the Ukrainian true-stories channel: palette, grade (vignette + grain), push-in camera,
flash cuts, typewriter dates, stamps, word-highlight captions.
Usage: python3 film.py            -> cartoon_video.mp4
       PREVIEW_DIR=dir python3 film.py 1.0 5.2 ...   -> preview frames"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
os.chdir(HERE)
from engine import *
import engine

t_of, DUR = load_timing('align.json')
T = dict(notwar=t_of('Не на війні'), toput=t_of('А щоб'), s1=t_of('Біля села'), burned=t_of('Він палав'),
         s2=t_of('Тоді в Москві'), s3=t_of('На глибину'), charge=t_of('заклали'), s4=t_of("Дев'ятого"),
         s5=t_of('А через'), s6=t_of('Операція'), fire_out=t_of('Операція') + 1.3, truth=t_of('А правду'), s7=t_of('Ви знали'))
BOOM = T['s4'] + 1.35          # moment of the underground blast
ERUPT = T['s5'] + 1.6          # the new fountain breaks out

# ---------- palette ----------
NIGHT_T, NIGHT_B = hx('06070F'), hx('1A1630')
EMBER, FIRE, FIRE2, SMOKE = hx('FF5A1F'), hx('FFB238'), hx('FFF1B0'), hx('2B2633')
STEPPE, STEPPE2 = hx('0E120C'), hx('1B2115')
SOV_RED, PAPER, INK = hx('B3121B'), hx('E8DCC0'), hx('1C1712')
EARTH = [hx('4A3524'), hx('3B2A1D'), hx('2E2117'), hx('231912'), hx('1A120D')]
WHITE = (1, 1, 1)

def S(c, k): k = max(k, 1e-3); c.scale(k, k)

def font(c, size, bold=True):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def tw(c, s, size):
    font(c, size); return c.text_extents(s).width

def typewriter(c, s, x, y, size, col, t, t0, cps=18, align='center', a=1.0):
    if t < t0: return
    n = min(len(s), int((t - t0) * cps) + 1)
    full_w = tw(c, s, size); part = s[:n]
    font(c, size); e = c.text_extents(part)
    x0 = x - full_w / 2 if align == 'center' else x
    c.move_to(x0 - e.x_bearing, y); c.set_source_rgba(*col, a); c.show_text(part)
    if n < len(s) and int(t * 6) % 2 == 0:
        c.rectangle(x0 + e.width + 6, y - size * 0.8, size * 0.08, size * 0.9); c.fill()

def stamp(c, x, y, s, txt, col, size=64, rot=-0.08, fill_bg=False):
    """rubber stamp: thick border, slams in (scale from big to 1)"""
    if s <= 0: return
    k = 1 + 1.6 * (1 - min(s, 1))
    c.save(); c.translate(x, y); c.rotate(rot); S(c, k)
    w = tw(c, txt, size) + 70; h = size * 1.55
    if fill_bg: rrect(c, -w / 2, -h / 2, w, h, 12); fill(c, col, 0.92)
    c.set_line_width(9); c.set_source_rgba(*col, min(1, s * 1.4)); rrect(c, -w / 2, -h / 2, w, h, 12); c.stroke()
    font(c, size); e = c.text_extents(txt)
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing)
    c.set_source_rgba(*(WHITE if fill_bg else col), min(1, s * 1.4)); c.show_text(txt)
    c.restore()

def label(c, x, y, txt, s, size=54, col=WHITE, bg=(0, 0, 0)):
    if s <= 0: return
    c.save(); c.translate(x, y); S(c, s)
    w = tw(c, txt, size) + 44
    rrect(c, -w / 2, -size * 0.85, w, size * 1.7, size * 0.85); fill(c, bg, 0.65)
    text_c(c, txt, 0, 0, size, col); c.restore()

def pin(c, x, y, s, txt):
    if s <= 0: return
    c.save(); c.translate(x, y); S(c, s)
    c.move_to(0, 0); c.curve_to(-40, -50, -40, -95, 0, -95); c.curve_to(40, -95, 40, -50, 0, 0); fill(c, SOV_RED)
    circle(c, 0, -62, 15, WHITE); c.restore()
    label(c, x, y - 160, txt, s, 54)

def trefoil(c, x, y, r, a=1.0, col=FIRE):
    c.save(); c.translate(x, y)
    circle(c, 0, 0, r * 1.15, INK, a)
    for k in range(3):
        a0 = -math.pi / 2 + k * 2 * math.pi / 3 - math.pi / 6
        c.move_to(0, 0); c.arc(0, 0, r, a0, a0 + math.pi / 3); c.close_path(); fill(c, col, a)
    circle(c, 0, 0, r * 0.28, INK, a); circle(c, 0, 0, r * 0.18, col, a)
    c.restore()

# ---------- world pieces ----------
def sky(c, t, top=NIGHT_T, bot=NIGHT_B, glow=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.paint()
    random.seed(3)
    for k in range(70):
        x = random.uniform(0, W); y = random.uniform(0, 1100); r = random.uniform(1.2, 3.2)
        circle(c, x, y, r, WHITE, (0.25 + 0.35 * abs(math.sin(t * 1.5 + k))) * (1 - glow * 0.8))
    if glow > 0:
        rg = cairo.RadialGradient(W / 2, 1200, 0, W / 2, 1200, 1100)
        rg.add_color_stop_rgba(0, *EMBER, 0.55 * glow); rg.add_color_stop_rgba(1, *EMBER, 0)
        c.set_source(rg); c.paint()

def steppe(c, y=1280, col=STEPPE):
    c.move_to(0, y)
    for k in range(0, W + 60, 60): c.line_to(k, y - 18 * math.sin(k * 0.006) - 8 * math.sin(k * 0.021))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, col)

def flame(c, x, y, h, w, t, seed=0, a=1.0):
    """roaring gas-fountain flame rising from (x, y)"""
    for layer, (col, kk) in enumerate([(EMBER, 1.0), (FIRE, 0.72), (FIRE2, 0.42)]):
        hh = h * kk; ww = w * kk
        c.move_to(x - ww * 0.18, y)
        n = 14
        for i in range(n + 1):  # left edge up
            f = i / n
            wob = math.sin(t * 9 + f * 9 + seed + layer) * ww * 0.12 * f
            c.line_to(x - ww * 0.5 * math.sin(math.pi * (0.15 + 0.85 * f)) * (1 - f * 0.6) + wob, y - hh * f)
        for i in range(n, -1, -1):  # right edge down
            f = i / n
            wob = math.sin(t * 11 + f * 7 + seed * 2 + layer) * ww * 0.12 * f
            c.line_to(x + ww * 0.5 * math.sin(math.pi * (0.15 + 0.85 * f)) * (1 - f * 0.6) + wob, y - hh * f)
        c.close_path(); fill(c, col, a)
    rg = cairo.RadialGradient(x, y - h * 0.4, 0, x, y - h * 0.4, h * 0.9)
    rg.add_color_stop_rgba(0, *FIRE, 0.35 * a); rg.add_color_stop_rgba(1, *EMBER, 0)
    c.set_source(rg); c.arc(x, y - h * 0.4, h * 0.9, 0, 2 * math.pi); c.fill()

def smoke(c, x, y, t, n=9, spread=1.0, a=0.55):
    random.seed(11)
    for k in range(n):
        ph = (t * 0.12 + k / n) % 1
        px = x + math.sin(k * 2.1 + t * 0.4) * 120 * spread * ph + random.uniform(-60, 60)
        py = y - ph * 900
        circle(c, px, py, 70 + ph * 220, SMOKE, a * (1 - ph))

def derrick(c, x, y, h, col=hx('0A0A0E')):
    c.set_line_width(7); c.set_source_rgb(*col)
    c.move_to(x - h * 0.28, y); c.line_to(x - 12, y - h); c.line_to(x + 12, y - h); c.line_to(x + h * 0.28, y); c.stroke()
    for k in range(1, 7):
        f = k / 7; yy = y - h * f; ww = h * 0.28 * (1 - f) + 12 * f
        yy2 = y - h * (k + 1) / 7; ww2 = h * 0.28 * (1 - (k + 1) / 7) + 12 * (k + 1) / 7
        c.move_to(x - ww, yy); c.line_to(x + ww, yy); c.line_to(x - ww2, yy2); c.stroke()

def house(c, x, y, w, lit, t):
    h = w * 0.62
    rrect(c, x - w / 2, y - h, w, h, 3); fill(c, hx('0B0C10'))
    c.move_to(x - w / 2 - 14, y - h); c.line_to(x, y - h - w * 0.45); c.line_to(x + w / 2 + 14, y - h); c.close_path(); fill(c, hx('0B0C10'))
    if lit:
        fl = 0.75 + 0.25 * math.sin(t * 3 + x)
        rrect(c, x - w * 0.2, y - h * 0.7, w * 0.4, h * 0.38, 4); fill(c, FIRE, fl)

def rocks(c, x, y, t0, t, n=26):
    random.seed(5)
    for k in range(n):
        vx = random.uniform(-520, 520); vy = random.uniform(-1500, -800); r = random.uniform(8, 22)
        dt = t - t0 - random.uniform(0, 0.4)
        if dt < 0: continue
        px = x + vx * dt; py = y + vy * dt + 900 * dt * dt
        if py > y + 40: continue
        circle(c, px, py, r, hx('1A1410'))

# ---------- scenes ----------
def scene0(c, t):
    sky(c, t, glow=0.85)
    smoke(c, W / 2, 1080, t)
    flame(c, W / 2, 1265, 900 + 60 * math.sin(t * 2), 360, t)
    steppe(c)
    derrick(c, W / 2, 1290, 330)
    typewriter(c, '1972', W / 2, 330, 170, FIRE2, t, 0.15, cps=10)
    typewriter(c, 'ХАРКІВЩИНА', W / 2, 440, 72, WHITE, t, 0.7, cps=22)
    if t > 0.2: trefoil(c, 900, 600, 70 * min(1, pop(t, 0.2)), 0.95)
    if t >= T['notwar']: stamp(c, W / 2, 760, pop(t, T['notwar'], 0.3), 'НЕ НА ВІЙНІ', SOV_RED, 70, -0.06, True)
    if t >= T['toput']: label(c, W / 2, 910, 'А ЩОБ ЗАГАСИТИ ПОЖЕЖУ', pop(t, T['toput'], 0.35), 58, FIRE2)

def scene1(c, t):
    lt = t - T['s1']; grow = 1 + 0.25 * eo((t - T['burned']) / 1.0)
    sky(c, t, glow=0.6)
    smoke(c, 760, 1100, t, spread=0.7)
    flame(c, 760, 1245, 700 * grow, 290 * grow, t, seed=2)
    steppe(c, 1260)
    derrick(c, 760, 1270, 260)
    for k, (x, w) in enumerate([(90, 150), (250, 120), (390, 140), (520, 100)]):
        house(c, x, 1300 + k * 6, w, k != 2, t)
    pin(c, 300, 1050, pop(t, T['s1'] + 0.5), 'с. ХРЕСТИЩЕ')
    label(c, W / 2, 360, 'АВАРІЙНА СВЕРДЛОВИНА', pop(t, T['s1'] + 1.6, 0.4), 58, FIRE2)
    if t >= T['burned']: stamp(c, W / 2, 560, pop(t, T['burned'] + 0.4, 0.3), 'НЕ МОГЛИ ЗУПИНИТИ', SOV_RED, 58, 0.05, True)

def scene2(c, t):
    lt = t - T['s2']
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('1A0507')); g.add_color_stop_rgb(1, *hx('3A0A0E'))
    c.set_source(g); c.paint()
    # star silhouette (Kremlin hint) behind the paper
    star(c, W / 2, 300, 120, SOV_RED, 0.55, 0)
    label(c, W / 2, 470, 'МОСКВА', pop(t, T['s2'] + 0.1), 64)
    c.save(); c.translate(W / 2, 1000); c.rotate(-0.03)
    rrect(c, -440, -360, 880, 720, 8); fill(c, PAPER)
    for k in range(9): line(c, -340, -240 + k * 60, 330 - (k % 3) * 70, -240 + k * 60, 4, INK, 0.12)
    c.restore()
    typewriter(c, 'РІШЕННЯ:', 150, 760, 64, INK, t, T['s2'] + 0.3, cps=20, align='left')
    typewriter(c, 'загасити газовий фонтан', 150, 860, 56, INK, t, T['s2'] + 0.9, cps=26, align='left')
    typewriter(c, 'ЯДЕРНИМ ВИБУХОМ', 150, 970, 72, SOV_RED, t, T['s2'] + 1.8, cps=20, align='left')
    stamp(c, W / 2, 1180, pop(t, T['s2'] + 2.4, 0.25), 'ЦІЛКОМ ТАЄМНО', SOV_RED, 62, -0.12)

def cutaway(c, t, depth_f, charge_a=0.0, boom=0.0):
    sky(c, t, glow=0.25)
    gy = 640
    for k, col in enumerate(EARTH):
        y0 = gy + k * 230
        c.move_to(0, y0)
        for x in range(0, W + 60, 60): c.line_to(x, y0 + 20 * math.sin(x * 0.008 + k))
        c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, col)
    flame(c, 260, gy, 330, 140, t, seed=4, a=0.95)
    derrick(c, 760, gy + 4, 170)
    # inclined well from the rig down-left
    x0, y0, x1, y1 = 760, gy, 360, 1400
    f = clamp(depth_f)
    c.set_line_width(12); c.set_source_rgba(*FIRE2, 0.9); c.set_dash([26, 14])
    c.move_to(x0, y0); c.line_to(lerp(x0, x1, f), lerp(y0, y1, f)); c.stroke(); c.set_dash([])
    m = int(2483 * f)
    label(c, 800, lerp(y0, y1, f) + 10, f'{m:,} м'.replace(',', ' '), 1 if f > 0.02 else 0, 64, FIRE2)
    if charge_a > 0:
        rg = cairo.RadialGradient(x1, y1, 0, x1, y1, 240); rg.add_color_stop_rgba(0, *FIRE, 0.5 * charge_a); rg.add_color_stop_rgba(1, *FIRE, 0)
        c.set_source(rg); c.arc(x1, y1, 240, 0, 2 * math.pi); c.fill()
        trefoil(c, x1, y1, 58 * charge_a, 1.0)
    if boom > 0:
        r = 60 + boom * 1400
        c.set_line_width(40 * (1 - boom) + 4); c.set_source_rgba(*FIRE2, 1 - boom); c.arc(x1, y1, r, 0, 2 * math.pi); c.stroke()
        circle(c, x1, y1, 200 * (1 - boom * 0.7), WHITE, (1 - boom) * 0.9)

def scene3(c, t):
    lt = t - T['s3']
    cutaway(c, t, eio((t - T['s3'] - 0.2) / 2.0), pop(t, T['charge'] + 0.2, 0.5))
    label(c, W / 2, 330, 'ПОХИЛА СВЕРДЛОВИНА', pop(t, T['s3'] + 0.2), 60)
    if t >= T['charge']: label(c, 360, 1230, 'ЯДЕРНИЙ ЗАРЯД', pop(t, T['charge'] + 0.4), 54, WHITE, SOV_RED)

def scene4(c, t):
    b = clamp((t - BOOM) / 1.2) if t >= BOOM else 0
    cutaway(c, t, 1.0, 1.0 if t < BOOM else 0, b)
    typewriter(c, '9 ЛИПНЯ 1972', W / 2, 340, 84, WHITE, t, T['s4'], cps=16)
    if t < BOOM:
        n = 3 - int((t - T['s4'] - 0.2) / ((BOOM - T['s4'] - 0.2) / 3))
        if t > T['s4'] + 0.2 and n > 0: text_c(c, str(n), W / 2, 520, 140, FIRE2)

def scene5(c, t):
    lt = t - T['s5']
    erupted = t >= ERUPT
    sky(c, t, glow=0.9 if erupted else 0.35)
    if erupted:
        smoke(c, W / 2, 1100, t, n=12, spread=1.4, a=0.7)
        k = eo((t - ERUPT) / 0.6)
        flame(c, W / 2, 1265, (500 + 700 * k) + 60 * math.sin(t * 3), 260 + 260 * k, t, seed=7)
        rocks(c, W / 2, 1240, ERUPT, t)
    else:
        flame(c, 260, 1265, 260, 110, t, seed=4, a=0.8)
    steppe(c)
    derrick(c, W / 2 + (0 if not erupted else 40 * eo((t - ERUPT) / 0.5)), 1290, 300)
    secs = min(20, int((t - T['s5']) / 1.6 * 20)) if t > T['s5'] else 0
    c.save(); rrect(c, W / 2 - 170, 300, 340, 130, 20); fill(c, (0.04, 0.03, 0.05), 0.92); c.restore()
    text_c(c, f'00:{secs:02d}', W / 2, 365, 88, SOV_RED if secs == 20 else WHITE)
    if erupted: stamp(c, W / 2, 620, pop(t, ERUPT + 0.4, 0.3), 'ЩЕ СИЛЬНІШИЙ ФОНТАН', SOV_RED, 54, 0.04, True)

def scene6(c, t):
    lt = t - T['s6']
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('0C0B10')); g.add_color_stop_rgb(1, *hx('1E1A24'))
    c.set_source(g); c.paint()
    if t < T['truth']:
        out = eo((t - T['fire_out'] - 0.5) / 2.0) if t > T['fire_out'] else 0
        flame(c, W / 2, 1450, 700 * (1 - out) + 1, 300 * (1 - out) + 1, t, seed=9, a=1 - out * 0.7)
        steppe(c, 1460, STEPPE2); derrick(c, W / 2, 1470, 260)
        text_c(c, 'ОПЕРАЦІЯ «ФАКЕЛ»', W / 2, 330, 84, WHITE)
        stamp(c, W / 2, 520, pop(t, T['s6'] + 0.9, 0.25), 'ПРОВАЛ', SOV_RED, 96, -0.1)
        if t > T['fire_out']:
            months = ['ЛИПЕНЬ', 'СЕРПЕНЬ', 'ВЕРЕСЕНЬ', 'ЖОВТЕНЬ']
            i = min(3, int((t - T['fire_out']) / 0.55))
            label(c, W / 2, 760, months[i] + ' 1972', 1, 66, FIRE2)
    else:
        c.save(); c.translate(W / 2, 950); c.rotate(0.025)
        rrect(c, -420, -480, 840, 960, 6); fill(c, PAPER)
        text_c(c, 'ОПЕРАЦІЯ «ФАКЕЛ»', 0, -390, 50, INK)
        line(c, -360, -340, 360, -340, 4, INK, 0.5)
        for k in range(10):
            yy = -270 + k * 62; wln = 700 - (k % 4) * 90
            line(c, -350, yy, -350 + wln, yy, 5, INK, 0.25)
            bar = eo((t - T['truth'] - 0.2 - k * 0.08) / 0.3)
            if bar > 0: rrect(c, -360, yy - 24, (wln + 20) * bar, 46, 4); fill(c, INK)
        c.restore()
        stamp(c, W / 2, 1000, pop(t, T['truth'] + 1.2, 0.25), 'ЗАСЕКРЕЧЕНО', SOV_RED, 80, -0.14)

def scene7(c, t):
    lt = t - T['s7']
    sky(c, t, glow=0.45)
    flame(c, W / 2, 1300, 420, 180, t, seed=3, a=0.7)
    steppe(c, 1310)
    trefoil(c, W / 2, 1060, 60, 0.9)
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 480, 104 * min(1, pop(t, T['s7'], 0.35)) + 1, FIRE2)
    s = pop(t, T['s7'] + 2.0, 0.35)
    if s > 0:
        c.save(); c.translate(W / 2, 720); S(c, s)
        rrect(c, -340, -90, 680, 180, 90); fill(c, WHITE)
        c.move_to(-180, 60); c.line_to(-230, 120); c.line_to(-120, 66); fill(c, WHITE)
        for k in range(3): circle(c, -80 + k * 80, 0, 22, INK, 0.4 + 0.6 * abs(math.sin(t * 5 + k)))
        c.restore()
    label(c, W / 2, 900, 'ПИШИ В КОМЕНТАРЯХ', pop(t, T['s7'] + 2.3), 60, FIRE2)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['s1'], T['s2'], T['s3'], T['s4'], T['s5'], T['s6'], T['s7'], DUR + 1]
HITS = [T['notwar'], T['s2'] + 2.4, BOOM, ERUPT, T['s6'] + 0.9, T['truth'] + 1.2]

# ---------- grade + frame ----------
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.62 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2, 0, 1) ** 1.3)[..., None].astype(np.float32)
rng = np.random.default_rng(1)
GRAIN = [rng.normal(0, 9, (H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None] for _ in range(6)]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t)
    lt = t - SCENES[idx]
    z = 1.0 + 0.07 * eio(lt / 6)          # slow push-in, documentary feel
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.45: shake = 22 * (1 - (t - h) / 0.45)
    if 0 <= t - BOOM < 1.2: shake = max(shake, 40 * (1 - (t - BOOM) / 1.2))
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake, H / 2 + math.cos(t * 53) * shake); c.scale(z, z); c.translate(-W / 2, -H / 2)
    SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32)
    img = img * VIG + GRAIN[int(t * 24) % 6]
    fl = 0.0
    if idx > 0 and lt < 0.18: fl = 0.55 * (1 - lt / 0.18)        # cut flash
    if 0 <= t - BOOM < 0.35: fl = max(fl, 1.0 - (t - BOOM) / 0.35)  # blast flash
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
