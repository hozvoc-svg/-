"""Reel ua/054 — Famine of 1946-47 in Ukraine: grain exported while 1.15 mln had dystrophy. Dossier style.
No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os, math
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
T = dict(war=t_of('Війна'), dry=t_of('Посуха'), kolh=t_of('Колгоспи'), exp=t_of('А в цей'), sch=t_of('Про цей'), third=t_of('Його'), q=t_of('Чи чули'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo; W = 1080
HT = []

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


def dryfield(c, t, x=100, y=640, w=880, h=760, crack=1.0, label='ПОЛЕ · ЛІТО 1946'):
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, (0.86, 0.7, 0.45))
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    r = 90 + 8 * math.sin(t * 3)
    c.arc(w * 0.7, 160, r, 0, 6.283); fill(c, (1, 0.85, 0.4))
    c.rectangle(0, h * 0.45, w, h); fill(c, (0.6, 0.45, 0.25))
    c.set_source_rgba(0.3, 0.2, 0.1, 0.8); c.set_line_width(4)
    import random; rnd = random.Random(3)
    for k in range(int(40 * clamp(crack))):
        x0 = rnd.uniform(0, w); y0 = rnd.uniform(h * 0.5, h)
        c.move_to(x0, y0)
        for j in range(4): x0 += rnd.uniform(-60, 60); y0 += rnd.uniform(-25, 25); c.line_to(x0, y0)
        c.stroke()
    for k in range(9):
        sx = 60 + k * 95; sy = h * 0.47
        c.set_source_rgba(0.45, 0.35, 0.2, 1); c.set_line_width(5); c.move_to(sx, sy + 60); c.line_to(sx + 12 * math.sin(k), sy); c.stroke()
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def card3(c, t, t0):
    for k, (yr, nm) in enumerate([('1921', 'ПЕРШИЙ'), ('1932', 'ДРУГИЙ'), ('1947', 'ТРЕТІЙ')]):
        a = clamp((t - t0 - k * 0.6) / 0.3)
        if a <= 0: continue
        x = 140 + k * 280; y = 820 + (k % 2) * 60 - 40 * (1 - eo(a))
        c.save(); c.translate(x, y); c.rotate(-0.04 + k * 0.04)
        D.shadow(c, 0, 0, 240, 320); c.rectangle(0, 0, 240, 320); fill(c, (0.93, 0.9, 0.8), a)
        D.text(c, yr, 120, 150, 76, RED if k == 2 else INK, a, mono=True)
        D.text(c, nm, 120, 250, 36, INK, 0.8 * a, mono=True)
        c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.caption_bar(c, 'УРСР · 1947', 300, t, 0.0)
    D.counter(c, 1150000, 540, 470, 120, t, -0.3, d=1.2)
    D.slam(c, 'ДІАГНОЗ: ДИСТРОФІЯ', 540, 580, 70, t, 0.9, bar=None, col=AMB)
    D.sheet(c, 200, 760, 680, 640, rot=-0.03, seed=4, holes=False)
    D.text(c, 'МЕДИЧНА ДОВІДКА', 340, 100, 52, INK, 0.9)
    c.rectangle(30, 140, 620, 6); fill(c, INK)
    for k in range(5):
        c.rectangle(40, 200 + k * 80, 580 * clamp((t - 0.2 - k * 0.2) / 0.4), 14); fill(c, INK, 0.35)
    c.restore()
    D.stamp(c, 560, 1250, 'ДИСТРОФІЯ', t, 1.4, 100)

def s_war(c, t):
    lt = t - T['war']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ВІЙНА ЗАКІНЧИЛАСЬ', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '1945', 350, 420, 200, INK, clamp(lt / 0.3), mono=True)
    c.restore()

def s_dry(c, t):
    lt = t - T['dry']; D.desk(c, t, 540, 900)
    dryfield(c, t, y=640, crack=clamp(lt / 2.0))
    D.slam(c, 'ПОСУХА', 540, 480, 100, t, T['dry'] + 0.2, col=AMB)
    if lt > 2.2: D.stamp(c, 540, 1100, 'ПЛАН БЕЗ ЗМІН', t, T['dry'] + 2.4, 90, rot=-0.1)

def s_kolh(c, t):
    lt = t - T['kolh']; D.desk(c, t)
    D.sheet(c, 140, 560, 800, 820, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ХЛІБОЗАГОТІВЛІ', 400, 120, 70, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['план: 100%', 'здано: все', 'залишок: 0'], 70, 300, 64, lt, 0.2, cps=18, cursor=False)
    c.restore()

def s_exp(c, t):
    lt = t - T['exp']; D.desk(c, t)
    D.slam(c, 'ЗЕРНО НА ЕКСПОРТ', 540, 400, 80, t, T['exp'] + 0.2, col=AMB)
    train(c, t, -300 + 380 * lt, y=900, label='ЗА КОРДОН')
    for k, nm in enumerate(['РУМУНІЯ', 'ЧЕХОСЛОВАЧЧИНА', 'ПОЛЬЩА']):
        a = clamp((t - t_of('Румунії') - k * 0.8) / 0.3)
        D.text(c, nm, 540, 1300 + k * 80, 56, WHITE, a, mono=True)
    if t > t_of('майже'): D.counter(c, 1850000, 540, 560, 90, t, t_of('майже'), d=0.8, suffix=' Т')

def s_sch(c, t):
    lt = t - T['sch']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 760, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ПІДРУЧНИК ІСТОРІЇ', 350, 100, 48, INK, 0.9)
    for k in range(8):
        c.rectangle(40, 180 + k * 60, 600, 12); fill(c, INK, 0.3)
    c.restore()
    for k in range(4): D.redact(c, 240, 820 + k * 80, 600, 44, (lt - 0.3 - k * 0.25) / 0.3, k)

def s_third(c, t):
    lt = t - T['third']; D.desk(c, t)
    D.slam(c, 'ТРЕТІЙ ГОЛОДОМОР', 540, 480, 90, t, T['third'] + 0.8)
    card3(c, t, T['third'])

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    card3(c, 99.0, 0.0)
    D.slam(c, 'ЧИ ЧУЛИ ВИ ПРО НЬОГО?', 540, 440, 78, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1330, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1480, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_war, s_dry, s_kolh, s_exp, s_sch, s_third, s_q]
SCENES = [0, T['war'], T['dry'], T['kolh'], T['exp'], T['sch'], T['third'], T['q']]
HITS = [0.9, T['dry'] + 0.2, T['dry'] + 2.4, T['exp'] + 0.2, t_of('майже'), T['third'] + 0.8, T['sbs'] + 0.2]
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
