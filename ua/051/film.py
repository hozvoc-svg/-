"""Reel ua/051 — Crimean Tatar deportation 18–20.05.1944: 180 014 people in 3 days. Dossier style.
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
T = dict(date=t_of('Вісімнадцяте'), sold=t_of('Тридцять'), mins=t_of('На збори'), train=t_of('Шістдесят'), ban=t_of('Повернутися'),
         book=t_of('А в радянських'), q=t_of('Чому'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
NIGHT = (0.06, 0.08, 0.11)
CRIMEA = [(33.37, 45.2), (33.86, 44.75), (34.1, 44.95), (34.16, 44.5), 'Феодосія', (36.47, 45.36)]

def village(c, t, x=100, y=640, w=880, h=760, dark=0.0, ring=0.0, label='СЕЛО · ЖОВТЕНЬ 1947'):
    """полароїд: нічне село; dark 0..1 — вікна гаснуть по черзі; ring 0..1 — кільце червоних міток стискається довкола"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, NIGHT)
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.arc(w * 0.8, 120, 46, 0, 6.283); fill(c, (0.9, 0.88, 0.75), 0.85)
    for k in range(40):
        rx = (k * 197) % w; ry = (k * 83) % 300
        c.rectangle(rx, ry, 3, 3); fill(c, WHITE, 0.25 + 0.2 * math.sin(t * 2 + k))
    c.rectangle(0, h * 0.72, w, h); fill(c, (0.1, 0.12, 0.1))
    n = 7
    for k in range(n):
        hx = 40 + k * (w - 80) / n; hy = h * 0.72 - 20 * (k % 2); bw = (w - 80) / n - 20
        c.rectangle(hx, hy - 110, bw, 110); fill(c, (0.2, 0.18, 0.16))
        c.move_to(hx - 12, hy - 110); c.line_to(hx + bw / 2, hy - 180); c.line_to(hx + bw + 12, hy - 110); c.close_path(); fill(c, (0.28, 0.22, 0.14))
        lit = 1.0 - clamp(dark * n - k)
        c.rectangle(hx + bw * 0.3, hy - 80, bw * 0.4, 40); fill(c, (1.0, 0.78, 0.35), 0.1 + 0.85 * lit)
    if ring > 0:
        cx, cy = w / 2, h * 0.62; R = 520 - 230 * eo(ring)
        for k in range(36):
            a = k / 36 * 6.283 + t * 0.1
            px, py = cx + R * math.cos(a), cy + R * 0.45 * math.sin(a)
            c.arc(px, py, 9, 0, 6.283); fill(c, RED, clamp(ring * 3 - k / 36))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def train(c, t, x0, y=1150, label='НА СХІД'):
    """товарний ешелон: паровоз + вагони рухаються праворуч"""
    c.rectangle(0, y + 60, W, 10); fill(c, (0.25, 0.22, 0.2))
    for k in range(30): c.rectangle(k * 40 - (x0 % 40), y + 70, 24, 10); fill(c, (0.3, 0.24, 0.18))
    for k in range(6):
        wx = x0 - k * 250
        c.rectangle(wx - 230, y - 120, 230, 170); fill(c, (0.36, 0.2, 0.14))
        c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(4)
        for j in range(1, 4): c.move_to(wx - 230 + j * 57, y - 120); c.line_to(wx - 230 + j * 57, y + 50)
        c.stroke()
        c.rectangle(wx - 150, y - 100, 70, 26); fill(c, (0.08, 0.05, 0.04))
        for dx in (-195, -35): c.arc(wx + dx, y + 58, 20, 0, 6.283); fill(c, (0.1, 0.1, 0.1))
    c.rectangle(x0 + 20, y - 80, 220, 130); fill(c, (0.12, 0.12, 0.12)); c.rectangle(x0 + 150, y - 170, 90, 120); fill(c, (0.15, 0.15, 0.15))
    c.rectangle(x0 + 40, y - 150, 40, 70); fill(c, (0.12, 0.12, 0.12))
    for dx in (60, 130, 200): c.arc(x0 + dx, y + 58, 24, 0, 6.283); fill(c, (0.08, 0.08, 0.08))
    for k in range(6):
        r = 30 + k * 22; c.arc(x0 + 60 - k * 70, y - 180 - k * 30, r, 0, 6.283); fill(c, (0.75, 0.75, 0.72), 0.35 - k * 0.05)
    D.text(c, label + ' →', 540, y + 200, 64, AMB, 1.0, mono=True)


