"""Long video yt/006 — Operation «Zakhid» (West), 21.10.1947, full story. HORIZONTAL 1920x1080, code-drawn «dossier» style.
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
MAP = dict(ox=640, oy=-120, s=190)
NIGHT = (0.06, 0.08, 0.11)
WEST = ['Львів', (25.6, 49.55), (26.25, 50.62), (25.33, 50.75), (24.71, 48.92), 'Чернівці', (22.3, 48.62)]
HT = []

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

def paper(c, t, t0, lines, head='ЦІЛКОМ ТАЄМНО', stamp=None, cps=30):
    D.desk(c, t, 960, 500)
    D.sheet(c, 460, 90, 1000, 900, rot=0.015, seed=int(t0 * 10))
    D.text(c, head, 500, 90, 40, RED, 0.9, mono=True)
    D.typed(c, lines, 90, 210, 52, t, t0, cps=cps); c.restore()
    if stamp: D.stamp(c, 1180, 860, stamp, t, t0 + 2.4, 80)

def village(c, t, x=100, y=640, w=880, h=760, dark=0.0, ring=0.0, label='СЕЛО · ЖОВТЕНЬ 1947'):
    """полароїд: нічне село; dark 0..1 — вікна гаснуть по черзі; ring 0..1 — кільце червоних міток стискається довкола"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, NIGHT)
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.arc(w * 0.8, 120, 46, 0, 6.283); fill(c, (0.9, 0.88, 0.75), 0.85)
    for k in range(40):
        rx = (k * 197) % w; ry = (k * 83) % 300
        c.rectangle(rx, ry, 3, 3); fill(c, WHITE, 0.25 + 0.2 * math.sin(t * 2 + k))
    c.rectangle(0, h * 0.72, w, h); fill(c, (0.1, 0.12, 0.1))
    n = 7
    for k in range(n):
        hx = 40 + k * (w - 80) / n; hy = h * 0.72 - 20 * (k % 2); bw = (w - 80) / n - 20
        c.rectangle(hx, hy - 110, bw, 110); fill(c, (0.2, 0.18, 0.16))
        c.move_to(hx - 12, hy - 110); c.line_to(hx + bw / 2, hy - 180); c.line_to(hx + bw + 12, hy - 110); c.close_path(); fill(c, (0.28, 0.22, 0.14))
        lit = 1.0 - clamp(dark * n - k)
        c.rectangle(hx + bw * 0.3, hy - 80, bw * 0.4, 40); fill(c, (1.0, 0.78, 0.35), 0.1 + 0.85 * lit)
    if ring > 0:
        cx, cy = w / 2, h * 0.62; R = 520 - 230 * eo(ring)
        for k in range(36):
            a = k / 36 * 6.283 + t * 0.1
            px, py = cx + R * math.cos(a), cy + R * 0.45 * math.sin(a)
            c.arc(px, py, 9, 0, 6.283); fill(c, RED, clamp(ring * 3 - k / 36))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def train(c, t, x0, y=1150, label='НА СХІД'):
    """товарний ешелон: паровоз + вагони рухаються праворуч"""
    c.rectangle(0, y + 60, W, 10); fill(c, (0.25, 0.22, 0.2))
    for k in range(30): c.rectangle(k * 40 - (x0 % 40), y + 70, 24, 10); fill(c, (0.3, 0.24, 0.18))
    for k in range(6):
        wx = x0 - k * 250
        c.rectangle(wx - 230, y - 120, 230, 170); fill(c, (0.36, 0.2, 0.14))
        c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(4)
        for j in range(1, 4): c.move_to(wx - 230 + j * 57, y - 120); c.line_to(wx - 230 + j * 57, y + 50)
        c.stroke()
        c.rectangle(wx - 150, y - 100, 70, 26); fill(c, (0.08, 0.05, 0.04))
        for dx in (-195, -35): c.arc(wx + dx, y + 58, 20, 0, 6.283); fill(c, (0.1, 0.1, 0.1))
    c.rectangle(x0 + 20, y - 80, 220, 130); fill(c, (0.12, 0.12, 0.12)); c.rectangle(x0 + 150, y - 170, 90, 120); fill(c, (0.15, 0.15, 0.15))
    c.rectangle(x0 + 40, y - 150, 40, 70); fill(c, (0.12, 0.12, 0.12))
    for dx in (60, 130, 200): c.arc(x0 + dx, y + 58, 24, 0, 6.283); fill(c, (0.08, 0.08, 0.08))
    for k in range(6):
        r = 30 + k * 22; c.arc(x0 + 60 - k * 70, y - 180 - k * 30, r, 0, 6.283); fill(c, (0.75, 0.75, 0.72), 0.35 - k * 0.05)
    D.text(c, label + ' →', W / 2, y + 200, 64, AMB, 1.0, mono=True)

