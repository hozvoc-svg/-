"""Reel ua/045 — Novoheorhiivsk: a whole town flooded by the Kremenchuk reservoir (1959–61), people moved, villages vanished under water.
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
T = dict(date=t_of('Новогеоргіївськ'), ges=t_of('На Дніпрі'), town=t_of('Місто з'), move=t_of('Людей'), hs=t_of('Будинки'), water=t_of('Вода піднімається'),
         vil=t_of('Під нею'), str=t_of('Кажуть'), who=t_of('Що ще'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
WATER = (0.25, 0.42, 0.55)

def town(c, t, water=0.0, zone=0.0, ghost=0.0, gone=0.0, x=100, y=600, w=880, h=880, label='НОВОГЕОРГІЇВСЬК · ПЛАН МІСТА'):
    """план міста зверху: квартали, церкви, школа, ринок; water 0..1 — вода, ghost — вулиці крізь воду"""
    D.sheet(c, x, y, w, h, rot=-0.012, seed=21, holes=False, col=(0.9, 0.88, 0.8))
    D.text(c, label, w / 2, 60, 34, INK, 0.85, mono=True)
    c.save(); c.rectangle(30, 90, w - 60, h - 120); c.clip()
    c.move_to(30, h - 160); c.curve_to(w * 0.3, h - 120, w * 0.6, h - 220, w - 30, h - 170); c.line_to(w - 30, h - 30); c.line_to(30, h - 30); c.close_path(); fill(c, WATER, 0.8)
    rnd = random.Random(4)
    for r_ in range(6):
        for q in range(6):
            bx = 60 + q * 130; by = 120 + r_ * 100; k = r_ * 6 + q
            if gone > 0 and rnd.random() < gone: continue
            c.rectangle(bx, by, 100, 70); fill(c, (0.62, 0.57, 0.5))
    for (px, py, lab) in [(255, 190, 'ЦЕРКВА'), (515, 390, 'ЦЕРКВА'), (385, 290, 'ШКОЛА'), (645, 490, 'РИНОК')]:
        if lab == 'ЦЕРКВА':
            c.rectangle(px - 5, py - 30, 10, 60); fill(c, INK); c.rectangle(px - 22, py - 15, 44, 10); fill(c, INK)
        else:
            c.rectangle(px - 50, py - 30, 100, 60); fill(c, (0.45, 0.35, 0.28))
        D.text(c, lab, px, py + 55, 22, INK, 0.9, mono=True)
    if zone > 0:
        c.set_source_rgba(*RED, 0.95); c.set_line_width(6); c.set_dash([18, 10])
        c.rectangle(45, 100, (w - 90) * zone, h - 150); c.stroke(); c.set_dash([])
        if zone >= 1: D.text(c, 'ЗОНА ЗАТОПЛЕННЯ', w / 2, h - 80, 40, RED, 1.0, mono=True)
    if water > 0:
        lv = (h - 30) - (h - 120) * water
        c.move_to(30, lv); 
        for k in range(0, int(w), 40): c.line_to(30 + k, lv + 8 * math.sin(k * 0.05 + t * 2))
        c.line_to(w - 30, h); c.line_to(30, h); c.close_path(); fill(c, WATER, 0.93)
    if ghost > 0:
        c.set_source_rgba(0.75, 0.85, 0.9, 0.35 * ghost); c.set_line_width(4)
        for q in range(7): c.move_to(50 + q * 130, 110); c.line_to(50 + q * 130, h - 40)
        for r_ in range(7): c.move_to(40, 110 + r_ * 100); c.line_to(w - 40, 110 + r_ * 100)
        c.stroke()
    c.restore(); c.restore()

def dam(c, t, lt):
    D.sheet(c, 120, 640, 840, 720, rot=0.015, seed=8, holes=False, col=(0.88, 0.86, 0.78))
    D.text(c, 'ДНІПРО · СХЕМА', 420, 70, 40, INK, 0.9, mono=True)
    c.rectangle(40, 300, 760, 160); fill(c, WATER, 0.85)
    p = eo(clamp((lt - 0.3) / 1.2)); c.rectangle(380, 300 - 120 * p, 80, 160 + 240 * p); fill(c, (0.5, 0.5, 0.52))
    if p >= 1:
        lv = clamp((lt - 1.5) / 1.5); c.rectangle(40, 300 - 140 * lv, 340, 140 * lv); fill(c, WATER, 0.85)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    town(c, t, water=0.1 + 0.45 * eo(clamp(t / 5.0)))
    D.caption_bar(c, 'УКРАЇНА · 1959', 300, t, 0.0)
    D.slam(c, 'МІСТО ПІД ВОДОЮ', 540, 490, 96, t, 0.3, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'НОВОГЕОРГІЇВСЬК', 350, 130, 46, INK, 0.9, mono=True)
    D.text(c, '1959', 350, 470, 230, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ПОЧАТОК КІНЦЯ', 540, 420, 96, t, T['date'] + 1.0)

def s_ges(c, t):
    lt = t - T['ges']; D.desk(c, t, 540, 900)
    dam(c, t, lt)
    D.slam(c, 'КРЕМЕНЧУЦЬКА ГЕС', 540, 440, 84, t, T['ges'] + 0.6)

def s_town(c, t):
    lt = t - T['town']; D.desk(c, t, 540, 900)
    town(c, t, zone=eo(clamp((lt - 1.2) / 1.2)))

def s_move(c, t):
    lt = t - T['move']; D.desk(c, t)
    D.sheet(c, 140, 560, 800, 860, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'НАКАЗ', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['про переселення', 'жителів міста', 'із зони затоплення'], 70, 280, 50, lt, 0.2, cps=22, cursor=False)
    c.restore()
    D.stamp(c, 560, 1250, 'ВИКОНАТИ', lt, 1.0, 100)

def s_hs(c, t):
    lt = t - T['hs']; D.desk(c, t, 540, 900)
    town(c, t, gone=clamp(lt / 2.5) * 0.7)
    D.slam(c, 'РОЗІБРАТИ', 540, 440, 110, t, T['hs'] + 0.4)

def s_water(c, t):
    lt = t - T['water']; D.desk(c, t, 540, 900)
    town(c, t, water=eo(clamp(lt / 2.2)), gone=0.7)
    D.counter(c, 2, 540, 470, 180, t, T['water'] + 0.5, d=0.6, suffix=' РОКИ')

def s_vil(c, t):
    lt = t - T['vil']
    D.board(c, lt, ['Київ', 'Дніпро', 'Кривий_Ріг'], 0.0)
    a = clamp((lt - 0.3) / 1.0)
    x0, y0 = D.geo(31.9, 49.5); x1, y1 = D.geo(33.4, 49.0)
    c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(0.35); c.scale(1.0, 0.35)
    c.arc(0, 0, (abs(x1 - x0) / 2 + 30) * eo(a), 0, 6.283); c.restore(); fill(c, WATER, 0.85)
    D.slam(c, 'ДЕСЯТКИ СІЛ', 540, 420, 110, t, T['vil'] + 0.6)

def s_str(c, t):
    lt = t - T['str']; D.desk(c, t, 540, 900)
    town(c, t, water=1.0, gone=0.7, ghost=clamp(lt / 1.2))
    D.slam(c, 'ВУЛИЦІ З-ПІД ВОДИ', 540, 440, 84, t, T['str'] + 1.0)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    town(c, t, water=1.0, gone=0.7, ghost=0.6 + 0.4 * math.sin(t * 2) ** 2)
    D.slam(c, 'ЩО НА ДНІ?', 540, 430, 120, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_ges, s_town, s_move, s_hs, s_water, s_vil, s_str, s_who]
SCENES = [0, T['date'], T['ges'], T['town'], T['move'], T['hs'], T['water'], T['vil'], T['str'], T['who']]
HITS = [0.3, T['date'] + 1.0, T['ges'] + 0.6, T['town'] + 2.4, T['move'] + 1.0, T['hs'] + 0.4, T['water'] + 0.5, T['vil'] + 0.6, T['str'] + 1.0, T['sbs'] + 0.2]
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
