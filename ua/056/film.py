"""Reel ua/056 — SVU show trial, Kharkiv opera, 1930. Dossier style.
No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os, math, cairo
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
T = dict(date=t_of('Харків'), bench=t_of('На лаві'), acc=t_of('Їх'), long=t_of('Суд'), nop=t_of('Але'), q=t_of('Хто ж'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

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


def stage(c, t, x=100, y=640, w=880, h=760, open_=1.0, seats=12, label='ОПЕРНИЙ ТЕАТР · ХАРКІВ'):
    """полароїд: сцена театру з завісою; open_ 0..1 — завіса розсувається; на сцені — лава підсудних і стіл суду"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, (0.12, 0.08, 0.06))
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.rectangle(80, 120, w - 160, h * 0.55); fill(c, (0.5, 0.38, 0.22))
    c.rectangle(80, 120 + h * 0.55, w - 160, 30); fill(c, (0.3, 0.2, 0.12))
    c.rectangle(w / 2 - 170, 220, 340, 80); fill(c, (0.55, 0.1, 0.08))
    D.text(c, 'СУД', w / 2, 278, 44, AMB, 1.0, mono=True)
    for k in range(seats):
        bx = 120 + (k % 6) * 110; by = 380 + (k // 6) * 95
        c.arc(bx, by, 18, 0, 6.283); fill(c, (0.15, 0.12, 0.1)); c.rectangle(bx - 22, by + 16, 44, 46); fill(c, (0.15, 0.12, 0.1))
    c.rectangle(110, 450, 680, 14); fill(c, (0.3, 0.2, 0.12)); c.rectangle(110, 545, 680, 14); fill(c, (0.3, 0.2, 0.12))
    cw = (w / 2) * (1 - 0.8 * eo(open_))
    for s in (0, 1):
        cx = 0 if s == 0 else w - cw
        c.rectangle(cx, 0, cw, h * 0.75); fill(c, (0.55, 0.08, 0.08))
        c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(5)
        for j in range(int(cw / 40)): c.move_to(cx + 20 + j * 40, 0); c.line_to(cx + 20 + j * 40, h * 0.75)
        c.stroke()
    c.rectangle(0, 0, w, 70); fill(c, (0.45, 0.06, 0.06))
    for k in range(9):
        hx = 50 + k * 98; hy = h * 0.88
        c.arc(hx, hy, 26, 0, 6.283); fill(c, (0.06, 0.05, 0.04)); c.rectangle(hx - 40, hy + 22, 80, 60); fill(c, (0.06, 0.05, 0.04))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def ticket(c, t, x, y, rot, n, a):
    c.save(); c.translate(x, y); c.rotate(rot)
    D.shadow(c, -170, -70, 340, 140); c.rectangle(-170, -70, 340, 140); fill(c, (0.92, 0.82, 0.55), a)
    c.set_source_rgba(*INK, 0.6 * a); c.set_line_width(3); c.set_dash([8, 6]); c.move_to(90, -70); c.line_to(90, 70); c.stroke(); c.set_dash([])
    D.text(c, 'КВИТОК', -40, -10, 40, INK, a, mono=True)
    D.text(c, 'СУД · №' + str(n), -40, 40, 28, RED, a, mono=True)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.caption_bar(c, 'ХАРКІВ · 1930', 300, t, 0.0)
    D.counter(c, 45, 540, 470, 170, t, -0.3, d=0.8)
    D.slam(c, 'ПІДСУДНИХ НА СЦЕНІ', 540, 580, 66, t, 0.9, bar=None, col=AMB)
    stage(c, t, y=700, h=700, open_=clamp(t / 1.6))

def s_tix(c, t):
    lt = t - t_of('а квитки'); D.desk(c, t)
    for k in range(6):
        a = clamp((lt - k * 0.25) / 0.25)
        if a > 0: ticket(c, t, 300 + (k % 2) * 420, 800 + k * 150 - 30 * (1 - eo(a)), -0.15 + k * 0.06, 100 + k * 37, a)
    D.slam(c, 'КВИТКИ НА СУД', 540, 520, 96, t, t_of('а квитки') + 0.3, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=0.03, seed=11, holes=False)
    D.text(c, 'БЕРЕЗЕНЬ', 350, 130, 66, INK, 0.9, mono=True)
    D.text(c, '1930', 350, 430, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_bench(c, t):
    D.desk(c, t)
    cards(c, t, T['bench'] + 0.3, [('СЕРГІЙ ЄФРЕМОВ', 'АКАДЕМІК'), ('ПРОФЕСОРИ', 'ВЧЕНІ'), ('ВЧИТЕЛІ', 'ПИСЬМЕННИКИ')], y0=560)

def s_acc(c, t):
    lt = t - T['acc']; D.desk(c, t)
    D.sheet(c, 140, 560, 800, 820, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ОБВИНУВАЧЕННЯ', 400, 120, 70, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['«Спілка', 'визволення', 'України»'], 70, 300, 70, lt, 0.6, cps=18, cursor=False)
    c.restore()
    D.stamp(c, 560, 1250, 'ЗМОВА', t, T['acc'] + 1.4, 120)

def s_long(c, t):
    lt = t - T['long']; D.desk(c, t, 540, 900)
    stage(c, t, y=760, h=640, open_=1.0)
    D.counter(c, 42, 540, 500, 150, t, T['long'] + 0.1, d=1.2, suffix=' ДНІ')

def s_nop(c, t):
    lt = t - T['nop']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 760, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ДОКАЗИ', 350, 110, 80, INK, 0.95)
    c.rectangle(40, 150, 620, 8); fill(c, INK)
    for k in range(5):
        c.rectangle(60, 230 + k * 90, 40, 40); c.set_source_rgba(*INK, 0.8); c.set_line_width(4); c.stroke()
    c.restore()
    D.stamp(c, 540, 1100, 'НЕМАЄ', t, t_of('знайшли'), 150, rot=-0.12)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    stage(c, t, x=190, y=1000, w=700, h=420, open_=1.0, label='ХАРКІВ · 1930')
    D.slam(c, 'ХТО ЇЇ ВИГАДАВ?', 540, 440, 86, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_tix, s_date, s_bench, s_acc, s_long, s_nop, s_q]
SCENES = [0, t_of('а квитки'), T['date'], T['bench'], T['acc'], T['long'], T['nop'], T['q']]
HITS = [0.9, t_of('а квитки') + 0.3, T['bench'] + 0.3, T['acc'] + 1.4, t_of('знайшли'), T['sbs'] + 0.2]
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
