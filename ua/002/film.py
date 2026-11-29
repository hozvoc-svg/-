"""Reel ua/002 — the three Chornobyl divers (May 1986). Curiosity-first story, twist at the end.
Cinematic code-drawn style: perspective corridor dolly, flashlight beams, water reflections, emergency light,
dust, personnel files, valve close-up, twist flash.  Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..')); sys.path.insert(0, os.path.join(HERE, '..', '001'))
from engine import *
import engine
import importlib.util as _iu          # helpers from reel 001 (palette, stamp, typewriter, label, grade)
_sp = _iu.spec_from_file_location('film001', os.path.join(HERE, '..', '001', 'film.py'))
F = _iu.module_from_spec(_sp); _sp.loader.exec_module(F)
os.chdir(HERE)

t_of, DUR = load_timing('align.json')
T = dict(may=t_of('Травень'), chnpp=t_of('Чорнобиль'), water=t_of('Під зруйнованим'), ifs=t_of('Якщо'),
         someone=t_of('Хтось'), went=t_of('Пішли'), names=t_of('Ананенко'), dark=t_of('У темряві'),
         drained=t_of('І воду'), decades=t_of('Десятиліттями'), twist=t_of('Але вони'), ask=t_of('Ви знали'))

WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
WATER = hx('0E2A2E'); WATER2 = hx('1E5A5C'); CONC = hx('2A2C30'); CONC2 = hx('1A1B1F'); RUST = hx('7A3B1C')
VX, VY = W / 2, 820            # vanishing point
S = F.S

# ---------- corridor ----------
def corridor(c, t, speed=0.6, water=0.5, red=0.0, beams=True, people=3, walk=True, drain=0.0):
    """one-point-perspective flooded basement corridor; camera dollies forward"""
    c.set_source_rgb(*hx('050608')); c.paint()
    zoff = (t * speed) % 1.0
    # receding frames (pipes, ribs)
    for k in range(14, -1, -1):
        z = k + 1 - zoff
        if z <= 0.15: continue
        sc = 1.0 / z
        hw, hh = 900 * sc, 1250 * sc
        x0, x1, y0, y1 = VX - hw, VX + hw, VY - hh * 0.62, VY + hh * 0.55
        shade = clamp(1 - z / 12) * 0.9
        c.set_line_width(max(2, 26 * sc)); c.set_source_rgba(*CONC, shade)
        c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke()
        # pipes along walls
        for side in (-1, 1):
            px = VX + side * hw * 0.92
            c.set_line_width(max(1.5, 16 * sc)); c.set_source_rgba(*RUST, shade * 0.9)
            c.move_to(px, y0 + (y1 - y0) * 0.25); c.line_to(px, y0 + (y1 - y0) * 0.7); c.stroke()
        # emergency lamp on the ceiling
        if k % 3 == 0:
            on = 0.5 + 0.5 * math.sin(t * 5 + k)
            circle(c, VX, y0 + 18 * sc, max(2, 22 * sc), RED, shade * (0.4 + 0.6 * on) * (0.3 + red))
    # walls as perspective gradients
    for side in (-1, 1):
        g = cairo.LinearGradient(VX + side * 60, 0, VX + side * 900, 0)
        g.add_color_stop_rgba(0, *CONC2, 0.0); g.add_color_stop_rgba(1, *CONC2, 0.85)
        c.set_source(g)
        c.move_to(VX + side * 60, VY - 80); c.line_to(VX + side * 1200, -200); c.line_to(VX + side * 1200, H + 200); c.line_to(VX + side * 60, VY + 70); c.close_path(); c.fill()
    # water surface
    wl = VY + 40 + (1 - water) * 900 + drain * 700
    if wl < H:
        g = cairo.LinearGradient(0, wl, 0, H); g.add_color_stop_rgba(0, *WATER2, 0.55); g.add_color_stop_rgba(1, *WATER, 0.95)
        c.set_source(g); c.rectangle(0, wl, W, H - wl); c.fill()
        random.seed(8)
        for k in range(40):  # ripples / reflections
            yy = wl + (k / 40) ** 1.6 * (H - wl)
            ww = 40 + (k / 40) * 420
            xx = VX + math.sin(k * 3.1 + t * 1.5) * (k * 12)
            line(c, xx - ww / 2, yy, xx + ww / 2, yy, 2 + k * 0.12, (0.6, 0.95, 0.9), 0.05 + 0.06 * abs(math.sin(t * 2 + k)))
        if red > 0:
            c.set_source_rgba(*RED, 0.12 * red * (0.5 + 0.5 * math.sin(t * 5))); c.rectangle(0, wl, W, H - wl); c.fill()
    # people walking away + flashlight beams
    if people:
        for i in range(people):
            px = VX + (i - (people - 1) / 2) * 230; base = 1560 + (i % 2) * 30
            bob = math.sin(t * 4 + i * 2) * 8 if walk else 0
            figure(c, px, base + bob, 0.88, t + i)
            if beams: beam(c, px + 50, base - 470 + bob, VX + (i - 1) * 160 + math.sin(t * 1.3 + i) * 140, VY + 40 + math.cos(t * 1.1 + i) * 70, 0.5)
    # dust in the light
    random.seed(4)
    for k in range(60):
        x = (random.uniform(0, W) + t * random.uniform(-8, 8)) % W; y = (random.uniform(0, H) - t * random.uniform(4, 14)) % H
        circle(c, x, y, random.uniform(1, 3), (1, 0.95, 0.85), 0.12 + 0.12 * abs(math.sin(t * 3 + k)))

def figure(c, x, y, s, t):
    """dark silhouette seen from behind: hard hat, coverall, respirator straps; legs in water"""
    c.save(); c.translate(x, y); S(c, s)
    col = hx('0B0C0E')
    rrect(c, -80, -420, 160, 260, 50); fill(c, col)             # torso
    rrect(c, -70, -170, 60, 220, 25); fill(c, col); rrect(c, 10, -170, 60, 220, 25); fill(c, col)
    circle(c, 0, -480, 62, col)                                     # head
    c.move_to(-90, -500); c.curve_to(-80, -590, 80, -590, 90, -500); c.close_path(); fill(c, hx('15161A'))  # hard hat
    line(c, -95, -500, 95, -500, 10, hx('15161A'))
    line(c, -70, -400, 70, -260, 6, hx('1E1F24'), 0.8)
    c.restore()

def beam(c, x0, y0, x1, y1, a):
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) * 1.2
    c.save(); c.translate(x0, y0); c.rotate(ang)
    g = cairo.LinearGradient(0, 0, L, 0); g.add_color_stop_rgba(0, 1, 0.96, 0.82, a); g.add_color_stop_rgba(1, 1, 0.96, 0.82, 0)
    c.set_source(g); c.move_to(0, -10); c.line_to(L, -L * 0.22); c.line_to(L, L * 0.22); c.line_to(0, 10); c.close_path(); c.fill()
    c.restore()
    rg = cairo.RadialGradient(x1, y1, 0, x1, y1, 160); rg.add_color_stop_rgba(0, 1, 0.95, 0.8, a * 0.7); rg.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.set_source(rg); c.arc(x1, y1, 160, 0, 2 * math.pi); c.fill()

def geiger(c, x, y, s, level):
    if s <= 0: return
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -150, -95, 300, 190, 22); fill(c, hx('C9B27A'))
    rrect(c, -125, -70, 250, 105, 10); fill(c, hx('EFE6C8'))
    for k in range(9):
        a = math.pi * (1.1 + 0.8 * k / 8)
        line(c, math.cos(a) * 95, 30 + math.sin(a) * 95, math.cos(a) * 110, 30 + math.sin(a) * 110, 3, INK)
    a = math.pi * (1.1 + 0.8 * clamp(level + 0.03 * math.sin(c.get_matrix()[4] + level * 40)))
    line(c, 0, 30, math.cos(a) * 100, 30 + math.sin(a) * 100, 6, RED)
    circle(c, 0, 30, 10, INK)
    text_c(c, 'ДП-5', 0, 65, 26, INK)
    c.restore()

# ---------- scenes ----------
def scene0(c, t):          # hook: they walk into darkness
    corridor(c, t, speed=0.45, water=0.55, red=0.6)
    if t > 2.2:
        F.typewriter(c, 'ЗВІДСИ НЕ ПОВЕРТАЮТЬСЯ?', W / 2, 330, 64, WHITE, t, 2.2, cps=26)

def chnpp(c, t, smoke_k=1.0):
    F.sky(c, t, top=hx('05060C'), bot=hx('1A1424'), glow=0.25)
    F.smoke(c, 640, 980, t, n=10, spread=0.8, a=0.45 * smoke_k)
    base = 1300
    rrect(c, 120, base - 360, 840, 360, 6); fill(c, hx('0C0D12'))                  # turbine hall
    rrect(c, 420, base - 560, 380, 220, 4); fill(c, hx('0E0F14'))                  # reactor block
    c.move_to(560, base - 560); c.line_to(640, base - 640); c.line_to(720, base - 590); c.line_to(800, base - 560); c.close_path(); fill(c, hx('0E0F14'))
    rg = cairo.RadialGradient(650, base - 560, 0, 650, base - 560, 260); rg.add_color_stop_rgba(0, *F.FIRE, 0.75); rg.add_color_stop_rgba(1, *F.EMBER, 0)
    c.set_source(rg); c.arc(650, base - 560, 260, 0, 2 * math.pi); c.fill()
    # striped ventilation stack
    for k in range(8):
        col = RED if k % 2 == 0 else (0.85, 0.85, 0.85)
        rrect(c, 300, base - 360 - (k + 1) * 75, 70, 75, 0); fill(c, col, 0.85)
    line(c, 300, base - 960, 370, base - 960, 8, (0.6, 0.6, 0.6))
    random.seed(21)
    for wx in range(150, 940, 44):
        for wy in (base - 300, base - 230, base - 160):
            if random.random() < 0.45: rrect(c, wx, wy, 22, 30, 3); fill(c, F.FIRE2, 0.35 + 0.3 * random.random())
    F.steppe(c, base, hx('07080A'))

def scene1(c, t):          # date and place
    if t < T['chnpp']:
        c.set_source_rgb(*hx('050608')); c.paint()
        F.typewriter(c, 'ТРАВЕНЬ', W / 2, 820, 120, WHITE, t, T['may'] + 0.05, cps=14)
        F.typewriter(c, '1986', W / 2, 1010, 210, F.FIRE2, t, T['may'] + 0.6, cps=8)
    else:
        chnpp(c, t)
        F.label(c, W / 2, 360, 'ЧОРНОБИЛЬСЬКА АЕС', pop(t, T['chnpp'] + 0.1, 0.35), 62, F.FIRE2)
        F.label(c, 650, 560, '4-й енергоблок', pop(t, T['chnpp'] + 0.6, 0.35), 46)

def cutaway(c, t, water_rise, lava=0.0, alarm=0.0):
    c.set_source_rgb(*hx('07080B')); c.paint()
    # building outline
    rrect(c, 120, 360, 840, 1160, 10); fill(c, hx('15171C'))
    c.set_line_width(6); c.set_source_rgba(1, 1, 1, 0.15); rrect(c, 120, 360, 840, 1160, 10); c.stroke()
    # reactor core (destroyed)
    rrect(c, 360, 520, 360, 300, 8); fill(c, hx('2A1410'))
    rg = cairo.RadialGradient(540, 660, 0, 540, 660, 220); rg.add_color_stop_rgba(0, *F.FIRE2, 0.95); rg.add_color_stop_rgba(0.5, *F.EMBER, 0.7); rg.add_color_stop_rgba(1, *F.EMBER, 0)
    c.set_source(rg); c.arc(540, 660, 220, 0, 2 * math.pi); c.fill()
    F.label(c, 540, 470, 'РЕАКТОР', 1, 44, F.FIRE2)
    # floors
    for y in (900, 1100): line(c, 140, y, 940, y, 10, (0.3, 0.32, 0.36))
    # basement water
    wl = lerp(1500, 1170, clamp(water_rise))
    g = cairo.LinearGradient(0, wl, 0, 1500); g.add_color_stop_rgba(0, *WATER2, 0.95); g.add_color_stop_rgba(1, *WATER, 1)
    c.set_source(g); c.rectangle(140, wl, 800, 1500 - wl); c.fill()
    for k in range(6): line(c, 160 + k * 130, wl + 8 + 4 * math.sin(t * 4 + k), 240 + k * 130, wl + 8 + 4 * math.sin(t * 4 + k + 1), 4, (0.7, 1, 0.95), 0.35)
    if water_rise > 0.2: F.label(c, 540, 1410, 'ВОДА', 1, 44, (0.7, 1, 0.95))
    # lava creeping down
    if lava > 0:
        yb = lerp(820, 1150, clamp(lava))
        c.move_to(470, 820)
        for k in range(9):
            f = k / 8; c.line_to(470 + 140 * f + math.sin(t * 3 + k) * 8, 820 + (yb - 820) * (0.75 + 0.25 * math.sin(k * 1.7)))
        c.line_to(610, 820); c.close_path(); fill(c, F.EMBER, 0.95)
        rg = cairo.RadialGradient(540, yb, 0, 540, yb, 140); rg.add_color_stop_rgba(0, *F.FIRE2, 0.8); rg.add_color_stop_rgba(1, *F.FIRE, 0)
        c.set_source(rg); c.arc(540, yb, 140, 0, 2 * math.pi); c.fill()
    if alarm > 0:
        c.set_source_rgba(*RED, 0.25 * alarm * (0.5 + 0.5 * math.sin(t * 9))); c.paint()

def scene2(c, t):          # tons of radioactive water
    cutaway(c, t, eo((t - T['water'] - 0.3) / 2.2))
    F.label(c, W / 2, 300, 'ТОННИ РАДІОАКТИВНОЇ ВОДИ', pop(t, T['water'] + 1.6, 0.35), 50, (0.7, 1, 0.95))
    geiger(c, 830, 1640 - 80, pop(t, T['water'] + 0.4, 0.35) * 0.8, 0.55 + 0.1 * math.sin(t * 7))

def scene3(c, t):          # the danger
    lv = eio((t - T['ifs'] - 0.2) / 2.6)
    cutaway(c, t, 1.0, lava=lv, alarm=clamp((t - T['ifs'] - 1.5) / 0.6))
    if t > T['ifs'] + 2.6:
        F.stamp(c, W / 2, 300, pop(t, T['ifs'] + 2.6, 0.25), 'НОВИЙ ВИБУХ?', RED, 84, -0.06, True)

def valve(c, x, y, s, rot, t):
    c.save(); c.translate(x, y); S(c, s)
    line(c, -600, 260, 600, 260, 90, RUST, 0.9); line(c, 0, 260, 0, 40, 60, RUST)
    c.save(); c.rotate(rot)
    c.set_line_width(46); c.set_source_rgb(*hx('8E2A1E')); c.arc(0, 0, 260, 0, 2 * math.pi); c.stroke()
    for k in range(5):
        a = k * 2 * math.pi / 5; line(c, 0, 0, math.cos(a) * 250, math.sin(a) * 250, 30, hx('8E2A1E'))
    circle(c, 0, 0, 60, hx('5E1A12'))
    c.restore(); c.restore()

def scene4(c, t):          # someone had to open the valves by hand
    c.set_source_rgb(*hx('040506')); c.paint()
    valve(c, W / 2, 980, 1.0 + 0.05 * (t - T['someone']), 0.0, t)
    # flashlight sweep
    sx = W / 2 + math.sin((t - T['someone']) * 1.4) * 320
    rg = cairo.RadialGradient(sx, 950, 0, sx, 950, 520); rg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.0); rg.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.save(); c.set_operator(cairo.OPERATOR_DEST_IN)
    mask = cairo.RadialGradient(sx, 950, 0, sx, 950, 560); mask.add_color_stop_rgba(0, 0, 0, 0, 1); mask.add_color_stop_rgba(0.7, 0, 0, 0, 0.5); mask.add_color_stop_rgba(1, 0, 0, 0, 0.08)
    c.set_source(mask); c.paint(); c.restore()
    g = cairo.LinearGradient(0, 1250, 0, H); g.add_color_stop_rgba(0, *WATER2, 0.6); g.add_color_stop_rgba(1, *WATER, 0.95)
    c.set_source(g); c.rectangle(0, 1250, W, H - 1250); c.fill()
    F.label(c, W / 2, 330, 'ВІДКРИТИ ЗАСУВКИ ВРУЧНУ', pop(t, T['someone'] + 1.2, 0.35), 56, F.FIRE2)

def idcard(c, x, y, s, name, role, t0, t, rot):
    if s <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); S(c, s)
    rrect(c, -320, -170, 640, 340, 10); fill(c, PAPER)
    rrect(c, -290, -140, 200, 260, 6); fill(c, hx('BFB29A'))
    c.save(); c.translate(-190, 110); S(c, 0.42); figure(c, 0, 0, 1, 0); c.restore()
    F.typewriter(c, name, -60, -50, 54, INK, t, t0, cps=18, align='left')
    F.typewriter(c, role, -60, 30, 34, hx('5A4F40'), t, t0 + 0.4, cps=26, align='left')
    line(c, -60, 70, 280, 70, 3, INK, 0.3)
    c.restore()

def scene5(c, t):          # three engineers
    c.set_source_rgb(*hx('0C0B0E')); c.paint()
    F.label(c, W / 2, 330, 'ТРОЄ ІНЖЕНЕРІВ', pop(t, T['went'] + 0.1, 0.35), 64, F.FIRE2)
    step = (T['dark'] - T['names']) / 3.2
    for k, (nm, rl) in enumerate([('АНАНЕНКО', 'Олексій · інженер'), ('БЕСПАЛОВ', 'Валерій · інженер'), ('БАРАНОВ', 'Борис · начальник зміни')]):
        t0 = T['names'] + k * step * 0.9
        idcard(c, W / 2 + (k - 1) * 30, 640 + k * 330, eo((t - t0 + 0.25) / 0.35), nm, rl, t0, t, (-1) ** k * 0.03)

def scene6(c, t):          # in the dark, knee deep — and they drained it
    drain = eio((t - T['drained'] - 0.1) / 1.2) if t > T['drained'] else 0
    corridor(c, t, speed=0.3, water=0.62, red=0.4, people=3, drain=drain)
    lvl = 0.85 - 0.6 * drain
    geiger(c, 830, 470, 0.75, lvl)
    if t > T['drained'] + 0.4:
        F.stamp(c, W / 2 - 120, 520, pop(t, T['drained'] + 0.4, 0.25), 'ВИКОНАНО', hx('3DDC97'), 70, -0.08)

def scene7(c, t):          # everyone was sure they died
    c.set_source_rgb(*hx('050505')); c.paint()
    fade = clamp((t - T['decades']) / 2.0)
    for i in range(3):
        x = W / 2 + (i - 1) * 260
        c.save(); c.push_group(); figure(c, x, 1150, 0.62, 0); c.pop_group_to_source(); c.paint_with_alpha(0.9 - 0.6 * fade); c.restore()
        # candle
        rrect(c, x - 22, 1250, 44, 120, 8); fill(c, hx('E8DCC0'))
        fl = 1 + 0.15 * math.sin(t * 13 + i)
        c.save(); c.translate(x, 1240); c.scale(fl, fl)
        c.move_to(0, -60); c.curve_to(22, -30, 18, 0, 0, 6); c.curve_to(-18, 0, -22, -30, 0, -60); fill(c, F.FIRE); c.restore()
        rg = cairo.RadialGradient(x, 1220, 0, x, 1220, 200); rg.add_color_stop_rgba(0, *F.FIRE, 0.25); rg.add_color_stop_rgba(1, *F.FIRE, 0)
        c.set_source(rg); c.arc(x, 1220, 200, 0, 2 * math.pi); c.fill()
    F.typewriter(c, 'ВСІ ДУМАЛИ, ЩО ВОНИ', W / 2, 420, 60, (0.8, 0.8, 0.8), t, T['decades'] + 0.4, cps=24)
    F.typewriter(c, 'ЗАГИНУЛИ…', W / 2, 520, 84, WHITE, t, T['decades'] + 1.3, cps=14)

def scene8(c, t):          # twist: they survived
    lt = t - T['twist']
    g = cairo.RadialGradient(W / 2, 700, 0, W / 2, 700, 1300)
    g.add_color_stop_rgb(0, *hx('FFE7A8')); g.add_color_stop_rgb(0.5, *hx('E0913A')); g.add_color_stop_rgb(1, *hx('3A1E0E'))
    c.set_source(g); c.paint()
    for k in range(16):  # god rays
        a = -math.pi / 2 + (k - 7.5) * 0.12 + math.sin(t + k) * 0.01
        c.move_to(W / 2, 700); c.line_to(W / 2 + math.cos(a - 0.03) * 2000, 700 + math.sin(a - 0.03) * 2000)
        c.line_to(W / 2 + math.cos(a + 0.03) * 2000, 700 + math.sin(a + 0.03) * 2000); c.close_path(); fill(c, (1, 1, 1), 0.06)
    for i in range(3):
        figure(c, W / 2 + (i - 1) * 230, 1450 + 20 * (1 - eo(lt / 0.8)), 0.75, 0)
    F.stamp(c, W / 2, 470, pop(t, T['twist'] + 0.35, 0.22), 'ВИЖИЛИ', hx('1F8A4C'), 120, -0.07, True)

def scene9(c, t):
    scene8(c, t)
    c.set_source_rgba(0, 0, 0, 0.55 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШИ В КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]
SCENES = [0, T['may'], T['water'], T['ifs'], T['someone'], T['went'], T['dark'], T['decades'], T['twist'], T['ask'], DUR + 1]
HITS = [T['chnpp'], T['ifs'] + 2.6, T['drained'] + 0.4, T['twist']]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t)
    lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5)
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    hand = 3  # subtle handheld drift
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * hand, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * hand)
    c.scale(z, z); c.translate(-W / 2, -H / 2)
    SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32)
    img = img * F.VIG + F.GRAIN[int(t * 24) % 6]
    # chromatic aberration on hits
    for h in HITS:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1
            img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.0
    if idx > 0 and lt < 0.16: fl = 0.45 * (1 - lt / 0.16)
    if 0 <= t - T['twist'] < 0.4: fl = max(fl, 1.0 - (t - T['twist']) / 0.4)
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
