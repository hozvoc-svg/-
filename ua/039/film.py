"""Reel ua/039 — Khreshchatyk, 24–28.09.1941: the centre of Kyiv blown up by mines laid in advance by Soviet authorities; blamed on the occupiers.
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
    D.shadow(c, 0, 0, w, h + 110); c.rectangle(0, 0, w, h + 110); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    g = cairo.LinearGradient(0, 30, 0, h); g.add_color_stop_rgb(0, 0.75, 0.78, 0.82); g.add_color_stop_rgb(1, 0.92, 0.9, 0.85); c.set_source(g); c.paint()
    n = 5; bw = (w - 60) / n
    for k in range(n):
        bx = 30 + k * bw; bh = h * (0.5 + 0.12 * ((k * 3) % 4)); top = h - bh
        tb = booms[k] if k < len(booms) else None
        hit = tb is not None and t >= tb
        if hit: bh *= 0.55 + 0.45 * max(0, 1 - (t - tb) / 0.6); top = h - bh
        c.rectangle(bx + 8, top, bw - 16, bh); fill(c, (0.55, 0.5, 0.46) if not hit else (0.32, 0.29, 0.27))
        c.move_to(bx + 4, top); c.line_to(bx + bw / 2, top - 40); c.line_to(bx + bw - 4, top); c.close_path(); fill(c, (0.45, 0.42, 0.4))  # фронтон
        for r_ in range(int(bh / 70)):
            for q in range(3):
                c.rectangle(bx + 22 + q * (bw - 44) / 3, top + 20 + r_ * 70, (bw - 44) / 3 - 14, 40); fill(c, (0.2, 0.2, 0.24) if hit else (0.82, 0.8, 0.72))
        if hit:
            fl = clamp(1 - (t - tb) / 0.35)
            if fl > 0: c.arc(bx + bw / 2, top + 40, 160 * (1 - fl) + 30, 0, 6.283); fill(c, (1, 0.9, 0.6), fl)
            F.smoke(c, bx + bw / 2, top, t, n=6, spread=0.7, a=0.45)
            if fire > 0: F.flame(c, bx + bw / 2, top + 20, 120 * fire, 90, t, k, 0.9)
    c.rectangle(30, h - 50, w - 60, 50); fill(c, (0.35, 0.35, 0.36))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    x0, y0 = c.user_to_device(30, 30); x1, y1 = c.user_to_device(w - 30, h)
    c.restore()
    return (max(0, x0), max(0, y0), min(W, x1), min(H, y1))

def plan(c, t, t0):
    """план вулиці зверху: квартали і червоні позначки мін, що зʼявляються"""
    D.sheet(c, 90, 520, 900, 900, rot=-0.02, seed=21, holes=False, col=(0.86, 0.84, 0.76))
    c.set_source_rgba(*INK, 0.25); c.set_line_width(2)
    for k in range(0, 900, 60): c.move_to(k, 0); c.line_to(k, 900); c.move_to(0, k); c.line_to(900, k)
    c.stroke()
    c.rectangle(410, 0, 80, 900); fill(c, (0.75, 0.72, 0.62))
    D.text(c, 'ХРЕЩАТИК', 450, 450, 40, INK, 0.7, mono=True)
    rnd = random.Random(4); pts = []
    for side in (0, 1):
        for k in range(6):
            bx = 60 + side * 450; by = 40 + k * 140
            c.rectangle(bx, by, 300, 110); fill(c, (0.6, 0.57, 0.5)); pts.append((bx + 150 + rnd.uniform(-60, 60), by + 55))
    for i, (px, py) in enumerate(pts):
        a = clamp((t - t0 - 0.4 - i * 0.12) / 0.15)
        if a <= 0: continue
        c.set_line_width(10); c.set_source_rgba(*RED, a)
        s_ = 26 * D.back(a); c.move_to(px - s_, py - s_); c.line_to(px + s_, py + s_); c.move_to(px + s_, py - s_); c.line_to(px - s_, py + s_); c.stroke()
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    HT.append(street(c, 100, 640, 880, 760, t, booms=(0.3, 0.9, 1.6, 2.3, 3.0), fire=clamp((t - 1.0) / 1.0)))
    D.caption_bar(c, 'КИЇВ · ВЕРЕСЕНЬ 1941', 300, t, 0.0)
    D.counter(c, 5, 540, 520, 190, t, -0.2, d=0.5, suffix=' ДНІВ')

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ВЕРЕСЕНЬ 1941', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '24', 350, 470, 300, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ПЕРШІ ВИБУХИ', 540, 420, 96, t, T['date'] + 1.0)

def s_occ(c, t):
    lt = t - T['occ']
    D.board(c, lt, ['Київ'], 0.0)
    D.slam(c, 'МІСТО ЩОЙНО ЗАЙНЯЛИ', 540, 380, 74, t, T['occ'] + 0.4)

def s_boom(c, t):
    lt = t - T['boom']; D.desk(c, t, 540, 900)
    b0 = T['boom'] + 0.9
    HT.append(street(c, 100, 640, 880, 760, t, booms=(b0, b0 + 0.6, b0 + 1.1, b0 + 1.7, b0 + 2.2)))
    D.slam(c, 'БУДИНОК ЗА БУДИНКОМ', 540, 470, 76, t, b0)

def s_fire(c, t):
    D.desk(c, t, 540, 900, warm=1.3)
    HT.append(street(c, 100, 640, 880, 760, t, booms=(0, 0, 0, 0, 0), fire=1.0))
    D.counter(c, 200, 540, 450, 170, t, T['fire'] + 0.6, d=1.0, suffix='')
    D.slam(c, 'БУДІВЕЛЬ', 540, 560, 74, t, T['fire'] + 1.2, bar=None)

def s_prop(c, t):
    lt = t - T['prop']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 420, 800, 1000, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ГАЗЕТА', 400, 120, 90, INK, 0.95)
    c.rectangle(40, 150, 720, 8); fill(c, INK)
    D.typed(c, ['ЗЛОЧИН', 'ОКУПАНТІВ'], 70, 290, 76, lt, 0.5, cps=14, cursor=False)
    for k in range(9): c.rectangle(70, 470 + k * 50, 660 - (k % 3) * 80, 18); fill(c, INK, 0.35)
    c.restore()
    D.stamp(c, 560, 1350, 'ВЕРСІЯ СРСР', lt, 2.0, 80)

def s_arch(c, t):
    lt = t - T['arch']; D.desk(c, t)
    D.folder(c, 150, 700, 780, 760, t, title='СПРАВА', num='1941-09', open_p=clamp((lt - 0.4) / 0.6), mark='АРХІВ')
    D.caption_bar(c, 'РОЗСЕКРЕЧЕНО', 420, t, T['arch'] + 0.5)

def s_mine(c, t):
    lt = t - T['mine']; D.desk(c, t, 540, 900)
    plan(c, t, T['mine'])
    D.slam(c, 'ЗАМІНОВАНО ЗАЗДАЛЕГІДЬ', 540, 400, 70, t, T['mine'] + 1.2)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    D.sheet(c, 150, 600, 780, 720, rot=-0.02, seed=9)
    D.text(c, 'НАКАЗ', 390, 120, 70, INK, 0.9, mono=True)
    for k in range(5): c.rectangle(80, 220 + k * 60, 600 - (k % 2) * 120, 16); fill(c, INK, 0.3)
    D.text(c, 'Підпис:', 80, 600, 44, INK, 0.9, mono=True, align='l')
    D.redact(c, 290, 560, 380, 60, (lt - 0.5) / 0.4, 7)
    c.restore()
    D.slam(c, 'ХТО НАКАЗАВ?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_occ, s_boom, s_fire, s_prop, s_arch, s_mine, s_who]
SCENES = [0, T['date'], T['occ'], T['boom'], T['fire'], T['prop'], T['arch'], T['mine'], T['who']]
HITS = [0.3, 1.6, T['date'] + 1.0, T['boom'] + 0.9, T['boom'] + 2.0, T['prop'] + 2.0, T['mine'] + 1.2, T['sbs'] + 0.2]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.06, dur=6)
    SC[idx](c, t); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    for (x0, y0, x1, y1) in HT:
        D.halftone(a, int(x0) + 6, int(y0) + 6, int(x1) - 6, int(y1) - 6, 7, tint=(30, 24, 20), paper=(236, 226, 200), contrast=1.5)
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
