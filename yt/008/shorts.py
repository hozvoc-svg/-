"""Three vertical Shorts linked to yt/008 (same «night river» style). Usage: python3 shorts.py sh1 [render|cover|t1 t2 ...]"""
import sys, os, math, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
FOLD = sys.argv[1]; MODE = sys.argv[2:] or ['render']
sys.argv = ['x', 'nop']
sys.path.insert(0, HERE)
import film as F
import cover as CV
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
F.W, F.H = W, H
os.chdir(os.path.join(HERE, FOLD))
A = json.load(open('align.json')); CH, ST, EN = A['characters'], A['character_start_times_seconds'], A['character_end_times_seconds']
TEXT = ''.join(CH); DUR = EN[-1] + 1.2
def t_of(p, after=0.0):
    k = TEXT.find(p)
    while k >= 0 and ST[k] < after: k = TEXT.find(p, k + 1)
    assert k >= 0, p
    return ST[k]
WORDS = []; i = 0
while i < len(TEXT):
    if TEXT[i] == ' ': i += 1; continue
    j = i
    while j < len(TEXT) and TEXT[j] != ' ': j += 1
    WORDS.append((TEXT[i:j], ST[i], EN[j - 1])); i = j
clamp, eio, fade, text, fill = F.clamp, F.eio, F.fade, F.text, F.fill
WHITE, AMB, WOOD, WOOD2, LAND, NIGHT = F.WHITE, F.AMB, F.WOOD, F.WOOD2, F.LAND, F.NIGHT

def title(c, s, a, y=330, size=92, col=WHITE):
    lines = s.split('|')
    for k, ln in enumerate(lines): text(c, ln, W / 2, y + k * size * 1.15, size, col, a)
def endcard(c, t, lt):
    F.sky(c, t); F.water(c, t, 1150); title(c, 'ПОВНА ІСТОРІЯ|У ДОВГОМУ ВІДЕО', fade(lt), y=640, size=96, col=AMB)
    text(c, 'НА КАНАЛІ «ЗАСЕКРЕЧЕНО»', W / 2, 960, 50, WHITE, fade(lt - 0.8))
def raft(c, x, y, a=1.0):
    for k in range(5): c.rectangle(x - 150, y - 50 + k * 22, 300, 18); fill(c, WOOD if k % 2 else WOOD2, a)
def vriver(c, a=1.0):
    c.set_line_width(60); c.set_source_rgba(*F.RIVER, a); c.move_to(420, -20); c.curve_to(800, 500, 250, 1100, 640, 1950); c.stroke()
def rpt(p):   # point on the river curve
    u = 1 - p; x = u**3 * 420 + 3 * u * u * p * 800 + 3 * u * p * p * 250 + p**3 * 640; y = u**3 * -20 + 3 * u * u * p * 500 + 3 * u * p * p * 1100 + p**3 * 1950
    return x, y
def houses(c, base, xs, a=1.0):
    for x in xs: F.house(c, x, base, 130, 95, a)
def ruins(c, x, base, a=1.0):
    for dx, hh, ww in ((-200, 180, 60), (-120, 260, 50), (40, 140, 70), (150, 220, 55)):
        c.rectangle(x + dx, base - hh, ww, hh); fill(c, (0.55, 0.5, 0.42), a)
    c.move_to(x - 120, base - 260); c.line_to(x - 30, base - 330); c.line_to(x + 40, base - 260); c.close_path(); fill(c, (0.55, 0.5, 0.42), a * 0.6)
def dam(c, y, a=1.0):
    c.rectangle(80, y, W - 160, 120); fill(c, (0.55, 0.55, 0.55), a); c.set_source_rgba(0.3, 0.3, 0.3, a); c.set_line_width(4)
    for k in range(7): c.rectangle(120 + k * 125, y + 30, 70, 90); c.stroke()

