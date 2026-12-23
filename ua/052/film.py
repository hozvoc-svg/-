"""Reel ua/052 — Sandarmokh 1937: 290 Ukrainians of the Solovki transport, 'Executed Renaissance'. Dossier style.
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
T = dict(date=t_of('Жовтень'), lie=t_of('Родичам'), names=t_of('Серед'), wait=t_of('Сім'), found=t_of('І лише'), ren=t_of('Їх тепер'), q=t_of('Чиї'), sbs=t_of('Підпишись'))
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

def envelopes(c, t, n):
    for k in range(n):
        x = 200 + (k * 137) % 600; y = 1350 - k * 38
        c.save(); c.translate(x, y); c.rotate(-0.2 + (k % 5) * 0.1)
        c.rectangle(-150, -90, 300, 180); fill(c, (0.9, 0.86, 0.75)); c.set_source_rgba(*INK, 0.5); c.set_line_width(3)
        c.move_to(-150, -90); c.line_to(0, 10); c.line_to(150, -90); c.stroke()
        c.restore()

def books(c, t, x, y, n=6):
    cols = [(0.55, 0.12, 0.1), (0.15, 0.25, 0.4), (0.2, 0.35, 0.25), (0.45, 0.35, 0.2), (0.3, 0.15, 0.3), (0.5, 0.4, 0.1)]
    for k in range(n):
        a = clamp((t - k * 0.15) / 0.3)
        c.save(); c.translate(x, y - k * 70 - 30 * (1 - eo(a)))
        c.rectangle(-300 + (k % 3) * 20, 0, 600 - (k % 2) * 40, 62); fill(c, cols[k % 6], a)
        c.rectangle(-260 + (k % 3) * 20, 22, 300, 8); fill(c, AMB, 0.8 * a)
        c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.caption_bar(c, 'СОЛОВКИ · 1937', 300, t, 0.0)
    D.counter(c, 290, 540, 470, 180, t, -0.2, d=0.9)
    D.slam(c, 'ЗНИКЛИХ УКРАЇНЦІВ', 540, 580, 70, t, 0.9, bar=None, col=AMB)
    for k in range(3):
        x = 150 + k * 260; a = clamp((t - 0.3 - k * 0.3) / 0.3)
        c.save(); c.translate(x, 900 + k * 40); c.rotate(-0.05 + k * 0.05)
        D.shadow(c, 0, 0, 260, 360); c.rectangle(0, 0, 260, 360); fill(c, (0.88, 0.85, 0.76), a)
        c.arc(130, 130, 70, 0, 6.283); fill(c, (0.45, 0.42, 0.38), a); c.rectangle(50, 210, 160, 120); fill(c, (0.45, 0.42, 0.38), a)
        c.restore()
        D.redact(c, x + 20, 1200 + k * 40, 220, 40, (t - 1.0 - k * 0.2) / 0.3, k)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ЖОВТЕНЬ', 350, 130, 60, INK, 0.9, mono=True)
    D.text(c, '1937', 350, 450, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_lie(c, t):
    lt = t - T['lie']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 560, 800, 800, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ДОВІДКА', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['засуджений до', '10 років', 'без права', 'листування'], 70, 290, 62, lt, 0.2, cps=20, cursor=False)
    c.restore()
    D.stamp(c, 560, 1320, 'НКВС', lt, 1.8, 100)

def s_names(c, t):
    lt = t - T['names']; D.desk(c, t)
    cards(c, t, T['names'] + 0.6, [('ЛЕСЬ КУРБАС', 'РЕЖИСЕР'), ('МИКОЛА КУЛІШ', 'ДРАМАТУРГ'), ('МИКОЛА ЗЕРОВ', 'ПОЕТ')], y0=560)

def s_wait(c, t):
    lt = t - T['wait']; D.desk(c, t)
    envelopes(c, t, int(clamp(lt / 2.0) * 18))
    yr = 1937 + int(20 * eo(clamp(lt / 2.2)))
    D.text(c, str(yr), 540, 560, 200, AMB, 1.0, mono=True)
    D.slam(c, 'ЛИСТІВ НЕМАЄ', 540, 380, 84, t, T['wait'] + 0.4)

def s_found(c, t):
    lt = t - T['found']; D.desk(c, t, 540, 900)
    forest(c, t, y=640, h=760, label='САНДАРМОХ · КАРЕЛІЯ')
    D.counter(c, 60, 540, 430, 150, t, T['found'] + 0.2, d=0.8, suffix=' РОКІВ')
    D.slam(c, 'ПО ТОМУ', 540, 540, 70, t, T['found'] + 1.0, bar=None, col=WHITE)

def s_ren(c, t):
    lt = t - T['ren']; D.desk(c, t)
    books(c, t - T['ren'], 540, 1500)
    D.slam(c, 'РОЗСТРІЛЯНЕ', 540, 460, 110, t, T['ren'] + 0.6)
    D.slam(c, 'ВІДРОДЖЕННЯ', 540, 600, 110, t, T['ren'] + 1.1, col=AMB, bar=None)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    books(c, 5.0, 540, 1430, n=4)
    D.slam(c, 'ЩО З НИХ ВИ ЧИТАЛИ?', 540, 440, 84, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 900, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1080, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_lie, s_names, s_wait, s_found, s_ren, s_q]
SCENES = [0, T['date'], T['lie'], T['names'], T['wait'], T['found'], T['ren'], T['q']]
HITS = [0.9, T['lie'] + 1.8, T['names'] + 0.6, T['wait'] + 0.4, T['found'] + 1.0, T['ren'] + 0.6, T['sbs'] + 0.2]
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