def clock(c, x, y, r, t, spin=0.0):
    c.save(); c.translate(x, y)
    D.shadow(c, -r, -r, 2 * r, 2 * r, r=60)
    c.arc(0, 0, r, 0, 6.283); fill(c, (0.93, 0.91, 0.85)); c.set_line_width(14); c.arc(0, 0, r, 0, 6.283); c.set_source_rgba(*INK, 1); c.stroke()
    for k in range(12):
        a = k / 12 * 6.283; c.move_to(math.sin(a) * r * 0.8, -math.cos(a) * r * 0.8); c.line_to(math.sin(a) * r * 0.9, -math.cos(a) * r * 0.9)
    c.set_line_width(8); c.stroke()
    a = spin * 6.283; c.set_source_rgba(*RED, 1); c.set_line_width(10); c.move_to(0, 0); c.line_to(math.sin(a) * r * 0.75, -math.cos(a) * r * 0.75); c.stroke()
    c.set_source_rgba(*INK, 1); c.set_line_width(14); c.move_to(0, 0); c.line_to(math.sin(a / 12 + 2.1) * r * 0.5, -math.cos(a / 12 + 2.1) * r * 0.5); c.stroke()
    c.arc(0, 0, 16, 0, 6.283); fill(c, INK)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.board(c, t, pins=CRIMEA, t0=0.1, string_p=clamp(t / 2.5), ox=-1110, oy=-680, s=200)
    D.caption_bar(c, 'КРИМ · 1944', 300, t, 0.0)
    D.counter(c, 180014, 540, 1290, 160, t, -0.2, d=1.0)
    D.slam(c, 'ЛЮДЕЙ ЗА 3 ДНІ', 540, 1400, 70, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ТРАВЕНЬ 1944', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '18', 350, 440, 280, RED, clamp(lt / 0.3))
    D.text(c, '04:00', 350, 640, 90, INK, clamp((lt - 1.5) / 0.3), mono=True)
    c.restore()

def s_sold(c, t):
    lt = t - T['sold']; D.desk(c, t, 540, 900)
    village(c, t, ring=clamp((lt - 0.3) / 2.2), label='КРИМСЬКЕ СЕЛО · СВІТАНОК')
    D.counter(c, 32000, 540, 430, 140, t, T['sold'], d=0.9)
    D.slam(c, 'ВІЙСЬКОВИХ НКВС', 540, 530, 64, t, T['sold'] + 0.8, bar=None, col=WHITE)

def s_mins(c, t):
    lt = t - T['mins']; D.desk(c, t); D.dust(c, t)
    clock(c, 540, 1050, 300, t, spin=lt * 0.8)
    D.slam(c, 'НА ЗБОРИ — ХВИЛИНИ', 540, 470, 84, t, T['mins'] + 0.3)

def s_train(c, t):
    lt = t - T['train']; D.desk(c, t, 540, 1100)
    D.counter(c, 67, 540, 420, 110, t, T['train'], d=0.7, suffix=' ЕШЕЛОНІВ')
    D.caption_bar(c, 'УЗБЕКИСТАН', 560, t, T['train'] + 2.0)
    train(c, t, -300 + 520 * lt)

def s_ban(c, t):
    lt = t - T['ban']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=-0.02, seed=4, holes=False)
    yr = 1944 + int(45 * eo(clamp((lt - 0.3) / 2.2)))
    D.text(c, 'ПОВЕРТАТИСЬ ЗАБОРОНЕНО', 350, 140, 40, INK, 0.9, mono=True)
    D.text(c, str(yr), 350, 440, 220, RED if yr == 1989 else INK, 1.0, mono=True)
    c.restore()

def s_book(c, t):
    lt = t - T['book']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 520, 800, 900, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ІСТОРІЯ СРСР', 400, 120, 70, INK, 0.95)
    c.rectangle(40, 150, 720, 8); fill(c, INK)
    D.text(c, 'ПІДРУЧНИК ІСТОРІЇ', 400, 210, 40, INK, 0.8, mono=True)
    for k in range(10): c.rectangle(70, 280 + k * 52, 660 - (k % 3) * 80, 18); fill(c, INK, 0.3)
    c.restore()
    D.stamp(c, 540, 1100, 'НІ СЛОВА', lt, 0.6, 110)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    if t <= T['sbs']: D.folder(c, 150, 700, 780, 700, t, title='СПРАВА', num='1944', open_p=0.0, mark='ЦІЛКОМ ТАЄМНО')
    D.slam(c, 'ЧОМУ МОВЧАЛИ?', 540, 440, 110, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1480, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_sold, s_mins, s_train, s_ban, s_book, s_q]
SCENES = [0, T['date'], T['sold'], T['mins'], T['train'], T['ban'], T['book'], T['q']]
HITS = [0.9, T['sold'] + 0.8, T['mins'] + 0.3, T['train'] + 0.7, T['ban'] + 2.5, T['book'] + 0.6, T['sbs'] + 0.2]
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