# ------------------------------------------------ painted stills, vertical crop with slow horizontal drift
from PIL import Image as _I
_vc = {}
def vstill(key):
    if key not in _vc:
        p = next((os.path.join(HERE, 'img', k2 + e) for k2 in (key + 'v', key) for e in ('.png', '.jpg') if os.path.exists(os.path.join(HERE, 'img', k2 + e))), None)
        if p:
            im = _I.open(p).convert('RGB'); sc = H * 1.06 / im.height; im = im.resize((int(im.width * sc), int(im.height * sc)), _I.LANCZOS)
            arr = np.dstack([np.array(im)[:, :, ::-1], np.full(im.size[::-1], 255, np.uint8)]).copy()
            _vc[key] = (cairo.ImageSurface.create_for_data(arr, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), arr)
        else: _vc[key] = None
    return _vc[key]
FOCUS = {'p6': 0.3, 'p7': 0.31, 'p8': 0.38, 'p1': 0.45}
TMUL = [1.0]
def vimg(key, d=1):
    def f(c, t, lt):
        v = vstill(key); k2 = key
        if v is None and key == 'raft': v = vstill('p6'); k2 = 'p6r'
        if v is None:
            c.rectangle(0, 0, W, H); fill(c, (0.12, 0.14, 0.2)); text(c, 'КАРТИНКА ' + key, W / 2, H / 2, 80, AMB); return
        sf = v[0]; p = clamp(lt / 14.0); fx = {'p6r': 0.74}.get(k2, FOCUS.get(key, 0.5)) * sf.get_width()
        ox = -(fx - W / 2) - d * 60 * (p - 0.5); ox = max(W - sf.get_width(), min(0, ox)); oy = -(sf.get_height() - H) / 2
        z = 1.0 + 0.04 * p; c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        c.set_source_surface(sf, ox, oy); c.paint(); c.restore()
    return f
def withtitle(fn, s, col=WHITE, size=100):
    def f(c, t, lt):
        fn(c, t, lt)
        g = cairo.LinearGradient(0, 0, 0, 700); g.add_color_stop_rgba(0, 0, 0, 0, 0.6); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.rectangle(0, 0, W, 700); c.fill()
        title(c, s, fade(lt - 0.7, 0.6) * TMUL[0], y=330, size=size, col=col); F.recon(c)
    return f
def iend(key):
    def f(c, t, lt):
        vimg(key)(c, t, lt + 20); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 0.5 * fade(lt)); c.fill()
        title(c, 'ПОВНА ІСТОРІЯ|У ДОВГОМУ ВІДЕО', fade(lt), y=640, size=96, col=AMB)
        text(c, 'НА КАНАЛІ «ЗАСЕКРЕЧЕНО»', W / 2, 960, 50, WHITE, fade(lt - 0.8))
    return f
SH1I = [(None, withtitle(vimg('p6'), 'КОЛОДА|ЗА КОЛОДОЮ', AMB, 110)), ('Козаки сплавляють', withtitle(vimg('raft', -1), 'ДНІПРОМ|ДО БЕРИСЛАВА')),
        ('Минає', withtitle(vimg('p8'), '1964|ПІД ВОДУ', AMB, 110)), ('А церква стоїть', withtitle(vimg('p7', 1), 'А ЦЕРКВА|СТОЇТЬ', AMB, 110)), ('Вона пережила', withtitle(vimg('p7', -1), 'ВИСТОЯЛА ДО|УДАРУ ДРОНА', AMB, 100)),
        ('Повна історія', iend('p1'))]
SH2I = [(None, withtitle(vimg('g1'), 'ЦЕРКВА|НА ВОДІ', AMB, 120)), ('Гусинці', withtitle(vimg('g2', -1), 'ГУСИНЦІ|1970-ті')),
        ('Людей переселили', withtitle(vimg('g3'), 'СЕЛО|ПІД ВОДОЮ', WHITE, 110)), ('Так Спасо', withtitle(vimg('g1', -1), 'ОДНА|ПОСЕРЕД ВОДИ')),
        ('А в двохтисячних', withtitle(vimg('g4'), 'ОСТРІВ|ПІДНЯЛИ', AMB, 110)), ('Повна історія', iend('g1'))]
