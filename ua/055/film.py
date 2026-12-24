"""Reel ua/055 — Kyiv Academy of Sciences library fire, 24.05.1964. Dossier style.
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
T = dict(date=t_of('Двадцять'), lib=t_of('Бібліотека'), fire=t_of('Вогонь'), hrs=t_of('Гасили'), who=t_of('Підпалював'), q=t_of('Що він'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

def books(c, t, x, y, n=6):
    cols = [(0.55, 0.12, 0.1), (0.15, 0.25, 0.4), (0.2, 0.35, 0.25), (0.45, 0.35, 0.2), (0.3, 0.15, 0.3), (0.5, 0.4, 0.1)]
    for k in range(n):
        a = clamp((t - k * 0.15) / 0.3)
        c.save(); c.translate(x, y - k * 70 - 30 * (1 - eo(a)))
        c.rectangle(-300 + (k % 3) * 20, 0, 600 - (k % 2) * 40, 62); fill(c, cols[k % 6], a)
        c.rectangle(-260 + (k % 3) * 20, 22, 300, 8); fill(c, AMB, 0.8 * a)
        c.restore()


def shelf(c, t, x=100, y=640, w=880, h=760, fire=0.0, label='ФОНД УКРАЇНІКИ'):
    """полароїд: книжкові полиці; fire 0..1 — помаранчеве сяйво й дим"""
    import random; rnd = random.Random(5)
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, (0.18, 0.12, 0.08))
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    cols = [(0.55, 0.12, 0.1), (0.15, 0.25, 0.4), (0.2, 0.35, 0.25), (0.45, 0.35, 0.2), (0.3, 0.15, 0.3), (0.6, 0.5, 0.3)]
    for r in range(4):
        yy = 40 + r * 180
        c.rectangle(0, yy + 150, w, 18); fill(c, (0.35, 0.24, 0.14))
        xx = 20
        while xx < w - 30:
            bw = rnd.randint(22, 40); bh = rnd.randint(100, 145)
            c.rectangle(xx, yy + 150 - bh, bw, bh); fill(c, rnd.choice(cols))
            c.rectangle(xx + 4, yy + 160 - bh, bw - 8, 6); fill(c, AMB, 0.6)
            xx += bw + 3
    if fire > 0:
        fl = 0.7 + 0.3 * math.sin(t * 17) * math.sin(t * 7)
        g = cairo.LinearGradient(0, h, 0, 0); g.add_color_stop_rgba(0, 1, 0.45, 0.05, 0.85 * fire * fl); g.add_color_stop_rgba(0.6, 1, 0.2, 0.0, 0.35 * fire); g.add_color_stop_rgba(1, 0.2, 0.1, 0.1, 0.0)
        c.set_source(g); c.rectangle(0, 0, w, h); c.fill()
        for k in range(14):
            fx = 30 + k * 64; fh = (120 + 60 * math.sin(t * 9 + k * 1.7)) * fire
            c.move_to(fx - 40, h); c.curve_to(fx - 30, h - fh * 0.6, fx + 10, h - fh * 0.7, fx + 4 * math.sin(t * 11 + k), h - fh)
            c.curve_to(fx + 10, h - fh * 0.5, fx + 30, h - fh * 0.4, fx + 40, h); c.close_path(); fill(c, (1, 0.55 + 0.2 * (k % 2), 0.1), 0.9)
        for k in range(8):
            sx = (k * 131 + t * 40) % w; sy = h - ((t * 90 + k * 97) % h)
            c.arc(sx, sy, 50 + k * 8, 0, 6.283); fill(c, (0.15, 0.13, 0.12), 0.35 * fire)
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def folders(c, t, t0):
    for k, nm in enumerate(['ЦЕНТРАЛЬНА РАДА', 'БОРИС ГРІНЧЕНКО', 'СТАРОДРУКИ']):
        a = clamp((t - t0 - k * 0.7) / 0.3)
        if a <= 0: continue
        x = 150 + (k % 2) * 40; y = 760 + k * 230 - 40 * (1 - eo(a))
        c.save(); c.translate(x, y); c.rotate(-0.03 + k * 0.03)
        D.shadow(c, 0, 0, 780, 190); c.rectangle(0, 0, 780, 190); fill(c, (0.78, 0.66, 0.45), a)
        c.rectangle(30, -30, 220, 40); fill(c, (0.78, 0.66, 0.45), a)
        D.text(c, 'АРХІВ', 140, -2, 28, INK, 0.7 * a, mono=True)
        D.text(c, nm, 390, 118, 58, INK, a)
        c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.caption_bar(c, 'КИЇВ · 1964', 300, t, 0.0)
    D.counter(c, 600000, 540, 470, 130, t, -0.3, d=1.1)
    D.slam(c, 'КНИЖОК І ДОКУМЕНТІВ', 540, 580, 64, t, 0.9, bar=None, col=AMB)
    shelf(c, t, y=700, h=700, fire=clamp((t - 0.6) / 1.5))

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=0.03, seed=11, holes=False)
    D.text(c, '24 ТРАВНЯ', 350, 130, 66, INK, 0.9, mono=True)
    D.text(c, '1964', 350, 430, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_lib(c, t):
    lt = t - T['lib']; D.desk(c, t, 540, 900)
    shelf(c, t, y=640, fire=0.0, label='БІБЛІОТЕКА АН УРСР')
    D.slam(c, 'АКАДЕМІЯ НАУК', 540, 480, 90, t, T['lib'] + 0.2, col=AMB)

def s_fire(c, t):
    lt = t - T['fire']; D.desk(c, t)
    D.slam(c, 'ВІДДІЛ УКРАЇНІКИ', 540, 470, 86, t, T['fire'] + 0.3)
    folders(c, t, T['fire'] + 1.6)
    if lt > 0.5:
        fl = 0.7 + 0.3 * math.sin(t * 15)
        g = cairo.LinearGradient(0, 1920, 0, 1000); g.add_color_stop_rgba(0, 1, 0.4, 0.05, 0.45 * fl * clamp((lt - 0.5) / 2)); g.add_color_stop_rgba(1, 1, 0.3, 0, 0)
        c.set_source(g); c.rectangle(0, 1000, 1080, 920); c.fill()

def s_hrs(c, t):
    lt = t - T['hrs']; D.desk(c, t, 540, 900)
    shelf(c, t, y=760, h=640, fire=1.0, label='25 ТРАВНЯ · ВСЕ ЩЕ ГОРИТЬ')
    D.counter(c, 31, 540, 500, 140, t, T['hrs'] + 0.1, d=1.0, suffix=' ГОДИНА')

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    D.sheet(c, 140, 560, 800, 820, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'СПРАВА: ПІДПАЛ', 400, 120, 70, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['підозрюваний:', '', 'посада:'], 70, 290, 58, lt, 0.1, cps=20, cursor=False)
    c.restore()
    D.redact(c, 220, 920, 560, 50, (lt - 0.8) / 0.4, 1)
    D.stamp(c, 560, 1260, 'СПІВРОБІТНИК', t, T['who'] + 2.0, 96, rot=-0.1)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    books(c, 5.0, 540, 1430, n=4)
    D.slam(c, 'ЩО ВІН ХОТІВ ЗНИЩИТИ?', 540, 440, 78, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 900, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1080, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_lib, s_fire, s_hrs, s_who, s_q]
SCENES = [0, T['date'], T['lib'], T['fire'], T['hrs'], T['who'], T['q']]
HITS = [0.9, T['lib'] + 0.2, T['fire'] + 0.3, T['hrs'] + 0.1, T['who'] + 2.0, T['sbs'] + 0.2]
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