def cards(c, t, t0, names, y0=640):
    """картки справ з іменами; з'являються по черзі"""
    for k, (nm, role) in enumerate(names):
        a = clamp((t - t0 - k * 0.9) / 0.3)
        if a <= 0: continue
        x = 130 + (k % 2) * 60; y = y0 + k * 300 - 40 * (1 - eo(a))
        c.save(); c.translate(x, y); c.rotate(-0.03 + k * 0.03)
        D.shadow(c, 0, 0, 760, 240); c.rectangle(0, 0, 760, 240); fill(c, (0.93, 0.9, 0.8), a)
        c.rectangle(0, 0, 760, 50); fill(c, (0.78, 0.7, 0.55), a)
        D.text(c, 'СПРАВА №' + str(1937 + k * 311), 380, 36, 30, INK, 0.8 * a, mono=True)
        D.text(c, nm, 380, 130, 64, INK, a)
        D.text(c, role, 380, 200, 40, RED, a, mono=True)
        c.restore()


def vil(c, t, dark=0.0, ring=0.0, label='СЕЛО · ЖОВТЕНЬ 1947'):
    D.desk(c, t, 960, 500); village(c, t, x=520, y=90, w=880, h=760, dark=dark, ring=ring, label=label)

def wmap(c, t, a, title=None):
    D.board(c, t - a, WEST, 0.0, string_p=clamp((t - a - 0.8) / 1.2), **MAP)
    if title: D.slam(c, title, 960, 130, 90, t, a + 0.6)

def big(c, t, a, s1, s2=None, col=WHITE):
    D.desk(c, t); D.dust(c, t, 960, 540)
    D.slam(c, s1, 960, 470 if s2 else 540, 110, t, a + 0.2, col=col)
    if s2: D.slam(c, s2, 960, 640, 80, t, a + 0.7, bar=None, col=AMB)

def cnt(c, t, a, v, suf, label=None, t2=None):
    D.desk(c, t); D.counter(c, v, 960, 470, 200, t, a + 0.1, d=1.3, suffix=suf)
    if label: D.slam(c, label, 960, 640, 80, t, (t2 or a) + 0.9, bar=None, col=AMB)

def tr(c, t, a, label='НА СХІД', speed=320, still=False):
    D.desk(c, t, 960, 700, warm=0.6)
    train(c, t, 1400 if still else -300 + speed * (t - a), y=620, label=label)

def snow(c, t, a):
    tr(c, t, a, label='СИБІР', speed=220)
    for k in range(120):
        x = (k * 7919 % 1931 + 40 * math.sin(t + k)) % W; y = (k * 3571 % 1087 + t * (90 + k % 5 * 20)) % H
        c.arc(x, y, 3 + k % 3, 0, 6.283); fill(c, WHITE, 0.7)
    D.slam(c, 'ЗИМА', 960, 200, 120, t, a + 0.3, col=WHITE)

def fam(c, t, a):
    D.desk(c, t); c.save(); c.translate(500, -380)
    cards(c, t, a + 0.3, [('БРАТ', 'ПІШОВ У ЛІС'), ('СУСІД', 'ДАВ ХЛІБА'), ('БАТЬКО', 'НЕ ВСТИГ УТЕКТИ')], y0=560)
    c.restore()