SH3I = [(None, withtitle(vimg('k0'), 'ПІД ВОДОЮ|СТОЇТЬ ЦЕРКВА', AMB, 96)), ('Село Покровське', withtitle(vimg('k2', -1), 'ПОКРОВСЬКЕ|БІЛЯ НІКОПОЛЯ', WHITE, 96)),
        ('У п\'ятдесятих', withtitle(vimg('k1', -1), '1950-ті|КАХОВСЬКЕ МОРЕ', AMB, 100)), ('Шостого червня', withtitle(vimg('k3'), '6 ЧЕРВНЯ|2023', AMB, 110)),
        ('Археологи', withtitle(vimg('k4', -1), 'КОЗАЦЬКА|ЗБРОЯ', AMB, 110)), ('Повна історія', iend('k3'))]

# ------------------------------------------------ sh1: Переволочна church
def a0(c, t, lt):
    F.sky(c, t, 1.2); F.water(c, t, 1000); raft(c, 200 + lt * 60, 1150 + 8 * math.sin(t)); F.wchurch(c, 620, 1000, 0.8, 0.35)
    title(c, 'КОЛОДА|ЗА КОЛОДОЮ', fade(lt, 0.6), y=380, size=110, col=AMB); F.recon(c)
def a1(c, t, lt):
    F.sky(c, t, 1.2); c.rectangle(0, 1150, W, H); fill(c, LAND); F.wchurch(c, W / 2 + 60, 1150, 1.1); F.recon(c)
    text(c, '1784', W / 2, 380, 170, AMB, fade(lt)); text(c, 'ПЕРЕВОЛОЧНА', W / 2, 520, 70, WHITE, fade(lt - 1))
def a2(c, t, lt):
    F.mapbg(c, t); vriver(c); p = clamp(lt / 7); x, y = rpt(0.08 + 0.64 * p); raft(c, x, y)
    F.pin(c, *rpt(0.08), 'ПЕРЕВОЛОЧНА'); F.pin(c, *rpt(0.72), 'БЕРИСЛАВ', fade(lt - 5), right=False)
    text(c, 'ДНІПРОМ УНИЗ', W / 2, 1380, 70, F.MAPI, fade(lt - 1), shadow=False)
def a3(c, t, lt):
    c.rectangle(0, 0, W, H); fill(c, NIGHT); text(c, '1964', W / 2, 640, 200, AMB, fade(lt)); dam(c, 900, fade(lt - 0.8))
    text(c, 'ГРЕБЛЯ НА ДНІПРІ', W / 2, 1180, 64, WHITE, fade(lt - 1.2))
def a4(c, t, lt):
    F.sky(c, t); houses(c, 1250, (60, 300, 540, 780)); F.palisade(c, 0, W, 1250); lvl = H - (H - 900) * eio(lt / 5); F.water(c, t, lvl, 0.93); F.recon(c)
    title(c, 'ПЕРЕВОЛОЧНА|ПІД ВОДОЮ', fade(lt - 2), y=380, size=90)
def a5(c, t, lt):
    F.sky(c, t, 1.0); c.rectangle(0, 1150, W, H); fill(c, LAND); F.wchurch(c, W / 2 + 60, 1150, 1.1); F.recon(c)
    title(c, 'А ЦЕРКВА|СТОЇТЬ', fade(lt), y=380, size=110, col=AMB); text(c, 'БЕРИСЛАВ', W / 2, 1300, 64, WHITE, fade(lt - 1))
def a6(c, t, lt):
    F.sky(c, t); c.rectangle(0, 1150, W, H); fill(c, LAND); al = 1 - clamp((lt - 3) / 2.5); F.wchurch(c, W / 2 + 60, 1150, 1.1, al)
    for k in range(6): c.arc(W / 2 + (k - 3) * 60, 900 - max(0, lt - 3) * 60 - k * 40, 80, 0, 6.283); fill(c, (0.25, 0.25, 0.27), 0.3 * (1 - al))
    F.recon(c)
SH1 = [(None, a0), ('Тисяча сімсот', a1), ('Козаки сплавляють', a2), ('Минає', a3), ('На Дніпрі будують', a4),
       ('А церква стоїть', a5), ('Вона пережила', a6), ('Повна історія', endcard)]

