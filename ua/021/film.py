"""Reel ua/021 — Duga over-the-horizon radar (Chornobyl-2), the "Russian Woodpecker" 1976–1989. No people harmed on screen.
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
T = dict(wall=t_of('У Чорнобильській'), maps=t_of('А на радянських'), camp=t_of('піонерський'), y76=t_of('Тисяча'), july=t_of('Липень'),
         hams=t_of('Радіоаматори'), knock=t_of('Стук'), ten=t_of('Десять'), jam=t_of('Він глушить'), dyat=t_of('Звук прозвали'),
         nobody=t_of('Звідки'), silent=t_of('А Радянський'), mean=t_of('Тим часом'), ch2=t_of('Чорнобиль-два'), nomap=t_of('Без жодної'),
         why=t_of('Але навіщо'), nocamp=t_of('Бо ніякого'), duga=t_of('Там стояла'), ants=t_of('Сотні'), see=t_of('Вона мала'),
         over=t_of('ще за горизонтом'), y13=t_of('Саме вона'), apr=t_of('А потім'), evac=t_of('Військове містечко евакуювали'),
         drop=t_of('Станцію кинули'), dec=t_of('А в грудні'), today=t_of('Сьогодні'), rust=t_of('Іржава'), ask=t_of('Як думаєте'),
         sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); STEEL = hx('5B6470'); RUST = hx('7A4A2A')
GREEN = hx('7CFF6B')

def sky(c, top, bot, h=H):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def forest(c, y, col, t, seed=1, h=220, sway=1.0):
    rnd = np.random.RandomState(seed); x = -40
    while x < W + 60:
        hh = h * (0.6 + 0.6 * rnd.rand()); ww = 50 + 40 * rnd.rand(); sw = math.sin(t * 0.8 + x * 0.01) * 6 * sway
        c.move_to(x - ww / 2, y); c.line_to(x + sw, y - hh); c.line_to(x + ww / 2, y); c.close_path(); fill(c, col)
        x += ww * 0.55
    c.rectangle(0, y - 2, W, H - y + 2); fill(c, col)

def fog(c, t, y, a=0.25, seed=2):
    rnd = np.random.RandomState(seed)
    for i in range(8):
        x = (rnd.rand() * W + t * (15 + 10 * rnd.rand())) % (W + 600) - 300; yy = y + rnd.rand() * 160 - 80
        g = cairo.RadialGradient(x, yy, 0, x, yy, 360); g.add_color_stop_rgba(0, 0.8, 0.85, 0.9, a); g.add_color_stop_rgba(1, 0.8, 0.85, 0.9, 0)
        c.set_source(g); c.paint()

def array(c, x0, y0, w, h, col, t, lights=True, a=1.0, ncol=26):
    """Duga antenna wall: lattice towers + horizontal bars + diagonal elements"""
    c.set_source_rgba(*col, a); c.set_line_width(max(2.5, w / 380))
    for i in range(ncol + 1):
        x = x0 + w * i / ncol; c.move_to(x, y0); c.line_to(x, y0 - h); c.stroke()
    for j in range(13):
        y = y0 - h * j / 12; c.move_to(x0, y); c.line_to(x0 + w, y); c.stroke()
    c.set_source_rgba(*col, a * 0.8); c.set_line_width(max(1.5, w / 800))
    for i in range(ncol):
        for j in range(12):
            xa = x0 + w * i / ncol; xb = x0 + w * (i + 1) / ncol; ya = y0 - h * j / 12; yb = y0 - h * (j + 1) / 12
            c.move_to(xa, ya); c.line_to(xb, yb); c.move_to(xb, ya); c.line_to(xa, yb)
    c.stroke()
    if lights:
        for i in range(0, ncol + 1, 4):
            on = 0.5 + 0.5 * math.sin(t * 4 + i)
            circle(c, x0 + w * i / ncol, y0 - h - 6, 7, (1, 0.15, 0.1), a * on)

def waves(c, x, y, t, col, n=6, sp=260, maxr=900, w=4, a=0.6):
    for i in range(n):
        r = ((t * sp + i * maxr / n) % maxr)
        c.set_line_width(w); c.set_source_rgba(*col, a * (1 - r / maxr)); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()

def radio(c, x, y, s, t, wave=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -330, -200, 660, 400, 30); fill(c, hx('3A2A1E')); rrect(c, -300, -170, 380, 200, 14); fill(c, hx('0E1A12'))
    c.set_line_width(4); c.set_source_rgba(*GREEN, 0.9); c.move_to(-290, -70)
    for k in range(73):
        xx = -290 + k * 5; ph = (xx / 37 + t * 10) % 1
        yy = -70 - (wave * 70 * math.exp(-ph * 9) * math.sin(ph * 60) if wave > 0 else 0) + (np.random.rand() - 0.5) * 6
        c.line_to(xx, yy)
    c.stroke()
    for i in range(6): circle(c, 200, -110 + i * 0, 0, WHITE)
    circle(c, 210, -80, 70, hx('22180F')); circle(c, 210, -80, 50, hx('C9A46A'))
    c.save(); c.translate(210, -80); c.rotate(t * 0.4); c.rectangle(-4, -50, 8, 30); fill(c, hx('22180F')); c.restore()
    for k in range(9): c.rectangle(-300 + k * 42, 60, 30, 110); fill(c, hx('2A1E15'))
    c.restore()

def world(c, t, a=1.0):
    c.set_source_rgba(0.12, 0.2, 0.18, a)
    for (x, y, rx, ry) in [(250, 820, 210, 160), (330, 1100, 110, 190), (620, 760, 230, 130), (640, 980, 120, 170), (860, 820, 200, 150), (920, 1150, 90, 70)]:
        c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()

def plane(c, x, y, s, col=WHITE, a=1.0):
    c.save(); c.translate(x, y); S(c, s); c.set_source_rgba(*col, a)
    c.move_to(-40, 0); c.line_to(40, 0); c.set_line_width(10); c.stroke()
    c.move_to(-5, 0); c.line_to(-20, -40); c.line_to(5, -40); c.line_to(15, 0); c.close_path(); c.fill()
    c.move_to(-5, 0); c.line_to(-20, 40); c.line_to(5, 40); c.line_to(15, 0); c.close_path(); c.fill(); c.restore()

def ship(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); S(c, s); c.set_source_rgba(1, 1, 1, a)
    c.move_to(-60, 0); c.line_to(60, 0); c.line_to(40, 25); c.line_to(-40, 25); c.close_path(); c.fill()
    c.rectangle(-15, -30, 30, 30); c.fill(); c.restore()

def static(c, t, a=0.12):
    rnd = np.random.RandomState(int(t * 30))
    for i in range(140):
        c.rectangle(rnd.rand() * W, rnd.rand() * H, 2 + rnd.rand() * 40, 2); fill(c, WHITE, a * rnd.rand())

def mapsheet(c, t, x, y, s, crossed=0.0, blank=False):
    c.save(); c.translate(x, y); S(c, s); c.rotate(-0.04)
    rrect(c, -380, -480, 760, 960, 12); fill(c, hx('D9CBA3'))
    c.set_source_rgba(0.35, 0.45, 0.3, 0.6)
    for k in range(9):
        c.set_line_width(3); c.move_to(-380, -400 + k * 100); c.curve_to(-120, -440 + k * 100, 120, -360 + k * 100, 380, -410 + k * 100); c.stroke()
    c.set_source_rgba(0.2, 0.35, 0.7, 0.8); c.set_line_width(10); c.move_to(250, -480); c.curve_to(150, -100, 330, 150, 200, 480); c.stroke()
    for (px, py) in [(-260, -250), (-150, 280), (120, -330)]: circle(c, px, py, 12, hx('3A3A3A'))
    text_c(c, 'Копачі', -260, -205, 30, hx('3A3A3A')); text_c(c, 'Діброва', -150, 325, 30, hx('3A3A3A'))
    if not blank:
        c.move_to(-20, 40); c.line_to(-70, 120); c.line_to(30, 120); c.close_path(); fill(c, hx('2E6B2E'))
        text_c(c, 'піонерський табір', -20, 170, 34, hx('2E2E2E'))
    if crossed > 0:
        c.set_line_width(16); c.set_source_rgba(*RED, 0.9)
        c.move_to(-200, 20); c.line_to(-200 + 360 * crossed, 20 + 180 * crossed); c.stroke()
        if crossed > 0.5: c.move_to(160, 20); c.line_to(160 - 360 * (crossed - 0.5) * 2, 20 + 180 * (crossed - 0.5) * 2); c.stroke()
    c.restore()

def topshade(c, h=700, a=0.55):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, h); c.fill()

def dusk_wall(c, t, k=0.0, h=900, rusty=False):
    sky(c, hx('2A3446'), hx('9A8E7A')) if not rusty else sky(c, hx('1C2026'), hx('5E6670')); fog(c, t, 900, 0.08)
    w = 2600; x0 = W / 2 - w / 2 - 300 * k
    c.save(); c.set_line_width(1)
    array(c, x0, 1350, w, h, hx('C2733C') if rusty else hx('0A0C10'), t, lights=not rusty)
    c.restore(); forest(c, 1370, hx('080C0A'), t, 3, 200); fog(c, t, 1380, 0.12, 4)

def scene0(c, t):                 # steel wall in the zone + map says pioneer camp
    lt = t - SCENES[0]
    if t < T['maps']:
        dusk_wall(c, t, lt / 8, 700 + 260 * eio(lt / 6)); topshade(c)
        F.label(c, W / 2, 300, 'ЧОРНОБИЛЬСЬКА ЗОНА', pop(t, 0.3), 64)
        F.label(c, W / 2, 420, 'ВИЩА ЗА 30 ПОВЕРХІВ', pop(t, T['wall'] + 3.2), 56, ORANGE)
    else:
        sky(c, hx('201A14'), hx('0E0B08')); mapsheet(c, t, W / 2, 1000, 1.0 + 0.08 * eio((t - T['maps']) / 5))
        F.label(c, W / 2, 330, 'НА РАДЯНСЬКИХ КАРТАХ', pop(t, T['maps'] + 0.2), 60)
        F.stamp(c, W / 2, 1030, pop(t, T['camp'] + 0.2, 0.3), 'ТАБІР?', RED, 70, 0.06)

def scene1(c, t):                 # July 1976: radio hams hear knocking
    sky(c, hx('14100C'), hx('2A2018')); k = 1.0 if t > T['knock'] else 0.2
    radio(c, W / 2, 1050, 1.25, t, k)
    if t > T['knock']:
        for i in range(3):
            s = pop(t, T['knock'] + i * 0.45, 0.25)
            if s > 0: text_c(c, 'СТУК!', 260 + i * 280, 640 + (i % 2) * 70, 70 * min(s, 1.2), ORANGE)
        waves(c, W / 2, 1050, t, GREEN, 5, 300, 900, 3, 0.35)
    F.typewriter(c, '1976 · ЛИПЕНЬ', W / 2, 330, 72, WHITE, t, T['y76'], 10)
    if t > T['ten']: F.label(c, W / 2, 1450, '10 УДАРІВ НА СЕКУНДУ', pop(t, T['ten'] + 0.2), 58, WHITE, RED)

def scene2(c, t):                 # jamming the world + "woodpecker", USSR silent
    lt = t - SCENES[2]; sky(c, hx('0B1418'), hx('122028')); world(c, t)
    waves(c, 640, 780, t, (1, 0.3, 0.2), 7, 380, 1300, 5, 0.55)
    for (x, y, s) in [(260, 600, 0.9), (880, 1050, 0.8)]: plane(c, x + math.sin(t * 2 + x) * 8, y, s, WHITE, 0.8)
    ship(c, 470, 1300, 1.0, 0.8); static(c, t, 0.10 * clamp((t - T['jam']) / 0.5))
    F.label(c, W / 2, 300, 'ГЛУШИТЬ ЛІТАКИ Й КОРАБЛІ', pop(t, T['jam'] + 0.5), 56)
    F.label(c, W / 2, 420, '«РОСІЙСЬКИЙ ДЯТЕЛ»', pop(t, T['dyat'] + 0.9), 70, ORANGE)
    F.stamp(c, W / 2, 1500, pop(t, T['silent'] + 0.4, 0.3), 'СРСР МОВЧИТЬ', RED, 70)

def scene3(c, t):                 # closed town Chornobyl-2 in Polissia forests
    lt = t - SCENES[3]; sky(c, hx('17201E'), hx('3D4A44')); fog(c, t, 800, 0.2)
    forest(c, 1050, hx('1B2A24'), t, 5, 200); forest(c, 1250, hx('0F1A16'), t, 6, 260)
    c.save(); c.translate(W / 2, 1380); S(c, 1 + 0.15 * eio(lt / 8))
    c.rectangle(-420, -260, 60, 300); fill(c, hx('2A2E2C')); c.rectangle(360, -260, 60, 300); fill(c, hx('2A2E2C'))
    c.rectangle(-360, -230, 720, 220); fill(c, hx('3C4A3E'))
    for k in range(9): c.rectangle(-360 + k * 80, -230, 8, 220); fill(c, hx('2A332C'))
    star(c, 0, -120, 60, RED); c.restore(); fog(c, t, 1350, 0.25, 7); topshade(c)
    F.label(c, W / 2, 300, 'ЗАКРИТЕ МІСТЕЧКО', pop(t, T['mean'] + 3.0), 62)
    F.label(c, W / 2, 420, 'ЧОРНОБИЛЬ-2', pop(t, T['ch2'] + 0.1), 80, ORANGE)
    if t > T['nomap']: F.stamp(c, W / 2, 600, pop(t, T['nomap'] + 0.3, 0.3), 'НЕМАЄ НА МАПІ', RED, 58, 0.05)

def scene4(c, t):                 # why hide a children's camp? -> no camp
    sky(c, hx('201A14'), hx('0E0B08'))
    mapsheet(c, t, W / 2, 1000, 1.05 + 0.05 * math.sin(t), crossed=clamp((t - T['nocamp'] - 0.4) / 1.0))
    text_c(c, 'НАВІЩО?', W / 2, 360, 110 * min(1, pop(t, T['why'] + 0.3, 0.35)) + 1, ORANGE)

def scene5(c, t):                 # Duga revealed
    lt = t - SCENES[5]; sh = 10 * max(0, 1 - lt / 0.6) * math.sin(t * 60)
    c.save(); c.translate(sh, 0); dusk_wall(c, t, -0.4 + lt / 10, 980); c.restore()
    c.set_source_rgba(1, 1, 1, 0.5 * max(0, 1 - lt / 0.3)); c.paint(); topshade(c)
    F.label(c, W / 2, 300, 'РЛС «ДУГА»', pop(t, T['duga'] + 0.6), 86, ORANGE)
    F.label(c, W / 2, 430, 'СОТНІ МЕТРІВ АНТЕН', pop(t, T['ants'] + 0.2), 56)

def scene6(c, t):                 # sees missile launches beyond the horizon
    lt = t - SCENES[6]; sky(c, hx('05080C'), hx('101A22'))
    c.save(); c.translate(W / 2, 2900); c.set_source_rgb(*hx('0F1F18')); c.arc(0, 0, 1700, 0, 2 * math.pi); c.fill(); c.restore()
    array(c, 120, 1240, 260, 180, hx('2A3038'), t, True, 1, 10)
    for i in range(5):
        r = ((t * 500 + i * 300) % 1500)
        c.set_line_width(5); c.set_source_rgba(1, 0.3, 0.2, 0.7 * (1 - r / 1500)); c.arc(250, 1150, r, -1.25, -0.25); c.stroke()
    k = clamp((t - T['see'] - 1.5) / 3)
    for j, x in enumerate([820, 930]):
        y = 1300 - 500 * k - j * 40
        if k > 0:
            c.set_line_width(6); c.set_source_rgba(1, 0.8, 0.4, 0.8); c.move_to(x, 1300); c.line_to(x - 20 * k, y); c.stroke()
            circle(c, x - 20 * k, y, 12, WHITE)
    text_c(c, 'США', 880, 1360, 44, hx('9AA6B2'))
    F.label(c, W / 2, 300, 'ЗАПУСК РАКЕТ', pop(t, T['see'] + 1.0), 64)
    F.label(c, W / 2, 420, 'ЗА ГОРИЗОНТОМ', pop(t, T['over'] + 0.2), 64, ORANGE)
    if t > T['y13']:
        c.set_source_rgba(0, 0, 0, 0.6 * clamp((t - T['y13']) / 0.4)); c.paint()
        F.label(c, W / 2, 900, '13 РОКІВ У ЕФІРІ', pop(t, T['y13'] + 0.3), 74, WHITE, RED)
        waves(c, W / 2, 900, t, (1, 0.4, 0.2), 6, 300, 1100, 4, 0.4)

def npp(c, x, y, s, col):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-300, -220, 600, 220); fill(c, col); c.rectangle(-40, -520, 80, 300); fill(c, col)
    for k in range(5): c.rectangle(-40, -520 + k * 60, 80, 10); fill(c, hx('6B2020'))
    c.restore()

def scene7(c, t):                 # 1986: neighbour NPP explodes; town evacuated; station abandoned
    lt = t - SCENES[7]; sky(c, hx('2A1410'), hx('5A3020')); fog(c, t, 900, 0.18)
    npp(c, 700, 1250, 1.1, hx('120C0A'))
    g = clamp((t - T['apr'] - 2.2) / 0.6)
    if g > 0:
        for i in range(6):
            ph = (t * 0.25 + i / 6) % 1
            c2 = cairo.RadialGradient(620 + 40 * math.sin(i), 1000 - ph * 700, 0, 620, 1000 - ph * 700, 120 + 200 * ph)
            c2.add_color_stop_rgba(0, 0.25, 0.2, 0.2, 0.55 * g * (1 - ph)); c2.add_color_stop_rgba(1, 0.2, 0.2, 0.2, 0); c.set_source(c2); c.paint()
    array(c, -200, 1300, 700, 320, hx('0E1012'), t, False, 1, 12)
    forest(c, 1330, hx('0A0E0C'), t, 8, 160)
    F.typewriter(c, 'КВІТЕНЬ 1986', W / 2, 330, 72, WHITE, t, T['apr'] + 0.3, 10)
    if t > T['evac']:
        for i in range(4):
            x = (1200 - (t - T['evac']) * 260 - i * 230)
            if -200 < x < W + 200:
                rrect(c, x - 90, 1480, 180, 80, 14); fill(c, hx('C9A23A')); circle(c, x - 55, 1565, 18, hx('111111')); circle(c, x + 55, 1565, 18, hx('111111'))
        F.label(c, W / 2, 450, 'ЕВАКУАЦІЯ', pop(t, T['evac'] + 0.4), 60, ORANGE)
    F.trefoil(c, 900, 700, 80 * pop(t, T['apr'] + 2.4, 0.4), 0.9)
    if t > T['drop']: F.stamp(c, W / 2, 1100, pop(t, T['drop'] + 0.2, 0.3), 'КИНУЛИ', RED, 80)

def scene8(c, t):                 # Dec 1989: woodpecker goes silent
    sky(c, hx('100D0A'), hx('1E1812')); k = max(0.0, 1 - clamp((t - T['dec'] - 2.0) / 1.0))
    radio(c, W / 2, 1050, 1.25, t, k)
    F.typewriter(c, 'ГРУДЕНЬ 1989', W / 2, 330, 72, WHITE, t, T['dec'] + 0.3, 10)
    if k < 0.5: F.label(c, W / 2, 1450, 'ТИША', pop(t, T['dec'] + 3.0), 80, ORANGE)

def scene9(c, t):                 # today: rusty wall in the forest
    lt = t - SCENES[9]; dusk_wall(c, t, 0.3 - lt / 9, 950, rusty=True)
    for i in range(5):
        x = (t * 90 + i * 220) % (W + 200) - 100; y = 520 + 40 * math.sin(t * 2 + i)
        c.set_line_width(4); c.set_source_rgba(0.05, 0.05, 0.05, 0.9); c.move_to(x - 18, y - 8); c.line_to(x, y); c.line_to(x + 18, y - 8); c.stroke()
    topshade(c)
    F.label(c, W / 2, 300, 'СЬОГОДНІ', pop(t, T['today'] + 0.2), 66)
    F.label(c, W / 2, 420, 'ІРЖАВА · МОВЧАЗНА', pop(t, T['rust'] + 0.1), 60, ORANGE)

def scene10(c, t):                # question + subscribe
    dusk_wall(c, t, 0.0, 950, rusty=True); c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    text_c(c, 'НАВІЩО ТУТ?', W / 2, 620, 100 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 780, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 3.0), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['y76'], T['jam'], T['mean'], T['why'], T['duga'], T['see'], T['apr'], T['dec'], T['today'], T['ask'], DUR + 1]
HITS = [T['camp'] + 0.2, T['knock'], T['silent'] + 0.4, T['duga'] + 0.1, T['drop'] + 0.2]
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
