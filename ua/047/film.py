"""Reel ua/047 — Bykivnia: NKVD secret burial site near Kyiv 1937–41; Soviet authorities told another version; truth admitted in 1989. No people shown.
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
T = dict(date=t_of('Двадцяте'), plot=t_of('Київська'), fence=t_of('Довкола'), truck=t_of('Щоночі'), sign=t_of('Місцевим'), lie=t_of('Після'),
         truth=t_of('Правду'), who=t_of('Скільки'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
NIGHT = (0.06, 0.08, 0.1); PINE = (0.08, 0.14, 0.12)

def forest(c, t, x=100, y=600, w=880, h=820, fence=0.0, truck=None, tower=0.0, label='БИКІВНЯНСЬКИЙ ЛІС · 1937'):
    """полароїд: нічний сосновий ліс; fence 0..1 — паркан; truck — x-позиція вантажівки (без людей)"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 110); c.rectangle(0, 0, w, h + 110); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    g = cairo.LinearGradient(0, 30, 0, h); g.add_color_stop_rgb(0, 0.1, 0.13, 0.2); g.add_color_stop_rgb(1, 0.05, 0.06, 0.07); c.set_source(g); c.paint()
    c.arc(w * 0.78, 130, 40, 0, 6.283); fill(c, (0.9, 0.9, 0.82), 0.85)
    rnd = random.Random(8)
    for k in range(26):
        px = rnd.uniform(0, w); ph = rnd.uniform(300, 560); base = h - 120 + rnd.uniform(-20, 20)
        c.rectangle(px - 5, base - ph, 10, ph); fill(c, (0.12, 0.1, 0.08))
        for j in range(4):
            yy = base - ph + j * 60; ww = 40 + j * 18
            c.move_to(px, yy - 50); c.line_to(px - ww, yy + 20); c.line_to(px + ww, yy + 20); c.close_path(); fill(c, PINE)
    c.rectangle(0, h - 110, w, 120); fill(c, (0.1, 0.1, 0.09))
    if fence > 0:
        n = int(30 * fence)
        for k in range(n):
            fx = 10 + k * 30; c.rectangle(fx, h - 260, 8, 160); fill(c, (0.35, 0.3, 0.24))
        c.rectangle(0, h - 250, 30 * n, 8); fill(c, (0.35, 0.3, 0.24)); c.rectangle(0, h - 160, 30 * n, 8); fill(c, (0.35, 0.3, 0.24))
        c.set_source_rgba(0.6, 0.6, 0.6, 0.8); c.set_line_width(2)
        for k in range(n): c.move_to(10 + k * 30, h - 270); c.curve_to(20 + k * 30, h - 262, 30 + k * 30, h - 278, 40 + k * 30, h - 270)
        c.stroke()
    if tower > 0:
        tx = w * 0.15; th = 300 * eo(tower)
        c.rectangle(tx - 6, h - 110 - th, 12, th); fill(c, (0.3, 0.25, 0.2)); c.rectangle(tx + 80, h - 110 - th, 12, th); fill(c, (0.3, 0.25, 0.2))
        c.rectangle(tx - 20, h - 130 - th, 130, 60); fill(c, (0.3, 0.25, 0.2))
        if tower >= 1:
            a = 0.25 + 0.1 * math.sin(t * 2); c.move_to(tx + 45, h - 100 - th); c.line_to(w, h - 300 - 200 * math.sin(t * 0.8)); c.line_to(w, h - 100 - 200 * math.sin(t * 0.8)); c.close_path(); fill(c, (1, 0.95, 0.7), a)
    if truck is not None:
        c.save(); c.translate(truck, h - 110)
        c.move_to(-10, -60); c.line_to(-700, -130); c.line_to(-700, 20); c.close_path(); fill(c, (1, 0.95, 0.75), 0.18)
        c.rectangle(0, -170, 230, 150); fill(c, (0.2, 0.22, 0.2)); c.rectangle(230, -130, 90, 110); fill(c, (0.25, 0.27, 0.24))
        c.rectangle(250, -115, 50, 40); fill(c, (0.4, 0.45, 0.5))
        for wx in (50, 270): c.arc(wx, -15, 30, 0, 6.283); fill(c, (0.05, 0.05, 0.05))
        c.arc(320, -50, 10, 0, 6.283); fill(c, (1, 0.95, 0.7))
        c.restore()
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    forest(c, t, fence=clamp(t / 4.0))
    D.caption_bar(c, 'КИЇВ · 1937–1938', 300, t, 0.0)
    D.counter(c, 19727, 540, 430, 160, t, -0.2, d=1.0, suffix='')
    D.slam(c, 'РОЗСТРІЛЯНИХ', 540, 530, 64, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'БЕРЕЗЕНЬ 1937', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '20', 350, 480, 300, RED, clamp(lt / 0.3))
    c.restore()

