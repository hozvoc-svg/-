"""Long video yt/004 — battleship Novorossiysk, Sevastopol 29.10.1955. HORIZONTAL 1920x1080. Reuses yt/001 + ua/028 helpers.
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
N = _load('ua028', os.path.join(HERE, '..', '..', 'ua', '028', 'film.py'))
F = Y.F
os.chdir(HERE)
t_raw, DUR = load_timing('align.json')
_text = ''.join(json.load(open('align.json'))['characters'])
def t_of(p):
    assert p in _text, p
    return t_raw(p)
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; FIRE2 = F.FIRE2; S = F.S; ORANGE = (1, 178 / 255, 56 / 255)
title = Y.title
WY = 800

def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def stars(c, t, n=90):
    rnd = np.random.RandomState(4)
    for i in range(n): circle(c, rnd.rand() * W, rnd.rand() * WY * 0.7, 1.5 + rnd.rand() * 2, WHITE, 0.3 + 0.5 * abs(math.sin(t + i)))

def bay(c, t, y=WY, lights=True, col=hx('0E2238')):
    c.rectangle(0, y - 90, W, 90); fill(c, hx('0A0E14'))
    if lights:
        for k in range(46): c.rectangle(20 + k * 41, y - 30 - (k * 37) % 50, 8, 8); fill(c, (1, 0.82, 0.45), 0.5 + 0.4 * math.sin(t + k))
    c.rectangle(0, y, W, H - y); fill(c, col)
    for k in range(30):
        xx = (k * 83 + t * 20) % (W + 120) - 60; c.rectangle(xx, y + 14 + (k % 6) * 30, 60, 4); fill(c, (1, 0.85, 0.5), 0.2)

def night(c, t, day=False):
    if day: sky(c, hx('6A88A8'), hx('E0C8A0'))
    else: sky(c, hx('03060E'), hx('1A2840')); stars(c, t)

def ship_scene(c, t, lt, label=None, sub=None, day=False, ensign=None, name=None, boom=None, tilt=0.0, hole=0.0, crew=False, x=960, s=1.15, lit=True):
    night(c, t, day); bay(c, t, lights=not day)
    sy = WY + 10 + 40 * tilt
    c.save(); c.translate(x, sy); c.rotate(0.12 * tilt); c.translate(-x, -sy)
    N.ship(c, x, sy, s, t, lit=lit, name=name, ensign=ensign, hole=hole)
    if crew:
        for k in range(16): Y.figure(c, x - 560 * s + k * 22, sy - 60 * s, 0.32, t)
    c.restore()
    c.rectangle(0, sy + 40, W, H - sy - 40); fill(c, hx('0E2238'), 0.85)
    if boom is not None: N.splash(c, x + 430 * s, sy + 30, clamp((t - boom) / 2.4))
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))
    if sub: F.label(c, W / 2, 230, sub, pop(t, t - lt + 1.0), 44, WHITE, RED)

def hull_up(c, t, lt, label=None, sub=None, knock=False, cut=0.0, divers=False):
    night(c, t); bay(c, t)
    c.save(); c.translate(960, WY + 30)
    c.move_to(-560, 0); c.curve_to(-420, -120, 420, -120, 560, 0); c.close_path(); fill(c, hx('6A3A30'))
    c.move_to(-560, 0); c.curve_to(-420, -60, 420, -60, 560, 0); c.close_path(); fill(c, hx('4A2A24'))
    c.restore()
    c.rectangle(0, WY + 30, W, H); fill(c, hx('0E2238'), 0.9)
    if knock:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1; c.set_line_width(4); c.set_source_rgba(1, 0.85, 0.4, 0.8 * (1 - ph))
            c.arc(960, WY - 40, 40 + 260 * ph, math.pi, 2 * math.pi); c.stroke()
        F.label(c, 960, WY - 160, 'ТУК · ТУК · ТУК', pop(t, t - lt + 0.8), 46, ORANGE)
    if cut > 0:
        k = clamp((t - (t - lt) - 0.5) / 3.0); x0 = 760
        for i in range(8): circle(c, x0 + 400 * k + math.sin(t * 40 + i) * 14, WY - 70 + math.cos(t * 33 + i) * 14, 4, (1, 0.9, 0.5), 0.9)
        c.set_line_width(6); c.set_source_rgb(1, 0.6, 0.2); c.move_to(x0, WY - 70); c.line_to(x0 + 400 * k, WY - 70); c.stroke()
    if divers:
        for k in range(2): diver(c, 700 + k * 420 + 40 * math.sin(t * 0.6 + k), 900, 1.0, t)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))
    if sub: F.label(c, W / 2, 230, sub, pop(t, t - lt + 1.0), 44, WHITE, RED)

def diver(c, x, y, s, t, charge=False):
    c.save(); c.translate(x, y); S(c, s); col = hx('0A0E12')
    rrect(c, -110, -26, 220, 52, 26); fill(c, col); circle(c, 130, -6, 30, col)
    rrect(c, -60, -56, 110, 30, 12); fill(c, hx('3A4A5A'))
    for sgn in (-1, 1):
        c.save(); c.translate(-110, 10 * sgn); c.rotate(0.3 * math.sin(t * 4 + sgn)); c.move_to(0, 0); c.line_to(-90, -20 * sgn); c.line_to(-90, 20 * sgn); c.close_path(); fill(c, col); c.restore()
    if charge: rrect(c, 160, 10, 80, 40, 6); fill(c, hx('6A5A3A'))
    c.restore()
    for k in range(4):
        ph = (t * 0.6 + k / 4) % 1; circle(c, x + 120 * s, y - 40 - ph * 260, 5 + k, WHITE, 0.3 * (1 - ph))

def underwater(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('1E4A6A')); g.add_color_stop_rgb(1, *hx('081420')); c.set_source(g); c.paint()
    c.move_to(0, 900)
    for x in range(0, W + 60, 60): c.line_to(x, 900 + 18 * math.sin(x * 0.02))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3A3424'))

def seabed_mine(c, t, lt, label=None, sub=None, n=1):
    underwater(c, t)
    for k in range(n): N.mine(c, 960 + (k - (n - 1) / 2) * 360, 700 + (k % 2) * 60, 0.9 if k == 0 else 0.6, t + k)
    c.rectangle(0, 0, W, 90); fill(c, hx('2A3440'), 0.9)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3), y=170)
    if sub: F.label(c, W / 2, 280, sub, pop(t, t - lt + 1.0), 44, WHITE, RED)

def frogmen(c, t, lt, label=None):
    underwater(c, t); c.rectangle(560, 0, 900, 120); fill(c, hx('3A424C'))
    diver(c, 400 + 400 * eio(clamp(lt / 8)), 480, 1.7, t, charge=True); diver(c, 150 + 400 * eio(clamp(lt / 8)), 700, 1.4, t + 1)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3), y=200)

def crack(c, t, lt, label=None):
    night(c, t); bay(c, t)
    N.ship(c, 960, WY + 10, 1.15, t)
    k = clamp((lt - 0.6) / 1.2); x = 960 + 430 * 1.15
    c.set_line_width(10); c.set_source_rgb(1, 0.6, 0.2)
    c.move_to(x, WY + 80); c.line_to(x - 20, WY + 80 - 80 * k); c.line_to(x + 15, WY + 80 - 140 * k); c.line_to(x - 10, WY + 80 - 210 * k); c.stroke()
    c.rectangle(0, WY + 50, W, H); fill(c, hx('0E2238'), 0.85)
    for i, s in enumerate(['ДНИЩЕ', 'ПАЛУБИ', 'ВЕРХНЯ ПАЛУБА']):
        if k > i / 3: F.label(c, x + 300, WY + 40 - i * 90, s, pop(t, t - lt + 0.6 + i * 0.4), 34, WHITE, RED)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def clock_scene(c, t, lt, h, m, label):
    Y.dark(c, hx('0B0E14'))
    x, y, r = 960, 560, 260
    circle(c, x, y, r, WHITE); c.set_line_width(10); c.set_source_rgb(*INK); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    for k in range(12): a = k / 12 * 2 * math.pi; c.move_to(x + r * 0.85 * math.sin(a), y - r * 0.85 * math.cos(a)); c.line_to(x + r * 0.95 * math.sin(a), y - r * 0.95 * math.cos(a)); c.stroke()
    mm = m + min(1, lt / 3) * 0.5; ah = ((h % 12) + mm / 60) / 12 * 2 * math.pi; am = mm / 60 * 2 * math.pi
    c.set_line_width(16); c.move_to(x, y); c.line_to(x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah)); c.stroke()
    c.set_line_width(9); c.set_source_rgb(*RED); c.move_to(x, y); c.line_to(x + r * 0.8 * math.sin(am), y - r * 0.8 * math.cos(am)); c.stroke()
    title(c, label, pop(t, t - lt + 0.3, 0.3), y=150)

def memorial(c, t, lt, label=None):
    Y.dark(c, hx('0A0B10'))
    N.anchor(c, 960, 560, 1.1, 0.9)
    for k in range(9): N.candle(c, 560 + k * 100, 980, t + k, 1.0)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3), y=110)

def newspaper(c, t, lt, label=None):
    Y.dark(c, hx('15110D')); N.paper(c, 960, 560, 1.0, t)
    if label: F.label(c, 1500, 300, label, pop(t, t - lt + 1.0), 48, WHITE, RED)

def versions(c, t, lt, hi=None):
    Y.dark(c, hx('0B0D12'))
    items = [('МІНА', hx('2A5AA8')), ('ПЛАВЦІ', hx('2A8A3A')), ('ВИБУХІВКА', RED)]
    for i, (s, col) in enumerate(items):
        if lt > 0.4 + i * 0.5:
            sc = min(1, pop(t, t - lt + 0.4 + i * 0.5, 0.3)) * (1.12 if hi == i else 0.92)
            N.card(c, 420 + i * 540, 540, sc * 1.1, s, col, (i - 1) * 0.05)
    text_c(c, '???', W / 2, 820, 90, FIRE2)

def outro(c, t, lt, sub=False):
    ship_scene(c, t, lt + 20); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    text_c(c, 'ЩО ПІДІРВАЛО ЛІНКОР?', W / 2, 330, 104 * min(1, pop(t, t - lt + 0.2, 0.35)) + 1, FIRE2)
    F.label(c, W / 2, 500, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, t - lt + 1.0), 60)
    if sub:
        F.label(c, W / 2, 680, 'ПІДПИШИСЬ', pop(t, t - lt + 0.2), 76, WHITE, RED)
        F.label(c, W / 2, 810, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, t - lt + 0.6), 54, WHITE, RED)

SEV = (33.52, 44.6, 'СЕВАСТОПОЛЬ')
SHOTS = [
 ('Ніч', ship_scene, dict(sub='СЕВАСТОПОЛЬСЬКА БУХТА')),
 ('На борту', ship_scene, dict(label='ПОНАД 1 000 ЛЮДЕЙ НА БОРТУ', x=900)),
 ('О пів на другу', clock_scene, dict(h=1, m=30, label='01:30')),
 ('За кілька годин', hull_up, dict(label='ДОГОРИ ДНОМ')),
 ('А всередині', hull_up, dict(knock=True)),
 ('Офіційна причина', Y.paper, dict(lines=['ПРИЧИНА: ВСТАНОВЛЕНО', 'СУПЕРЕЧКИ: 70 РОКІВ'], stamp_txt='???', stamp_t=2.4)),
 ('Сьогодні ми', ship_scene, dict(label='ЛІНКОР «НОВОРОСІЙСЬК»', name='НОВОРОСІЙСЬК')),
 ('Розділ перший', Y.chapter, dict(n=1, name='КОРАБЕЛЬ З ЧУЖИМ ІМЕНЕМ')),
 ('Цей лінкор', ship_scene, dict(day=True, ensign='it', label='ІТАЛІЯ · ДО 1914', lit=False)),
 ('І звали', ship_scene, dict(day=True, ensign='it', name='GIULIO CESARE', label='«ДЖУЛІО ЧЕЗАРЕ»', lit=False)),
 ('Він пройшов', Y.big_number, dict(val='2 ВІЙНИ', sub='ПІД ІТАЛІЙСЬКИМ ПРАПОРОМ')),
 ('Після Другої', Y.paper, dict(lines=['ІТАЛІЯ ВІДДАЄ ФЛОТ', 'ПЕРЕМОЖЦЯМ', 'ЛІНКОР → СРСР'], stamp_txt='РЕПАРАЦІЇ', stamp_t=2.4)),
 ('У тисяча дев', ship_scene, dict(day=True, ensign='su', name='НОВОРОСІЙСЬК', label='1949 · НОВЕ ІМ\'Я')),
 ('Корабель був старий', Y.big_number, dict(val='ФЛАГМАН', sub='НАЙБІЛЬШИЙ КОРАБЕЛЬ ЧОРНОМОРСЬКОГО ФЛОТУ')),
 ('В Італії цю', Y.paper, dict(lines=['РЕАКЦІЯ В ІТАЛІЇ:', '«ПРИНИЖЕННЯ»'], stamp_txt='ЗАПАМ\'ЯТАЙТЕ', stamp_t=2.6, col=hx('2A8A3A'))),
 ('Розділ другий', Y.chapter, dict(n=2, name='НІЧ НА 29 ЖОВТНЯ')),
 ('Двадцять восьмого', Y.date_card, dict(a='28 ЖОВТНЯ', b='1955')),
 ('стає на якір', Y.map_ua, dict(pins=[SEV], k=58, ox=520, oy=230)),
 ('Частина офіцерів', ship_scene, dict(label='НА БОРТУ — МОЛОДІ МАТРОСИ', crew=False)),
 ('О першій годині', ship_scene, dict(boom=0, label='01:30 · ВИБУХ')),
 ('Вибух пробиває', crack, dict(label='НАСКРІЗЬ')),
 ('У носових', memorial, dict(label='ЗАГИНУЛИ, НЕ ПРОКИНУВШИСЬ')),
 ('У пробоїну', ship_scene, dict(hole=1.0, tilt=0.3, label='ВОДА В ПРОБОЇНІ')),
 ('Розділ третій', Y.chapter, dict(n=3, name='ТРИ ГОДИНИ')),
 ('Те, що сталося', ship_scene, dict(hole=1.0, tilt=0.4)),
 ('Корабель не тонув', Y.big_number, dict(val='≈ 3 ГОДИНИ', sub='ЧАС, ЩОБ УРЯТУВАТИ ЛЮДЕЙ')),
 ('Але командування', Y.paper, dict(lines=['РІШЕННЯ:', 'РЯТУВАТИ КОРАБЕЛЬ'], stamp_txt='НАКАЗ', stamp_t=2.0)),
 ('А сотні матросів, які', ship_scene, dict(hole=1.0, tilt=0.5, crew=True, label='ШИКУЮТЬ НА КОРМІ')),
 ('Вони стояли', ship_scene, dict(hole=1.0, tilt=0.6, crew=True, label='ЧЕКАЮТЬ НАКАЗУ')),
 ('Тим часом', ship_scene, dict(hole=1.0, tilt=0.9, label='КРЕН РОСТЕ')),
 ('О четвертій', clock_scene, dict(h=4, m=15, label='04:15')),
 ('Люди на палубі', hull_up, dict(label='ХОЛОДНА ЖОВТНЕВА ВОДА')),
 ('А сотні матросів залишилися', hull_up, dict(label='СОТНІ — ВСЕРЕДИНІ')),
 ('Розділ четвертий', Y.chapter, dict(n=4, name='СТУК ІЗ ГЛИБИНИ')),
 ('Над водою', hull_up, dict(label='НАД ВОДОЮ — ЛИШЕ ДНИЩЕ')),
 ('І з цього', hull_up, dict(knock=True)),
 ('Рятувальники прорізали', hull_up, dict(cut=1.0, label='ПРОРІЗАЛИ ДНИЩЕ')),
 ('Ще двох', hull_up, dict(divers=True, label='ВОДОЛАЗИ')),
 ('Усього після', Y.big_number, dict(val='9', sub='ВРЯТОВАНИХ ПІСЛЯ ПЕРЕКИДАННЯ', col=FIRE2)),
 ('Водолази розповідали', hull_up, dict(knock=True, label='СТУКІТ — КІЛЬКА ДНІВ')),
 ('А першого листопада', Y.date_card, dict(a='1 ЛИСТОПАДА', b='ЗВУКИ ЗАТИХЛИ')),
 ('Загиблих, за', memorial, dict(label='ВІД 600 ДО 800+ ЗАГИБЛИХ')),
 ('Це найбільша', Y.big_number, dict(val='№ 1', sub='НАЙБІЛЬША КАТАСТРОФА ФЛОТУ СРСР У МИРНИЙ ЧАС', col=RED)),
 ('ятий. Версії', Y.chapter, dict(n=5, name='ВЕРСІЇ')),
 ('Для розслідування', Y.paper, dict(lines=['УРЯДОВА КОМІСІЯ', 'З МОСКВИ'], stamp_txt='ТАЄМНО', stamp_t=2.0)),
 ('Її висновок', seabed_mine, dict(label='НІМЕЦЬКА ДОННА МІНА')),
 ('Звучить логічно', seabed_mine, dict(n=3, label='ТАКИХ МІН БУЛО БАГАТО')),
 ('Але є питання', Y.big_number, dict(val='10 РОКІВ', sub='ЛЕЖАЛА — І ВИБУХНУЛА САМЕ ТОДІ?')),
 ('І чому деякі', crack, dict(label='ЗАНАДТО ПОТУЖНО?')),
 ('Звідси інші', versions, {}),
 ('Перша: диверсія', frogmen, dict(label='ІТАЛІЙСЬКІ БОЙОВІ ПЛАВЦІ')),
 ('І саме цей лінкор', ship_scene, dict(day=True, ensign='it', name='GIULIO CESARE', label='КОЛИШНЯ ГОРДІСТЬ ІТАЛІЇ', lit=False)),
 ('У дві тисячі тринадцятому', Y.paper, dict(lines=['2013 · ЗАЯВА ВЕТЕРАНА', 'ДОКАЗІВ: —'], stamp_txt='НЕ ДОВЕДЕНО', stamp_t=3.0)),
 ('Друга версія', versions, dict(hi=2)),
 ('Є й інші', versions, dict(hi=1)),
 ('Але жодна', Y.big_number, dict(val='0', sub='ДОВЕДЕНИХ ВЕРСІЙ', col=RED)),
 ('Розділ шостий', Y.chapter, dict(n=6, name='МОВЧАННЯ')),
 ('Після катастрофи', Y.paper, dict(lines=['КОМАНДУВАЧ ФЛОТУ — ПОНИЖЕНИЙ', 'ГОЛОВКОМ ВМФ — ЗНЯТИЙ'], stamp_txt='ПОКАРАНО', stamp_t=2.4)),
 ('А самої трагедії', newspaper, dict(label='НІ СЛОВА')),
 ('Лінкор підняли', Y.paper, dict(lines=['ЛІНКОР — НА МЕТАЛ', 'ДОКУМЕНТИ — В АРХІВ'], stamp_txt='ТАЄМНО', stamp_t=2.2)),
 ('Про масштаби', Y.big_number, dict(val='КІНЕЦЬ 80-Х', sub='ПРО ТРАГЕДІЮ ЗАГОВОРИЛИ ВІДКРИТО')),
 ('Тож що ми знаємо', ship_scene, dict(label='ЩО МИ ЗНАЄМО НАПЕВНО?')),
 ('Знаємо, що понад', memorial, dict(label='ПОНАД 600 НЕ ПОВЕРНУЛИСЯ')),
 ('І знаємо, що через', ship_scene, dict(day=True, label='70 РОКІВ БЕЗ ВІДПОВІДІ', lit=False)),
 ('А як думаєте', outro, {}),
 ('Коротку версію', outro, dict(sub=True)),
]
STARTS = [0.0] + [t_of(a) - 0.1 for a, _, _ in SHOTS[1:]]
assert all(b > a for a, b in zip(STARTS, STARTS[1:])), [(SHOTS[i][0], round(STARTS[i], 1)) for i in range(len(STARTS))]
STARTS.append(DUR + 1)
HITS = [t_of('О пів на другу') + 0.3, t_of('О першій годині') + 4.5, t_of('О четвертій') + 3.0, t_of('Її висновок') + 0.5]

def draw_shot(c, t, i):
    a, fn, kw = SHOTS[i]; lt = t - STARTS[i]
    if fn is ship_scene and kw.get('boom') == 0: kw = dict(kw, boom=STARTS[i] + 2.6)
    fn(c, t, lt, **kw)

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
        I, Nn = int(sys.argv[2]), int(sys.argv[3]); NF = int(DUR * FPS); a, b = NF * I // Nn, NF * (I + 1) // Nn
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', f'part_{I}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done', I, a, b)
    elif len(sys.argv) > 1 and sys.argv[1] == 'chapters':
        for st, (a, fn, kw) in zip(STARTS, SHOTS):
            if fn is Y.chapter: print(f'{int(st // 60):02d}:{int(st % 60):02d}', kw['name'])
    else:
        for s in sys.argv[1:]:
            frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'y4_{s}.png'))
