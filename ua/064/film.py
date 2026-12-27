"""Reel ua/064 — famine of 1921-23 in southern Ukraine, hidden behind the Volga famine. Dossier style.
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
T = dict(date=t_of('Тисяча'), dry=t_of('Посуха'), plan=t_of('Але'), tr=t_of('Ешелони'), rec=t_of('Лише на'), q=t_of('Скільки'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SKY = (0.1, 0.12, 0.2)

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



def steppe(c, w, h, t, dry=1.0):
    sky = (0.85 - 0.1 * dry, 0.75 - 0.15 * dry, 0.55 - 0.2 * dry)
    c.rectangle(0, 0, w, h); fill(c, sky)
    r = 70 + 6 * math.sin(t * 3)
    for k in range(3):
        c.arc(w * 0.75, h * 0.25, r + k * 25, 0, 6.283); fill(c, (1, 0.8, 0.4), 0.25 - k * 0.07)
    c.arc(w * 0.75, h * 0.25, r * 0.7, 0, 6.283); fill(c, (1, 0.92, 0.6))
    c.rectangle(0, h * 0.55, w, h); fill(c, (0.62 - 0.1 * dry, 0.5 - 0.12 * dry, 0.3 - 0.1 * dry))
    c.set_source_rgba(0.25, 0.18, 0.1, 0.6 * dry); c.set_line_width(3)
    for k in range(14):
        x = (k * 131) % w; y = h * 0.6 + (k * 53) % (h * 0.35)
        c.move_to(x, y); c.line_to(x + 40, y + 12); c.line_to(x + 70, y - 5); c.stroke()
    for k in range(9):
        x = 40 + k * w / 9; hh = 30 + 20 * (k % 3)
        c.set_source_rgba(0.45, 0.35, 0.18, 1); c.set_line_width(4)
        c.move_to(x, h * 0.6); c.line_to(x + 8 * math.sin(t * 2 + k), h * 0.6 - hh * (1 - 0.5 * dry)); c.stroke()

def paper(c, t, t0):
    D.sheet(c, 140, 560, 800, 780, rot=-0.02, seed=4, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ГАЗЕТА · 1921', 400, 90, 52, INK, 0.9, mono=True)
    c.rectangle(40, 130, 720, 6); fill(c, INK, 0.8)
    D.text(c, 'ГОЛОД У ПОВОЛЖІ', 400, 230, 74, INK, clamp((t - t0) / 0.3))
    D.text(c, 'ДОПОМОЖЕМО ПОВОЛЖЮ!', 400, 320, 48, RED, clamp((t - t0 - 0.4) / 0.3))
    for k in range(6):
        c.rectangle(60 + (k % 2) * 370, 400 + (k // 2) * 110, 320, 14); fill(c, INK, 0.25)
        c.rectangle(60 + (k % 2) * 370, 430 + (k // 2) * 110, 260, 14); fill(c, INK, 0.25)
    c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    paper(c, t, 0.0)
    D.text(c, '6 МІСЯЦІВ', 540, 420, 120, AMB, 1.0, mono=True)
    D.slam(c, 'ПРО УКРАЇНУ — НІ СЛОВА', 540, 1450, 64, t, 2.6, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ПІВДЕНЬ УСРР', 350, 140, 60, INK, 0.9, mono=True)
    D.text(c, '1921', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_dry(c, t):
    lt = t - T['dry']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ЗАПОРІЖЖЯ — МИКОЛАЇВ', lambda w, h: steppe(c, w, h, t, clamp(lt / 1.5)))
    D.slam(c, 'ПОСУХА', 540, 470, 110, t, T['dry'] + 0.4, col=AMB)

def s_plan(c, t):
    lt = t - T['plan']; D.desk(c, t)
    D.sheet(c, 160, 640, 760, 640, rot=0.02, seed=8, holes=False)
    D.text(c, 'ПРОДПОДАТОК', 380, 110, 60, INK, 0.9, mono=True)
    D.counter(c, 100000000, 380, 330, 92, t, T['plan'] + 0.3, d=1.4)
    D.text(c, 'ПУДІВ ХЛІБА', 380, 470, 60, RED, clamp((lt - 1.2) / 0.3), mono=True)
    c.restore()
    D.stamp(c, 540, 470, 'ПЛАН', t, T['plan'] + 1.6, 130)

def s_tr(c, t):
    lt = t - T['tr']; D.desk(c, t)
    train(c, t, 250 + 380 * lt, 1050, 'НА ПОВОЛЖЯ')
    D.slam(c, 'УКРАЇНСЬКЕ ЗЕРНО', 540, 470, 80, t, T['tr'] + 0.4, col=AMB)

def s_rec(c, t):
    lt = t - T['rec']; D.desk(c, t)
    D.sheet(c, 160, 600, 760, 760, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ПОСТАНОВА · 1922', 380, 110, 50, INK, 0.9, mono=True)
    D.typed(c, ['Запорізьку губернію', 'визнати', 'голодуючою.'], 70, 260, 60, lt, 0.3, cps=30, cursor=False)
    c.restore()
    D.stamp(c, 540, 1300, 'ЛИШЕ 1922', t, T['rec'] + 1.8, 110)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'СТЕП · 1921', lambda w, h: steppe(c, w, h, t, 1.0))
    D.slam(c, 'ЧОМУ ПРО НЬОГО НЕ ЗНАЮТЬ?', 540, 440, 56, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_dry, s_plan, s_tr, s_rec, s_q]
SCENES = [0, T['date'], T['dry'], T['plan'], T['tr'], T['rec'], T['q']]
HITS = [2.6, T['dry'] + 0.4, T['plan'] + 1.6, T['tr'] + 0.4, T['rec'] + 1.8, T['sbs'] + 0.2]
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
