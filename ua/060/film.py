"""Reel ua/060 — Directive of 22.01.1933: peasants barred from leaving Ukraine (~190 000 sent back). Dossier style.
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
T = dict(date=t_of('Двадцять'), dir=t_of('З Москви'), ticket=t_of('Селянам'), post=t_of('На станціях'), stop=t_of('Хто'), back=t_of('А повертали'), q=t_of('Чому'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

def fill(c, col, a=1.0):
    c.set_source_rgba(*col, a); c.fill()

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


def border(c, t, t0, n=24, back=True):
    """схема: стрілки з України б'ються об червону лінію кордону і повертаються"""
    D.sheet(c, 140, 620, 800, 700, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'УСРР', 200, 360, 70, (0.1, 0.2, 0.45), 0.9, mono=True)
    D.text(c, 'РСФРР · БСРР', 640, 120, 40, (0.1, 0.2, 0.45), 0.7, mono=True)
    k = clamp((t - t0) / 0.8)
    c.set_source_rgba(*RED, 1); c.set_line_width(14); c.move_to(450, 40); c.line_to(450, 40 + 600 * k); c.stroke()
    for i in range(n):
        ph = ((t - t0) * 0.7 + i * 0.37) % 1.0
        y = 80 + (i * 53) % 540
        x = 120 + 320 * (ph * 2 if ph < 0.5 else (1 - ph) * 2) if back else 120 + 600 * ph
        c.arc(x, y, 9, 0, 6.283); fill(c, AMB if (ph < 0.5 or not back) else (0.5, 0.5, 0.5))
    c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    border(c, t, 0.0)
    D.counter(c, 190000, 540, 470, 130, t, 0.2, d=2.6, suffix='')
    D.slam(c, 'ПОВЕРНУЛИ НАЗАД', 540, 570, 66, t, 3.0, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, '22 СІЧНЯ', 350, 140, 70, INK, 0.9, mono=True)
    D.text(c, '1933', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_dir(c, t):
    lt = t - T['dir']; D.desk(c, t)
    D.sheet(c, 160, 560, 760, 860, rot=-0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ДИРЕКТИВА № 65/ш', 380, 110, 54, INK, 0.95, mono=True)
    D.typed(c, ['«...в связи', 'с массовым', 'выездом', 'крестьян...»'], 70, 260, 60, lt, 0.3, cps=16, cursor=False)
    c.restore()
    D.stamp(c, 560, 1380, 'ТАЄМНО', t, T['dir'] + 1.4, 120)

def s_ticket(c, t):
    lt = t - T['ticket']; D.desk(c, t, 540, 900)
    c.rectangle(190, 640, 700, 620); fill(c, (0.32, 0.24, 0.18))
    c.rectangle(290, 800, 500, 320); fill(c, (0.1, 0.1, 0.12))
    D.text(c, 'КАСА', 540, 720, 80, AMB, 1, mono=True)
    D.text(c, 'КВИТКИ', 540, 980, 60, (0.8, 0.8, 0.8), 0.7, mono=True)
    D.stamp(c, 540, 960, 'НЕ ПРОДАВАТИ', t, T['ticket'] + 1.0, 90)
    D.slam(c, 'КВИТКІВ НЕМАЄ', 540, 470, 80, t, T['ticket'] + 0.3)

def s_post(c, t):
    lt = t - T['post']; D.desk(c, t, 540, 900)
    train(c, t, 1100 - 0 * lt, y=1150, label='СТАНЦІЯ')
    c.rectangle(80, 820, 920, 30); fill(c, RED)
    for i in range(8): c.rectangle(100 + i * 120, 850, 20, 170); fill(c, (0.25, 0.2, 0.15))
    D.slam(c, 'ЗАГОРОДЖУВАЛЬНІ ЗАГОНИ', 540, 470, 62, t, T['post'] + 0.3, col=AMB)

def s_stop(c, t):
    lt = t - T['stop']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 760, rot=0.02, seed=9, holes=False)
    D.text(c, 'ПРОТОКОЛ ЗАТРИМАННЯ', 350, 110, 46, INK, 0.9)
    D.typed(c, ['Мета: хліб', 'Документів: нема', 'Рішення:'], 70, 260, 58, lt, 0.2, cps=18, cursor=False)
    c.restore()
    D.stamp(c, 560, 1250, 'ЗАТРИМАНИЙ', t, T['stop'] + 1.8, 100)

def s_back(c, t):
    lt = t - T['back']; D.desk(c, t)
    border(c, t, T['back'] - 2)
    D.slam(c, 'НАЗАД — ДО ГОЛОДУ', 540, 470, 74, t, T['back'] + 0.4)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    border(c, t, T['q'] - 2)
    D.slam(c, 'ЧОМУ САМЕ ДЛЯ УКРАЇНЦІВ?', 540, 440, 56, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_dir, s_ticket, s_post, s_stop, s_back, s_q]
SCENES = [0, T['date'], T['dir'], T['ticket'], T['post'], T['stop'], T['back'], T['q']]
HITS = [3.0, T['dir'] + 1.4, T['ticket'] + 1.0, T['post'] + 0.3, T['stop'] + 1.8, T['back'] + 0.4, T['sbs'] + 0.2]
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
