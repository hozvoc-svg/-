"""Long video yt/007 — how Soviet power destroyed the shrines of Kyiv, 1934–1941. HORIZONTAL 1920x1080, code-drawn «dossier» style.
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
HT = []
GOLDD = (0.95, 0.75, 0.25); WALL = (0.93, 0.92, 0.88); SKY = (0.66, 0.74, 0.8); BLUE = (0.55, 0.75, 0.88)

def fill(c, col, a=1.0):
    c.set_source_rgba(*col, a); c.fill()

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
    D.text(c, label + ' →', 540, y + 200, 64, AMB, 1.0, mono=True)



def chapter(c, t, t0, num, name):
    c.rectangle(0, 0, W, H); fill(c, (0.03, 0.03, 0.03))
    D.dust(c, t, 960, 540, 50)
    D.slam(c, f'РОЗДІЛ {num}', 960, 450, 70, t, t0 + 0.1, bar=None, col=AMB, sans=False)
    D.slam(c, name, 960, 600, 120, t, t0 + 0.4)

def church(c, cx, base, s=1.0, a=1.0, boom=-1.0, wall=WALL, domes=7):
    c.save(); c.translate(cx, base); c.scale(s, s)
    k = clamp(boom) if boom >= 0 else 0.0
    sink = 300 * eo(k)
    c.save(); c.rectangle(-400, -800, 800, 800); c.clip(); c.translate(0, sink)
    c.rectangle(-300, -300, 600, 300); fill(c, wall, a)
    c.rectangle(-300, -300, 600, 16); fill(c, WHITE, a)
    for i in range(5):
        c.move_to(-240 + i * 120, -60); c.line_to(-240 + i * 120, -170); c.arc(-210 + i * 120, -170, 30, math.pi, 0); c.line_to(-180 + i * 120, -60); c.close_path(); fill(c, (0.15, 0.2, 0.25), a)
    for i, (dx, dy, r) in enumerate([(0, -300, 1.3), (-170, -300, 0.8), (170, -300, 0.8), (-90, -300, 0.7), (90, -300, 0.7), (-250, -300, 0.6), (250, -300, 0.6)][:domes]):
        h = 160 * r
        c.rectangle(dx - 40 * r, dy - h, 80 * r, h); fill(c, wall, a)
        c.move_to(dx - 55 * r, dy - h); c.curve_to(dx - 60 * r, dy - h - 90 * r, dx, dy - h - 110 * r, dx, dy - h - 150 * r)
        c.curve_to(dx, dy - h - 110 * r, dx + 60 * r, dy - h - 90 * r, dx + 55 * r, dy - h); c.close_path(); fill(c, GOLDD, a)
        c.set_source_rgba(*GOLDD, a); c.set_line_width(5); c.move_to(dx, dy - h - 150 * r); c.line_to(dx, dy - h - 200 * r)
        c.move_to(dx - 18, dy - h - 180 * r); c.line_to(dx + 18, dy - h - 180 * r); c.stroke()
    c.restore()
    if boom >= 0 and k < 1.0:
        for j in range(26):
            ang = j * 2.4; rr = 60 + 520 * eo(boom * 1.4) * (0.5 + (j % 5) / 8)
            c.arc(math.cos(ang) * rr * 0.6, -200 - abs(math.sin(ang)) * rr * 0.7, 40 + j % 4 * 20, 0, 6.283)
            fill(c, (0.7, 0.66, 0.6), 0.55 * (1 - k * 0.5))
    if boom >= 0:
        for j in range(4):
            c.arc(-200 + j * 130, -40 - 40 * (j % 2), 120, 0, 6.283); fill(c, (0.5, 0.47, 0.42), 0.6 * k)
    c.restore()

def ground(c, w, h):
    c.rectangle(0, h * 0.8, w, h); fill(c, (0.45, 0.42, 0.35))

def palace(c, w, h, a=1.0, label='ПАЛАЦ ПІОНЕРІВ'):
    c.rectangle(w * 0.15, h * 0.45, w * 0.7, h * 0.35); fill(c, (0.75, 0.72, 0.66), a)
    for i in range(8):
        c.rectangle(w * 0.18 + i * w * 0.083, h * 0.5, w * 0.05, h * 0.24); fill(c, (0.3, 0.4, 0.5), a)
    c.rectangle(w * 0.15, h * 0.42, w * 0.7, h * 0.04); fill(c, RED, a)
    if label: D.text(c, label, w / 2, h * 0.37, 32, RED, a, mono=True)

def pol(c, t, label, draw, x=170, y=110, w=780, h=680):
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.save(); c.rectangle(0, 0, w, h); c.clip(); draw(w, h); c.restore()
    D.text(c, label, w / 2, h + 66, 36, INK, 0.85, mono=True)
    c.restore()

def side(c, t, a, s1, s2=None, col=WHITE, d1=0.5, d2=1.1):
    D.slam(c, s1, 1430, 470 if s2 else 540, 84, t, a + d1, col=col)
    if s2: D.slam(c, s2, 1430, 600, 60, t, a + d2, bar=None, col=AMB)

def cpic(c, t, a, label, s1=None, s2=None, boom=None, wall=WALL, domes=7, sc=0.9, col=WHITE):
    D.desk(c, t, 600, 500)
    b = -1.0 if boom is None else clamp((t - a - boom) / 2.0)
    pol(c, t, label, lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, sc + 0.005 * (t - a), boom=b, wall=wall, domes=domes)))
    if s1: side(c, t, a, s1, s2, col)

def ppic(c, t, a, label, s1=None, s2=None, build=1.0):
    D.desk(c, t, 600, 500)
    pol(c, t, label, lambda w, h: (ground(c, w, h), palace(c, w, h, clamp((t - a) / 1.0) * build)))
    if s1: side(c, t, a, s1, s2)

def paper(c, t, t0, lines, head='ЦІЛКОМ ТАЄМНО', stamp=None, cps=30):
    D.desk(c, t, 960, 500)
    D.sheet(c, 460, 90, 1000, 900, rot=0.015, seed=int(t0 * 10) % 97)
    D.text(c, head, 500, 90, 40, RED, 0.9, mono=True)
    D.typed(c, lines, 90, 210, 60, t, t0 + 0.3, cps=cps, cursor=False); c.restore()
    if stamp: D.stamp(c, 1180, 860, stamp, t, t0 + 2.4, 80)

def big(c, t, a, s1, s2=None, col=WHITE):
    D.desk(c, t); D.dust(c, t, 960, 540)
    D.slam(c, s1, 960, 470 if s2 else 540, 110, t, a + 0.2, col=col)
    if s2: D.slam(c, s2, 960, 640, 80, t, a + 0.7, bar=None, col=AMB)

def cnt(c, t, a, v, suf, label=None):
    D.desk(c, t); D.counter(c, v, 960, 470, 200, t, a + 0.1, d=1.3, suffix=suf)
    if label: D.slam(c, label, 960, 660, 80, t, a + 1.2, bar=None, col=AMB)

def book(c, t, a):
    D.desk(c, t, 960, 500)
    D.sheet(c, 560, 120, 800, 840, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ПУТІВНИК ПО КИЄВУ', 400, 100, 44, INK, 0.9)
    for k in range(9): c.rectangle(50, 180 + k * 64, 700, 12); fill(c, INK, 0.3)
    c.restore()
    for k in range(4): D.redact(c, 610, 420 + k * 128, 700, 46, (t - a - 0.4 - k * 0.3) / 0.3, k)

def cap(c, t, a):
    D.desk(c, t)
    D.sheet(c, 460, 160, 1000, 760, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'ПЕРЕНЕСЕННЯ СТОЛИЦІ · 1934', 500, 100, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    D.text(c, 'ХАРКІВ', 830 - 600, 420, 60, INK, 0.9, mono=True); D.text(c, 'КИЇВ', 1640 - 900, 420, 70, RED, 1, mono=True)
    k = eo(clamp((t - a - 0.5) / 1.4))
    c.set_source_rgba(*RED, 1); c.set_line_width(12); c.move_to(400, 400); c.line_to(400 + 230 * k, 400); c.stroke()
    c.restore()

def plan(c, t, a, kill=None):
    D.desk(c, t)
    D.sheet(c, 460, 120, 1000, 840, rot=0.01, seed=5, col=(0.88, 0.9, 0.86), holes=False)
    D.text(c, 'ПЛАН УРЯДОВОГО ЦЕНТРУ', 500, 90, 46, (0.1, 0.25, 0.2), 0.9, mono=True)
    c.set_source_rgba(0.1, 0.25, 0.2, 0.5); c.set_line_width(4)
    for k in range(6): c.move_to(80 + k * 170, 160); c.line_to(80 + k * 170, 780)
    for k in range(4): c.move_to(60, 200 + k * 170); c.line_to(940, 200 + k * 170)
    c.stroke()
    for (x, y, lab, d) in ((300, 460, 'МИХАЙЛІВСЬКИЙ', 0.4), (700, 460, 'СОФІЙСЬКИЙ', 0.9)):
        al = clamp((t - a - d) / 0.3)
        c.arc(x, y, 50, 0, 6.283); fill(c, GOLDD, al); D.text(c, lab, x, y + 110, 38, INK, al, mono=True)
    if kill is not None:
        al = clamp((t - kill) / 0.3)
        c.set_source_rgba(*RED, al); c.set_line_width(14)
        c.move_to(220, 380); c.line_to(380, 540); c.move_to(380, 380); c.line_to(220, 540); c.stroke()
    c.restore()

def icon(c, t, t0, gone_t=None):
    D.desk(c, t, 960, 500)
    D.sheet(c, 560, 120, 800, 840, rot=0.01, seed=3, col=(0.2, 0.15, 0.1), holes=False)
    gone = clamp((t - gone_t) / 2.5) if gone_t else 0.0
    for r in range(7):
        if r < 7 * gone: continue
        n = 7 - (r // 2)
        for i in range(n):
            x = 400 - n * 50 + i * 100 + 10; y = 700 - r * 100
            al = clamp((t - t0 - r * 0.15) / 0.3)
            c.rectangle(x, y, 80, 86); fill(c, GOLDD, al)
            c.rectangle(x + 10, y + 10, 60, 66); fill(c, (0.45, 0.25, 0.15), al)
    c.restore()

def mosaic(c, t, t0, strip=None):
    D.desk(c, t, 960, 500)
    D.sheet(c, 560, 120, 800, 840, rot=-0.01, seed=6, col=(0.25, 0.2, 0.15), holes=False)
    gone = clamp((t - strip) / 4.0) if strip else 0.0
    for i in range(16):
        for j in range(16):
            k = (i * 7 + j * 13) % 256 / 256
            if k < gone: continue
            cx, cy = i - 7.5, j - 7.5
            d = math.hypot(cx, cy * 0.8)
            col = GOLDD if d > 4.5 else ((0.55, 0.12, 0.12) if (i + j) % 3 == 0 else (0.15, 0.3, 0.5))
            if 3.2 < d < 4.5: col = (0.9, 0.85, 0.7)
            al = clamp((t - t0 - k * 0.8) / 0.3)
            c.rectangle(60 + i * 43, 80 + j * 43, 38, 38); fill(c, col, al)
    D.text(c, 'МОЗАЇКА · XII СТ.', 400, 800, 40, (0.9, 0.85, 0.7), 0.9, mono=True)
    c.restore()

def mines(c, t, t0):
    D.desk(c, t)
    D.sheet(c, 460, 120, 1000, 840, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'СХЕМА МІНУВАННЯ · 1941', 500, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    c.set_source_rgba(0.1, 0.2, 0.45, 0.8); c.set_line_width(5); c.rectangle(220, 180, 560, 500); c.stroke(); c.rectangle(350, 300, 300, 260); c.stroke()
    for k, (x, y) in enumerate([(250, 210), (750, 210), (250, 650), (750, 650), (500, 430), (380, 330), (620, 530)]):
        al = clamp((t - t0 - 0.5 - k * 0.3) / 0.2)
        if al > 0:
            c.arc(x, y, 22, 0, 6.283); fill(c, RED, al)
            c.set_source_rgba(*RED, al); c.set_line_width(4); c.move_to(x - 30, y - 30); c.line_to(x + 30, y + 30); c.move_to(x + 30, y - 30); c.line_to(x - 30, y + 30); c.stroke()
    c.restore()

def skyline(c, t, a):
    D.desk(c, t, 960, 600)
    for i in range(7):
        al = clamp((t - a - i * 0.2) / 0.3)
        church(c, 180 + i * 260, 760 + (i % 2) * 40, 0.33, a=al, domes=5 if i % 2 else 7, wall=WALL if i % 3 else BLUE)
    D.slam(c, 'МІСТО ЦЕРКОВ', 960, 200, 100, t, a + 1.0)

def paint(c, t, a):
    D.desk(c, t, 600, 500)
    def dr(w, h):
        ground(c, w, h); church(c, w / 2, h * 0.82, 0.9)
        p = clamp((t - a - 1.0) / 3.0)
        c.rectangle(0, 0, w * p, h * 0.8); fill(c, SKY)
        if 0 < p < 1:
            c.rectangle(w * p - 10, h * 0.2, 30, 160); fill(c, (0.4, 0.28, 0.15))
    pol(c, t, 'ФОТО · РЕТУШ', dr)
    side(c, t, a, 'ЗАМАЛЬОВАНО', 'НІБИТО НЕ БУЛО', d1=2.0, d2=2.6)

def rise(c, t, a):
    D.desk(c, t, 600, 500)
    def dr(w, h):
        ground(c, w, h); p = eo(clamp((t - a - 0.5) / 4.0))
        c.save(); c.rectangle(0, h * 0.82 - h * 0.85 * p, w, h); c.clip(); church(c, w / 2, h * 0.82, 0.9, wall=BLUE); c.restore()
    pol(c, t, 'ВІДБУДОВА · 1997–1999', dr)
    side(c, t, a, 'ВІДБУДОВАНО', 'НА СТАРОМУ МІСЦІ', d1=1.0, d2=1.6)

def two(c, t, a):
    D.desk(c, t)
    pol(c, t, 'СОФІЯ · МУЗЕЙ', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.7, wall=WALL, domes=7)), x=150, y=150, w=740, h=600)
    pol(c, t, 'МИХАЙЛІВСЬКИЙ', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.7, wall=BLUE, boom=clamp((t - a - 1.5) / 2.0))), x=1030, y=150, w=740, h=600)
    D.slam(c, 'ОДИН ЗАМІСТЬ ІНШОГО', 960, 70, 64, t, a + 0.5, bar=None, col=AMB)

def fin(c, t, a):
    D.desk(c, t)
    D.slam(c, 'ЯКИЙ ВТРАЧЕНИЙ ХРАМ', 960, 300, 80, t, a + 0.2)
    D.slam(c, 'ВИ ХОТІЛИ Б ПОБАЧИТИ?', 960, 430, 90, t, a + 0.8, bar=None, col=AMB)
    sb = t_of('Підпишись')
    if t > sb:
        D.stamp(c, 960, 680, 'ПІДПИШИСЬ', t, sb + 0.2, 120)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, sb + 0.6, 50)

S = [
 ('Київ, серпень', lambda c, t, a: (cpic(c, t, a, 'МИХАЙЛІВСЬКА ГОРА', boom=2.6, wall=BLUE), D.caption_bar(c, 'КИЇВ · СЕРПЕНЬ 1937', 1000, t, a), side(c, t, a, 'ВИБУХ', None, RED, d1=2.6))),
 ('Собор, який стояв', lambda c, t, a: cnt(c, t, a, 800, ' РОКІВ', 'БАТИЙ · ПОЖЕЖІ · ВІЙНИ')),
 ('А за три роки', lambda c, t, a: cpic(c, t, a, 'ПЕЧЕРСЬК · 1934', 'СОБОР МАЗЕПИ', 'ЗНИК ЗА РІК')),
 ('Ще за чотири роки', lambda c, t, a: cpic(c, t, a, 'ЛАВРА · 1941', 'УСПЕНСЬКИЙ', 'ЗЛЕТИТЬ У ПОВІТРЯ', boom=2.0)),
 ('Хто і навіщо', lambda c, t, a: big(c, t, a, 'ХТО І НАВІЩО', 'НИЩИВ СВЯТИНІ КИЄВА?')),
 ('І чому про це', lambda c, t, a: book(c, t, a)),
 ('Розділ перший', lambda c, t, a: chapter(c, t, a, 1, 'НОВА СТОЛИЦЯ')),
 ('Влітку тисяча', lambda c, t, a: cap(c, t, a)),
 ('Для влади це', lambda c, t, a: big(c, t, a, 'НЕ ПРОСТО', 'ПЕРЕЇЗД')),
 ('Київ — місто', lambda c, t, a: skyline(c, t, a)),
 ('А нова столиця', lambda c, t, a: ppic(c, t, a, 'ПРОЄКТ · 1934', 'ПАРАДИ', 'ПАЛАЦИ · МАЙДАНИ')),
 ('Архітектори', lambda c, t, a: paper(c, t, a, ['ЗАВДАННЯ:', 'урядовий центр', '', 'ДЕ?'], head='КОНКУРС · 1934')),
 ('Обирають найвище', lambda c, t, a: (plan(c, t, a), D.slam(c, 'ОДИН МУСИТЬ ЗНИКНУТИ', 960, 1010, 60, t, t_of('І один'), bar=None, col=RED))),
 ('Ще раніше', lambda c, t, a: cnt(c, t, a, 100, '+ ХРАМІВ', 'ЗАКРИТО У 1920–30-ті')),
 ('У них влаштовують', lambda c, t, a: paper(c, t, a, ['— склад', '— клуб', '— майстерня', '— цвинтар → парк'], head='ПЕРЕПРОФІЛЮВАТИ', stamp='ЗАКРИТО')),
 ('Але закрити', lambda c, t, a: big(c, t, a, 'ХТО СТАНЕ', 'ПЕРШИМ?', RED)),
 ('Розділ другий', lambda c, t, a: chapter(c, t, a, 2, 'СОБОР МАЗЕПИ')),
 ('На Печерську', lambda c, t, a: cpic(c, t, a, 'ПЕЧЕРСЬК · 1690-ті', 'МИКІЛЬСЬКИЙ', 'КОШТОМ МАЗЕПИ')),
 ('Всередині', lambda c, t, a: (icon(c, t, a), D.slam(c, '22 × 15,5 М', 960, 1010, 60, t, t_of('Майже двадцять'), bar=None, col=AMB))),
 ('Собор стоїть', lambda c, t, a: cnt(c, t, a, 240, ' РОКІВ', 'ЦАРІ · ВІЙНИ · РЕВОЛЮЦІЇ')),
 ("Але ім'я Мазепи", lambda c, t, a: paper(c, t, a, ['МАЗЕПА =', '  «зрада»', '  «націоналізм»'], head='ІДЕОЛОГІЯ', stamp='ВОРОГ')),
 ('За свідченнями', lambda c, t, a: paper(c, t, a, ['ВІЗИТ ДО КИЄВА', '', 'П. Постишев,', '2-й секретар', 'ЦК КП(б)У'], head='ЦІЛКОМ ТАЄМНО')),
 ('Бачачи храм', lambda c, t, a: big(c, t, a, '«А ЩО ЦЕ', 'ЗА ЦЕРКВА?»')),
 ("У тисяча дев'ятсот тридцять четвертому спершу", lambda c, t, a: (icon(c, t, a - 2, a + 0.6), D.slam(c, 'ІКОНОСТАС РОЗІБРАНО', 960, 1010, 60, t, a + 0.4, bar=None, col=RED))),
 ('Джерела розходяться', lambda c, t, a: paper(c, t, a, ['РОЗІБРАЛИ?', '', 'ПІДІРВАЛИ?'], head='ДЖЕРЕЛА РОЗХОДЯТЬСЯ', stamp='1934')),
 ('На його місці зводять', lambda c, t, a: ppic(c, t, a, 'ТЕ САМЕ МІСЦЕ', 'ПАЛАЦ', 'ПІОНЕРІВ')),
 ('А тим часом', lambda c, t, a: big(c, t, a, 'НАСТУПНА', 'ЦІЛЬ', RED)),
 ('Розділ третій', lambda c, t, a: chapter(c, t, a, 3, 'ЗОЛОТОВЕРХИЙ')),
 ('Михайлівський Золотоверхий собор —', lambda c, t, a: cpic(c, t, a, 'МИХАЙЛІВСЬКИЙ · XII СТ.', 'ЗОЛОТОВЕРХИЙ', 'ПОЧАТОК XII СТОЛІТТЯ', wall=BLUE)),
 ('Тут були', lambda c, t, a: mosaic(c, t, a)),
 ('Саме тут', lambda c, t, a: plan(c, t, a)),
 ('Керівництво', lambda c, t, a: (plan(c, t, a - 2), D.stamp(c, 760, 900, 'ЗНЕСТИ', t, a + 1.0, 110))),
 ('Ще в тисяча', lambda c, t, a: mosaic(c, t, a - 2, a + 0.3)),
 ('Навесні', lambda c, t, a: paper(c, t, a, ['11.04.1934', '', 'Політбюро', 'ЦК КП(б)У:', 'зняти мозаїки'], head='ПОСТАНОВА', stamp='КОМІСІЯ')),
 ('Частину мозаїк', lambda c, t, a: (D.desk(c, t, 960, 700, warm=0.6), train(c, t, 300 + 260 * (t - a), y=620, label='МОСКВА · ЛЕНІНГРАД'))),
 ('Деякі з них', lambda c, t, a: paper(c, t, a, ['Третяковська', 'галерея', '', 'Російський', 'музей'], head='ЗБЕРІГАЮТЬСЯ ДОСІ')),
 ('Києвознавці', lambda c, t, a: paper(c, t, a, ['«Просимо', 'зберегти', 'собор...»'], head='ЛИСТ ДО УРЯДУ', stamp='ВІДМОВЛЕНО')),
 ('У серпні тисяча', lambda c, t, a: cpic(c, t, a, 'МИХАЙЛІВСЬКИЙ · 1937', 'ПІДІРВАНО', None, boom=1.0, wall=BLUE, col=RED)),
 ('Вісімсот років', lambda c, t, a: cnt(c, t, a, 800, ' РОКІВ', 'ЗА ОДИН ДЕНЬ')),
 ('Урядовий центр так', lambda c, t, a: (D.desk(c, t, 600, 500), pol(c, t, 'ПУСТИР · 1940–1990-ті', lambda w, h: (ground(c, w, h), palace(c, w * 0.6, h, 1.0, label=None))), side(c, t, a, 'ЛИШЕ ОДНА', 'БУДІВЛЯ · ПУСТИР'))),
 ('Навіщо ж тоді', lambda c, t, a: big(c, t, a, 'НАВІЩО ТОДІ', 'БУЛО НИЩИТИ?')),
 ('Розділ четвертий', lambda c, t, a: chapter(c, t, a, 4, 'ЛИШЕ ПОЧАТОК')),
 ('Того ж часу', lambda c, t, a: cpic(c, t, a, 'ТРЬОХСВЯТИТЕЛЬСЬКА · 1183', 'ПОРУЧ', 'НА МИХАЙЛІВСЬКІЙ ПЛОЩІ', domes=3, sc=1.0)),
 ("У тисяча дев'ятсот тридцять п'ятому", lambda c, t, a: (cpic(c, t, a - 3, 'ТРЬОХСВЯТИТЕЛЬСЬКА · 1935', domes=3, sc=1.0, boom=3.4), D.stamp(c, 1430, 540, 'РОЗІБРАТИ', t, a + 0.4, 100))),
 ('Зникають і парафіяльні', lambda c, t, a: paper(c, t, a, ['ц. Іоанна Златоуста', 'ц. Олександра Невського', 'ц. Марії Магдалини', '...'], head='ЗНИЩЕНО · 1930-ті', cps=40)),
 ('Одна київська', lambda c, t, a: cnt(c, t, a, 14, ' ХРАМІВ', 'НА ВИСТАВЦІ · НАСПРАВДІ — БІЛЬШЕ')),
 ('Чому ж уціліла', lambda c, t, a: cpic(c, t, a, 'СОФІЯ КИЇВСЬКА', 'ЧОМУ', 'УЦІЛІЛА СОФІЯ?', domes=7, sc=0.85)),
 ('Софію перетворили', lambda c, t, a: (cpic(c, t, a, 'СОФІЯ КИЇВСЬКА', domes=7, sc=0.85), D.stamp(c, 1430, 540, 'МУЗЕЙ', t, a + 0.8, 130))),
 ('Влада ніби', lambda c, t, a: two(c, t, a)),
 ("Розділ п'ятий", lambda c, t, a: chapter(c, t, a, 5, 'ЛАВРА')),
 ('Третього листопада', lambda c, t, a: (cpic(c, t, a, 'ЛАВРА · 03.11.1941', boom=3.0), side(c, t, a, '03.11.1941', 'УСПЕНСЬКИЙ СОБОР', RED, d1=3.0, d2=3.5))),
 ('За радянських часів', lambda c, t, a: paper(c, t, a, ['«Злочин', 'німецьких', 'окупантів»'], head='ОФІЦІЙНА ВЕРСІЯ', stamp='КРАПКА')),
 ('Але після відкриття', lambda c, t, a: (D.desk(c, t), D.folder(c, 610, 140, 700, 780, t, title='АРХІВ', num='1941', open_p=clamp((t - a - 1) / 0.8)), D.stamp(c, 960, 560, 'РОЗСЕКРЕЧЕНО', t, a + 2.0, 110))),
 ('Перед відступом', lambda c, t, a: mines(c, t, a)),
 ('Ще у вересні', lambda c, t, a: big(c, t, a, 'ВЕРЕСЕНЬ 1941', 'ВИБУХИ НА ХРЕЩАТИКУ', RED)),
 ('Хто саме', lambda c, t, a: big(c, t, a, 'ХТО НАТИСНУВ', 'НА ДЕТОНАТОР?')),
 ('Розділ шостий', lambda c, t, a: chapter(c, t, a, 6, 'МОВЧАННЯ')),
 ('У радянських підручниках', lambda c, t, a: book(c, t, a)),
 ('На фотографіях', lambda c, t, a: paint(c, t, a)),
 ('Ціле покоління', lambda c, t, a: big(c, t, a, 'ЦІЛЕ ПОКОЛІННЯ', 'НЕ ЗНАЛО')),
 ("Ті, хто пам'ятав", lambda c, t, a: paper(c, t, a, ['Розповісти', 'про храм —', '«релігійна', ' пропаганда»'], head='НЕБЕЗПЕЧНО', stamp='МОВЧИ')),
 ('Лише після проголошення', lambda c, t, a: big(c, t, a, '1991', 'НАРЕШТІ — ПРАВДА', AMB)),
 ("У дев'ятдесятих", lambda c, t, a: rise(c, t, a)),
 ('А от оригінальні', lambda c, t, a: paper(c, t, a, ['Мозаїки', 'Михайлівського', 'досі в Росії'], head='УКРАЇНА ПРОСИТЬ', stamp='ПОВЕРНУТИ')),
 ('А Микільський собор Мазепи так', lambda c, t, a: (D.desk(c, t, 600, 500), pol(c, t, 'ПЛОЩА СЛАВИ · СЬОГОДНІ', lambda w, h: ground(c, w, h)), side(c, t, a, 'НЕ ПОВЕРНУВСЯ', 'ЛИШЕ ПЛОЩА', RED))),
 ('Отже, що', lambda c, t, a: big(c, t, a, 'ЦЕ БУВ', 'ПЛАН', RED)),
 ('Храми, що пережили', lambda c, t, a: (big(c, t, a, 'ПЕРЕЖИЛИ МОНГОЛІВ', 'НЕ ПЕРЕЖИЛИ СРСР'), D.slam(c, "ПАМ'ЯТЬ СИЛЬНІША ЗА ДИНАМІТ", 960, 860, 60, t, t_of("Але пам'ять"), bar=None, col=WHITE))),
 ('А тепер питання', lambda c, t, a: fin(c, t, a)),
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
