"""Long video yt/003 — Duga radar / Chornobyl-2 «Russian Woodpecker». HORIZONTAL 1920x1080. Reuses yt/001 helpers.
Usage: python3 film.py render I N | python3 film.py chapters | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
import engine
engine.W, engine.H = 1920, 1080
from engine import *
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
Y = _load('yt001', os.path.join(HERE, '..', '001', 'film.py'))
F = Y.F
os.chdir(HERE)
t_raw, DUR = load_timing('align.json')
_text = ''.join(json.load(open('align.json'))['characters'])
def t_of(p):
    assert p in _text, p
    return t_raw(p)
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; FIRE2 = F.FIRE2; GREEN = hx('7CFF6B'); RUSTC = hx('C2733C')
title = Y.title; S = F.S

def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def forest(c, y, col, t, seed=1, h=180):
    rnd = np.random.RandomState(seed); x = -40
    while x < W + 60:
        hh = h * (0.6 + 0.6 * rnd.rand()); ww = 44 + 36 * rnd.rand(); sw = math.sin(t * 0.8 + x * 0.01) * 5
        c.move_to(x - ww / 2, y); c.line_to(x + sw, y - hh); c.line_to(x + ww / 2, y); c.close_path(); fill(c, col); x += ww * 0.55
    c.rectangle(0, y - 2, W, H - y + 2); fill(c, col)

def fog(c, t, y, a=0.12, seed=2):
    rnd = np.random.RandomState(seed)
    for i in range(9):
        x = (rnd.rand() * W + t * (15 + 10 * rnd.rand())) % (W + 700) - 350; yy = y + rnd.rand() * 140 - 70
        g = cairo.RadialGradient(x, yy, 0, x, yy, 380); g.add_color_stop_rgba(0, 0.8, 0.85, 0.9, a); g.add_color_stop_rgba(1, 0.8, 0.85, 0.9, 0); c.set_source(g); c.paint()

def lattice(c, x0, y0, w, h, col, t, lights=True, ncol=30, a=1.0):
    c.set_source_rgba(*col, a); c.set_line_width(3)
    for i in range(ncol + 1):
        x = x0 + w * i / ncol; c.move_to(x, y0); c.line_to(x, y0 - h)
    for j in range(11):
        y = y0 - h * j / 10; c.move_to(x0, y); c.line_to(x0 + w, y)
    c.stroke(); c.set_line_width(1.6); c.set_source_rgba(*col, a * 0.8)
    for i in range(ncol):
        for j in range(10):
            xa = x0 + w * i / ncol; xb = x0 + w * (i + 1) / ncol; ya = y0 - h * j / 10; yb = y0 - h * (j + 1) / 10
            c.move_to(xa, ya); c.line_to(xb, yb); c.move_to(xb, ya); c.line_to(xa, yb)
    c.stroke()
    if lights:
        for i in range(0, ncol + 1, 3): circle(c, x0 + w * i / ncol, y0 - h - 6, 6, (1, 0.15, 0.1), a * (0.5 + 0.5 * math.sin(t * 4 + i)))

def duga(c, t, lt, rusty=False, label=None, sub=None, flashes=False, night=False):
    if night: sky(c, hx('05070B'), hx('1A2230'))
    elif rusty: sky(c, hx('1C2026'), hx('5E6670'))
    else: sky(c, hx('2A3446'), hx('9A8E7A'))
    fog(c, t, 520, 0.07); w = 3600; x0 = W / 2 - w / 2 - 260 + 520 * eio(lt / 14)
    lattice(c, x0, 900, w, 760, RUSTC if rusty else hx('0A0C10'), t, not rusty)
    forest(c, 920, hx('080C0A'), t, 3, 170); fog(c, t, 930, 0.12, 4)
    if flashes:
        rnd = np.random.RandomState(int(t * 3))
        if rnd.rand() < 0.5: circle(c, rnd.rand() * W, 980 + rnd.rand() * 40, 26, WHITE, 0.8)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))
    if sub: F.label(c, W / 2, 230, sub, pop(t, t - lt + 1.2, 0.3), 46, FIRE2)

def radio(c, t, lt, wave=1.0, label=None, knock=False):
    sky(c, hx('14100C'), hx('2A2018')); c.save(); c.translate(W / 2, 560); S(c, 1.15)
    rrect(c, -520, -300, 1040, 600, 40); fill(c, hx('3A2A1E')); rrect(c, -470, -250, 620, 300, 18); fill(c, hx('0E1A12'))
    c.set_line_width(4); c.set_source_rgba(*GREEN, 0.9); c.move_to(-460, -100)
    rnd = np.random.RandomState(int(t * 30))
    for k in range(121):
        xx = -460 + k * 5; ph = (xx / 37 + t * 10) % 1
        c.line_to(xx, -100 - wave * 90 * math.exp(-ph * 9) * math.sin(ph * 60) + (rnd.rand() - 0.5) * 6)
    c.stroke()
    circle(c, 330, -100, 110, hx('22180F')); circle(c, 330, -100, 80, hx('C9A46A'))
    c.save(); c.translate(330, -100); c.rotate(t * 0.3); c.rectangle(-5, -80, 10, 45); fill(c, hx('22180F')); c.restore()
    for k in range(14): c.rectangle(-470 + k * 66, 110, 46, 150); fill(c, hx('2A1E15'))
    c.restore()
    if knock and wave > 0.3:
        for i in range(4):
            ph = (t * 2.5 + i / 4) % 1
            text_c(c, 'ТУК', 300 + i * 440, 160 + (i % 2) * 60, 60, FIRE2, a=1 - ph)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def world(c, t, lt, label=None, jam=True):
    sky(c, hx('0B1418'), hx('122028'))
    c.set_source_rgba(0.12, 0.2, 0.18, 1)
    for (x, y, rx, ry) in [(420, 420, 300, 200), (520, 760, 150, 230), (1050, 380, 330, 170), (1060, 700, 170, 230), (1480, 420, 300, 190), (1600, 820, 130, 90)]:
        c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    ox, oy = 1120, 360
    for i in range(7):
        r = (t * 420 + i * 300) % 2100; c.set_line_width(5); c.set_source_rgba(1, 0.3, 0.2, 0.55 * (1 - r / 2100)); c.arc(ox, oy, r, 0, 2 * math.pi); c.stroke()
    circle(c, ox, oy, 12, FIRE2)
    for (x, y) in [(380, 300), (700, 560), (1500, 700)]:
        c.save(); c.translate(x + math.sin(t * 2 + x) * 10, y); c.set_source_rgba(1, 1, 1, 0.85)
        c.move_to(-46, 0); c.line_to(46, 0); c.set_line_width(10); c.stroke()
        c.move_to(-5, 0); c.line_to(-22, -44); c.line_to(6, -44); c.line_to(16, 0); c.close_path(); c.fill()
        c.move_to(-5, 0); c.line_to(-22, 44); c.line_to(6, 44); c.line_to(16, 0); c.close_path(); c.fill(); c.restore()
    for (x, y) in [(260, 900), (900, 980)]:
        c.save(); c.translate(x, y); c.set_source_rgba(1, 1, 1, 0.85); c.move_to(-70, 0); c.line_to(70, 0); c.line_to(48, 28); c.line_to(-48, 28); c.close_path(); c.fill()
        c.rectangle(-18, -34, 36, 34); c.fill(); c.restore()
    if jam:
        rnd = np.random.RandomState(int(t * 30))
        for i in range(160): c.rectangle(rnd.rand() * W, rnd.rand() * H, 2 + rnd.rand() * 50, 2); fill(c, WHITE, 0.10 * rnd.rand())
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def ionos(c, t, lt, label=None, echo=True):
    sky(c, hx('04060A'), hx('0E1822'))
    for k in range(80): circle(c, (k * 397) % W, (k * 211) % 500, 1.6, WHITE, 0.5)
    c.save(); c.translate(W / 2, 3300); c.set_source_rgb(*hx('12301F')); c.arc(0, 0, 2900, 0, 2 * math.pi); c.fill()
    c.set_line_width(40); c.set_source_rgba(0.35, 0.5, 1.0, 0.18); c.arc(0, 0, 3150, math.pi * 1.3, math.pi * 1.7); c.stroke(); c.restore()
    text_c(c, 'ІОНОСФЕРА', W / 2, 250, 36, hx('8FA8FF'))
    lattice(c, 160, 560, 220, 150, hx('2A3038'), t, True, 8)
    k = (lt * 0.35) % 1.4
    pts = [(270, 410), (W / 2, 175), (1700, 470)]
    def along(f):
        if f < 0.5: a, b, g = pts[0], pts[1], f / 0.5
        else: a, b, g = pts[1], pts[2], (f - 0.5) / 0.5
        return a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
    for i in range(10):
        f = clamp(k - i * 0.03)
        if 0 < f <= 1: x, y = along(f); circle(c, x, y, 10 - i * 0.8, (1, 0.35, 0.2), 0.9 - i * 0.08)
    c.set_dash([18, 12]); c.set_line_width(3); c.set_source_rgba(1, 0.4, 0.2, 0.4)
    c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.stroke(); c.set_dash([])
    mk = clamp((lt - 1) / 4); my = 560 - 260 * mk
    c.set_line_width(6); c.set_source_rgba(1, 0.8, 0.4, 0.9); c.move_to(1720, 560); c.line_to(1720, my); c.stroke(); circle(c, 1720, my, 12, WHITE)
    text_c(c, 'ЗА ГОРИЗОНТОМ', 1700, 640, 36, hx('C9D2DC'))
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def mapsheet(c, t, lt, crossed=0.0, label=None):
    Y.dark(c, hx('1A140F')); c.save(); c.translate(W / 2, 560); S(c, 0.95 + 0.05 * eio(lt / 6)); c.rotate(-0.03)
    rrect(c, -620, -440, 1240, 880, 12); fill(c, hx('D9CBA3')); c.set_source_rgba(0.35, 0.45, 0.3, 0.6)
    for k in range(9):
        c.set_line_width(3); c.move_to(-620, -360 + k * 95); c.curve_to(-200, -400 + k * 95, 200, -320 + k * 95, 620, -370 + k * 95); c.stroke()
    c.set_source_rgba(0.2, 0.35, 0.7, 0.8); c.set_line_width(12); c.move_to(420, -440); c.curve_to(300, -100, 520, 150, 360, 440); c.stroke()
    for (px, py, n) in [(-420, -230, 'Копачі'), (-250, 280, 'Діброва'), (180, -300, '')]:
        circle(c, px, py, 12, hx('3A3A3A')); text_c(c, n, px, py + 46, 30, hx('3A3A3A'))
    c.move_to(-40, 20); c.line_to(-100, 120); c.line_to(20, 120); c.close_path(); fill(c, hx('2E6B2E'))
    text_c(c, 'піонерський табір', -40, 170, 36, hx('2E2E2E'))
    if crossed > 0:
        c.set_line_width(18); c.set_source_rgba(*RED, 0.9); c.move_to(-280, 0); c.line_to(-280 + 480 * min(1, crossed * 2), 0 + 220 * min(1, crossed * 2)); c.stroke()
        if crossed > 0.5: c.move_to(200, 0); c.line_to(200 - 480 * (crossed - 0.5) * 2, 220 * (crossed - 0.5) * 2); c.stroke()
    c.restore()
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def town(c, t, lt, label=None, empty=False):
    sky(c, hx('17201E'), hx('3D4A44')); fog(c, t, 500, 0.12)
    forest(c, 700, hx('1B2A24'), t, 5, 160)
    for k in range(5):
        x = 260 + k * 300; c.rectangle(x, 520, 220, 280); fill(c, hx('5A5F5C') if not empty else hx('3E423F'))
        for r in range(4):
            for q in range(3):
                lit = (not empty) and ((k + r + q) % 3 == 0)
                c.rectangle(x + 20 + q * 68, 545 + r * 64, 44, 38); fill(c, hx('E8C46A') if lit else hx('22282A'))
    forest(c, 900, hx('0F1A16'), t, 6, 200); fog(c, t, 900, 0.18, 7)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def gate(c, t, lt, label=None):
    sky(c, hx('17201E'), hx('3D4A44')); fog(c, t, 520, 0.12); forest(c, 760, hx('1B2A24'), t, 8, 200)
    c.save(); c.translate(W / 2, 900); S(c, 1 + 0.1 * eio(lt / 8))
    c.rectangle(-560, -380, 80, 420); fill(c, hx('2A2E2C')); c.rectangle(480, -380, 80, 420); fill(c, hx('2A2E2C'))
    c.rectangle(-480, -340, 960, 320); fill(c, hx('3C4A3E'))
    for k in range(12): c.rectangle(-480 + k * 80, -340, 8, 320); fill(c, hx('2A332C'))
    star(c, 0, -180, 80, RED); c.restore(); forest(c, 960, hx('0B140F'), t, 9, 120)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def npp(c, t, lt, smoke=False, label=None):
    sky(c, hx('2A1410') if smoke else hx('2A3446'), hx('5A3020') if smoke else hx('8A8478')); fog(c, t, 500, 0.1)
    c.rectangle(560, 560, 900, 300); fill(c, hx('15100E')); c.rectangle(1100, 230, 100, 330); fill(c, hx('15100E'))
    for k in range(6): c.rectangle(1100, 230 + k * 55, 100, 12); fill(c, hx('6B2020'))
    if smoke:
        for i in range(8):
            ph = (t * 0.2 + i / 8) % 1; x = 900 + 60 * math.sin(i); y = 540 - ph * 520
            g = cairo.RadialGradient(x, y, 0, x, y, 120 + 220 * ph); g.add_color_stop_rgba(0, 0.25, 0.2, 0.2, 0.6 * (1 - ph)); g.add_color_stop_rgba(1, 0.2, 0.2, 0.2, 0); c.set_source(g); c.paint()
        F.trefoil(c, 1650, 230, 90 * pop(t, t - lt + 1.0, 0.4), 0.9)
    forest(c, 880, hx('0A0E0C'), t, 10, 140)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def buses(c, t, lt, label=None):
    town(c, t, lt, None, True)
    for i in range(6):
        x = W + 200 - (lt * 300 + i * 330) % (W + 700)
        rrect(c, x - 130, 880, 260, 110, 18); fill(c, hx('C9A23A'))
        for q in range(4): c.rectangle(x - 110 + q * 58, 900, 44, 36); fill(c, hx('2A2E30'))
        circle(c, x - 80, 995, 24, hx('111111')); circle(c, x + 80, 995, 24, hx('111111'))
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def school(c, t, lt, label=None):
    sky(c, hx('2A2622'), hx('3A342E')); c.rectangle(0, 700, W, 380); fill(c, hx('4A3A2A'))
    c.rectangle(560, 120, 800, 380); fill(c, hx('1E2E24')); text_c(c, '26 квітня', 960, 300, 70, hx('D8D8C8'), False)
    for r in range(2):
        for q in range(4):
            x = 260 + q * 400 + r * 60; y = 640 + r * 200
            c.rectangle(x, y, 300, 30); fill(c, hx('7A5A3A')); c.rectangle(x + 20, y + 30, 16, 120); fill(c, hx('3A2A1E')); c.rectangle(x + 264, y + 30, 16, 120); fill(c, hx('3A2A1E'))
            c.rectangle(x + 90, y - 20, 110, 20); fill(c, hx('B04030') if (q + r) % 2 else hx('305090'))
    for i in range(50):
        x = (i * 173 + t * 10) % W; y = (i * 97 + t * 14 * (1 + i % 3)) % H; circle(c, x, y, 2.5, (1, 0.95, 0.8), 0.4)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def laurel(c, t, lt, label=None):
    Y.dark(c, hx('0C0B0A'))
    line(c, W / 2 - 420, 430, W / 2 + 420, 430, 3, hx('C9A23A')); line(c, W / 2 - 420, 720, W / 2 + 420, 720, 3, hx('C9A23A'))
    text_c(c, 'SUNDANCE · 2015', W / 2, 520, 72, hx('E8D8A8'))
    text_c(c, '«РОСІЙСЬКИЙ ДЯТЕЛ»', W / 2, 640, 64, FIRE2)
    if label: title(c, label, pop(t, t - lt + 0.4, 0.3))

def outro(c, t, lt, sub=False):
    duga(c, t, lt + 20, True); c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    text_c(c, 'НАВІЩО ТУТ?', W / 2, 380, 130 * min(1, pop(t, t - lt + 0.2, 0.35)) + 1, FIRE2)
    F.label(c, W / 2, 560, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, t - lt + 1.0), 60)
    if sub:
        F.label(c, W / 2, 720, 'ПІДПИШИСЬ', pop(t, t - lt + 0.2), 76, WHITE, RED)
        F.label(c, W / 2, 850, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, t - lt + 0.6), 54, WHITE, RED)

UAPIN = dict(ch=(30.1, 51.39, 'ЧОРНОБИЛЬ-2'), mk=(31.99, 46.97, 'МИКОЛАЇВ'), lb=(30.65, 51.70, 'ЛЮБЕЧ-1'))
SHOTS = [
 ('Посеред Чорнобильської зони', duga, dict(sub='ЧОРНОБИЛЬСЬКА ЗОНА')),
 ('Вона вища', duga, dict(label='ВИЩА ЗА 30 ПОВЕРХІВ')),
 ('Тринадцять років ця', world, dict(label='13 РОКІВ У ЕФІРІ')),
 ('Люди не могли', radio, dict(knock=True)),
 ('А на радянських картах', mapsheet, {}),
 ('Сьогодні ми розповімо', duga, dict(night=True, label='ЗАСЕКРЕЧЕНО · «ДУГА»')),
 ('А наприкінці буде', Y.paper, dict(lines=['ГІПОТЕЗА:', '«ДУГА» І ЧАЕС', 'ДОКАЗІВ: —'], stamp_txt='???', stamp_t=2.6)),
 ('Розділ перший', Y.chapter, dict(n=1, name='СТУК В ЕФІРІ')),
 ('Липень тисяча', Y.date_card, dict(a='ЛИПЕНЬ', b='1976')),
 ('Холодна війна', Y.big_number, dict(val='1976', sub='ХОЛОДНА ВІЙНА · ТИСЯЧІ РАКЕТ З ОБОХ БОКІВ', col=RED)),
 ('І саме тоді радіоаматори', radio, dict(label='РАДІОАМАТОРИ ПО ВСЬОМУ СВІТУ')),
 ('Приблизно десять', radio, dict(knock=True, label='10 УДАРІВ НА СЕКУНДУ')),
 ('Звук стрибає', world, dict(label='ГЛУШИТЬ ЛІТАКИ Й КОРАБЛІ')),
 ('І він дуже', Y.big_number, dict(val='МЕГАВАТИ', sub='ЗА ОЦІНКАМИ ЗАХІДНИХ ФАХІВЦІВ')),
 ('Люди скаржаться', world, dict(label='ПЕЛЕНГАЦІЯ → СРСР', jam=False)),
 ('Радіоаматори дають', Y.big_number, dict(val='«ДЯТЕЛ»', sub='WOODPECKER BLANKER — ГЛУШИЛКА ДЯТЛА')),
 ('А Москва мовчить', Y.paper, dict(lines=['ЗАПИТИ: ОТРИМАНО', 'ВІДПОВІДЬ: —'], stamp_txt='МОВЧАННЯ', stamp_t=2.0)),
 ('Розділ другий', Y.chapter, dict(n=2, name='ЩО ШУКАЛИ НА ЗАХОДІ')),
 ('Чим був', radio, dict(label='ЧУТКИ', wave=0.6)),
 ('Нібито сигнал', Y.paper, dict(lines=['ВЕРСІЯ 1: ПОГОДА', 'ВЕРСІЯ 2: НАСТРІЙ ЛЮДЕЙ', 'ДОКАЗІВ: НЕМАЄ'], stamp_txt='ЧУТКИ', stamp_t=2.4)),
 ('Розвідки країн', Y.paper, dict(lines=['ОБ\'ЄКТ: РАДІОЛОКАТОР', 'КОД НАТО:', '«STEEL YARD»'], stamp_txt='НАТО', stamp_t=2.2, col=hx('2A5AA8'))),
 ('А у Сполучених', world, dict(label='США: ДОСЛІДЖЕННЯ FCC · 1988')),
 ('Але що саме', duga, dict(night=True, label='ЩО ВІН ШУКАВ?')),
 ('Розділ третій', Y.chapter, dict(n=3, name='БАЧИТИ ЗА ГОРИЗОНТ')),
 ('Звичайний радар', ionos, dict(label='ЗВИЧАЙНИЙ РАДАР — ДО ГОРИЗОНТУ')),
 ('Радянські інженери взяли', Y.paper, dict(lines=['ІДЕЯ: МИКОЛА КАБАНОВ', 'ПІСЛЯ ВІЙНИ', 'ВІДБИТИ ХВИЛІ ВІД НЕБА'], stamp_txt='ІДЕЯ', stamp_t=2.4, col=hx('1F8A4C'))),
 ('Короткі хвилі можна', ionos, dict(label='ВІДБИТТЯ ВІД ІОНОСФЕРИ')),
 ('Щоб упіймати', Y.big_number, dict(val='ГІГАНТИ', sub='ВЕЛЕТЕНСЬКІ АНТЕНИ І ВЕЛИЧЕЗНА ПОТУЖНІСТЬ', col=FIRE2)),
 ('Першу експериментальну', Y.map_ua, dict(pins=[UAPIN['mk']], k=58, ox=520, oy=230)),
 ('Її головним', Y.paper, dict(lines=['ГОЛОВНИЙ КОНСТРУКТОР:', 'ФРАНЦ КУЗЬМИНСЬКИЙ'], stamp_txt='ЦІЛКОМ ТАЄМНО', stamp_t=2.0)),
 ('І вона запрацювала', Y.big_number, dict(val='2 500 КМ', sub='ЗАПУСКИ З БАЙКОНУРА ПОМІТИЛИ')),
 ('Після цього вирішили', Y.map_far, dict(txt='КОМСОМОЛЬСЬК-НА-АМУРІ', year='ДРУГИЙ ВЕЛЕТЕНЬ')),
 ('А інший тут', Y.map_ua, dict(pins=[UAPIN['ch']], k=58, ox=520, oy=230)),
 ('Але іоносфера', ionos, dict(label='ІОНОСФЕРА МІНЛИВА', echo=False)),
 ('Розділ четвертий', Y.chapter, dict(n=4, name='МІСТО, ЯКОГО НЕМАЄ')),
 ('Посеред поліських', gate, dict(label='ЧОРНОБИЛЬ-2')),
 ('Тут жили', town, dict(label='ДОМИ · ШКОЛА · КЛУБ')),
 ('Але на мапах', mapsheet, dict(label='НА МАПАХ — НЕМАЄ')),
 ('Сама станція', duga, dict(label='РЯДИ СТАЛЕВИХ ВЕЖ')),
 ('Тут, у Чорнобилі', Y.map_ua, dict(pins=[UAPIN['ch'], UAPIN['lb']], k=58, ox=520, oy=230)),
 ('Саме звідти', duga, dict(night=True, label='ТУТ СЛУХАЛИ ВІДЛУННЯ')),
 ('Чому станцію', npp, dict(label='ПОРУЧ — АТОМНА СТАНЦІЯ')),
 ('Але документів', Y.paper, dict(lines=['ПРИЧИНА ВИБОРУ МІСЦЯ:', 'ДОКУМЕНТІВ: —'], stamp_txt='НЕВІДОМО', stamp_t=2.0)),
 ('Розділ п\'ятий', Y.chapter, dict(n=5, name='КВІТЕНЬ 1986')),
 ('Двадцять шостого квітня', npp, dict(smoke=True, label='26 КВІТНЯ 1986')),
 ('Чорнобиль-два опиняється', buses, dict(label='ЕВАКУАЦІЯ')),
 ('У школі лишаються', school, dict(label='НАЗАВЖДИ')),
 ('А в лісі', duga, dict(rusty=True, label='СТАНЦІЮ КИНУЛИ')),
 ('У грудні тисяча', radio, dict(wave=0.0, label='ГРУДЕНЬ 1989 · ТИША')),
 ('Експериментальну станцію під', Y.paper, dict(lines=['МИКОЛАЇВ — РОЗІБРАНО', 'ЛЮБЕЧ — ЗНЕСЕНО', 'ДАЛЕКИЙ СХІД — РОЗІБРАНО'], stamp_txt='ДЕМОНТАЖ', stamp_t=2.6)),
 ('А чорнобильська стіна', duga, dict(rusty=True, label='А ЦЯ — СТОЇТЬ')),
 ('Розділ шостий', Y.chapter, dict(n=6, name='ТАЄМНИЦЯ, ЯКА ЛИШИЛАСЯ')),
 ('У дві тисячі п', laurel, {}),
 ('Його герой', Y.paper, dict(lines=['ГІПОТЕЗА ХУДОЖНИКА:', 'АВАРІЯ ≈ ПРОВАЛ «ДУГИ»?', 'ПІДТВЕРДЖЕНЬ: НЕМАЄ'], stamp_txt='НЕ ДОВЕДЕНО', stamp_t=3.0)),
 ('Над об', duga, dict(night=True, label='ЗАЛИШАЮТЬСЯ ПИТАННЯ')),
 ('Після відомого', duga, dict(rusty=True, flashes=True, label='ТИСЯЧІ ТУРИСТІВ')),
 ('А в дві тисячі двадцять', Y.big_number, dict(val='2022', sub='ЗОНУ ЗАХОПИЛИ РОСІЙСЬКІ ВІЙСЬКА', col=RED)),
 ('Стіна і зараз', duga, dict(rusty=True, label='ІРЖАВА · МОВЧАЗНА')),
 ('А як думаєте', outro, {}),
 ('Коротку версію', outro, dict(sub=True)),
]
STARTS = [0.0] + [t_of(a) - 0.1 for a, _, _ in SHOTS[1:]]
assert all(b > a for a, b in zip(STARTS, STARTS[1:])), [(SHOTS[i][0], round(STARTS[i], 1)) for i in range(len(STARTS))]
STARTS.append(DUR + 1)
HITS = [t_of('Приблизно десять') + 0.3, t_of('А Москва мовчить') + 2.0, t_of('Двадцять шостого квітня') + 2.0, t_of('Його герой') + 3.0]

def draw_shot(c, t, i):
    a, fn, kw = SHOTS[i]; lt = t - STARTS[i]; fn(c, t, lt, **kw)

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    i = max(k for k in range(len(SHOTS)) if STARTS[k] <= t); lt = t - STARTS[i]
    z = 1.0 + 0.05 * eio(lt / 8); px = (1 if i % 2 else -1) * 20 * eio(lt / 8); shake = 0
    for h in HITS:
        if 0 <= t - h < 0.6: shake = 16 * (1 - (t - h) / 0.6)
    c.save(); c.translate(W / 2 + px + math.sin(t * 61) * shake, H / 2 + math.cos(t * 53) * shake); c.scale(z, z); c.translate(-W / 2, -H / 2)
    draw_shot(c, t, i); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32) * F.VIG + F.GRAIN[int(t * 24) % 6]
    if SHOTS[i][1] is Y.chapter and lt < 0.5: img *= lt / 0.5
    elif i > 0 and lt < 0.12: img = img * (1 - 0.35 * (1 - lt / 0.12)) + 255 * 0.35 * (1 - lt / 0.12)
    if t > DUR - 1.2: img *= max(0, (DUR - t) / 1.2)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    Y.captions_l(pil, t)
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render':
        I, N = int(sys.argv[2]), int(sys.argv[3]); NF = int(DUR * FPS); a, b = NF * I // N, NF * (I + 1) // N
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', f'part_{I}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done', I, a, b)
    elif len(sys.argv) > 1 and sys.argv[1] == 'chapters':
        for st, (a, fn, kw) in zip(STARTS, SHOTS):
            if fn is Y.chapter: print(f'{int(st // 60):02d}:{int(st % 60):02d}', kw['name'])
    else:
        for s in sys.argv[1:]:
            frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'y3_{s}.png'))