def s_plot(c, t):
    lt = t - T['plot']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 560, 800, 860, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'РІШЕННЯ', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['ділянку лісу', 'передати', 'для потреб НКВС'], 70, 280, 56, lt, 0.2, cps=20, cursor=False)
    c.restore()
    D.stamp(c, 560, 1250, 'ЦІЛКОМ ТАЄМНО', lt, 1.8, 84)

def s_fence(c, t):
    lt = t - T['fence']; D.desk(c, t, 540, 900)
    forest(c, t, fence=1.0, tower=clamp((lt - 0.6) / 0.8))
    D.slam(c, 'ПАРКАН І ОХОРОНА', 540, 440, 88, t, T['fence'] + 0.4)

def s_truck(c, t):
    lt = t - T['truck']; D.desk(c, t, 540, 900)
    forest(c, t, fence=1.0, tower=1.0, truck=-350 + 900 * clamp(lt / 2.6))
    D.slam(c, 'ЩОНОЧІ', 540, 440, 120, t, T['truck'] + 0.4, col=AMB)

def s_sign(c, t):
    lt = t - T['sign']; D.desk(c, t)
    c.save(); c.translate(540, 1000)
    c.rectangle(-16, 0, 32, 520); fill(c, (0.35, 0.28, 0.2))
    c.rectangle(-360, -260, 720, 280); fill(c, (0.95, 0.95, 0.9)); c.set_source_rgba(*RED, 1); c.set_line_width(12); c.rectangle(-360, -260, 720, 280); c.stroke()
    D.text(c, 'СПЕЦОБ\'ЄКТ', 0, -150, 80, INK, 1.0)
    D.text(c, 'ВХІД ЗАБОРОНЕНО', 0, -50, 52, RED, clamp((lt - 0.4) / 0.3))
    c.restore(); D.dust(c, t)

def s_lie(c, t):
    lt = t - T['lie']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 520, 800, 900, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ГАЗЕТА', 400, 120, 90, INK, 0.95)
    c.rectangle(40, 150, 720, 8); fill(c, INK)
    D.typed(c, ['«Це злочини', 'окупантів»'], 70, 290, 70, lt, 0.4, cps=14, cursor=False)
    for k in range(8): c.rectangle(70, 480 + k * 50, 660 - (k % 3) * 80, 18); fill(c, INK, 0.35)
    c.restore()
    D.stamp(c, 560, 1350, 'ВЕРСІЯ СРСР', lt, 1.8, 80)

def s_truth(c, t):
    lt = t - T['truth']; D.desk(c, t)
    D.folder(c, 150, 700, 780, 760, t, title='СПРАВА', num='1989', open_p=clamp((lt - 0.3) / 0.6), mark='АРХІВ')
    D.caption_bar(c, 'ВИЗНАНО ЛИШЕ 1989', 420, t, T['truth'] + 0.5)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    D.sheet(c, 150, 560, 780, 820, rot=-0.02, seed=9)
    D.text(c, 'СПИСОК', 390, 110, 66, INK, 0.9, mono=True)
    for k in range(7):
        D.text(c, f'{k + 1}.', 80, 230 + k * 80, 40, INK, 0.9, mono=True, align='l')
        D.redact(c, 140, 196 + k * 80, 520 - (k % 3) * 60, 44, (lt - 0.2 - k * 0.1) / 0.25, k)
    c.restore()
    D.slam(c, 'СКІЛЬКИ ІМЕН?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1480, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_plot, s_fence, s_truck, s_sign, s_lie, s_truth, s_who]
SCENES = [0, T['date'], T['plot'], T['fence'], T['truck'], T['sign'], T['lie'], T['truth'], T['who']]
HITS = [0.9, T['plot'] + 1.8, T['fence'] + 0.4, T['truck'] + 0.4, T['sign'] + 0.4, T['lie'] + 1.8, T['truth'] + 0.5, T['sbs'] + 0.2]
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
