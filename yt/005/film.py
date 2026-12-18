"""Long video yt/005 — Pripyat: 36 hours of silence, full story. HORIZONTAL 1920x1080, code-drawn «dossier» style.
Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
D = _load('dossier', os.path.join(HERE, '..', '..', 'autopilot', 'dossier.py'))
D.set_size(1920, 1080)
W, H = 1920, 1080
os.chdir(HERE)
t_raw, DUR = load_timing('align.json')
_text = ''.join(json.load(open('align.json'))['characters'])
def t_of(p):
    assert p in _text, p
    return t_raw(p)
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
D.CITIES["Прип'ять"] = (30.05, 51.40); D.CITIES['ЧАЕС'] = (30.10, 51.39)
MAP = dict(ox=560, oy=170, s=92)
HT = []

# reuse the drawn Pripyat polaroid, radio and bus from the short ua/037 (same style)
_src = open(os.path.join(HERE, '..', '..', 'ua', '037', 'film.py')).read()
exec(_src[_src.index('def town('):_src.index('# ---------- scenes')], globals())

def chapter(c, t, t0, num, name):
    c.rectangle(0, 0, W, H); fill(c, (0.03, 0.03, 0.03))
    D.dust(c, t, 960, 540, 50)
    D.slam(c, f'РОЗДІЛ {num}', 960, 470, 70, t, t0 + 0.1, bar=None, col=AMB, sans=False)
    D.slam(c, name, 960, 610, 120, t, t0 + 0.4)

def clock(c, x, y, r, hh, mm, t, t0, spin=False):
    c.save(); c.translate(x, y)
    D.shadow(c, -r, -r, 2 * r, 2 * r, 30)
    c.arc(0, 0, r, 0, 6.283); fill(c, (0.93, 0.9, 0.82)); c.set_line_width(12); c.set_source_rgb(*INK); c.arc(0, 0, r, 0, 6.283); c.stroke()
    for k in range(12):
        a = k * math.pi / 6; c.set_line_width(6); c.move_to(r * 0.82 * math.sin(a), -r * 0.82 * math.cos(a)); c.line_to(r * 0.94 * math.sin(a), -r * 0.94 * math.cos(a)); c.stroke()
    tot = hh * 60 + mm
    if spin: tot = tot * eo((t - t0) / 1.5) + (1 - eo((t - t0) / 1.5)) * (tot - 720)
    am = tot % 60 / 60 * 6.283; ah = (tot / 60) % 12 / 12 * 6.283
    c.set_line_width(14); c.move_to(0, 0); c.line_to(r * 0.5 * math.sin(ah), -r * 0.5 * math.cos(ah)); c.stroke()
    c.set_line_width(8); c.move_to(0, 0); c.line_to(r * 0.78 * math.sin(am), -r * 0.78 * math.cos(am)); c.stroke()
    c.arc(0, 0, 14, 0, 6.283); fill(c, RED)
    c.restore()

def station(c, t, glow=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.04, 0.05, 0.09); g.add_color_stop_rgb(1, 0.12, 0.1, 0.12); c.set_source(g); c.paint()
    rnd = random.Random(2)
    for _ in range(80): c.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.5), 0, 6.283); fill(c, WHITE, 0.4)
    if glow > 0:
        gg = cairo.LinearGradient(0, 120, 0, 700); gg.add_color_stop_rgba(0, 0.6, 0.75, 1.0, 0); gg.add_color_stop_rgba(1, 0.6, 0.8, 1.0, 0.45 * glow)
        c.move_to(820, 700); c.line_to(700 + 30 * math.sin(t), 100); c.line_to(1050 + 30 * math.sin(t * 0.8), 100); c.line_to(980, 700); c.close_path(); c.set_source(gg); c.fill()
        F.smoke(c, 900, 520, t, n=9, spread=1.4, a=0.35)
    c.rectangle(0, 860, W, 220); fill(c, (0.08, 0.07, 0.07))
    c.rectangle(420, 600, 1080, 260); fill(c, hx('6A6F76'))                  # корпус
    c.rectangle(780, 520, 300, 120); fill(c, hx('5A5F66'))
    c.move_to(1080, 520); c.line_to(1100, 620); c.line_to(1180, 600); c.close_path(); fill(c, hx('3A3A40'))   # зруйнований край
    for k in range(8): c.rectangle(1010 + k * 4, 250 + k * 32, 26 - k, 30); fill(c, RED if k % 2 == 0 else (0.9, 0.9, 0.9))  # вентиляційна труба
    for k in range(14): c.rectangle(460 + k * 74, 660, 40, 26); fill(c, (1, 0.85, 0.45) if (k * 7) % 5 else (0.2, 0.2, 0.25))
    D.text(c, 'ЧАЕС · БЛОК 4', 960, 960, 44, AMB, 0.85, mono=True)

def bigmap(c, t, lt, pins, ring=0.0):
    D.board(c, lt, pins, 0.0, string_p=clamp((lt - 0.8) / 1.0), **MAP)
    if ring > 0:
        X, Y = D.geo(30.10, 51.39, **MAP)
        c.set_line_width(6); c.set_dash([16, 10]); c.set_source_rgba(*RED, ring); c.arc(X, Y, 30 * MAP['s'] / 78 * 1.0 * ring + 1, 0, 6.283); c.stroke(); c.set_dash([])

def paper(c, t, t0, lines, head='ЦІЛКОМ ТАЄМНО', stamp=None, cps=30):
    D.desk(c, t, 960, 500)
    D.sheet(c, 460, 90, 1000, 900, rot=0.015, seed=int(t0 * 10))
    D.text(c, head, 500, 90, 40, RED, 0.9, mono=True)
    D.typed(c, lines, 90, 210, 52, t, t0, cps=cps); c.restore()
    if stamp: D.stamp(c, 1180, 860, stamp, t, t0 + 2.4, 80)

def desk_town(c, t, lit=1.0, people=0.0, wheel=True):
    D.desk(c, t, 960, 500)
    HT.append(town(c, 160, 90, 800, 760, t, lit=lit, people=people, wheel_rot=wheel))

# ---------- the scene table: (start phrase, draw function(c, t, t0)) ----------
S = [
 ('Неділя', lambda c, t, a: (D.desk(c, t, 960, 480), radio(c, 960, 560, t, t > a + 1.0), D.caption_bar(c, '27.04.1986 · НЕДІЛЯ', 150, t, a))),
 ('Спокійний', lambda c, t, a: paper(c, t, a, ['«Взяти документи,', ' найнеобхідніші речі', ' і харчі', ' на перший час.»'], head='ОГОЛОШЕННЯ ПО РАДІО')),
 ('дям кажуть', lambda c, t, a: (desk_town(c, t, 1.0, 1.0), D.slam(c, 'НЕНАДОВГО', 1440, 520, 100, t, a + 0.5, col=AMB))),
 ('Майже', lambda c, t, a: (D.desk(c, t), D.counter(c, 50000, 960, 470, 220, t, a, d=1.3, suffix=''), D.slam(c, 'ЛЮДЕЙ', 960, 600, 90, t, a + 0.8, bar=None),
                          D.slam(c, 'НАЗАВЖДИ', 960, 860, 110, t, t_of('І більше')))),
 ('Але найдивніше', lambda c, t, a: (D.desk(c, t), clock(c, 520, 540, 300, 1, 23, t, a, spin=True), D.counter(c, 36, 1350, 520, 230, t, a + 2.0, d=1.0, suffix=' ГОД'),
                                    D.slam(c, 'ЧОМУ МОВЧАЛИ?', 1350, 720, 90, t, t_of('Чому місто')))),
 ('Розділ перший', lambda c, t, a: chapter(c, t, a, 1, 'НІЧ')),
 ('О першій', lambda c, t, a: (station(c, t, clamp((t - t_of('Реактор')) / 1.0)), D.caption_bar(c, '26.04.1986 · 01:23', 140, t, a))),
 ('До Прип', lambda c, t, a: (bigmap(c, t, t - a, ["Прип'ять", 'Київ']), F.trefoil(c, *D.geo(30.6, 51.9, **MAP), 50, 1.0, col=AMB), D.slam(c, '3 КМ ДО РЕАКТОРА', 960, 130, 80, t, a + 0.6))),
 ('А місто', lambda c, t, a: (desk_town(c, t, 0.15), D.slam(c, 'МІСТО СПИТЬ', 1440, 520, 90, t, a + 0.3, col=AMB))),
 ('Розділ другий', lambda c, t, a: chapter(c, t, a, 2, 'СУБОТА')),
 ('Ранок', lambda c, t, a: (desk_town(c, t, 1.0, clamp((t - a - 2) / 1.5)), D.caption_bar(c, 'СУБОТА · 26 КВІТНЯ', 540, t, a, 50) if False else _cb(c, 'СУБОТА · 26 КВІТНЯ', t, a))),
 ('Тим часом', lambda c, t, a: (D.desk(c, t), _dosi(c, 960, 500, t, clamp((t - a - 0.4) / 2.0)), D.slam(c, 'РАДІАЦІЯ ВЖЕ ПАДАЄ', 960, 950, 80, t, a + 1.5, col=AMB))),
 ('Пояснень', lambda c, t, a: paper(c, t, a, ['ДОВІДКА', '', 'Населення', 'не інформувати.', '', 'Паніки', 'не допускати.'], stamp='НЕ РОЗГОЛОШУВАТИ')),
 ('Розділ третій', lambda c, t, a: chapter(c, t, a, 3, 'РІШЕННЯ')),
 ('Увечері до', lambda c, t, a: (D.desk(c, t, 700, 500), D.folder(c, 140, 230, 700, 720, t, title='КОМІСІЯ', num='26.04', open_p=clamp((t - a - 1.5) / 0.7)),
                                D.caption_bar(c, '26.04 · ВЕЧІР', 120, t, a), _names(c, t, a + 1.8))),
 ('Вони бачать', lambda c, t, a: (station(c, t, 1.0), D.slam(c, 'ЗРУЙНОВАНИЙ', 960, 200, 120, t, t_of('Він зруйнований')))),
 ('Лише вночі', lambda c, t, a: paper(c, t, a, ['РІШЕННЯ', '', 'Населення', "м. Прип'ять", 'евакуювати.'], head='ЦІЛКОМ ТАЄМНО', stamp='ЕВАКУАЦІЯ')),
 ('Ще до ранку', lambda c, t, a: (_buses(c, t, a), D.counter(c, 1000, 960, 230, 170, t, t_of('Понад'), d=1.0, suffix='+'),
                                 D.slam(c, 'АВТОБУСІВ', 960, 350, 80, t, t_of('Понад') + 0.6, bar=None))),
 ('Розділ четвертий', lambda c, t, a: chapter(c, t, a, 4, 'ОГОЛОШЕННЯ')),
 ('Двадцять сьомого', lambda c, t, a: (D.desk(c, t, 600, 480), radio(c, 560, 540, t, True), _quote(c, t, t_of('Людей просять')))),
 ('О чотирнадцятій', lambda c, t, a: (D.desk(c, t), clock(c, 520, 540, 300, 14, 0, t, a, spin=True), D.slam(c, 'АВТОБУС', 1350, 480, 110, t, a + 1.5, bar=None),
                                     D.slam(c, 'ДО КОЖНОГО ПІДʼЇЗДУ', 1350, 620, 64, t, a + 2.0))),
 ('Тварин', lambda c, t, a: paper(c, t, a, ['ІНСТРУКЦІЯ', '', 'Тварин', 'не брати.'], head='ДЛЯ ЕВАКУАЦІЇ')),
 ('Колони', lambda c, t, a: (_buses(c, t, a), D.slam(c, 'КІЛЬКА ГОДИН', 960, 200, 110, t, t_of('Евакуація')))),
 ('Увечері При', lambda c, t, a: (desk_town(c, t, 1 - clamp((t - a) / 3.0), 0, wheel=False), D.slam(c, 'ПОРОЖНЯ', 1440, 520, 110, t, a + 0.6, col=AMB))),
 ('Розділ пʼятий', lambda c, t, a: chapter(c, t, a, 5, 'ТРИ ДНІ')),
 ('дям казали', lambda c, t, a: _calendar(c, t, a)),
 ('Але за тиждень', lambda c, t, a: (bigmap(c, t, t - a, ["Прип'ять", 'Чорнобиль', 'Київ'], ring=clamp((t - a - 0.5) / 1.0)),
                                    D.counter(c, 100000, 960, 140, 120, t, t_of('До кінця'), d=1.2, suffix='+ ЛЮДЕЙ'))),
 ('А перше', lambda c, t, a: paper(c, t, a, ['ТАРС, 28.04.1986', '', 'На Чорнобильській', 'АЕС сталася', 'аварія...'], head='ПОВІДОМЛЕННЯ', cps=26)),
 ('Першотравнева', lambda c, t, a: (bigmap(c, t, t - a + 3, ['Київ']), D.slam(c, '1 ТРАВНЯ · ДЕМОНСТРАЦІЯ', 960, 140, 80, t, a + 0.4))),
 ('ять стоїть', lambda c, t, a: (desk_town(c, t, 0.0, 0, wheel=False), D.counter(c, 40, 1440, 540, 150, t, a + 0.3, d=0.8, suffix=' РОКІВ', col=AMB))),
 ('Отже', lambda c, t, a: (D.desk(c, t), D.counter(c, 36, 960, 420, 230, t, a, d=0.8, suffix=' ГОД'), D.slam(c, 'ПРАВДУ МОГЛИ', 960, 640, 100, t, t_of('Чи могли')),
                          D.slam(c, 'СКАЗАТИ РАНІШЕ?', 960, 790, 100, t, t_of('Чи могли') + 0.5, bar=None, col=AMB))),
 ('Напишіть', lambda c, t, a: (D.desk(c, t), D.slam(c, 'ПИШІТЬ У КОМЕНТАРЯХ', 960, 380, 90, t, a + 0.2), D.stamp(c, 960, 640, 'ПІДПИШИСЬ', t, t_of('Під'+'пишись'), 120),
                              D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 880, t, t_of('Під'+'пишись') + 0.6, 50))),
]

def _cb(c, txt, t, a):
    c.save(); c.translate(480, 0); D.caption_bar(c, txt, 540, t, a, 50); c.restore()

def _dosi(c, x, y, t, p):
    c.save(); c.translate(x, y); c.scale(1.6, 1.6)
    c.rectangle(-240, -170, 480, 340); fill(c, hx('3C4A3A')); c.rectangle(-200, -140, 400, 200); fill(c, hx('E8E0C8'))
    a = math.pi + math.pi * clamp(0.1 + 0.85 * eo(p) + 0.03 * math.sin(t * 25) * (p > 0.3))
    for k in range(11):
        b = math.pi + k * math.pi / 10; c.set_line_width(4); c.set_source_rgba(*(RED if k > 7 else INK), 0.9)
        c.move_to(170 * math.cos(b), 40 + 170 * math.sin(b)); c.line_to(150 * math.cos(b), 40 + 150 * math.sin(b)); c.stroke()
    c.set_line_width(7); c.set_source_rgb(*RED); c.move_to(0, 40); c.line_to(150 * math.cos(a), 40 + 150 * math.sin(a)); c.stroke()
    D.text(c, 'ДП-5', -150, 130, 40, (0.9, 0.9, 0.85), 0.9, mono=True); c.restore()

def _names(c, t, t0):
    D.sheet(c, 1000, 260, 760, 600, rot=-0.02, seed=3, holes=False)
    D.typed(c, ['УРЯДОВА КОМІСІЯ', '', 'Голова:', '  Б. Щербина', '', 'Наука:', '  акад. В. Легасов'], 60, 100, 46, t, t0, cps=30); c.restore()

def _buses(c, t, a):
    D.desk(c, t, 960, 700, warm=0.6); lt = t - a
    for r_ in range(4):
        for k in range(7):
            x = ((k * 320 + lt * 300 + r_ * 110) % 2300) - 200
            bus(c, x, 560 + r_ * 130, 0.9)

def _quote(c, t, t0):
    D.sheet(c, 1000, 300, 800, 480, rot=0.02, seed=6, holes=False)
    D.typed(c, ['«Взяти документи', ' і речі', ' на кілька днів»'], 60, 150, 56, t, t0, cps=24); c.restore()

def _calendar(c, t, a):
    D.desk(c, t); lt = t - a
    D.sheet(c, 560, 160, 800, 740, rot=0.02, seed=11, holes=False)
    D.text(c, 'КВІТЕНЬ 1986', 400, 130, 56, INK, 0.9, mono=True)
    for k in range(3):
        D.text(c, str(27 + k), 160 + k * 240, 440, 140, INK, 0.9)
        if lt > 0.8 + k * 0.3:
            p = clamp((lt - 0.8 - k * 0.3) / 0.2); c.set_line_width(14); c.set_source_rgba(*RED, 0.9)
            c.move_to(80 + k * 240, 300); c.line_to(80 + k * 240 + 160 * p, 300 + 160 * p); c.stroke()
    c.restore()
    D.slam(c, '«НА 3 ДНІ»', 960, 980, 90, t, a + 0.3)

SCENES = [t_of(p) if i else 0.0 for i, (p, _) in enumerate(S)]
SC = [fn for _, fn in S]
assert all(SCENES[i] < SCENES[i + 1] for i in range(len(SCENES) - 1)), SCENES
HITS = [s + 0.3 for s in SCENES[1:] if s > 0]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.05, dur=10)
    SC[idx](c, t, SCENES[idx]); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    for (x0, y0, x1, y1) in HT:
        D.halftone(a, int(x0) + 6, int(y0) + 6, int(x1) - 6, int(y1) - 6, 7, tint=(30, 24, 20), paper=(236, 226, 200), contrast=1.8)
    a = D.post(a, t, hits=HITS, cut=idx > 0, lt=lt)
    pil = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 8, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        NF = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
