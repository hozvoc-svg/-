"""Long video yt/008 — «Куди зникли ці міста України? 10 забутих історій» (calm, for 45+).
HORIZONTAL 1920x1080. New calm «night river» style: code-drawn reconstructions, slow camera, big captions.
Usage: python3 film.py [align.json]  |  PREVIEW_DIR=d python3 film.py 1.0 5.0 ..."""
import sys, os, math, json, subprocess
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
W, H, FPS = 1920, 1080, 30
PART = os.environ.get('PART', '1')
PDIR = '.' if PART == '1' else f'part{PART}'
ALIGN = os.environ.get('ALIGN', os.path.join(PDIR, 'align.json'))
A = json.load(open(ALIGN))
CH, ST, EN = A['characters'], A['character_start_times_seconds'], A['character_end_times_seconds']
TEXT = ''.join(CH); DUR = EN[-1] + 0.05
def t_of(p, after=0.0):
    k = TEXT.find(p)
    while k >= 0 and ST[k] < after: k = TEXT.find(p, k + 1)
    assert k >= 0, p
    return ST[k]
# sentences for captions
SENTS = []; i = 0
while i < len(TEXT):
    j = i
    while j < len(TEXT) and TEXT[j] not in '.?!': j += 1
    s = TEXT[i:j + 1].strip()
    if s: k = TEXT.find(s, i); SENTS.append((s, ST[k], EN[min(k + len(s) - 1, len(EN) - 1)]))
    i = j + 1

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eio(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def fade(lt, d=1.2): return eio(lt / d)
NIGHT = (0.05, 0.07, 0.13); DUSK = (0.16, 0.2, 0.32); HORIZ = (0.55, 0.42, 0.38)
WATER = (0.07, 0.15, 0.22); WAVE = (0.45, 0.6, 0.7); AMB = (1.0, 0.72, 0.3); WHITE = (0.96, 0.95, 0.92)
WOOD = (0.42, 0.29, 0.18); WOOD2 = (0.3, 0.2, 0.12); ROOF = (0.25, 0.2, 0.16); WALLC = (0.86, 0.82, 0.72)
LAND = (0.16, 0.17, 0.12); MAPP = (0.85, 0.8, 0.68); MAPI = (0.25, 0.2, 0.15); RIVER = (0.35, 0.55, 0.68)
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'

def fill(c, col, a=1.0): c.set_source_rgba(*col, a); c.fill()
def font(c, size, bold=True):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def text(c, s, x, y, size, col=WHITE, a=1.0, align='c', bold=True, shadow=True):
    font(c, size, bold); e = c.text_extents(s)
    x0 = x - e.width / 2 - e.x_bearing if align == 'c' else (x if align == 'l' else x - e.width)
    if shadow:
        c.move_to(x0 + 4, y + 4); c.set_source_rgba(0, 0, 0, 0.6 * a); c.show_text(s)
    c.move_to(x0, y); c.set_source_rgba(*col, a); c.show_text(s)
def big(c, a, s1, s2=None, y=430, col=WHITE, size=120, size2=72):
    text(c, s1, W / 2, y, size, col, a)
    if s2: text(c, s2, W / 2, y + size * 0.55 + size2 * 1.3, size2, AMB, a)
def recon(c, a=1.0):
    text(c, 'РЕКОНСТРУКЦІЯ', 60, 80, 30, (0.85, 0.85, 0.85), 0.75 * a, align='l', bold=False, shadow=False)

# ---------------------------------------------------------------- landscape pieces
def sky(c, t, glow=1.0):
    g = cairo.LinearGradient(0, 0, 0, H * 0.62)
    g.add_color_stop_rgb(0, *NIGHT); g.add_color_stop_rgb(0.7, *DUSK)
    g.add_color_stop_rgb(1, *[d + (h - d) * glow for d, h in zip(DUSK, HORIZ)])
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    for k in range(60):
        x = (k * 397) % W; y = (k * 173) % int(H * 0.45)
        c.arc(x, y, 1.6, 0, 6.283); fill(c, WHITE, 0.25 + 0.25 * math.sin(t * 0.7 + k))
    c.arc(W * 0.9, H * 0.12, 40, 0, 6.283); fill(c, (0.95, 0.9, 0.75), 0.85)

def water(c, t, y, a=1.0):
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgb(0, 0.12, 0.2, 0.28); g.add_color_stop_rgb(1, *WATER)
    c.set_source(g); c.rectangle(0, y, W, H - y); c.save(); c.clip(); c.paint_with_alpha(a)
    c.set_line_width(2)
    for k in range(26):
        yy = y + 10 + (k ** 1.35) * 9
        c.set_source_rgba(*WAVE, 0.18 * a * (1 - k / 30))
        c.move_to(0, yy)
        for x in range(0, W + 40, 40): c.line_to(x, yy + 4 * math.sin(x * 0.012 + t * 0.9 + k))
        c.stroke()
    c.arc(W * 0.8, y + 60, 1, 0, 1)
    for k in range(8):   # moon path
        c.rectangle(W * 0.8 - 60 + 15 * math.sin(t + k), y + 20 + k * 28, 120 - k * 10, 4); fill(c, (1, 0.95, 0.8), 0.25 * a)
    c.restore()

def house(c, x, base, w, h, a=1.0, lit=True, burn=0.0):
    c.rectangle(x, base - h, w, h); fill(c, WALLC, a)
    c.move_to(x - 12, base - h); c.line_to(x + w / 2, base - h - h * 0.75); c.line_to(x + w + 12, base - h); c.close_path(); fill(c, ROOF, a)
    if lit:
        c.rectangle(x + w * 0.3, base - h * 0.65, w * 0.4, h * 0.35); fill(c, AMB, 0.8 * a)
    if burn > 0:
        for k in range(5):
            fx = x + w * (0.1 + 0.2 * k); fh = (30 + 25 * math.sin(burn * 9 + k * 2)) * min(1, burn * 3)
            c.move_to(fx - 14, base - h - h * 0.4); c.curve_to(fx - 6, base - h - h * 0.4 - fh, fx + 6, base - h - h * 0.4 - fh, fx + 14, base - h - h * 0.4)
            fill(c, (1, 0.45 + 0.2 * math.sin(burn * 7 + k), 0.1), 0.85 * a)

def wchurch(c, x, base, s=1.0, a=1.0):
    """дерев'яна козацька церква: три зруби, три бані"""
    c.save(); c.translate(x, base); c.scale(s, s)
    for dx, w, h in ((-150, 110, 150), (-55, 110, 200), (55, 110, 150)):
        c.rectangle(dx, -h, w, h); fill(c, WOOD, a)
        c.set_source_rgba(*WOOD2, a); c.set_line_width(3)
        for yy in range(-h + 14, 0, 18): c.move_to(dx, yy); c.line_to(dx + w, yy)
        c.stroke()
        cx = dx + w / 2; top = -h
        for k, (bw, bh) in enumerate(((50, 40), (32, 34))):
            c.move_to(cx - bw, top); c.curve_to(cx - bw, top - bh, cx + bw, top - bh, cx + bw, top); c.close_path(); fill(c, (0.2, 0.3, 0.28), a)
            c.rectangle(cx - bw * 0.55, top - bh - 30, bw * 1.1, 30); fill(c, WOOD, a); top -= bh + 30
        c.set_source_rgba(*AMB, a); c.set_line_width(5); c.move_to(cx, top); c.line_to(cx, top - 45); c.move_to(cx - 15, top - 30); c.line_to(cx + 15, top - 30); c.stroke()
    c.restore()

def palisade(c, x0, x1, base, a=1.0):
    for x in range(int(x0), int(x1), 22):
        c.move_to(x, base); c.line_to(x, base - 70); c.line_to(x + 9, base - 86); c.line_to(x + 18, base - 70); c.line_to(x + 18, base); c.close_path(); fill(c, WOOD2, a)

def town(c, t, base=700, a=1.0, burn=-1.0, church=True, fort=True):
    c.rectangle(0, base, W, H - base); fill(c, LAND, a)
    if fort: palisade(c, 120, 520, base, a)
    for k, (x, w, h) in enumerate(((560, 120, 90), (720, 140, 100), (1210, 120, 85), (1370, 150, 95), (1560, 120, 80), (1720, 110, 75))):
        house(c, x, base, w, h, a, burn=(burn - k * 0.15) if burn > 0 else 0)
    if church: wchurch(c, 1040, base, 0.9, a)

def under(c, t, a_town=0.6, level=560):
    sky(c, t); water(c, t, level)
    c.save(); c.rectangle(0, level + 6, W, H); c.clip()
    c.translate(0, 120); town(c, t, base=level + 160, a=a_town); c.restore()

def boat(c, x, y, s=1.0, cargo=True, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-120, 0); c.line_to(120, 0); c.line_to(90, 34); c.line_to(-90, 34); c.close_path(); fill(c, WOOD2, a)
    if cargo:
        for k in range(3): c.arc(-50 + k * 50, -18, 20, 0, 6.283); fill(c, WOOD, a)
    c.restore()

# ---------------------------------------------------------------- map
def mapbg(c, t, a=1.0):
    c.rectangle(0, 0, W, H); fill(c, MAPP, a)
    for k in range(400):
        c.arc((k * 617) % W, (k * 331) % H, 1.2, 0, 6.283); fill(c, MAPI, 0.08 * a)
def dnipro(c, a=1.0, w=26):
    c.set_line_width(w); c.set_source_rgba(*RIVER, a)
    c.move_to(520, -20); c.curve_to(700, 260, 860, 380, 1000, 520); c.curve_to(1160, 680, 1180, 900, 1320, 1110); c.stroke()
def vorskla(c, a=1.0):
    c.set_line_width(10); c.set_source_rgba(*RIVER, a)
    c.move_to(1500, 140); c.curve_to(1380, 300, 1180, 380, 1020, 530); c.stroke()
def pin(c, x, y, label, a=1.0, col=(0.75, 0.12, 0.1), right=True):
    c.arc(x, y, 14, 0, 6.283); fill(c, col, a)
    text(c, label, x + (30 if right else -30), y + 14, 44, MAPI, a, align='l' if right else 'r', shadow=False)

# ---------------------------------------------------------------- scenes  (c, t, lt)
def s_under(c, t, lt): under(c, t); recon(c)
def s_past(c, t, lt):
    sky(c, t, 1.2); water(c, t, 760); town(c, t, base=760, a=fade(lt)); boat(c, 900, 900 + 6 * math.sin(t), 0.9); recon(c)
def s_1709(c, t, lt):
    sky(c, t); water(c, t, 640, 0.7); big(c, fade(lt), '1709', 'ШВЕДСЬКА АРМІЯ СКЛАЛА ЗБРОЮ', y=420, size=200)
def s_now(c, t, lt): sky(c, t); water(c, t, 560); text(c, 'СЬОГОДНІ', W / 2, 400, 90, WHITE, fade(lt) * 0.9)
def s_three(c, t, lt):
    c.rectangle(0, 0, W, H); fill(c, NIGHT)
    for k, (lab, x) in enumerate((('ПІД ВОДОЮ', 400), ('ПІД ПОЛЕМ', 960), ('РУЇНИ', 1520))):
        a = fade(lt - k * 1.3)
        c.save(); c.rectangle(x - 230, 300, 460, 340); c.clip()
        if k == 0: water(c, t, 300, a)
        elif k == 1:
            c.rectangle(x - 230, 300, 460, 340); fill(c, (0.35, 0.3, 0.16), a)
            c.set_source_rgba(0.5, 0.45, 0.25, a); c.set_line_width(4)
            for yy in range(320, 640, 30): c.move_to(x - 230, yy); c.line_to(x + 230, yy + 20)
            c.stroke()
        else:
            c.rectangle(x - 230, 300, 460, 340); fill(c, DUSK, a)
            for dx, hh in ((-120, 180), (-20, 120), (90, 210)): c.rectangle(x + dx, 640 - hh, 70, hh); fill(c, (0.5, 0.44, 0.38), a)
        c.restore()
        text(c, lab, x, 720, 64, WHITE, a)
def s_return(c, t, lt):
    sky(c, t); lvl = 560 + 260 * eio(lt / 6.0); water(c, t, lvl)
    for k in range(7): c.rectangle(300 + k * 200, lvl - 20, 120, 40); fill(c, (0.4, 0.36, 0.3), clamp((lvl - 600) / 150))
    recon(c)
def s_ten(c, t, lt): sky(c, t); water(c, t, 700); big(c, fade(lt), '10 ІСТОРІЙ', 'ВЛАШТОВУЙТЕСЯ ЗРУЧНІШЕ', y=400, size=170)
def chap(num, name):
    def f(c, t, lt):
        c.rectangle(0, 0, W, H); fill(c, NIGHT); a = fade(lt)
        text(c, 'ІСТОРІЯ ' + num, W / 2, 420, 64, AMB, a); text(c, name, W / 2, 600, 170, WHITE, a)
        c.rectangle(W / 2 - 300 * a, 660, 600 * a, 6); fill(c, AMB, a)
    return f
def s_map(c, t, lt):
    mapbg(c, t); dnipro(c); vorskla(c, fade(lt - 1.5)); text(c, 'ДНІПРО', 470, 200, 52, RIVER, 1, shadow=False)
    text(c, 'ВОРСКЛА', 1420, 120, 44, RIVER, fade(lt - 1.5), shadow=False)
    if lt > 3: pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', fade(lt - 3))
    text(c, 'ПОЛТАВЩИНА', 1500, 820, 60, MAPI, 1, shadow=False)
def s_fort(c, t, lt):
    sky(c, t, 1.2); water(c, t, 780); town(c, t, base=780, church=False); recon(c)
    if lt > 2: text(c, 'XVII СТОЛІТТЯ', W / 2, 220, 90, WHITE, fade(lt - 2))
def s_ferry(c, t, lt):
    sky(c, t, 1.2); water(c, t, 600); x = 300 + 1300 * clamp(lt / 14)
    boat(c, x, 760 + 5 * math.sin(t * 1.3), 1.4)
    c.set_line_width(3); c.set_source_rgba(0.8, 0.75, 0.6, 0.6); c.move_to(0, 740); c.line_to(W, 740); c.stroke()
    text(c, 'ПЕРЕПРАВА І МИТНИЦЯ', W / 2, 300, 90, WHITE, fade(lt)); recon(c)
def s_year(c, t, lt): c.rectangle(0, 0, W, H); fill(c, NIGHT); big(c, fade(lt), '1709', None, y=600, size=300, col=AMB)
def s_mazepa(c, t, lt):
    c.rectangle(0, 0, W, H); fill(c, NIGHT); a = fade(lt)
    c.save(); c.translate(W / 2, 520); c.rotate(-0.5)   # булава
    c.rectangle(-10, -40, 20, 320); fill(c, (0.75, 0.6, 0.3), a)
    for k in range(8):
        ang = k * math.pi / 4; c.move_to(0, -40); c.line_to(40 * math.cos(ang), -80 + 40 * math.sin(ang)); c.line_to(0, -120); c.close_path(); fill(c, (0.85, 0.7, 0.35), a)
    c.restore(); text(c, 'ПІДТРИМАЛИ ЗАПОРОЖЦІВ І МАЗЕПУ', W / 2, 850, 70, WHITE, a)
def s_burn(c, t, lt):
    sky(c, t, 1.6); town(c, t, base=800, burn=lt / 2.0, church=False)
    for k in range(6):
        y = 700 - (lt * 40 + k * 90) % 500; c.arc(500 + k * 230, y, 60 + k * 10, 0, 6.283); fill(c, (0.2, 0.2, 0.22), 0.35)
    text(c, 'КВІТЕНЬ 1709', W / 2, 200, 90, WHITE, fade(lt)); recon(c)
def s_route(c, t, lt):
    mapbg(c, t); dnipro(c); vorskla(c); pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', 1, right=False); pin(c, 1470, 180, 'ПОЛТАВА', 1)
    p = eio(lt / 5); c.set_source_rgba(0.75, 0.12, 0.1, 0.9); c.set_line_width(8); c.set_dash([24, 16])
    c.move_to(1470, 180); c.line_to(1470 + (1010 - 1470) * p, 180 + (525 - 180) * p); c.stroke(); c.set_dash([])
    text(c, 'ВІДСТУП ШВЕДСЬКОЇ АРМІЇ', 560, 800, 60, MAPI, fade(lt - 1), shadow=False)
def s_cross(c, t, lt):
    sky(c, t); water(c, t, 520)
    boat(c, 500 + 1100 * clamp(lt / 9), 640 + 4 * math.sin(t), 0.8, cargo=False)
    c.rectangle(0, 780, W, H); fill(c, LAND)
    for k in range(14):
        x = 80 + k * 135; c.move_to(x - 50, 840); c.line_to(x, 770); c.line_to(x + 50, 840); c.close_path(); fill(c, WALLC, 0.85)
    text(c, 'ПЕРЕПРАВИЛИСЯ НЕ ВСІ', W / 2, 260, 90, WHITE, fade(lt)); recon(c)
def s_surr(c, t, lt):
    sky(c, t); water(c, t, 640, 0.6); a = fade(lt)
    c.save(); c.translate(W / 2, 560)
    for sgn in (-1, 1):
        c.save(); c.rotate(sgn * 0.12); c.rectangle(-330, -8, 560, 16); fill(c, (0.75, 0.75, 0.78), a); c.rectangle(230, -20, 22, 40); fill(c, (0.7, 0.55, 0.3), a); c.restore()
    c.restore(); text(c, 'КАПІТУЛЯЦІЯ БІЛЯ ПЕРЕВОЛОЧНИ', W / 2, 300, 84, WHITE, a); text(c, '1709', W / 2, 790, 120, AMB, a)
def s_rebuilt(c, t, lt): sky(c, t, 1.2); water(c, t, 800); town(c, t, base=800, fort=False); recon(c); text(c, 'СВЯТО-ВВЕДЕНСЬКА ЦЕРКВА', W / 2, 200, 80, WHITE, fade(lt - 2))
def s_logs(c, t, lt):
    sky(c, t, 1.2); c.rectangle(0, 800, W, H); fill(c, LAND)
    p = clamp(lt / 9); wchurch(c, 700, 800, 0.9, 1 - p)
    for k in range(int(p * 18)):
        c.rectangle(1150 + (k % 3) * 20, 780 - (k // 3) * 26 - (k % 2) * 4, 420, 22); fill(c, WOOD if k % 2 else WOOD2)
    text(c, '1784', W / 2, 220, 120, AMB, fade(lt)); recon(c)
def s_raft(c, t, lt):
    mapbg(c, t); dnipro(c); pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', 1, right=False)
    c.set_line_width(26); c.set_source_rgba(*RIVER, 1); c.move_to(1320, 1110); c.stroke()
    p = eio(lt / 8); bx, by = 1010 + (1300 - 1010) * p, 525 + (1060 - 525) * p
    c.rectangle(bx - 30, by - 12, 60, 24); fill(c, WOOD2)
    if p > 0.95: pin(c, 1300, 1040, 'БЕРИСЛАВ', fade(lt - 7.6))
    text(c, 'ДНІПРОМ УНИЗ', 560, 820, 70, MAPI, fade(lt - 1), shadow=False)
def s_survived(c, t, lt): sky(c, t, 1.0); c.rectangle(0, 820, W, H); fill(c, LAND); wchurch(c, W / 2 + 100, 820, 1.2); recon(c); text(c, 'БЕРИСЛАВ', W / 2, 200, 90, WHITE, fade(lt))
def s_dam(c, t, lt):
    c.rectangle(0, 0, W, H); fill(c, NIGHT); big(c, fade(lt), '1964', None, y=360, size=220, col=AMB)
    c.rectangle(260, 640, 1400, 140); fill(c, (0.55, 0.55, 0.55)); c.set_source_rgba(0.3, 0.3, 0.3, 1); c.set_line_width(4)
    for k in range(10): c.rectangle(300 + k * 135, 680, 80, 100); c.stroke()
    text(c, 'ГРЕБЛЯ НА ДНІПРІ', W / 2, 860, 70, WHITE, fade(lt - 1))
def s_flood(c, t, lt):
    sky(c, t); lvl = H - (H - 470) * eio(lt / 10); town(c, t, base=820); water(c, t, lvl, 0.93); recon(c)
    text(c, 'ДЕСЯТКИ СІЛ ПІД ВОДОЮ', W / 2, 200, 84, WHITE, fade(lt - 3))
def s_move(c, t, lt):
    sky(c, t, 1.2); c.rectangle(0, 800, W, H); fill(c, LAND)
    for k in range(8): house(c, 220 + k * 190, 800, 120, 80, fade(lt - k * 0.3))
    text(c, 'СВІТЛОГІРСЬКЕ', W / 2, 230, 100, WHITE, fade(lt)); recon(c)
def s_gone(c, t, lt):
    sky(c, t); c.rectangle(0, 820, W, H); fill(c, LAND); a = 1 - clamp((lt - 4) / 3)
    wchurch(c, W / 2 + 100, 820, 1.2, a)
    if lt > 4:
        for k in range(6): c.arc(W / 2 + 100 + (k - 3) * 60, 600 - (lt - 4) * 50 - k * 30, 70, 0, 6.283); fill(c, (0.25, 0.25, 0.27), 0.3 * (1 - a))
    recon(c)
def s_twice(c, t, lt): under(c, t, 0.2); big(c, fade(lt), 'ЗНИКЛА ДВІЧІ', None, y=330, size=150)
def s_next(c, t, lt):
    mapbg(c, t); dnipro(c); text(c, 'СУЛА', 440, 420, 44, RIVER, fade(lt), shadow=False)
    c.set_line_width(10); c.set_source_rgba(*RIVER, fade(lt)); c.move_to(250, 300); c.curve_to(420, 420, 600, 300, 720, 260); c.stroke()

# ---------------------------------------------------------------- painted stills (Google Flow) with slow camera
IMG_DIR = os.path.join(HERE, 'img'); _cache = {}
def still(key):
    if key not in _cache:
        p = os.path.join(IMG_DIR, key + '.png')
        if not os.path.exists(p): p = os.path.join(IMG_DIR, key + '.jpg')
        if os.path.exists(p):
            im = Image.open(p).convert('RGB'); s = max(W * 1.12 / im.width, H * 1.12 / im.height)
            im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            arr = np.dstack([np.array(im)[:, :, ::-1], np.full(im.size[::-1], 255, np.uint8)]).copy()
            _cache[key] = cairo.ImageSurface.create_for_data(arr, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4); _cache[key + '_a'] = arr
        else: _cache[key] = None
    return _cache[key]
PANS = {}
FALLBACK = {'raft': ('p6', 0.74, 0.74, 1.6)}
def kb(key, t0, t1, d=0, fx=0.5, fy=0.5, zb=1.0):
    """Ken Burns: slow zoom and gentle drift around focus (fx, fy) with base zoom zb."""
    def f(c, t, lt):
        k2, x2, y2, z2 = key, fx, fy, zb
        if still(k2) is None and k2 in FALLBACK: k2, x2, y2, z2 = FALLBACK[k2]
        sf = still(k2); p = eio(clamp((t - t0) / max(1.0, t1 - t0)))
        if sf is None:
            c.rectangle(0, 0, W, H); fill(c, (0.12, 0.14, 0.2)); text(c, 'КАРТИНКА ' + key, W / 2, H / 2, 90, AMB); return
        z = z2 * (1.0 + 0.07 * (p if d % 2 == 0 else 1 - p))
        sw, sh = sf.get_width(), sf.get_height()
        cx = x2 * sw + (sw - W) * 0.08 * ((p - 0.5) if d in (0, 3) else (0.5 - p)); cy = y2 * sh + (sh - H) * 0.1 * (0.5 - p)
        # keep inside the image
        hw, hh = W / 2 / z, H / 2 / z; cx = min(max(cx, hw), sw - hw); cy = min(max(cy, hh), sh - hh)
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
        c.set_source_surface(sf, 0, 0); c.paint(); c.restore()
    return f
def toptext(c, a, s1, s2=None, size=96):
    g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.55 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, 420); c.fill()
    text(c, s1, W / 2, 190, size, WHITE, a)
    if s2: text(c, s2, W / 2, 190 + size * 0.55 + 70, 60, AMB, a)
def chapcard(c, a, num, name):
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 0.55 * a); c.fill()
    text(c, 'ІСТОРІЯ ' + num, W / 2, 420, 64, AMB, a); text(c, name, W / 2, 600, 170, WHITE, a)
    c.rectangle(W / 2 - 300 * a, 660, 600 * a, 6); fill(c, AMB, a)

# overlays: (start_phrase, end_phrase_or_None, fn(c, a))
OV = [('У тисяча сімсот', 'А сьогодні над', lambda c, a: toptext(c, a, '1709', 'ШВЕДСЬКА АРМІЯ СКЛАЛА ЗБРОЮ', 130)),
      ('Одні пішли', 'Інші лежать', lambda c, a: toptext(c, a, 'ПІД ВОДОЮ', None, 120)),
      ('Інші лежать', 'А одне місце', lambda c, a: toptext(c, a, 'ПІД ПОЛЕМ', None, 120)),
      ('А одне місце', 'Сьогодні десять', lambda c, a: toptext(c, a, 'ВОДА ВІДДАЛА', None, 120)),
      ('Сьогодні десять', 'Історія перша', lambda c, a: toptext(c, a, '10 ІСТОРІЙ', 'ВЛАШТОВУЙТЕСЯ ЗРУЧНІШЕ', 130)),
      ('Історія перша', 'Полтавщина.', lambda c, a: chapcard(c, a, 'ПЕРША', 'ПЕРЕВОЛОЧНА')),
      ('Тому тут', 'Працювала митниця', lambda c, a: toptext(c, a, 'XVII СТОЛІТТЯ', 'ФОРТЕЦЯ НАД ПЕРЕПРАВОЮ', 100)),
      ('А потім настав', 'Того року', lambda c, a: toptext(c, a, '1709', None, 160)),
      ('Того року', 'У квітні', lambda c, a: toptext(c, a, 'ПІДТРИМАЛИ ЗАПОРОЖЦІВ І МАЗЕПУ', None, 76)),
      ('У квітні', 'Минуло два', lambda c, a: toptext(c, a, 'КВІТЕНЬ 1709', None, 100)),
      ('Тут, біля', 'Містечко пережило', lambda c, a: toptext(c, a, 'КАПІТУЛЯЦІЯ', '1709 · ПЕРЕВОЛОЧНА', 110)),
      ('Його відбудували', 'І тут починається', lambda c, a: toptext(c, a, 'СВЯТО-ВВЕДЕНСЬКА ЦЕРКВА', None, 84)),
      ('І тут починається', 'І сплавили', lambda c, a: toptext(c, a, '1784', 'КОЛОДА ЗА КОЛОДОЮ', 140)),
      ('І сплавили', 'Бо в тисяча', lambda c, a: toptext(c, a, 'БЕРИСЛАВ', 'ЦЕРКВУ ЗІБРАЛИ ЗНОВУ', 100)),
      ('Бо в тисяча', 'Почало наповнюватися', lambda c, a: toptext(c, a, '1964', 'ГРЕБЛЯ НА ДНІПРІ', 150)),
      ('Почало наповнюватися', 'Людей переселили', lambda c, a: toptext(c, a, 'ДЕСЯТКИ СІЛ ПІД ВОДОЮ', None, 84)),
      ('Людей переселили', 'А її церква', lambda c, a: toptext(c, a, 'СВІТЛОГІРСЬКЕ', None, 100)),
      ('А її церква', 'Тож Переволочна', lambda c, a: toptext(c, a, 'БЕРИСЛАВ', None, 100)),
      ('Тож Переволочна', None, lambda c, a: toptext(c, a, 'ЗНИКЛА ДВІЧІ', '1709 · 1964', 140))]
if PART != '1': exec(open(os.path.join(PDIR, 'shots.py')).read())
OVT = [(t_of(p), t_of(q) if q else DUR, fn) for p, q, fn in OV]

def map1(c, t, lt):
    mapbg(c, t); dnipro(c); vorskla(c, fade(lt - 1.5)); text(c, 'ДНІПРО', 470, 200, 52, RIVER, 1, shadow=False)
    text(c, 'ВОРСКЛА', 1420, 120, 44, RIVER, fade(lt - 1.5), shadow=False)
    if lt > 3: pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', fade(lt - 3))
    text(c, 'ПОЛТАВЩИНА', 1500, 760, 60, MAPI, 1, shadow=False)
def map2(c, t, lt):
    mapbg(c, t); dnipro(c); vorskla(c); pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', 1, right=False); pin(c, 1470, 180, 'ПОЛТАВА', 1)
    p = eio(lt / 4); c.set_source_rgba(0.75, 0.12, 0.1, 0.9); c.set_line_width(8); c.set_dash([24, 16])
    c.move_to(1470, 180); c.line_to(1470 + (1010 - 1470) * p, 180 + (525 - 180) * p); c.stroke(); c.set_dash([])
    text(c, 'ВІДСТУП ШВЕДСЬКОЇ АРМІЇ', 560, 760, 60, MAPI, fade(lt - 1), shadow=False)
def map3(c, t, lt):
    mapbg(c, t); dnipro(c); pin(c, 1010, 525, 'ПЕРЕВОЛОЧНА', 1, right=False)
    p = eio(lt / 5); bx, by = 1010 + (1250 - 1010) * p, 525 + (740 - 525) * p
    c.rectangle(bx - 30, by - 12, 60, 24); fill(c, WOOD2)
    pin(c, 1250, 740, 'ДО БЕРИСЛАВА ↓', fade(lt - 4.5))
    text(c, 'ДНІПРОМ УНИЗ', 560, 760, 70, MAPI, fade(lt - 1), shadow=False)

# shot list: (start phrase, scene fn). Images p1..p8 — see PROMPTS.md
if PART == '1': _sh = [(None, 'p1'), ('Інші лежать', 'f1'), ('А одне місце', 'r1'), ('Полтавщина.', map1), ('Тут здавна', 'p2'), ('Працювала митниця', 'p3'),
       ('У квітні', 'p4'), ('І відступала', map2), ('Переправитися', 'p5'), ('Його відбудували', ('p2', 0.41, 0.4, 1.5)),
       ('І тут починається', 'p6'), ('І сплавили', 'raft'), ('Там храм', 'p7'), ('Бо в тисяча', 'p8'),
       ('А її церква', ('p7', 0.3, 0.45, 1.3)), ('Тож Переволочна', 'p1')]
SCENES = [0.0]
for p, _ in _sh[1:]: SCENES.append(t_of(p, SCENES[-1]))
SC = []
for k, (_, f) in enumerate(_sh):
    t1 = SCENES[k + 1] if k + 1 < len(SCENES) else DUR
    if isinstance(f, str): SC.append(kb(f, SCENES[k], t1, k))
    elif isinstance(f, tuple): SC.append(kb(f[0], SCENES[k], t1, k, f[1], f[2], f[3]))
    else: SC.append(f)
assert max(SCENES[i + 1] - SCENES[i] for i in range(len(SCENES) - 1)) <= 40, 'кадр довше 40 с'
assert all(SCENES[i] < SCENES[i + 1] for i in range(len(SCENES) - 1)), SCENES

_fc = ImageFont.truetype(FS, 56)
def caption(img, t):
    cur = [s for s in SENTS if s[1] - 0.1 <= t <= s[2] + 0.4]
    if not cur: return
    s = cur[-1][0]; d = ImageDraw.Draw(img, 'RGBA')
    words = s.split(); lines = ['']
    for w in words:
        if _fc.getlength(lines[-1] + ' ' + w) > W - 300: lines.append(w)
        else: lines[-1] = (lines[-1] + ' ' + w).strip()
    y = H - 70 - 66 * len(lines)
    d.rectangle([0, y - 20, W, H], fill=(0, 0, 0, 150))
    for k, ln in enumerate(lines):
        w = _fc.getlength(ln); d.text(((W - w) / 2, y + k * 66), ln, font=_fc, fill=(250, 248, 240), stroke_width=3, stroke_fill=(0, 0, 0))

XF = 1.6   # crossfade seconds
def draw_scene(c, idx, t):
    lt = t - SCENES[idx]
    c.save(); SC[idx](c, t, lt); c.restore()
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    if idx > 0 and lt < XF:
        draw_scene(c, idx - 1, t)
        c.push_group(); draw_scene(c, idx, t); c.pop_group_to_source(); c.paint_with_alpha(eio(lt / XF))
    else:
        draw_scene(c, idx, t)
    for t0, t1, fn in OVT:
        if t0 <= t < t1 - 0.6:
            a = min(eio((t - t0) / 0.7), eio((t1 - 0.6 - t) / 0.6)); fn(c, a)
    if _cache and any(v is not None for v in _cache.values()) and isinstance(_sh[idx][1], (str, tuple)): recon(c)
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.05)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); c.set_source(g); c.paint()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]]
    img = Image.fromarray(a.copy()); caption(img, t); return img

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] != 'render':
        for s in sys.argv[1:]: frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        NF = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', os.path.join(PDIR, 'video.mp4')], stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