# ------------------------------------------------ sh2: Гусинці
def island(c, t, lift=1.0, a=1.0):
    y0 = 1210 - 40 * lift
    c.move_to(140, 1230); c.curve_to(330, y0 - 90, 750, y0 - 90, 940, 1230); c.close_path(); fill(c, (0.2, 0.22, 0.15), a)
    CV.stone_church(c, 520, y0 - 40, 0.85)
def b0(c, t, lt):
    F.sky(c, t, 1.3); F.water(c, t, 1200); island(c, t); F.recon(c)
    title(c, 'ЦЕРКВА|НА ВОДІ', fade(lt, 0.6), y=380, size=120, col=AMB)
def b1(c, t, lt):
    F.sky(c, t, 1.2); c.rectangle(0, 1250, W, H); fill(c, LAND); island(c, t)
    houses(c, 1330, (40, 820)); houses(c, 1450, (200, 520)); F.recon(c)
    text(c, 'ГУСИНЦІ', W / 2, 380, 120, WHITE, fade(lt)); text(c, 'КИЇВЩИНА · 1970-ті', W / 2, 500, 60, AMB, fade(lt - 1))
def b2(c, t, lt):
    F.sky(c, t); c.rectangle(0, 1250, W, H); fill(c, LAND); island(c, t)
    houses(c, 1330, (40, 820)); houses(c, 1450, (200, 520)); lvl = H - (H - 1215) * eio(lt / 6); F.water(c, t, lvl, 0.95); F.recon(c)
def b3(c, t, lt):
    F.sky(c, t); F.water(c, t, 1200); island(c, t)
    c.set_line_width(6); c.set_source_rgba(*AMB, fade(lt) * (0.5 + 0.5 * math.sin(t * 3))); c.move_to(160, 1225); c.curve_to(330, 1030, 750, 1030, 920, 1225); c.stroke()
    title(c, 'НАЙВИЩИЙ|ПАГОРБ', fade(lt), y=380, size=110); F.recon(c)
def b4(c, t, lt):
    F.sky(c, t, 0.6); F.water(c, t, 1200); island(c, t, 0.0); F.recon(c); title(c, 'ДЕСЯТКИ РОКІВ|ЗАНЕДБАНА', fade(lt), y=380, size=90)
def b5(c, t, lt):
    F.sky(c, t, 1.2); F.water(c, t, 1200); island(c, t, eio(lt / 4)); F.recon(c); title(c, 'ОСТРІВ|ПІДНЯЛИ', fade(lt), y=380, size=110, col=AMB)
def b6(c, t, lt):
    F.sky(c, t, 1.3); F.water(c, t, 1200); island(c, t); F.boat(c, 1000 - lt * 70, 1400 + 6 * math.sin(t), 0.9, cargo=False); F.recon(c)
SH2 = [(None, b0), ('Гусинці', b1), ('Людей переселили', b2), ('Але церква', b3), ('Десятки років', b4),
       ('А в двохтисячних', b5), ('Тепер до неї', b6), ('Повна історія', endcard)]

# ------------------------------------------------ sh3: Покровське / Каховське море
def stone3(c, x, base, s=1.0, a=1.0, outline=False):
    c.save(); c.translate(x, base); c.scale(s, s)
    WL = (0.82, 0.78, 0.68); GR = (0.32, 0.36, 0.3)
    shapes = [(-230, -170, 460, 170), (-80, -300, 160, 130), (-210, -240, 110, 70), (100, -240, 110, 70)]
    for (rx, ry, rw, rh) in shapes:
        c.rectangle(rx, ry, rw, rh)
        if outline: c.set_source_rgba(*F.MAPI, a); c.set_line_width(5); c.stroke()
        else: fill(c, WL, a)
    for cx, top, r in ((0, -300, 85), (-155, -240, 55), (155, -240, 55)):
        c.move_to(cx - r, top); c.curve_to(cx - r, top - r * 1.3, cx + r, top - r * 1.3, cx + r, top); c.close_path()
        if outline: c.set_source_rgba(*F.MAPI, a); c.set_line_width(5); c.stroke()
        else: fill(c, GR, a)
    c.restore()
