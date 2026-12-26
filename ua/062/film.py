"""Reel ua/062 — St Nicholas Military Cathedral (Mazepa, 1690s) demolished 1934. Dossier style.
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
T = dict(date=t_of('Київ'), cap=t_of('Столицю'), plan=t_of('Новому'), icon=t_of('Спершу'), walls=t_of('А потім'), pal=t_of('На місці'), q=t_of('Навіщо'), sbs=t_of('Підпишись'))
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



def palace(c, w, h, a=1.0):
    c.rectangle(w * 0.15, h * 0.45, w * 0.7, h * 0.37); fill(c, (0.75, 0.72, 0.66), a)
    for i in range(8):
        c.rectangle(w * 0.18 + i * w * 0.083, h * 0.5, w * 0.05, h * 0.25); fill(c, (0.3, 0.4, 0.5), a)
    c.rectangle(w * 0.15, h * 0.42, w * 0.7, h * 0.04); fill(c, RED, a)
    D.text(c, 'ПАЛАЦ ПІОНЕРІВ', w / 2, h * 0.39, 34, RED, a, mono=True)

def icon(c, t, t0):
    """семиярусний іконостас: 7 рядів золотих рамок, ряди зникають"""
    D.sheet(c, 140, 560, 800, 860, rot=0.01, seed=3, col=(0.2, 0.15, 0.1), holes=False)
    gone = clamp((t - t0) / 2.0)
    for r in range(7):
        if r < 7 * gone: continue
        n = 7 - (r // 2)
        for i in range(n):
            x = 400 - n * 50 + i * 100 + 10; y = 720 - r * 105
            c.rectangle(x, y, 80, 90); fill(c, GOLDD)
            c.rectangle(x + 10, y + 10, 60, 70); fill(c, (0.45, 0.25, 0.15))
    c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'ПЕЧЕРСЬК · 1690-ті', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.8 + 0.01 * t)))
    D.counter(c, 240, 540, 470, 140, t, -0.2, d=1.2, suffix=' РОКІВ')
    D.slam(c, 'І ЗНИК ЗА ОДИН РІК', 540, 570, 66, t, 2.6, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=0.03, seed=11, holes=False)
    D.text(c, 'КИЇВ', 350, 130, 70, INK, 0.9, mono=True)
    D.text(c, '1934', 350, 430, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_cap(c, t):
    lt = t - T['cap']; D.desk(c, t)
    D.sheet(c, 140, 600, 800, 700, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'ПЕРЕНЕСЕННЯ СТОЛИЦІ', 400, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    D.text(c, 'ХАРКІВ', 160, 420, 50, INK, 0.9, mono=True); D.text(c, 'КИЇВ', 640, 420, 60, RED, 1, mono=True)
    k = eo(clamp(lt / 1.2))
    c.set_source_rgba(*RED, 1); c.set_line_width(10); c.move_to(280, 400); c.line_to(280 + 260 * k, 400); c.stroke()
    if k > 0.95:
        c.move_to(540, 400); c.line_to(510, 380); c.line_to(510, 420); c.close_path(); fill(c, RED)
    c.restore()
    D.slam(c, 'СТОЛИЦЯ — У КИЇВ', 540, 470, 76, t, T['cap'] + 0.4)

def s_plan(c, t):
    lt = t - T['plan']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ПЛАН «НОВОГО ЦЕНТРУ»', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.8)))
    c.set_source_rgba(*RED, clamp(lt / 0.5)); c.set_line_width(16)
    c.move_to(260, 800); c.line_to(820, 1300); c.move_to(820, 800); c.line_to(260, 1300); c.stroke()
    D.stamp(c, 540, 470, 'ЗАВАЖАЄ', t, T['plan'] + 1.0, 120)

def s_icon(c, t):
    lt = t - T['icon']; D.desk(c, t)
    icon(c, t, T['icon'] + 0.8)
    D.slam(c, 'СЕМИЯРУСНИЙ ІКОНОСТАС', 540, 470, 64, t, T['icon'] + 0.3, col=AMB)

def s_walls(c, t):
    lt = t - T['walls']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, '1934', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.82, 0.8, boom=clamp((lt - 0.4) / 1.6))))
    D.slam(c, 'ВАЛЯТЬ СТІНИ', 540, 440, 100, t, T['walls'] + 0.8)

def s_pal(c, t):
    lt = t - T['pal']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ТЕ САМЕ МІСЦЕ', lambda w, h: (ground(c, w, h), palace(c, w, h, clamp(lt / 1.0))))
    D.slam(c, 'ПАЛАЦ ПІОНЕРІВ', 540, 470, 84, t, T['pal'] + 0.6, col=AMB)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'МИКІЛЬСЬКИЙ СОБОР', lambda w, h: (ground(c, w, h), church(c, w / 2, h * 0.85, 0.55)))
    D.slam(c, 'ЧОМУ САМЕ МАЗЕПИН ХРАМ?', 540, 440, 56, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_cap, s_plan, s_icon, s_walls, s_pal, s_q]
SCENES = [0, T['date'], T['cap'], T['plan'], T['icon'], T['walls'], T['pal'], T['q']]
HITS = [2.6, T['cap'] + 0.4, T['plan'] + 1.0, T['icon'] + 0.3, T['walls'] + 0.8, T['pal'] + 0.6, T['sbs'] + 0.2]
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
