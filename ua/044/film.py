"""Reel ua/044 — Dniprodzerzhynsk, 25.06.1972: fire in a police van, over a thousand people besiege the police station; silence in the press.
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
T = dict(date=t_of('Дніпродзержинськ'), day=t_of('День'), van=t_of('Міліцейська'), fire=t_of('Раптом'), rum=t_of('Чутки'), crowd=t_of('Натовп'),
         stone=t_of('Летить'), news=t_of('Наступного'), who=t_of('Що сталося'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
def people(c, t, t0, gone_t=None, frac=0.0, x0=90, y0=640, cols=12, rows=11, red=False):
    """сітка безликих фігурок; після gone_t частина зникає, лишаючи пунктир"""
    rnd = random.Random(7); sz = 900 / cols
    for r_ in range(rows):
        for q in range(cols):
            i = r_ * cols + q; px = x0 + q * sz + sz / 2; py = y0 + r_ * sz * 1.15
            a = clamp((t - t0 - i * 0.006) / 0.2)
            if a <= 0: continue
            gone = gone_t is not None and rnd.random() < frac and t > gone_t + rnd.random() * 1.2
            if gone:
                c.set_source_rgba(*(RED if red else INK), 0.55); c.set_line_width(2); c.set_dash([5, 5])
                c.arc(px, py - 14, 11, 0, 6.283); c.stroke(); c.move_to(px - 16, py + 26); c.line_to(px - 16, py + 4); c.curve_to(px - 16, py - 4, px + 16, py - 4, px + 16, py + 4); c.line_to(px + 16, py + 26); c.stroke(); c.set_dash([])
                continue
            c.arc(px, py - 14, 11, 0, 6.283); fill(c, (0.88, 0.85, 0.76), a)
            c.move_to(px - 16, py + 26); c.line_to(px - 16, py + 4); c.curve_to(px - 16, py - 6, px + 16, py - 6, px + 16, py + 4); c.line_to(px + 16, py + 26); c.close_path(); fill(c, (0.88, 0.85, 0.76), a)

def van(c, x, y, t, smoke=0.0):
    """радянська спецмашина збоку (без людей), за нею — дим"""
    c.save(); c.translate(x, y)
    if smoke > 0: F.smoke(c, 60, -120, t, n=8, spread=0.8, a=0.5 * smoke)
    c.rectangle(0, -260, 460, 260); fill(c, (0.62, 0.6, 0.5))
    c.rectangle(460, -200, 200, 200); fill(c, (0.58, 0.56, 0.46)); c.rectangle(500, -180, 120, 80); fill(c, (0.3, 0.38, 0.45))
    c.rectangle(0, -150, 660, 40); fill(c, (0.2, 0.3, 0.6))
    D.text(c, 'МІЛІЦІЯ', 230, -170, 46, WHITE, 1.0)
    for wx in (110, 540):
        c.arc(wx, 0, 56, 0, 6.283); fill(c, (0.12, 0.12, 0.12)); c.arc(wx, 0, 24, 0, 6.283); fill(c, (0.5, 0.5, 0.5))
    if smoke > 0:
        fl = 0.5 + 0.5 * math.sin(t * 20); c.rectangle(10, -250, 40, 240); fill(c, (1, 0.6, 0.2), 0.5 * smoke * fl)
    c.restore()

def station(c, t, cracks=0.0):
    c.save(); c.translate(140, 640)
    c.rectangle(0, 0, 800, 560); fill(c, (0.7, 0.66, 0.58)); c.rectangle(0, 0, 800, 90); fill(c, (0.55, 0.5, 0.44))
    D.text(c, 'МІСЬКВІДДІЛ МІЛІЦІЇ', 400, 62, 44, INK, 0.95, mono=True)
    for r_ in range(2):
        for q in range(4):
            wx = 60 + q * 185; wy = 140 + r_ * 200
            c.rectangle(wx, wy, 120, 140); fill(c, (0.35, 0.45, 0.52))
            k = r_ * 4 + q
            if cracks * 8 > k:
                c.set_source_rgba(*WHITE, 0.9); c.set_line_width(3)
                cx, cy = wx + 60, wy + 70
                for a in range(7):
                    ang = a * 0.9 + k; c.move_to(cx, cy); c.line_to(cx + 70 * math.cos(ang), cy + 80 * math.sin(ang)); c.stroke()
    c.rectangle(340, 420, 120, 140); fill(c, (0.35, 0.25, 0.18))
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    people(c, t, -0.3, x0=90, y0=700, rows=9)
    D.caption_bar(c, 'УРСР · 1972', 300, t, 0.0)
    D.counter(c, 1000, 540, 520, 180, t, -0.2, d=0.7, suffix='+')

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ЧЕРВЕНЬ 1972', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '25', 350, 480, 300, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ДНІПРОДЗЕРЖИНСЬК', 540, 420, 84, t, T['date'] + 0.5)

def s_day(c, t):
    lt = t - T['day']; D.desk(c, t, 540, 900)
    D.sheet(c, 160, 560, 760, 860, rot=-0.02, seed=4, holes=False, col=(0.9, 0.86, 0.76))
    c.rectangle(40, 40, 680, 300); fill(c, RED, 0.85)
    D.text(c, 'ДЕНЬ', 380, 170, 110, WHITE, 1.0); D.text(c, 'МОЛОДІ', 380, 300, 110, WHITE, 1.0)
    for k in range(5):
        fx = 90 + k * 140; c.rectangle(fx, 420, 6, 260); fill(c, INK)
        w_ = 70 + 10 * math.sin(t * 4 + k); c.move_to(fx + 6, 420); c.line_to(fx + 6 + w_, 440); c.line_to(fx + 6, 470); c.close_path(); fill(c, RED)
    c.restore()

def s_van(c, t):
    lt = t - T['van']; D.desk(c, t, 540, 900)
    c.rectangle(0, 1300, W, 20); fill(c, (0.3, 0.28, 0.25))
    van(c, -700 + 1000 * eo(clamp(lt / 1.8)), 1240, t)
    D.slam(c, 'ТРОЄ ЗАТРИМАНИХ', 540, 440, 90, t, T['van'] + 0.6)

def s_fire(c, t):
    lt = t - T['fire']; D.desk(c, t, 540, 900, warm=1.3)
    c.rectangle(0, 1300, W, 20); fill(c, (0.3, 0.28, 0.25))
    van(c, 300, 1240, t, smoke=clamp((lt - 0.3) / 0.5))
    D.slam(c, 'ВОГОНЬ У КУЗОВІ', 540, 440, 90, t, T['fire'] + 0.4, col=AMB)

def s_rum(c, t):
    lt = t - T['rum']
    D.board(c, lt, ['Дніпро'], 0.0)
    x, y = D.geo(34.61, 48.51)
    for k in range(4):
        r = ((lt * 220 + k * 120) % 480)
        c.set_source_rgba(*RED, 0.8 * (1 - r / 480)); c.set_line_width(6); c.arc(x, y, r, 0, 6.283); c.stroke()
    D.slam(c, 'ЧУТКИ', 540, 420, 130, t, T['rum'] + 0.3)

def s_crowd(c, t):
    lt = t - T['crowd']; D.desk(c, t)
    station(c, t)
    people(c, t, T['crowd'], x0=90, y0=1330, cols=12, rows=3)
    D.slam(c, 'ОБЛОГА', 540, 440, 130, t, T['crowd'] + 0.5)

def s_stone(c, t):
    lt = t - T['stone']; D.desk(c, t)
    station(c, t, cracks=clamp(lt / 1.5))
    people(c, t, T['stone'] - 1, x0=90, y0=1330, cols=12, rows=3)

def s_news(c, t):
    lt = t - T['news']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 520, 800, 900, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ПРАВДА', 400, 120, 90, INK, 0.95)
    c.rectangle(40, 150, 720, 8); fill(c, INK)
    D.text(c, '26 червня 1972', 400, 210, 34, INK, 0.8, mono=True)
    for k in range(12): c.rectangle(70, 270 + k * 46, 660 - (k % 3) * 80, 16); fill(c, INK, 0.35)
    c.restore()
    D.stamp(c, 540, 1150, 'ЖОДНОГО РЯДКА', lt, 0.6, 90)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    people(c, t, T['who'] - 2, T['who'] - 0.5, 0.45, x0=90, y0=700, rows=9, red=True)
    D.slam(c, 'ЩО З НИМИ СТАЛО?', 540, 430, 96, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_day, s_van, s_fire, s_rum, s_crowd, s_stone, s_news, s_who]
SCENES = [0, T['date'], T['day'], T['van'], T['fire'], T['rum'], T['crowd'], T['stone'], T['news'], T['who']]
HITS = [T['date'] + 0.5, T['van'] + 0.6, T['fire'] + 0.4, T['rum'] + 0.3, T['crowd'] + 0.5, T['stone'] + 0.3, T['news'] + 0.6, T['sbs'] + 0.2]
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
