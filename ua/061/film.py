"""Reel ua/061 — Dem'ianiv Laz: NKVD June 1941, 524 found in 1989. Dossier style.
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
T = dict(city=t_of('Станіслав'), war=t_of('Війна'), night=t_of("А в'язнів"), y89=t_of('Тисяча дев\'ятсот вісімдесят'), dig=t_of('Активісти'), days=t_of('Сорок днів'), pits=t_of('Три'), q=t_of('Хто'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SKY = (0.12, 0.14, 0.22)

def fill(c, col, a=1.0):
    c.set_source_rgba(*col, a); c.fill()

def polaroid(c, x, y, w, h, label, draw):
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.save(); c.rectangle(0, 0, w, h); c.clip(); draw(w, h); c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()


def car(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-160, -70, 320, 70); fill(c, (0.06, 0.06, 0.07))
    c.move_to(-100, -70); c.line_to(-60, -130); c.line_to(80, -130); c.line_to(120, -70); c.close_path(); fill(c, (0.06, 0.06, 0.07))
    for dx in (-90, 90):
        c.arc(dx, 0, 34, 0, 6.283); fill(c, (0.02, 0.02, 0.02)); c.arc(dx, 0, 14, 0, 6.283); fill(c, (0.4, 0.4, 0.4))
    c.arc(160, -40, 12, 0, 6.283); fill(c, (1, 0.9, 0.6))
    c.restore()


def tree(c, x, y, s, col=(0.2, 0.32, 0.18)):
    c.rectangle(x - 8 * s, y - 60 * s, 16 * s, 60 * s); fill(c, (0.3, 0.22, 0.15))
    for dx, dy, r in ((0, -100, 55), (-35, -75, 40), (35, -75, 40)):
        c.arc(x + dx * s, y + dy * s, r * s, 0, 6.283); fill(c, col)


def forest(c, w, h, t, night=True, pits=0.0, flags=0.0, shovel=-1.0):
    c.rectangle(0, 0, w, h); fill(c, SKY if night else (0.62, 0.7, 0.75))
    if night: c.arc(w * 0.85, h * 0.15, 30, 0, 6.283); fill(c, (0.9, 0.9, 0.8))
    c.move_to(0, h * 0.62); c.curve_to(w * 0.3, h * 0.62, w * 0.35, h * 0.85, w * 0.5, h * 0.85)
    c.curve_to(w * 0.65, h * 0.85, w * 0.7, h * 0.62, w, h * 0.62); c.line_to(w, h); c.line_to(0, h); c.close_path()
    fill(c, (0.18, 0.2, 0.13) if night else (0.36, 0.42, 0.26))
    for i in range(9):
        x = 30 + i * (w - 60) / 8
        if abs(x - w / 2) < 120: continue
        tree(c, x, h * 0.64, 1.1, (0.12, 0.22, 0.12) if night else (0.2, 0.34, 0.18))
    for k in range(3):
        a = clamp(pits * 3 - k)
        if a > 0:
            c.save(); c.translate(w * 0.38 + k * w * 0.12, h * 0.88); c.scale(1, 0.35)
            c.arc(0, 0, 50, 0, 6.283); c.restore(); fill(c, (0.22, 0.15, 0.1), a)
            if flags > 0:
                c.rectangle(w * 0.38 + k * w * 0.12 + 40, h * 0.74, 5, 70); fill(c, (0.9, 0.9, 0.9), flags)
                c.move_to(w * 0.38 + k * w * 0.12 + 45, h * 0.74); c.line_to(w * 0.38 + k * w * 0.12 + 85, h * 0.76); c.line_to(w * 0.38 + k * w * 0.12 + 45, h * 0.78); c.close_path(); fill(c, RED, flags)
    if shovel >= 0:
        ang = 0.3 * math.sin(shovel * 4)
        c.save(); c.translate(w * 0.62, h * 0.8); c.rotate(-0.5 + ang)
        c.rectangle(-4, -160, 8, 150); fill(c, (0.5, 0.35, 0.2))
        c.move_to(-22, -10); c.line_to(22, -10); c.line_to(16, 30); c.line_to(-16, 30); c.close_path(); fill(c, (0.6, 0.6, 0.62))
        c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'ЛІСОВИЙ ЯР', lambda w, h: forest(c, w, h, t, night=False, pits=clamp((t - 0.5) / 2.5)))
    D.counter(c, 524, 540, 470, 140, t, 0.2, d=2.2)
    D.slam(c, '48 РОКІВ МОВЧАННЯ', 540, 570, 64, t, 2.6, bar=None, col=AMB)

def s_city(c, t):
    lt = t - T['city']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'СТАНІСЛАВ · ЧЕРВЕНЬ', 350, 140, 54, INK, 0.9, mono=True)
    D.text(c, '1941', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_war(c, t):
    lt = t - T['war']; D.desk(c, t)
    D.sheet(c, 160, 560, 760, 820, rot=-0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'НКВС · ЕВАКУАЦІЯ', 380, 110, 54, INK, 0.95, mono=True)
    D.typed(c, ['Архів — спалити', 'Тюрма — ...'], 70, 280, 60, lt, 0.3, cps=16, cursor=False)
    c.restore()
    D.redact(c, 520, 900, 280, 50, 1.0, 1)
    D.stamp(c, 560, 1320, 'ТЕРМІНОВО', t, T['war'] + 1.6, 110)

def s_night(c, t):
    lt = t - T['night']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, "ДЕМ'ЯНІВ ЛАЗ · НІЧ", lambda w, h: (forest(c, w, h, t), car(c, -200 + 600 * eo(clamp(lt / 2.2)), h * 0.66, 0.8)))
    D.slam(c, "УРОЧИЩЕ ДЕМ'ЯНІВ ЛАЗ", 540, 470, 66, t, T['night'] + 0.8)

def s_y89(c, t):
    lt = t - T['y89']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=-0.03, seed=13, holes=False)
    D.text(c, 'ВЕРЕСЕНЬ', 350, 140, 70, INK, 0.9, mono=True)
    D.text(c, '1989', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_dig(c, t):
    lt = t - T['dig']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, '«МЕМОРІАЛ» · РОЗКОПКИ', lambda w, h: forest(c, w, h, t, night=False, pits=0.34 * clamp(lt / 1.5), shovel=t))
    D.slam(c, 'БЕРУТЬ ЛОПАТИ', 540, 470, 86, t, T['dig'] + 0.4, col=AMB)

def s_days(c, t):
    lt = t - T['days']; D.desk(c, t)
    D.sheet(c, 140, 600, 800, 760, rot=0.02, seed=7, holes=False)
    D.text(c, '21.09 — 29.10.1989', 400, 90, 50, INK, 0.9, mono=True)
    for k in range(40):
        x = 80 + (k % 8) * 82; y = 160 + (k // 8) * 100
        c.rectangle(x, y, 66, 80); fill(c, (0.85, 0.82, 0.74))
        if lt > k * 0.03:
            c.set_source_rgba(*RED, 0.9); c.set_line_width(6); c.move_to(x + 8, y + 10); c.line_to(x + 58, y + 70); c.move_to(x + 58, y + 10); c.line_to(x + 8, y + 70); c.stroke()
    c.restore()
    D.counter(c, 40, 540, 470, 140, t, T['days'] + 0.05, d=1.1, suffix=' ДНІВ')

def s_pits(c, t):
    lt = t - T['pits']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ТРИ ЯМИ', lambda w, h: forest(c, w, h, t, night=False, pits=1.0, flags=clamp(lt / 0.6)))
    D.slam(c, 'ТРИ ЯМИ', 540, 470, 110, t, T['pits'] + 0.2)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, "ДЕМ'ЯНІВ ЛАЗ", lambda w, h: forest(c, w, h, t, night=True, pits=1.0, flags=1.0))
    D.slam(c, 'ХТО ВІДДАВ НАКАЗ?', 540, 440, 70, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_city, s_war, s_night, s_y89, s_dig, s_days, s_pits, s_q]
SCENES = [0, T['city'], T['war'], T['night'], T['y89'], T['dig'], T['days'], T['pits'], T['q']]
HITS = [2.6, T['war'] + 1.6, T['night'] + 0.8, T['dig'] + 0.4, T['days'] + 0.1, T['pits'] + 0.2, T['sbs'] + 0.2]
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
