"""Reel ua/043 — Kalush: the only open-pit potash quarry in the world (1967), sinkholes over old mines, the pit filling with brine above the Dniester basin.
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
T = dict(date=t_of('Калуш'), dig=t_of('Радянська'), grow=t_of('Кар\'єр росте'), mines=t_of('Під містом'), sink=t_of('Земля'), hs=t_of('Сотні'),
         brine=t_of('А кар\'єр'), riv=t_of('Нижче'), who=t_of('Що буде'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
BRINE = (0.45, 0.62, 0.6); SOIL = (0.5, 0.42, 0.32); SALT = (0.88, 0.84, 0.8)

def pit(c, x, y, w, h, t, depth=1.0, brine=0.0, label='КАЛУШ · КАР\'ЄР'):
    """полароїд: кар'єр зверху — концентричні тераси, на дні розсіл"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 110); c.rectangle(0, 0, w, h + 110); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    c.rectangle(0, 0, w, h); fill(c, (0.5, 0.55, 0.38))
    cx, cy = w / 2, h / 2 + 10; n = max(1, int(8 * depth))
    for k in range(n):
        r = 340 - k * 38; sh = 0.62 + 0.03 * ((k % 2) * 2 - 1) - k * 0.03
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.72); c.arc(0, 0, r, 0, 6.283); c.restore(); fill(c, (sh + 0.1, sh, sh - 0.1))
    if brine > 0:
        r = 60 + 260 * brine
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.72); c.arc(0, 0, r, 0, 6.283); c.restore(); fill(c, BRINE, 0.95)
        c.set_source_rgba(*WHITE, 0.4); c.set_line_width(3)
        for k in range(3):
            rr = r * (0.4 + 0.2 * k) + 8 * math.sin(t * 2 + k)
            c.save(); c.translate(cx, cy); c.scale(1.0, 0.72); c.arc(0, 0, rr, 0.3, 2.4); c.restore(); c.stroke()
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def section(c, t, mode, lt):
    """розріз: місто зверху, під ним шахтні виробки; mode='sink' — провал; 'brine' — розсіл у кар'єрі"""
    D.sheet(c, 100, 620, 880, 760, rot=-0.015, seed=12, holes=False, col=(0.88, 0.86, 0.78))
    D.text(c, 'РОЗРІЗ', 440, 70, 44, INK, 0.9, mono=True)
    c.rectangle(40, 200, 800, 500); fill(c, SOIL)
    c.rectangle(40, 420, 800, 280); fill(c, SALT, 0.55)
    if mode in ('mines', 'sink'):
        for k in range(4):
            a = clamp((lt - 0.2 - k * 0.25) / 0.3); c.rectangle(80 + k * 190, 470, 150 * a, 50); fill(c, (0.15, 0.12, 0.1))
        c.rectangle(280, 200, 14, 300); fill(c, (0.15, 0.12, 0.1))
        drop = 0
        if mode == 'sink': drop = 160 * eo(clamp((lt - 0.4) / 0.9))
        for k in range(7):
            hx = 70 + k * 110; hy = 200
            if mode == 'sink' and 300 < hx < 600: hy += drop * (1 - abs(hx - 450) / 200)
            c.rectangle(hx, hy - 70, 70, 70); fill(c, (0.75, 0.7, 0.6)); c.move_to(hx - 6, hy - 70); c.line_to(hx + 35, hy - 105); c.line_to(hx + 76, hy - 70); c.close_path(); fill(c, (0.5, 0.35, 0.25))
        if mode == 'sink':
            c.move_to(300, 200); c.curve_to(380, 200 + drop, 520, 200 + drop, 600, 200); c.close_path(); fill(c, (0.12, 0.1, 0.08), clamp(drop / 80))
    else:
        c.move_to(160, 200); c.line_to(280, 640); c.line_to(600, 640); c.line_to(720, 200); c.close_path(); fill(c, (0.25, 0.22, 0.18))
        lv = 640 - 300 * eo(clamp(lt / 2.5))
        k0 = (lv - 200) / 440
        c.move_to(160 + 120 * (1 - k0) + 0, lv); c.line_to(280, 640); c.line_to(600, 640); c.line_to(720 - 120 * (1 - k0), lv); c.close_path(); fill(c, BRINE)
        c.set_source_rgba(*RED, 0.9); c.set_line_width(4); c.set_dash([12, 8]); c.move_to(130, 230); c.line_to(750, 230); c.stroke(); c.set_dash([])
        D.text(c, 'КРАЙ', 790, 240, 28, RED, 0.9, mono=True, align='l')
    c.restore()

