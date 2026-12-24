"""Reel ua/057 — Dormition Cathedral of the Kyiv Pechersk Lavra blown up 3.11.1941. Dossier style.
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
T = dict(date=t_of('Третє'), occ=t_of('Київ уже'), boom=t_of('Удень'), lie=t_of('Десятиліттями'), mem=t_of('Але у'), mine=t_of('собор замінували'), q=t_of('То хто'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
GOLDD = (0.95, 0.75, 0.25); WALL = (0.93, 0.92, 0.88); SKY = (0.66, 0.74, 0.8)

def church(c, cx, base, s=1.0, a=1.0, boom=-1.0):
    """собор: блакитні стіни, 7 золотих бань; boom>=0 — стадія руйнування (0..1)"""
    c.save(); c.translate(cx, base); c.scale(s, s)
    k = clamp(boom) if boom >= 0 else 0.0
    sink = 300 * eo(k)
    c.save(); c.rectangle(-400, -800, 800, 800); c.clip()
    c.translate(0, sink)
    c.rectangle(-300, -300, 600, 300); fill(c, WALL, a)
    c.rectangle(-300, -300, 600, 16); fill(c, WHITE, a)
    for i in range(5):
        c.move_to(-240 + i * 120, -60); c.line_to(-240 + i * 120, -170); c.arc(-210 + i * 120, -170, 30, math.pi, 0); c.line_to(-180 + i * 120, -60); c.close_path(); fill(c, (0.15, 0.2, 0.25), a)
    for i, (dx, dy, r) in enumerate([(0, -300, 1.3), (-170, -300, 0.8), (170, -300, 0.8), (-90, -300, 0.7), (90, -300, 0.7), (-250, -300, 0.6), (250, -300, 0.6)]):
        h = 160 * r
        c.rectangle(dx - 40 * r, dy - h, 80 * r, h); fill(c, WALL, a)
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

def polaroid(c, x, y, w, h, label, draw):
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.save(); c.rectangle(0, 0, w, h); c.clip(); draw(w, h); c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def ground(c, w, h):
    c.rectangle(0, h * 0.8, w, h); fill(c, (0.45, 0.42, 0.35))


def lavra(c, t, y=640, boom=-1.0, label='КИЄВО-ПЕЧЕРСЬКА ЛАВРА'):
    polaroid(c, 100, y, 880, 760, label, lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.8 + 0.01 * t, boom=boom)))

def mines(c, t, t0):
    """схема фундаменту з мітками мін"""
    D.sheet(c, 140, 600, 800, 760, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'СХЕМА ФУНДАМЕНТУ', 400, 90, 50, (0.1, 0.2, 0.45), 0.9, mono=True)
    c.set_source_rgba(0.1, 0.2, 0.45, 0.8); c.set_line_width(5); c.rectangle(120, 180, 560, 440); c.stroke()
    c.rectangle(250, 300, 300, 200); c.stroke()
    for k, (x, y) in enumerate([(150, 210), (650, 210), (150, 590), (650, 590), (400, 400), (280, 330), (520, 470)]):
        a = clamp((t - t0 - k * 0.25) / 0.2)
        if a > 0:
            c.arc(x, y, 22, 0, 6.283); fill(c, RED, a)
            c.set_source_rgba(*RED, a); c.set_line_width(4); c.move_to(x - 30, y - 30); c.line_to(x + 30, y + 30); c.move_to(x + 30, y - 30); c.line_to(x - 30, y + 30); c.stroke()
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    lavra(c, t, y=700, label='КИЇВ · 1078–1941')
    D.caption_bar(c, 'КИЇВ · 1941', 300, t, 0.0)
    D.counter(c, 860, 540, 470, 140, t, -0.2, d=0.9, suffix=' РОКІВ')
    D.slam(c, 'І КІЛЬКА СЕКУНД', 540, 570, 70, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=0.03, seed=11, holes=False)
    D.text(c, '3 ЛИСТОПАДА', 350, 130, 60, INK, 0.9, mono=True)
    D.text(c, '1941', 350, 430, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_occ(c, t):
    lt = t - T['occ']; D.desk(c, t, 540, 900)
    lavra(c, t, label='КИЇВ · ОКУПАЦІЯ')
    D.slam(c, 'МІСТО ОКУПОВАНЕ', 540, 470, 80, t, T['occ'] + 0.2)

def s_boom(c, t):
    lt = t - T['boom']; D.desk(c, t, 540, 900)
    lavra(c, t, boom=clamp((lt - 0.8) / 1.2), label='3.11.1941 · ДЕНЬ')
    D.slam(c, 'ВИБУХ', 540, 440, 140, t, T['boom'] + 1.0)

def s_lie(c, t):
    lt = t - T['lie']; D.desk(c, t)
    D.sheet(c, 140, 560, 800, 820, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ОФІЦІЙНА ВЕРСІЯ', 400, 120, 66, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['Собор', 'підірвали', 'нацисти.'], 70, 300, 74, lt, 0.4, cps=16, cursor=False)
    c.restore()
    D.stamp(c, 560, 1260, 'СРСР', t, T['lie'] + 2.0, 120)

def s_mem(c, t):
    lt = t - T['mem']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 820, rot=-0.03, seed=9, holes=False)
    D.text(c, 'СПОГАДИ САПЕРА', 350, 110, 56, INK, 0.9)
    for k in range(8): c.rectangle(40, 190 + k * 70, 620, 12); fill(c, INK, 0.3)
    c.restore()
    D.redact(c, 230, 900, 620, 44, 1.0, 1)
    c.rectangle(230, 1040, 620 * clamp((lt - 1.0) / 0.6), 50); fill(c, AMB, 0.55)

def s_mine(c, t):
    lt = t - T['mine']; D.desk(c, t)
    mines(c, t, T['mine'] + 0.3)
    D.slam(c, 'ЗАМІНУВАЛИ ЗАЗДАЛЕГІДЬ', 540, 460, 66, t, T['mine'] + 0.2, col=AMB)
    D.stamp(c, 560, 1500, 'ДО ВІДСТУПУ', t, T['mine'] + 2.2, 90)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'РУЇНИ · 1941', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.85, 0.55, boom=1.0)))
    D.slam(c, 'ХТО ЗНИЩИВ СВЯТИНЮ?', 540, 440, 80, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_occ, s_boom, s_lie, s_mem, s_mine, s_q]
SCENES = [0, T['date'], T['occ'], T['boom'], T['lie'], T['mem'], T['mine'], T['q']]
HITS = [0.9, T['occ'] + 0.2, T['boom'] + 1.0, T['lie'] + 2.0, T['mine'] + 0.2, T['mine'] + 2.2, T['sbs'] + 0.2]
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
