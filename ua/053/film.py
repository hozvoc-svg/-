"""Reel ua/053 — Kengir uprising 1954: 40 days of a self-run Gulag camp. Dossier style.
No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os, math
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
T = dict(date=t_of('Травень'), out=t_of('В\'язні'), wom=t_of('Жінки'), tank=t_of('Двадцять'), off=t_of('Офіційно'), wit=t_of('Свідки'), end=t_of('Такого'), q=t_of('Чи чули'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
STEPPE = (0.55, 0.47, 0.3); SKY = (0.55, 0.62, 0.68); DAWN = (0.85, 0.55, 0.4)

def camp(c, t, x=100, y=620, w=880, h=760, flags=0.0, gate=0.0, sky=SKY, women=0.0, tanks=None, label='КЕНГІР · 1954'):
    """полароїд: табір — паркан з колючим дротом, вишка, барак; flags 0..1 — білі прапори; gate 0..1 — ворота відчинені;
    women 0..1 — ряд жіночих силуетів, що тримаються за руки; tanks — x-зсув колони танків"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, sky)
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.rectangle(0, h * 0.55, w, h); fill(c, STEPPE)
    # barracks
    for k in range(3):
        bx = 60 + k * 230; c.rectangle(bx, h * 0.38, 190, 130); fill(c, (0.32, 0.27, 0.22))
        c.move_to(bx - 12, h * 0.38); c.line_to(bx + 95, h * 0.30); c.line_to(bx + 202, h * 0.38); c.close_path(); fill(c, (0.22, 0.18, 0.15))
        if flags > 0:
            a = clamp((flags - k * 0.25) / 0.4); fx = bx + 95; fy = h * 0.30
            c.set_source_rgb(0.2, 0.15, 0.1); c.set_line_width(5); c.move_to(fx, fy); c.line_to(fx, fy - 110 * eo(a)); c.stroke()
            if a > 0.5:
                wv = 8 * math.sin(t * 6 + k)
                c.move_to(fx, fy - 110); c.curve_to(fx + 30, fy - 120 + wv, fx + 50, fy - 100 - wv, fx + 80, fy - 108 + wv)
                c.line_to(fx + 80, fy - 58 + wv); c.curve_to(fx + 50, fy - 50 - wv, fx + 30, fy - 70 + wv, fx, fy - 60); c.close_path(); fill(c, WHITE)
    # tower
    tx, ty = w - 90, h * 0.6
    c.set_source_rgb(0.2, 0.15, 0.1); c.set_line_width(8)
    c.move_to(tx - 40, ty); c.line_to(tx - 20, ty - 300); c.move_to(tx + 40, ty); c.line_to(tx + 20, ty - 300); c.stroke()
    c.rectangle(tx - 50, ty - 360, 100, 60); fill(c, (0.22, 0.16, 0.11))
    # fence with gate
    fy = h * 0.72
    c.set_source_rgb(0.18, 0.14, 0.1); c.set_line_width(6)
    gx = w * 0.42; gw = 170
    for k in range(13):
        px = 20 + k * 70
        if gx - 10 < px < gx + gw + 10: continue
        c.move_to(px, fy); c.line_to(px, fy - 150)
    c.stroke()
    c.set_line_width(2.5)
    for r in range(4):
        yy = fy - 30 - r * 35
        c.move_to(0, yy)
        for k in range(60):
            xx = k * 16
            if gx < xx < gx + gw: c.move_to(xx, yy); continue
            c.line_to(xx, yy + (4 if k % 2 else -4))
        c.stroke()
    # gate leaves
    op = eo(gate)
    for s in (-1, 1):
        hx = gx if s < 0 else gx + gw; lw = gw / 2 * (1 - 0.8 * op)
        c.rectangle(hx if s < 0 else hx - lw, fy - 150, lw, 150); fill(c, (0.3, 0.24, 0.17))
    if women > 0:
        n = 9
        for k in range(n):
            a = clamp((women - k * 0.06) / 0.3)
            px = 70 + k * 92; py = h * 0.97
            c.arc(px, py - 140, 20, 0, 6.283); fill(c, (0.12, 0.1, 0.09), a)
            c.move_to(px - 26, py); c.line_to(px - 16, py - 115); c.line_to(px + 16, py - 115); c.line_to(px + 26, py); c.close_path(); fill(c, (0.12, 0.1, 0.09), a)
            c.move_to(px - 20, py - 100); c.line_to(px - 15, py - 90); fill(c, (0.12, 0.1, 0.09), a)
            if k < n - 1 and a > 0.8:
                c.set_source_rgba(0.12, 0.1, 0.09, 1); c.set_line_width(9); c.move_to(px + 14, py - 100); c.line_to(px + 78, py - 100); c.stroke()
    if tanks is not None:
        for k in range(5):
            bx = tanks - k * 210; by = h * 0.93
            c.rectangle(bx - 85, by - 50, 170, 50); fill(c, (0.16, 0.18, 0.13))
            c.rectangle(bx - 45, by - 90, 90, 42); fill(c, (0.2, 0.22, 0.16))
            c.rectangle(bx + 40, by - 76, 90, 12); fill(c, (0.16, 0.18, 0.13))
            for wk in range(5): c.arc(bx - 64 + wk * 32, by - 8, 13, 0, 6.283); fill(c, (0.08, 0.08, 0.07))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.caption_bar(c, 'ГУЛАГ · 1954', 300, t, 0.0)
    D.counter(c, 40, 540, 470, 170, t, -0.3, d=0.8, suffix=' ДНІВ')
    D.slam(c, 'ТАБІР БЕЗ ОХОРОНИ', 540, 580, 66, t, 0.9, bar=None, col=AMB)
    camp(c, t, y=700, h=700, flags=clamp((t - 0.4) / 1.6), gate=clamp(t / 1.2))

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 160, 560, 760, 820, rot=-0.02, seed=7, holes=False)
    D.text(c, 'ТРАВЕНЬ', 380, 130, 60, INK, 0.9, mono=True)
    D.text(c, '1954', 380, 400, 220, RED, clamp(lt / 0.3), mono=True)
    D.typed(c, ['КЕНГІР,', 'КАЗАХСТАН'], 120, 580, 64, lt, 0.8, cps=16, cursor=False)
    c.restore()