def houses(c, t, t0):
    rnd = random.Random(9)
    for r_ in range(7):
        for q in range(8):
            i = r_ * 8 + q; hx = 120 + q * 110; hy = 700 + r_ * 120
            a = clamp((t - t0 - i * 0.01) / 0.2)
            if a <= 0: continue
            bad = rnd.random() < 0.45 and t > t0 + 0.8 + rnd.random()
            col = RED if bad else (0.85, 0.8, 0.7)
            c.rectangle(hx, hy, 60, 50); fill(c, col, a); c.move_to(hx - 6, hy); c.line_to(hx + 30, hy - 30); c.line_to(hx + 66, hy); c.close_path(); fill(c, col, a)

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    pit(c, 100, 640, 880, 760, t, depth=clamp(0.2 + t / 3.0), brine=0.0)
    D.caption_bar(c, 'УКРАЇНА · КАЛУШ', 300, t, 0.0)
    D.slam(c, 'ЄДИНИЙ У СВІТІ', 540, 500, 96, t, 0.3, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'КАЛУШ', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '1967', 350, 470, 230, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ПЕРШИЙ КОВШ', 540, 420, 96, t, T['date'] + 0.8)

def s_dig(c, t):
    lt = t - T['dig']; D.desk(c, t, 540, 900)
    pit(c, 100, 640, 880, 760, t, depth=clamp(lt / 2.5))
    D.slam(c, 'СІЛЬ ПРОСТО НЕБА', 540, 440, 88, t, T['dig'] + 0.6)

def s_grow(c, t):
    lt = t - T['grow']; D.desk(c, t, 540, 900)
    pit(c, 100, 640, 880, 760, t, depth=1.0)
    D.counter(c, 41, 540, 480, 190, t, T['grow'] + 0.2, d=1.0, suffix=' РІК')

def s_mines(c, t):
    lt = t - T['mines']; D.desk(c, t)
    section(c, t, 'mines', lt)
    D.slam(c, 'ПОРОЖНЕЧА ПІД МІСТОМ', 540, 440, 74, t, T['mines'] + 0.5)

def s_sink(c, t):
    lt = t - T['sink']; D.desk(c, t)
    section(c, t, 'sink', lt)
    D.slam(c, 'ПРОВАЛ', 540, 440, 130, t, T['sink'] + 0.9, col=AMB)

def s_hs(c, t):
    lt = t - T['hs']; D.desk(c, t)
    houses(c, t, T['hs'])
    D.slam(c, 'ЗОНА ПРОСІДАННЯ', 540, 440, 86, t, T['hs'] + 0.8)

def s_brine(c, t):
    lt = t - T['brine']; D.desk(c, t)
    section(c, t, 'brine', lt)
    D.slam(c, '+3–4 М ЩОРОКУ', 540, 440, 96, t, T['brine'] + 1.0, col=AMB)

def s_riv(c, t):
    lt = t - T['riv']
    D.board(c, lt, ['Львів', 'Чернівці'], 0.0)
    x, y = D.geo(24.37, 49.03); a = clamp((lt - 0.3) / 0.3)
    c.arc(x, y, 18 * D.back(a), 0, 6.283); fill(c, RED)
    D.text(c, 'КАЛУШ', x + 30, y - 20, 34, INK, a, mono=True, align='l')
    p = clamp((lt - 0.6) / 1.2); c.set_source_rgba(0.25, 0.4, 0.6, 0.9); c.set_line_width(10)
    c.move_to(*D.geo(23.6, 49.4)); c.curve_to(*D.geo(24.6, 49.0), *D.geo(25.8, 48.7), *D.geo(24.6 + 4.5 * p, 48.6 - 1.6 * p)); c.stroke()
    D.slam(c, 'ДНІСТЕР', 540, 420, 110, t, T['riv'] + 0.9)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    pit(c, 100, 640, 880, 760, t, depth=1.0, brine=0.85 + 0.1 * clamp(lt / 3))
    D.slam(c, 'ЩО БУДЕ ДАЛІ?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_dig, s_grow, s_mines, s_sink, s_hs, s_brine, s_riv, s_who]
SCENES = [0, T['date'], T['dig'], T['grow'], T['mines'], T['sink'], T['hs'], T['brine'], T['riv'], T['who']]
HITS = [0.3, T['date'] + 0.8, T['dig'] + 0.6, T['mines'] + 0.5, T['sink'] + 0.9, T['hs'] + 0.8, T['brine'] + 1.0, T['riv'] + 0.9, T['sbs'] + 0.2]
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
