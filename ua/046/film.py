"""Reel ua/046 — Torgsin 1933: 45 t of gold handed to the state in one year for flour.
Dossier style. No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
D = _load('dossier', os.path.join(HERE, '..', '..', 'autopilot', 'dossier.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(date=t_of('Двадцять'), occ=t_of('Німці'), boom=t_of('І раптом'), fire=t_of('Пожежа'), prop=t_of('Радянська'), arch=t_of('Але архівні'),
         mine=t_of('Ще влітку'), who=t_of('Хто віддав'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

def street(c, x, y, w, h, t, booms=(), fire=0.0, label='КИЇВ · ХРЕЩАТИК · 1941'):
    """полароїд: ряд будинків Хрещатика; booms — часи вибухів для кожного будинку; fire — вогонь і дим"""
    c.save(); c.translate(x, y)
T = dict(date=t_of('Тисяча'), shop=t_of('По всій'), goods=t_of('Тут є'), money=t_of('Але за'), gold=t_of('Тільки'), items=t_of('Люди несуть'),
         trade=t_of('За обручку'), who=t_of('А куди'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
GOLD = (0.88, 0.7, 0.25); GOLD2 = (0.7, 0.52, 0.15)

def bar(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 20); c.line_to(60, 20); c.line_to(45, -20); c.line_to(-45, -20); c.close_path(); fill(c, GOLD)
    c.move_to(-45, -20); c.line_to(45, -20); c.line_to(35, -28); c.line_to(-35, -28); c.close_path(); fill(c, (0.98, 0.85, 0.45))
    c.set_source_rgba(*GOLD2, 1); c.set_line_width(2); c.move_to(-60, 20); c.line_to(60, 20); c.line_to(45, -20); c.line_to(-45, -20); c.close_path(); c.stroke()
    c.restore()

def bars(c, t, t0, n=21, x0=540, y0=1450):
    k = 0
    for row in range(6):
        for q in range(6 - row):
            if k >= n: return
            a = clamp((t - t0 - k * 0.06) / 0.18)
            if a > 0: bar(c, x0 + (q - (5 - row) / 2) * 125, y0 - row * 50 - (1 - eo(a)) * 300)
            k += 1

def ring(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.set_source_rgb(*GOLD); c.set_line_width(14); c.arc(0, 0, 40, 0, 6.283); c.stroke(); c.restore()

def cross(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-8, -45, 16, 90); fill(c, GOLD); c.rectangle(-30, -25, 60, 16); fill(c, GOLD); c.restore()

def earrings(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-30, 30):
        c.new_path(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.arc(dx, -30, 10, 0, 6.283); c.stroke(); c.new_path(); c.arc(dx, 10, 18, 0, 6.283); fill(c, GOLD)
    c.restore()

def tooth(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-30, -30); c.curve_to(-30, -50, 30, -50, 30, -30); c.line_to(25, 10); c.line_to(12, 45); c.line_to(0, 10); c.line_to(-12, 45); c.line_to(-25, 10); c.close_path(); fill(c, GOLD); c.restore()

def storefront(c, lt):
    D.sheet(c, 140, 560, 800, 900, rot=0.0, seed=8, holes=False, col=(0.78, 0.74, 0.64))
    c.rectangle(60, 60, 680, 140); fill(c, (0.18, 0.22, 0.3))
    D.text(c, 'ТОРГСИН', 400, 160, 100, GOLD, clamp(lt / 0.4) * (0.8 + 0.2 * math.sin(lt * 8)))
    c.rectangle(80, 260, 260, 320); fill(c, (0.55, 0.62, 0.66)); c.rectangle(460, 260, 260, 320); fill(c, (0.55, 0.62, 0.66))
    for k in range(3): c.rectangle(110 + k * 75, 450, 55, 110); fill(c, (0.85, 0.82, 0.72))
    c.rectangle(300, 580, 200, 300); fill(c, (0.35, 0.25, 0.18))
    c.restore()

def shelf(c, lt):
    D.sheet(c, 120, 600, 840, 760, rot=0.015, seed=6, holes=False, col=(0.6, 0.48, 0.35))
    for r_ in range(2): c.rectangle(30, 330 + r_ * 330, 780, 20); fill(c, (0.4, 0.3, 0.2))
    labs = ['БОРОШНО', 'КРУПА', 'ОЛІЯ', 'ЦУКОР', 'СІЛЬ', 'МИЛО']
    for k, s in enumerate(labs):
        a = clamp((lt - k * 0.2) / 0.2)
        if a <= 0: continue
        bx = 70 + (k % 3) * 250; by = 330 + (k // 3) * 330
        c.move_to(bx + 20, by); c.curve_to(bx - 5, by - 120, bx + 40, by - 210, bx + 100, by - 210); c.curve_to(bx + 160, by - 210, bx + 205, by - 120, bx + 180, by); c.close_path(); fill(c, (0.9, 0.86, 0.74), a)
        D.text(c, s, bx + 100, by - 70, 26, INK, a, mono=True)
    c.restore()

def scales(c, t, lt):
    D.sheet(c, 120, 600, 840, 760, rot=-0.01, seed=3, holes=False, col=(0.88, 0.86, 0.78))
    ang = 0.2 * (1 - eo(clamp((lt - 0.4) / 1.0))) + 0.015 * math.sin(t * 3)
    c.rectangle(410, 200, 20, 450); fill(c, INK); c.rectangle(320, 640, 200, 24); fill(c, INK)
    c.save(); c.translate(420, 210); c.rotate(ang)
    c.rectangle(-270, -8, 540, 16); fill(c, INK)
    for sx in (-250, 250):
        c.set_source_rgba(*INK, 1); c.set_line_width(3); c.new_path(); c.move_to(sx, 0); c.line_to(sx - 80, 200); c.move_to(sx, 0); c.line_to(sx + 80, 200); c.stroke()
        c.save(); c.translate(sx, 200); c.rotate(-ang); c.rectangle(-110, 0, 220, 14); fill(c, INK)
        if sx < 0: ring(c, 0, -40, 0.8)
        else:
            c.move_to(-60, 0); c.curve_to(-80, -90, -40, -150, 0, -150); c.curve_to(40, -150, 80, -90, 60, 0); c.close_path(); fill(c, (0.9, 0.86, 0.74))
            D.text(c, 'БОРОШНО', 0, -50, 22, INK, 0.9, mono=True)
        c.restore()
    c.restore(); c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    bars(c, t, 0.1)
    D.caption_bar(c, 'УРСР · ГОЛОД', 300, t, 0.0)
    D.counter(c, 45, 540, 520, 200, t, -0.2, d=0.8, suffix=' ТОНН')
    D.slam(c, 'ЗОЛОТА', 540, 650, 80, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'УРСР', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '1933', 350, 470, 230, RED, clamp(lt / 0.3))
    c.restore()

def s_shop(c, t):
    lt = t - T['shop']; D.desk(c, t, 540, 900)
    storefront(c, lt - 1.5)
    D.slam(c, 'ДИВНА КРАМНИЦЯ', 540, 440, 90, t, T['shop'] + 0.5)

def s_goods(c, t):
    lt = t - T['goods']; D.desk(c, t, 540, 900, warm=1.2)
    shelf(c, lt)
    D.slam(c, 'Є ВСЕ', 540, 440, 130, t, T['goods'] + 0.3, col=AMB)

def s_money(c, t):
    lt = t - T['money']; D.desk(c, t, 540, 900)
    D.sheet(c, 160, 760, 760, 380, rot=0.05, seed=2, holes=False, col=(0.72, 0.78, 0.66))
    D.text(c, 'ДЕРЖБАНК СРСР', 380, 90, 44, INK, 0.8, mono=True)
    D.text(c, '10', 120, 260, 140, INK, 0.7); D.text(c, 'ЧЕРВОНЦІВ', 480, 250, 54, INK, 0.7, mono=True)
    c.restore()
    D.stamp(c, 540, 960, 'НЕ ПРИЙМАЄТЬСЯ', lt, 0.6, 80)

def s_gold(c, t):
    lt = t - T['gold']; D.desk(c, t, 540, 900, warm=1.2)
    for k in range(9):
        a = clamp((lt - k * 0.08) / 0.2); x = 300 + (k % 3) * 240; y = 900 + (k // 3) * 180
        c.arc(x, y - (1 - eo(a)) * 200, 70, 0, 6.283); fill(c, GOLD if k % 2 == 0 else (0.8, 0.8, 0.82), a)
    D.slam(c, 'ЛИШЕ ЗОЛОТО Й СРІБЛО', 540, 440, 76, t, T['gold'] + 0.3)

def s_items(c, t):
    lt = t - T['items']; D.desk(c, t)
    D.sheet(c, 140, 640, 800, 700, rot=0.0, seed=7, holes=False, col=(0.25, 0.2, 0.18))
    fns = [(ring, 'ОБРУЧКА'), (cross, 'ХРЕСТИК'), (earrings, 'СЕРЕЖКИ'), (tooth, 'КОРОНКА')]
    for k, (fn, lab) in enumerate(fns):
        a = clamp((lt - 0.2 - k * 0.55) / 0.25)
        if a <= 0: continue
        x = 220 + (k % 2) * 360; y = 200 + (k // 2) * 300
        fn(c, x, y, D.back(a)); D.text(c, lab, x, y + 110, 30, (0.9, 0.85, 0.7), a, mono=True)
    c.restore()
    D.slam(c, 'ВСЕ, ЩО МАЛИ', 540, 440, 100, t, T['items'] + 0.4)

def s_trade(c, t):
    lt = t - T['trade']; D.desk(c, t)
    scales(c, t, lt)
    D.slam(c, 'ОБРУЧКА = КІЛЬКА КГ', 540, 440, 76, t, T['trade'] + 0.8, col=AMB)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    bars(c, t, T['who'] - 3)
    D.slam(c, 'КУДИ ПІШЛО ЗОЛОТО?', 540, 430, 86, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1000, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1180, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_shop, s_goods, s_money, s_gold, s_items, s_trade, s_who]
SCENES = [0, T['date'], T['shop'], T['goods'], T['money'], T['gold'], T['items'], T['trade'], T['who']]
HITS = [0.9, T['shop'] + 0.5, T['goods'] + 0.3, T['money'] + 0.6, T['gold'] + 0.3, T['items'] + 0.4, T['trade'] + 0.8, T['sbs'] + 0.2]
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.06, dur=6)
    SC[idx](c, t); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    a = D.post(a, t, hits=HITS, cut=idx > 0, lt=lt)
    pil = Image.fromarray(a.astype(np.uint8)); engine.captions(pil, t)
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 10, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        NF = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