def book(c, t, a):
    D.desk(c, t, 960, 500)
    D.sheet(c, 560, 120, 800, 840, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ПІДРУЧНИК ІСТОРІЇ СРСР', 400, 100, 44, INK, 0.9)
    for k in range(9): c.rectangle(50, 180 + k * 64, 700, 12); fill(c, INK, 0.3)
    c.restore()
    for k in range(4): D.redact(c, 610, 420 + k * 128, 700, 46, (t - a - 0.4 - k * 0.3) / 0.3, k)

S = [
 ('Двадцять першого', lambda c, t, a: (vil(c, t, clamp(t / 4.0)), D.caption_bar(c, '21.10.1947 · 06:00', 1000, t, a))),
 ('У тисячах', lambda c, t, a: (vil(c, t, 0.3, clamp((t - a) / 2.5)), D.slam(c, 'СТУК У ДВЕРІ', 960, 120, 80, t, t_of('стукають')))),
 ('За одну добу зника', lambda c, t, a: cnt(c, t, a, 76000, '+', 'ЛЮДЕЙ ЗА ОДНУ ДОБУ')),
 ('Без суду', lambda c, t, a: paper(c, t, a, ['Без суду.', 'Без вироку.', 'Без права', 'повернутися.'], head='ВИСЕЛЕННЯ', stamp='ВИСЕЛИТИ')),
 ('Ця операція', lambda c, t, a: (D.desk(c, t, 960, 500), D.folder(c, 610, 140, 700, 780, t, title='ОПЕРАЦІЯ', num='«ЗАХІД»', open_p=0))),
 ('Як можна', lambda c, t, a: big(c, t, a, 'ХТО ЦЕ', 'СПЛАНУВАВ?')),
 ('Розділ перший', lambda c, t, a: chapter(c, t, a, 1, 'НАКАЗ')),
 ('Літо тисяча', lambda c, t, a: wmap(c, t, a, 'ЛІТО 1947')),
 ('У лісах', lambda c, t, a: big(c, t, a, 'ПОВСТАНЦІ', 'НЕ ЗЛАМАТИ')),
 ('Тоді в Москві', lambda c, t, a: big(c, t, a, 'УДАР', 'ПО РОДИНАХ', col=RED)),
 ('Тринадцятого', lambda c, t, a: (paper(c, t, a, ['13.08.1947', '', 'Рішення', 'Політбюро', 'ЦК ВКП(б)'], head='ЦІЛКОМ ТАЄМНО'))),
 ('А двадцять другого', lambda c, t, a: paper(c, t, a, ['НАКАЗ № 00430', '22.08.1947', '', '«Про виселення', '  сімей»'], head='МІНІСТР ДЕРЖБЕЗПЕКИ', stamp='МДБ СРСР')),
 ('Серед них', lambda c, t, a: paper(c, t, a, ['— засуджених', '— загиблих', '— тих, хто', '  переховується', '— «націоналістів»'], head='КОГО ВИСЕЛЯТИ', cps=34)),
 ('Насправді', lambda c, t, a: fam(c, t, a)),
 ('Списки', lambda c, t, a: paper(c, t, a, ['СПИСОК', '', '1. ____________', '2. ____________', '3. ____________', '4. ____________'], head='ЗА ДОНОСАМИ', stamp='ПЛАН')),
 ('Розділ другий', lambda c, t, a: chapter(c, t, a, 2, 'НІЧ')),
 ('Підготовка', lambda c, t, a: (tr(c, t, a, 'СТАНЦІЯ', still=True), D.slam(c, 'ПОРОЖНІ ВАГОНИ', 960, 160, 90, t, a + 0.8))),
 ('Усе роблять', lambda c, t, a: (D.desk(c, t), D.folder(c, 610, 140, 700, 780, t, title='ПІДГОТОВКА', num='1947-10', open_p=0), D.stamp(c, 960, 560, 'ТАЄМНО', t, a + 0.6, 130))),
 ('Ще темно', lambda c, t, a: vil(c, t, 0.2, clamp((t - a) / 2.0), label='21.10.1947 · ДО СВІТАНКУ')),
 ('На збори', lambda c, t, a: (D.desk(c, t), clock(c, 520, 540, 300, 6, 0, t, a, spin=True), D.slam(c, 'КІЛЬКА ГОДИН', 1350, 470, 100, t, a + 0.8), D.slam(c, 'НА ЗБОРИ', 1350, 610, 80, t, a + 1.2, bar=None, col=AMB))),
 ('Худобу', lambda c, t, a: paper(c, t, a, ['Худоба —', 'Земля —', 'Хата —', '', '  ДЕРЖАВІ'], head='МАЙНО', stamp='КОНФІСКОВАНО')),
 ('Свідки', lambda c, t, a: (vil(c, t, 1.0, 0, label='РАНОК · ПОРОЖНЯ ВУЛИЦЯ'), D.slam(c, 'ТИША', 960, 120, 100, t, t_of('тиша')))),
 ('Діти, люди', lambda c, t, a: big(c, t, a, 'ДІТИ · СТАРІ', 'ЖІНКИ З НЕМОВЛЯТАМИ')),
 ('До вечора', lambda c, t, a: (cnt(c, t, a, 76192, '', 'ЗВІТ МДБ · 22 ЖОВТНЯ'))),
 ('Операція тривала', lambda c, t, a: (D.desk(c, t), D.slam(c, 'ДО 26 ЖОВТНЯ', 960, 150, 70, t, a + 0.3, col=AMB), D.counter(c, 26000, 960, 330, 130, t, t_of('близько'), d=1.0, suffix=' СІМЕЙ', col=WHITE),
                                      D.counter(c, 77791, 960, 560, 200, t, t_of('сімдесят сім'), d=1.4, suffix=''), D.slam(c, 'ЛЮДЕЙ', 960, 720, 80, t, t_of('сімдесят сім') + 1.2, bar=None, col=AMB))),
 ('Розділ третій', lambda c, t, a: chapter(c, t, a, 3, 'ЕШЕЛОНИ')),
 ('Людей завантажують', lambda c, t, a: tr(c, t, a, 'ТОВАРНІ ВАГОНИ', speed=160) if False else (D.desk(c, t, 960, 700, warm=0.6), train(c, t, 500 + 160 * (t - a), y=620, label='ТОВАРНІ ВАГОНИ'))),
 ('Понад сорок', lambda c, t, a: (paper(c, t, a, ['Вагон № ____', '', 'Людей: 40+', 'Нари', 'Пічка', 'Відро'], head='ЕШЕЛОН', stamp='ЗАЧИНЕНО ЗЗОВНІ'))),
 ('Ешелони йдуть', lambda c, t, a: (tr(c, t, a, 'НА СХІД', speed=380), D.slam(c, 'СИБІР · УРАЛ · КАЗАХСТАН', 960, 160, 80, t, t_of('Сибір')))),
 ('Зима', lambda c, t, a: snow(c, t, a)),
 ('На станціях вагони', lambda c, t, a: (paper(c, t, a, ['ЗВІТ КОНВОЮ', '', 'В дорозі:', '', '  ________', '  ________'], head='ЦІЛКОМ ТАЄМНО'), D.redact(c, 560, 680, 640, 50, (t - a - 2.0) / 0.4, 2))),
 ('Розділ четвертий', lambda c, t, a: chapter(c, t, a, 4, 'СПЕЦПОСЕЛЕННЯ')),
 ('У Сибіру', lambda c, t, a: (D.desk(c, t), D.folder(c, 610, 140, 700, 780, t, title='СПЕЦПОСЕЛЕНЕЦЬ', num='№ ____', open_p=0))),
 ('Вони живуть', lambda c, t, a: big(c, t, a, 'БАРАКИ', 'ШАХТИ · ЛІСОПОВАЛ · БУДОВИ')),
 ('Щомісяця', lambda c, t, a: paper(c, t, a, ['ВІДМІТКА', '', 'січень   +', 'лютий    +', 'березень +', 'квітень  +'], head='КОМЕНДАТУРА', stamp='БЕЗ ДОЗВОЛУ — ЗЛОЧИН')),
 ('А в тисяча', lambda c, t, a: paper(c, t, a, ['УКАЗ · 1948', '', 'Виселені —', 'НАЗАВЖДИ.', '', 'Без права', 'повернення.'], head='ЦІЛКОМ ТАЄМНО', stamp='НАВІЧНО')),
 ('Діти ростуть', lambda c, t, a: big(c, t, a, 'ДАЛЕКО', 'ВІД УКРАЇНИ')),
 ("Розділ п'", lambda c, t, a: chapter(c, t, a, 5, 'МОВЧАННЯ')),
 ('Лише після', lambda c, t, a: big(c, t, a, '1953', 'ПІСЛЯ СМЕРТІ СТАЛІНА')),
 ('Але повернутися', lambda c, t, a: (vil(c, t, 0.0, 0, label='РІДНЕ СЕЛО'), D.slam(c, 'ХАТИ ЗАЙНЯТІ', 960, 120, 90, t, t_of('хати зайняті')))),
 ('У радянських', lambda c, t, a: book(c, t, a)),
 ('Документи розсекречують', lambda c, t, a: (D.desk(c, t), D.folder(c, 610, 140, 700, 780, t, title='ОПЕРАЦІЯ', num='«ЗАХІД»', open_p=clamp((t - a - 1) / 0.8)),
                                             D.stamp(c, 960, 560, 'РОЗСЕКРЕЧЕНО', t, a + 2.2, 110))),
 ('Отже', lambda c, t, a: (D.desk(c, t), D.counter(c, 76000, 960, 380, 150, t, a + 0.2, d=0.8, suffix='+ ЗА ДОБУ'), D.counter(c, 78000, 960, 600, 150, t, t_of('За тиждень'), d=0.8, suffix=' ЗА ТИЖДЕНЬ', col=WHITE),
                          D.slam(c, 'ЦЕ БУВ ПЛАН', 960, 820, 100, t, t_of('Це був')))),
 ('Чи були', lambda c, t, a: (D.desk(c, t), D.slam(c, 'ЧИ БУЛИ У ВАШІЙ РОДИНІ', 960, 330, 80, t, a + 0.2), D.slam(c, 'ТІ, КОГО ВИВЕЗЛИ?', 960, 460, 100, t, a + 0.8, bar=None, col=AMB),
                             D.stamp(c, 960, 700, 'ПІДПИШИСЬ', t, t_of('Під'+'пишись'), 120), D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 920, t, t_of('Під'+'пишись') + 0.6, 50))),
]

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