def s_out(c, t):
    lt = t - T['out']; D.desk(c, t, 540, 900)
    camp(c, t, y=600, flags=clamp((lt - 0.8) / 2.0), gate=clamp(lt / 0.8))
    D.slam(c, 'ОХОРОНУ ВИГНАНО', 540, 470, 76, t, T['out'] + 0.3)

def s_wom(c, t):
    lt = t - T['wom']; D.desk(c, t, 540, 900)
    camp(c, t, y=600, flags=1.0, gate=1.0, women=clamp(lt / 1.5), label='ЖІНОЧА ЗОНА')
    D.slam(c, 'ЖИВИЙ ЛАНЦЮГ', 540, 470, 80, t, T['wom'] + 0.5, col=AMB)

def s_tank(c, t):
    lt = t - T['tank']; D.desk(c, t, 540, 900)
    camp(c, t, y=720, h=680, flags=1.0, gate=1.0, sky=DAWN, tanks=-200 + 300 * lt, label='26 ЧЕРВНЯ · СВІТАНОК')
    D.counter(c, 5, 540, 450, 120, t, T['tank'] + 1.2, d=0.4, suffix=' ТАНКІВ')
    if lt > 2.2: D.counter(c, 1600, 540, 590, 76, t, T['tank'] + 2.2, d=0.8, suffix=' СОЛДАТІВ')

def s_off(c, t):
    lt = t - T['off']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 560, 800, 820, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ДОВІДКА МВС', 400, 120, 70, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['загиблих:'], 70, 290, 62, lt, 0.1, cps=20, cursor=False)
    D.text(c, '37', 400, 520, 220, INK, clamp((lt - 0.6) / 0.3), mono=True)
    c.restore()
    if t > T['wit']:
        D.stamp(c, 560, 1250, 'СОТНІ?', t, T['wit'] + 0.4, 140, rot=-0.12)

def s_end(c, t):
    lt = t - T['end']; D.desk(c, t, 540, 900)
    camp(c, t, y=640, flags=1.0, gate=1.0, label='КЕНГІР · 1954')
    D.slam(c, 'НАЙБІЛЬШЕ ПОВСТАННЯ ГУЛАГУ', 540, 470, 56, t, T['end'] + 0.3, col=AMB)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    camp(c, t, x=190, y=1000, w=700, h=420, flags=1.0, gate=1.0, label='КЕНГІР')
    D.slam(c, 'ЧИ ЧУЛИ ВИ ПРО КЕНГІР?', 540, 440, 76, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_out, s_wom, s_tank, s_off, s_end, s_q]
SCENES = [0, T['date'], T['out'], T['wom'], T['tank'], T['off'], T['end'], T['q']]
HITS = [0.9, T['out'] + 0.3, T['wom'] + 0.5, T['tank'] + 1.2, T['off'] + 0.6, T['wit'] + 0.4, T['end'] + 0.3, T['sbs'] + 0.2]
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
