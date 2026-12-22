"""Reel ua/050 — St Michael's Golden-Domed cathedral, Kyiv: mosaics removed, blown up 14.08.1937, empty lot for 60 years. Dossier style.
No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
T = dict(date=t_of('Чотирнадцяте'), name=t_of('Михайлівський'), mos=t_of('Ще до'), crate=t_of('Частину'), boom=t_of('А потім'), plan=t_of('Тут мали'),
         lot=t_of('Але на'), back=t_of('Відбудували'), q=t_of('Чи повернуть'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
GOLDD = (0.95, 0.75, 0.25); WALL = (0.55, 0.78, 0.85); SKY = (0.66, 0.74, 0.8)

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

def tiles(c, x, y, n, m, sz, t, gone=0.0):
    """мозаїка: золоті й сині кахлі; gone 0..1 — кахлі зникають"""
    rnd = __import__('random').Random(5)
    for i in range(n):
        for j in range(m):
            v = rnd.random()
            if v < gone: continue
            col = GOLDD if (i * 3 + j) % 4 else (0.2, 0.35, 0.6)
            sh = 0.75 + 0.25 * rnd.random()
            c.rectangle(x + i * sz, y + j * sz, sz - 4, sz - 4); fill(c, tuple(q * sh for q in col))

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'КИЇВ · XII–XX СТ.', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.78 + 0.02 * t)))
    D.caption_bar(c, 'КИЇВ · 1937', 300, t, 0.0)
    D.counter(c, 800, 540, 470, 140, t, -0.2, d=0.9, suffix=' РОКІВ')
    D.slam(c, 'І ОДНА МИТЬ', 540, 570, 70, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'СЕРПЕНЬ 1937', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '14', 350, 480, 300, RED, clamp(lt / 0.3))
    c.restore()

def s_name(c, t):
    lt = t - T['name']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'МИХАЙЛІВСЬКИЙ ЗОЛОТОВЕРХИЙ', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.8 + 0.04 * lt)))
    D.slam(c, 'ЗОЛОТОВЕРХИЙ', 540, 440, 100, t, T['name'] + 0.3, col=AMB)

def s_mos(c, t):
    lt = t - T['mos']; D.desk(c, t)
    c.save(); c.translate(140, 640); D.shadow(c, 0, 0, 800, 800)
    c.rectangle(-16, -16, 832, 832); fill(c, (0.3, 0.25, 0.2))
    tiles(c, 0, 0, 16, 16, 50, t, gone=clamp((lt - 0.4) / 2.6) * 0.85)
    c.restore()
    D.slam(c, 'ЗНІМАЮТЬ МОЗАЇКИ', 540, 440, 84, t, T['mos'] + 0.4)

def s_crate(c, t):
    lt = t - T['crate']; D.desk(c, t)
    for k, (x, y, lab) in enumerate([(150, 820, 'МОСКВА'), (560, 900, 'ЛЕНІНГРАД'), (330, 1250, 'МОСКВА')]):
        a = clamp((lt - k * 0.35) / 0.3)
        if a <= 0: continue
        c.save(); c.translate(x, y - 60 * (1 - eo(a)))
        D.shadow(c, 0, 0, 380, 260); c.rectangle(0, 0, 380, 260); fill(c, (0.62, 0.47, 0.28))
        c.set_source_rgba(0.35, 0.25, 0.14, 1); c.set_line_width(8)
        for j in range(1, 4): c.move_to(0, j * 65); c.line_to(380, j * 65)
        c.stroke()
        c.rectangle(40, 90, 300, 80); fill(c, (0.93, 0.9, 0.8))
        D.text(c, lab, 190, 145, 44, RED, 1.0, mono=True)
        c.restore()
    D.slam(c, 'ВИВЕЗЛИ', 540, 470, 120, t, T['crate'] + 0.4, col=AMB)

def s_boom(c, t):
    lt = t - T['boom']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, '14.08.1937', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.85, boom=clamp((lt - 0.1) / 0.9))))
    D.slam(c, 'ВИБУХ', 540, 440, 140, t, T['boom'] + 0.4)

def s_plan(c, t):
    lt = t - T['plan']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 560, 800, 860, rot=0.02, seed=5, col=(0.82, 0.88, 0.95), holes=False)
    D.text(c, 'ПРОЄКТ', 400, 110, 70, (0.1, 0.2, 0.4), 0.95, mono=True)
    c.set_source_rgba(0.1, 0.2, 0.45, 0.9); c.set_line_width(5)
    p = clamp((lt - 0.2) / 1.5)
    for k in range(int(10 * p)):
        c.rectangle(120 + (k % 5) * 115, 260 + (k // 5) * 220, 95, 180)
    c.rectangle(100, 240, 600 * p, 440); c.stroke()
    c.restore()
    D.caption_bar(c, 'УРЯДОВИЙ ЦЕНТР', 420, t, T['plan'] + 0.4)

def s_lot(c, t):
    lt = t - T['lot']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ТЕ САМЕ МІСЦЕ · 1937–1997', lambda w, h: ground(c, w, h))
    D.counter(c, 60, 540, 430, 150, t, T['lot'] + 0.3, d=0.8, suffix=' РОКІВ')
    D.slam(c, 'ПУСТИР', 540, 540, 70, t, T['lot'] + 1.2, bar=None, col=WHITE)

def s_back(c, t):
    lt = t - T['back']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'КИЇВ · 1999', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82 + 300 * (1 - eo(clamp(lt / 1.6))), 0.85)))
    D.slam(c, 'ВІДБУДОВАНО', 540, 440, 100, t, T['back'] + 1.0, col=AMB)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    c.save(); c.translate(240, 640); tiles(c, 0, 0, 12, 12, 50, t, gone=0.55); c.restore()
    D.slam(c, 'ПОВЕРНУТЬ?', 540, 440, 120, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1300, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1480, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_name, s_mos, s_crate, s_boom, s_plan, s_lot, s_back, s_q]
SCENES = [0, T['date'], T['name'], T['mos'], T['crate'], T['boom'], T['plan'], T['lot'], T['back'], T['q']]
HITS = [0.9, T['name'] + 0.3, T['mos'] + 0.4, T['crate'] + 0.4, T['boom'] + 0.4, T['lot'] + 1.2, T['back'] + 1.0, T['sbs'] + 0.2]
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
