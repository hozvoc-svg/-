"""«Досьє КДБ» — новий кодовий стиль (без справжніх фото і без ШІ-картинок).
Темний стіл під лампою, папери з машинописом, чорні цензурні смуги, червоні штампи,
коркова дошка з картою України і червоними нитками, великі кінетичні цифри,
друкарський растр (halftone) і кіношний грейдинг.

Використання у ua/NNN/film.py:
    D = _load('dossier', os.path.join(HERE, '..', '..', 'autopilot', 'dossier.py'))
    ... сцени малюють D.desk / D.sheet / D.typed / D.redact / D.slam / D.board ...
    у frame():  img = D.post(arr_rgb_float, t, hits=HITS, lt=lt, idx=idx)
Демо:  PREVIEW_DIR=d python3 autopilot/dossier.py   (кадри-приклади)
"""
import math, random, os, sys
import numpy as np
import cairo

W, H = 1080, 1920
def hx(s): s = s.lstrip('#'); return tuple(int(s[k:k + 2], 16) / 255 for k in (0, 2, 4))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x, s=2.2):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2

DESK = hx('15120E'); PAPER = hx('DCCFAE'); PAPER2 = hx('C9B98F'); INK = hx('1E1B17')
RED = hx('B3261E'); AMBER = hx('FFB238'); WHITE = (1, 1, 1); MANILA = hx('C8A866'); CORK = hx('8C6A43')
MONO = 'Liberation Mono'; SANS = 'Inter'