def under_ruins(c, t, lvl, a=0.6):
    F.sky(c, t); c.rectangle(0, 1250, W, H); fill(c, (0.3, 0.27, 0.2)); ruins(c, W / 2, 1300, a); F.water(c, t, lvl, 0.7)
def c0(c, t, lt):
    under_ruins(c, t, 950, 0.95); title(c, 'ПІД ВОДОЮ|СТОЇТЬ ЦЕРКВА', fade(lt, 0.6), y=380, size=96, col=AMB); F.recon(c)
def c1(c, t, lt):
    F.sky(c, t, 1.2); c.rectangle(0, 1250, W, H); fill(c, LAND); stone3(c, W / 2, 1250, 1.0); houses(c, 1250, (20, 900)); F.recon(c)
    text(c, 'ПОКРОВСЬКЕ', W / 2, 380, 110, WHITE, fade(lt)); text(c, 'БІЛЯ НІКОПОЛЯ', W / 2, 490, 60, AMB, fade(lt - 1))
def c2(c, t, lt):
    c.rectangle(0, 0, W, H); fill(c, F.MAPP); a = fade(lt)
    c.save(); c.translate(W / 2, 1100); c.rotate(0.6)   # перо
    c.move_to(0, -330); c.curve_to(110, -200, 90, 120, 0, 260); c.curve_to(-60, 120, -80, -200, 0, -330); fill(c, (0.95, 0.93, 0.88), a)
    c.set_source_rgba(*F.MAPI, a); c.set_line_width(5); c.move_to(0, -300); c.line_to(0, 330); c.stroke(); c.restore()
    text(c, '1843', W / 2, 420, 150, (0.5, 0.15, 0.1), a, shadow=False); text(c, 'ТАРАС ШЕВЧЕНКО', W / 2, 540, 70, F.MAPI, fade(lt - 0.8), shadow=False)
def c3(c, t, lt):
    F.sky(c, t); c.rectangle(0, 1250, W, H); fill(c, LAND); stone3(c, W / 2, 1250, 1.0)
    lvl = H - (H - 900) * eio(lt / 6); F.water(c, t, lvl, 0.93); text(c, '1950-ті', W / 2, 380, 120, AMB, fade(lt)); F.recon(c)
def c4(c, t, lt):
    F.mapbg(c, t); c.rectangle(0, 300, W, 1200); fill(c, F.RIVER, 0.55)
    for k in range(5):
        x, y = 220 + (k % 3) * 300, 600 + k * 170; F.pin(c, x, y, 'СІЧ', fade(lt - k * 0.5))
    text(c, '5 ЗАПОРІЗЬКИХ СІЧЕЙ', W / 2, 1420, 72, F.MAPI, fade(lt), shadow=False)
def c5(c, t, lt):
    lvl = 950 + 420 * eio((lt - 2) / 6); under_ruins(c, t, lvl, 0.6 + 0.4 * clamp((lt - 2) / 6))
    text(c, '6 ЧЕРВНЯ 2023', W / 2, 380, 110, AMB, fade(lt)); F.recon(c)
def c6(c, t, lt):
    F.sky(c, t, 1.2); c.rectangle(0, 1250, W, H); fill(c, (0.33, 0.29, 0.21)); ruins(c, W / 2, 1300); F.recon(c)
    title(c, 'РУЇНИ|З МУЛУ', fade(lt), y=380, size=110)
def c7(c, t, lt):
    F.sky(c, t, 1.2); c.rectangle(0, 1250, W, H); fill(c, (0.33, 0.29, 0.21))
    c.save(); c.translate(W / 2, 1380); c.rotate(-0.15); c.rectangle(-330, -10, 520, 20); fill(c, (0.35, 0.35, 0.37)); c.rectangle(170, -24, 200, 48); fill(c, WOOD); c.restore()
    title(c, 'КОЗАЦЬКА|ЗБРОЯ', fade(lt), y=380, size=110, col=AMB); F.recon(c)