# ---------------------------------------------------------------- primitives
def fill(c, col, a=1.0): c.set_source_rgba(*col, a); c.fill()
def font(c, size, mono=False, bold=True):
    c.select_font_face(MONO if mono else SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
def text(c, s, x, y, size, col, a=1.0, mono=False, align='c', bold=True):
    font(c, size, mono, bold); e = c.text_extents(s)
    x0 = x - e.width / 2 - e.x_bearing if align == 'c' else (x - e.width - e.x_bearing if align == 'r' else x)
    c.move_to(x0, y); c.set_source_rgba(*col, a); c.show_text(s); return e.width
def shadow(c, x, y, w, h, r=40, a=0.55):
    for k in range(6):
        g = r * (1 - k / 6)
        c.rectangle(x - g * 0.3, y + g * 0.2, w + g * 0.6, h + g * 0.6); fill(c, (0, 0, 0), a / 6)

# ---------------------------------------------------------------- desk + lamp
def desk(c, t, lx=540, ly=760, r=1250, warm=1.0, seed=0):
    """темний стіл, тепла пляма лампи (ледь мерехтить), пил у світлі"""
    c.rectangle(0, 0, W, H); fill(c, DESK)
    rnd = random.Random(seed)
    c.set_line_width(2)
    for k in range(40):                                   # волокна дерева
        y = rnd.uniform(0, H); c.move_to(0, y)
        c.curve_to(300, y + rnd.uniform(-30, 30), 700, y + rnd.uniform(-30, 30), W, y + rnd.uniform(-20, 20))
        c.set_source_rgba(0, 0, 0, 0.25); c.stroke()
    fl = 1.0 - 0.06 * (math.sin(t * 23) * math.sin(t * 7.3) > 0.85) - 0.02 * math.sin(t * 3.1)
    g = cairo.RadialGradient(lx, ly, 20, lx, ly, r)
    g.add_color_stop_rgba(0, 1.0, 0.78, 0.45, 0.42 * warm * fl)
    g.add_color_stop_rgba(0.45, 0.9, 0.55, 0.25, 0.16 * warm * fl)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()

def dust(c, t, lx=540, ly=760, n=40, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        x0, y0, sp, ph = rnd.uniform(-500, 500), rnd.uniform(-700, 700), rnd.uniform(6, 22), rnd.uniform(0, 6.28)
        x = lx + x0 + math.sin(t * 0.4 + ph) * 40; y = ly + ((y0 - t * sp + 700) % 1400) - 700
        a = 0.35 * max(0, 1 - math.hypot(x - lx, y - ly) / 800)
        c.arc(x, y, rnd.uniform(1.5, 3.5), 0, 6.283); fill(c, (1, 0.9, 0.7), a)

# ---------------------------------------------------------------- paper
def sheet(c, x, y, w, h, rot=0.0, seed=1, col=PAPER, holes=True, ring=False):
    """аркуш з тінню; після виклику система координат = лівий верх аркуша (не забудь c.restore())"""
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.translate(-w / 2, -h / 2)
    shadow(c, 0, 0, w, h)
    c.rectangle(0, 0, w, h); fill(c, col)
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, 1, 1, 1, 0.10); g.add_color_stop_rgba(1, 0.35, 0.25, 0.1, 0.22)
    c.set_source(g); c.rectangle(0, 0, w, h); c.fill()
    rnd = random.Random(seed)
    for k in range(18):                                   # плями старості
        c.arc(rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(10, 60), 0, 6.283); fill(c, (0.45, 0.33, 0.15), 0.05)
    if ring:
        c.set_line_width(10); c.arc(w * 0.78, h * 0.82, 70, 0.3, 5.9); c.set_source_rgba(0.4, 0.25, 0.1, 0.25); c.stroke()
    if holes:
        for hy in (h * 0.3, h * 0.7): c.arc(36, hy, 13, 0, 6.283); fill(c, DESK, 0.9)

def typed(c, lines, x, y, size, t, t0, cps=26, lh=1.45, col=INK, cursor=True):
    """машинопис по рядках з кареткою; повертає True коли надруковано все"""
    if t < t0: return False
    n = int((t - t0) * cps); font(c, size, mono=True, bold=True)
    for i, s in enumerate(lines):
        if n <= 0: break
        part = s[:n]; n -= len(s)
        c.move_to(x, y + i * size * lh); c.set_source_rgba(*col, 0.92); c.show_text(part)
        if n < 0 and cursor and int(t * 5) % 2 == 0:
            e = c.text_extents(part); c.rectangle(x + e.x_advance + 4, y + i * size * lh - size * 0.8, size * 0.55, size * 0.95); fill(c, col, 0.8)
    return n >= 0

def redact(c, x, y, w, h, p, seed=0, col=(0.03, 0.03, 0.03)):
    """чорна цензурна смуга маркером, p 0..1 — прогрес мазка"""
    if p <= 0: return
    rnd = random.Random(seed); ww = w * eo(p)
    c.move_to(x, y + rnd.uniform(-3, 3))
    for k in range(1, 9): c.line_to(x + ww * k / 8, y + rnd.uniform(-5, 5))
    for k in range(8, -1, -1): c.line_to(x + ww * k / 8, y + h + rnd.uniform(-5, 5))
    c.close_path(); fill(c, col, 0.96)

def stamp(c, x, y, txt, t, t0, size=88, col=RED, rot=-0.12, d=0.28):
    """штамп «гуп» — падає з великого масштабу, легка нерівність фарби"""
    if t < t0: return
    p = clamp((t - t0) / d); k = 1 + 2.2 * (1 - eo(p)); a = 0.25 + 0.65 * p
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    font(c, size); e = c.text_extents(txt); w = e.width + 80; h = size * 1.6
    c.set_line_width(10); c.set_source_rgba(*col, a)
    c.rectangle(-w / 2, -h / 2, w, h); c.stroke()
    c.set_line_width(4); c.rectangle(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgba(*col, a); c.show_text(txt)
    rnd = random.Random(int(t0 * 100))                    # «пропуски фарби»
    for _ in range(40):
        c.arc(rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2), rnd.uniform(2, 9), 0, 6.283); fill(c, PAPER, 0.5 * p)
    c.restore()

def folder(c, x, y, w, h, t, title='СПРАВА №', num='0001', rot=0.0, open_p=0.0, mark='ЦІЛКОМ ТАЄМНО', org='СРСР · КДБ'):
    """папка-справа; open_p 0..1 відкриває обкладинку (вона «їде» вгору)"""
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(rot); c.translate(-w / 2, -h / 2)
    shadow(c, 0, 0, w, h, 50)
    c.move_to(0, 0); c.line_to(w * 0.34, 0); c.line_to(w * 0.38, -46); c.line_to(w * 0.7, -46); c.line_to(w * 0.74, 0); c.line_to(w, 0)
    c.line_to(w, h); c.line_to(0, h); c.close_path(); fill(c, hx('B8965A'))
    c.rectangle(24, 20, w - 48, h - 40); fill(c, PAPER2)     # аркуш усередині
    if open_p < 1:
        off = eio(open_p) * (w + 300)
        c.save(); c.translate(off, off * 0.15); c.rotate(0.25 * eio(open_p))
        c.rectangle(0, 0, w, h); fill(c, MANILA)
        c.set_line_width(3); c.set_source_rgba(*INK, 0.6); c.rectangle(40, 40, w - 80, h - 80); c.stroke()
        text(c, org, w / 2, 150, 46, INK, 0.75, mono=True)
        text(c, title + ' ' + num, w / 2, 290, 64, INK, 0.9, mono=True)
        c.set_line_width(3)
        for k in range(4):
            c.move_to(120, 420 + k * 80); c.line_to(w - 120, 420 + k * 80); c.set_source_rgba(*INK, 0.35); c.stroke()
        c.restore()
        if mark and off < 40: stamp(c, w / 2, h * 0.72, mark, 99, 0, 70)
    c.restore()

# ---------------------------------------------------------------- board + map
UA = [(22.1, 48.4), (22.7, 49.0), (22.6, 49.6), (23.6, 50.4), (24.0, 50.8), (23.6, 51.5), (24.9, 51.9), (26.0, 51.9), (27.8, 51.6),
      (29.3, 51.4), (30.2, 51.5), (30.6, 51.3), (30.9, 52.1), (31.8, 52.1), (33.2, 52.4), (34.1, 51.7), (34.4, 51.2), (35.4, 50.6),
      (36.1, 50.4), (37.4, 50.4), (38.0, 49.9), (39.2, 49.9), (40.1, 49.6), (39.7, 48.8), (40.0, 48.3), (39.7, 47.8), (38.2, 47.1),
      (37.4, 46.9), (35.9, 46.6), (35.0, 46.3), (34.6, 46.0), (35.4, 45.4), (36.6, 45.4), (35.1, 44.8), (34.0, 44.4), (33.4, 44.6),
      (33.6, 45.1), (32.5, 45.4), (33.6, 46.0), (32.0, 46.5), (31.5, 46.6), (30.8, 46.5), (30.2, 45.8), (29.7, 45.3), (28.2, 45.5),
      (28.9, 46.4), (30.0, 46.5), (29.6, 47.3), (29.2, 47.9), (28.2, 48.2), (27.5, 48.5), (26.6, 48.3), (25.0, 47.8), (24.0, 47.9), (22.9, 47.9)]
CITIES = dict(Київ=(30.52, 50.45), Чорнобиль=(30.22, 51.27), Харків=(36.23, 49.99), Дніпро=(35.05, 48.46), Запоріжжя=(35.14, 47.84),
              Одеса=(30.73, 46.48), Львів=(24.03, 49.84), Севастополь=(33.52, 44.62), Донецьк=(37.80, 48.0), Вінниця=(28.47, 49.23),
              Чернівці=(25.94, 48.29), Миколаїв=(31.99, 46.97), Феодосія=(35.38, 45.03), Кривий_Ріг=(33.39, 47.91), Жовті_Води=(33.50, 48.35))
def geo(lon, lat, ox=74, oy=640, s=78):
    return ox + (lon - 22.0) * 0.66 * s, oy + (52.6 - lat) * s

def board(c, t, pins=(), t0=0.0, ox=74, oy=640, s=78, string_p=1.0):
    """коркова дошка з контуром України, шпильки (назва міста з CITIES або (lon,lat)) і червоні нитки між ними"""
    c.rectangle(0, 0, W, H); fill(c, CORK)
    rnd = random.Random(9)
    for _ in range(900):
        c.rectangle(rnd.uniform(0, W), rnd.uniform(0, H), 3, 3); fill(c, (0.25, 0.16, 0.08), 0.35)
    c.save(); c.translate(8, 14)
    for i, (lo, la) in enumerate(UA):
        X, Y = geo(lo, la, ox, oy, s); (c.move_to if i == 0 else c.line_to)(X, Y)
    c.close_path(); fill(c, (0, 0, 0), 0.35); c.restore()
    for i, (lo, la) in enumerate(UA):
        X, Y = geo(lo, la, ox, oy, s); (c.move_to if i == 0 else c.line_to)(X, Y)
    c.close_path(); c.set_source_rgb(*PAPER); c.fill_preserve(); c.set_line_width(5); c.set_source_rgba(*INK, 0.7); c.stroke()
    pts = []
    for p in pins:
        lo, la = CITIES[p] if isinstance(p, str) else p
        pts.append((geo(lo, la, ox, oy, s), p if isinstance(p, str) else ''))
    if len(pts) > 1 and string_p > 0:                     # нитки тягнуться по черзі
        tot = string_p * (len(pts) - 1)
        c.set_line_width(5); c.set_source_rgba(*RED, 0.95)
        for k in range(len(pts) - 1):
            q = clamp(tot - k)
            if q <= 0: break
            (x1, y1), _ = pts[k]; (x2, y2), _ = pts[k + 1]
            c.move_to(x1, y1); c.line_to(x1 + (x2 - x1) * q, y1 + (y2 - y1) * q + math.sin(q * 3.14) * 18); c.stroke()
    for k, ((X, Y), name) in enumerate(pts):
        a = clamp((t - t0 - k * 0.25) / 0.25)
        if a <= 0: continue
        c.arc(X + 4, Y + 6, 17, 0, 6.283); fill(c, (0, 0, 0), 0.4 * a)
        c.arc(X, Y, 16 * back(a), 0, 6.283); fill(c, RED, a); c.arc(X - 5, Y - 5, 5, 0, 6.283); fill(c, WHITE, 0.6 * a)
        if name:
            nm = name.replace('_', ' ').upper(); font(c, 36, mono=True); e = c.text_extents(nm)
            c.rectangle(X + 22, Y - 34, e.width + 20, 48); fill(c, PAPER, a)
            text(c, nm, X + 32, Y + 2, 36, INK, a, mono=True, align='l')
    return [p for p, _ in pts]

# ---------------------------------------------------------------- kinetic type
def slam(c, s, x, y, size, t, t0, col=WHITE, bar=RED, d=0.22, sans=True):
    """слово «влітає» з масштабу 1.8 з перельотом; під ним червона планка"""
    if t < t0: return
    p = clamp((t - t0) / d); k = 1.8 - 0.8 * back(p)
    c.save(); c.translate(x, y); c.scale(k, k)
    font(c, size, mono=not sans); e = c.text_extents(s)
    if bar:
        bw = (e.width + 50) * eo(clamp((t - t0 - 0.1) / 0.25))
        c.rectangle(-bw / 2, size * 0.18, bw, size * 0.16); fill(c, bar)
    c.move_to(-e.width / 2 - e.x_bearing + 6, 6); c.set_source_rgba(0, 0, 0, 0.6 * p); c.show_text(s)
    c.move_to(-e.width / 2 - e.x_bearing, 0); c.set_source_rgba(*col, p); c.show_text(s)
    c.restore()

def counter(c, value, x, y, size, t, t0, d=1.0, suffix='', col=AMBER, mono=True):
    """цифра, що «накручується» до value (лічильник) з легким тремтінням"""
    if t < t0: return
    p = eo((t - t0) / d); v = int(round(value * p))
    s = f'{v:,}'.replace(',', ' ') + suffix
    jit = (1 - p) * 6
    text(c, s, x + math.sin(t * 90) * jit, y, size, col, 1.0, mono=mono)

def scan_lines(c, t, a=0.06):
    y = (t * 600) % H; c.rectangle(0, y, W, 6); fill(c, WHITE, a)

def caption_bar(c, s, y, t, t0, size=46):
    """жовто-чорний «гриф» угорі: СПРАВА · ДАТА · МІСЦЕ"""
    if t < t0: return
    p = eo((t - t0) / 0.3); font(c, size, mono=True); e = c.text_extents(s)
    w = (e.width + 60) * p
    c.rectangle(W / 2 - w / 2, y - size, w, size * 1.5); fill(c, (0.02, 0.02, 0.02), 0.85)
    c.save(); c.rectangle(W / 2 - w / 2, y - size, w, size * 1.5); c.clip()
    text(c, s, W / 2, y + 4, size, AMBER, 1.0, mono=True); c.restore()

# ---------------------------------------------------------------- post-processing
def set_size(w, h):
    """перемкнути бібліотеку на інший розмір кадру (довгі відео: set_size(1920, 1080))"""
    global W, H, GRAIN, VIG
    W, H = w, h
    rng = np.random.default_rng(7)
    GRAIN = [(rng.normal(0, 11, (H // 2, W // 2, 1))).repeat(2, 0).repeat(2, 1).astype(np.float32) for _ in range(6)]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    VIG = (1 - 0.62 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.58)) ** 2, 0, 1) ** 1.3)[:, :, None]
set_size(W, H)

def halftone(img, x0, y0, x1, y1, cell=9, tint=(40, 30, 22), paper=(220, 207, 174), contrast=1.0):
    """друкарський растр на прямокутнику (ілюстрація виглядає як газетний друк)"""
    x0 -= x0 % cell; y0 -= y0 % cell; x1 -= (x1 - x0) % cell; y1 -= (y1 - y0) % cell
    reg = img[y0:y1, x0:x1]; hh, ww = (y1 - y0) // cell, (x1 - x0) // cell
    lum = reg.reshape(hh, cell, ww, cell, 3).mean(axis=(1, 3, 4)) / 255.0
    lum = np.clip((lum - 0.5) * contrast + 0.5, 0, 1)
    yy, xx = np.mgrid[0:cell, 0:cell].astype(np.float32); d = np.hypot(yy - cell / 2 + 0.5, xx - cell / 2 + 0.5) / (cell * 0.72)
    r = np.sqrt(1 - lum)[:, None, :, None]                 # радіус точки ~ темряві
    dot = (d[None, :, None, :] < r).astype(np.float32)
    dot = dot.reshape(hh * cell, ww * cell)[:, :, None]
    img[y0:y1, x0:x1] = np.array(paper, np.float32) * (1 - dot) + np.array(tint, np.float32) * dot

def post(img, t, hits=(), cut=False, lt=1.0):
    """img: float32 HxWx3 RGB. Грейдинг «плівка»: теплі світла/холодні тіні, віньєтка, зерно, подряпини, удари"""
    lum = img.mean(axis=2, keepdims=True)
    img = img * 0.82 + lum * 0.18                          # трохи знебарвити
    img[:, :, 2:3] += (1 - lum / 255) * 10                 # холодні тіні
    img[:, :, 0:1] += (lum / 255) * 8                      # теплі світла
    img = img * VIG + GRAIN[int(t * 24) % 6]
    rnd = random.Random(int(t * 24))
    if rnd.random() < 0.35:                                # подряпина плівки
        x = rnd.randrange(40, W - 40); img[:, x:x + 2] += 40
    for h in hits:
        if 0 <= t - h < 0.25:
            sh = int(12 * (1 - (t - h) / 0.25)) + 1
            img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    if cut and lt < 0.12: img = img * 0.4 + 255 * 0.6 * (1 - lt / 0.12) + img * 0.6 * (lt / 0.12)
    return np.clip(img, 0, 255)

def camera(c, t, lt, hits=(), push=0.07, dur=5.0):
    """повільний наїзд + ручна камера + трясіння на ударах (викликати перед сценою, потім c.restore())"""
    z = 1.0 + push * eio(lt / dur); sh = 0
    for h in hits:
        if 0 <= t - h < 0.4: sh = 22 * (1 - (t - h) / 0.4)
    c.save(); c.translate(W / 2 + math.sin(t * 1.3) * 5 + math.sin(t * 61) * sh, H / 2 + math.cos(t * 1.1) * 5 + math.cos(t * 53) * sh)
    c.scale(z, z); c.translate(-W / 2, -H / 2)

# ---------------------------------------------------------------- cover
def make_cover(scene_fn, line1, banner, q1, q2, out='cover.png', t=2.5):
    """обкладинка в стилі досьє: кадр сцени + затемнений верх + гриф, червоний штамп-банер, жовте питання.
    Той самий кадр, з якого починається відео, тож після обкладинки немає «стрибка»."""
    from PIL import Image, ImageDraw, ImageFont
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s_); scene_fn(c, t)
    g = cairo.LinearGradient(0, 0, 0, 980); g.add_color_stop_rgba(0, 0, 0, 0, 0.92); g.add_color_stop_rgba(0.8, 0, 0, 0, 0.7); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, 980); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s_.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    img = Image.fromarray(post(a, 0.0).astype(np.uint8)); d = ImageDraw.Draw(img)
    fm = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', 58)
    fb = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
    w = d.textlength(line1, font=fm); d.rectangle([(W - w) / 2 - 30, 170, (W + w) / 2 + 30, 270], fill=(8, 8, 8))
    d.text(((W - w) / 2, 185), line1, font=fm, fill=(255, 178, 56))
    size = 84
    while ImageFont.truetype(fb, size).getlength(banner) > W - 170: size -= 4
    f = ImageFont.truetype(fb, size); w = f.getlength(banner)
    ban = Image.new('RGBA', (int(w) + 110, size + 90), (0, 0, 0, 0)); bd = ImageDraw.Draw(ban)
    bd.rectangle([4, 4, ban.width - 5, ban.height - 5], outline=(200, 30, 26), width=10)
    bd.text((55, 30), banner, font=f, fill=(225, 40, 32)); ban = ban.rotate(4, expand=True, resample=Image.BICUBIC)
    img.paste(ban, ((W - ban.width) // 2, 345), ban)
    for txt, y in ((q1, 590), (q2, 715)):
        if not txt: continue
        sz = 116
        while ImageFont.truetype(fb, sz).getlength(txt) > W - 90: sz -= 4
        f = ImageFont.truetype(fb, sz); w = f.getlength(txt)
        d.text(((W - w) / 2, y), txt, font=f, fill=(255, 178, 56), stroke_width=9, stroke_fill=(5, 5, 8))
    img.save(out); return out

# ---------------------------------------------------------------- demo
def _demo_scene(c, t):
    if t < 3.0:                                            # хук: число + штамп на столі
        desk(c, t); dust(c, t)
        c.save(); c.translate(540, 980); c.rotate(-0.04); c.translate(-540, -980)
        folder(c, 150, 620, 780, 900, t, num='1986-04', open_p=clamp((t - 1.6) / 0.8)); c.restore()
        caption_bar(c, 'ПРИПʼЯТЬ · 26.04.1986 · 01:23', 300, t, 0.1)
        counter(c, 36, 540, 520, 190, t, 0.2, d=0.9, suffix=' ГОД')
        slam(c, 'МОВЧАННЯ', 540, 1580 - 200, 120, t, 1.0)
    elif t < 6.0:                                          # документ із цензурою
        lt = t - 3.0; desk(c, t, 540, 900)
        sheet(c, 110, 380, 860, 1120, rot=0.03, seed=4, ring=True)
        text(c, 'ЦІЛКОМ ТАЄМНО', 430, 110, 40, RED, 0.9, mono=True)
        typed(c, ['ДОВІДКА', '', 'Про обстановку на', 'обʼєкті у м. Прип\'ять.', 'Евакуацію населення', 'не проводити до', 'окремого розпорядження.'], 80, 220, 44, lt, 0.0, cps=40)
        redact(c, 80, 560, 600, 50, (lt - 1.6) / 0.4, 1); redact(c, 80, 625, 420, 50, (lt - 1.9) / 0.4, 2)
        c.restore(); stamp(c, 600, 1300, 'НЕ РОЗГОЛОШУВАТИ', lt, 2.2, 64)
    else:                                                  # дошка з картою
        lt = t - 6.0; board(c, lt, ['Київ', 'Чорнобиль', 'Вінниця', 'Харків'], 0.0, string_p=clamp((lt - 0.6) / 1.5))
        slam(c, 'ЩО ПРИХОВАЛИ?', 540, 1460, 104, lt, 1.2)

def demo(times=(0.05, 0.6, 1.3, 2.4, 3.4, 4.6, 5.5, 6.6, 7.6, 8.6)):
    from PIL import Image
    out = os.environ.get('PREVIEW_DIR', '.')
    ims = []
    for t in times:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        camera(c, t, t % 3.0, hits=(1.0, 5.2)); _demo_scene(c, t); c.restore()
        a = np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, [2, 1, 0]].astype(np.float32)
        a = post(a, t, hits=(1.0, 5.2))
        ims.append(Image.fromarray(a.astype(np.uint8)).resize((270, 480)))
    sheet_ = Image.new('RGB', (270 * 5, 480 * 2))
    for i, im in enumerate(ims): sheet_.paste(im, ((i % 5) * 270, (i // 5) * 480))
    sheet_.save(os.path.join(out, 'dossier_demo.png')); print('saved', os.path.join(out, 'dossier_demo.png'))
    make_cover(_demo_scene, 'ПРИПʼЯТЬ · 1986', 'ЕВАКУАЦІЮ НЕ ПРОВОДИТИ', 'ЧОМУ МОВЧАЛИ', '36 ГОДИН?', os.path.join(out, 'dossier_cover.png'), t=0.02)

if __name__ == '__main__':
    demo()