def c8(c, t, lt): under_ruins(c, t, 1370, 1.0); title(c, 'ВОДА|ВІДДАЛА', fade(lt), y=380, size=120); F.recon(c)
SH3 = [(None, c0), ('Село Покровське', c1), ('Тарас Шевченко', c2), ('У п\'ятдесятих', c3), ('А разом', c4),
       ('Шостого червня', c5), ('І з мулу', c6), ('Археологи', c7), ('Вода ховала', c8), ('Повна історія', endcard)]

S = {'sh1': SH1I, 'sh2': SH2I, 'sh3': SH3I}[FOLD]
SCENES = [0.0]
for p, _ in S[1:]: SCENES.append(t_of(p, SCENES[-1]))
SC = [f for _, f in S]
assert all(SCENES[i] < SCENES[i + 1] for i in range(len(SCENES) - 1)), SCENES

_fc = ImageFont.truetype(F.FB, 74)
CAP_Y = int(H * 0.66)
def caption(img, t):
    cur = [w for w in WORDS if w[1] - 0.05 <= t]
    if not cur: return
    k = len(cur) - 1; g0 = k - (k % 3); grp = WORDS[g0:g0 + 3]
    if t > grp[-1][2] + 0.6: return
    d = ImageDraw.Draw(img); lines = [[]]
    for w in grp:
        trial = ' '.join(x[0] for x in lines[-1] + [w]).upper()
        if lines[-1] and _fc.getlength(trial) > W - 100: lines.append([w])
        else: lines[-1].append(w)
    for li, ln in enumerate(lines):
        line = ' '.join(x[0] for x in ln).upper(); x = (W - _fc.getlength(line)) / 2; y = CAP_Y + li * 92
        for w in ln:
            s_ = w[0].upper() + ' '; col = (255, 200, 80) if w[1] <= t <= w[2] + 0.05 else (250, 248, 240)
            d.text((x, y), s_, font=_fc, fill=col, stroke_width=7, stroke_fill=(0, 0, 0)); x += _fc.getlength(s_)

def frame(t, cap=True):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    z = 1.0 + 0.05 * eio(lt / 8)
    if idx > 0 and lt < 1.0:
        TMUL[0] = 1 - eio(min(1, lt / 0.5)); c.save(); SC[idx - 1](c, t, t - SCENES[idx - 1]); c.restore(); TMUL[0] = 1.0
        c.push_group(); SC[idx](c, t, lt); c.pop_group_to_source(); c.paint_with_alpha(eio(lt / 1.0))
    else:
        c.save(); SC[idx](c, t, lt); c.restore()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.5); c.set_source(g); c.paint()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]]
    img = Image.fromarray(a.copy())
    if cap: caption(img, t)
    return img

COVERQ = {'sh1': ('ЦЕРКВА, ЯКУ', 'ПУСТИЛИ ДНІПРОМ'), 'sh2': ('ДЕ ПОДІЛОСЯ', 'ЦЕ СЕЛО?'), 'sh3': ('ЩО ВІДДАЛА', 'ВОДА?')}[FOLD]
if MODE[0] == 'cover':
    img = frame(1.2, cap=False); d = ImageDraw.Draw(img); sz = 104
    while max(ImageFont.truetype(F.FB, sz).getlength(l) for l in COVERQ) > W - 80: sz -= 4
    f = ImageFont.truetype(F.FB, sz)
    d.rectangle([0, 230, W, 600], fill=(5, 7, 14))
    for k, ln in enumerate(COVERQ):
        w = f.getlength(ln); d.text(((W - w) / 2, 270 + k * 140), ln, font=f, fill=(255, 190, 70), stroke_width=6, stroke_fill=(0, 0, 0))
    img.save('cover.png'); print('cover ok')
elif MODE[0] == 'render':
    NF = int(DUR * FPS)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', 'video.mp4'], stdin=subprocess.PIPE)
    for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print('dur', DUR)
else:
    for s in MODE: frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'{FOLD}_{s}.png'))
