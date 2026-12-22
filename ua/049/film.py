"""Reel ua/049 — Law of Spikelets, 7.08.1932: 10 years of camps for a handful of grain. Dossier style.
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
T = dict(date=t_of('Сьоме'), law=t_of('Сталін'), prop=t_of('Колгоспне зерно'), tower=t_of('Поля'), cnt=t_of('За перші'), kids=t_of('Серед'),
         till=t_of('А закон'), q=t_of('Що б'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
GOLD = (0.86, 0.68, 0.3); SKY = (0.62, 0.7, 0.74)

def spike(c, x, y, s=1.0, sway=0.0, col=GOLD):
    """колосок: стебло + зерна"""
    c.save(); c.translate(x, y); c.rotate(sway); c.scale(s, s)
    c.set_source_rgba(*col, 1); c.set_line_width(5); c.move_to(0, 0); c.line_to(0, -160); c.stroke()
    for k in range(7):
        yy = -170 - k * 22
        for sd in (-1, 1):
            c.save(); c.translate(sd * 9, yy); c.rotate(sd * 0.5); c.scale(1, 1.9); c.arc(0, 0, 8, 0, 6.283); c.restore(); fill(c, col)
        c.set_line_width(2); c.move_to(sd * 0, yy - 4); c.line_to(sd * 0 + 6, yy - 40)
    c.arc(0, -330, 7, 0, 6.283); fill(c, col)
    c.restore()

def field(c, t, x=100, y=640, w=880, h=760, tower=0.0, label='КОЛГОСПНЕ ПОЛЕ · 1932'):
    """полароїд: пшеничне поле, tower 0..1 — виростає вартова вишка"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.arc(w * 0.2, 130, 60, 0, 6.283); fill(c, (1, 0.93, 0.7), 0.9)
    c.rectangle(0, h * 0.5, w, h); fill(c, (0.72, 0.56, 0.24))
    for r in range(5):
        yy = h * 0.52 + r * 70
        for k in range(14):
            spike(c, 20 + k * 66 + (r % 2) * 33, yy + 160, 0.35 + r * 0.08, 0.06 * math.sin(t * 2 + k + r))
    if tower > 0:
        tx, ty = w * 0.72, h * 0.5; th = 330 * eo(tower)
        c.set_source_rgba(0.22, 0.16, 0.1, 1); c.set_line_width(9)
        c.move_to(tx - 50, ty); c.line_to(tx - 25, ty - th); c.move_to(tx + 50, ty); c.line_to(tx + 25, ty - th)
        c.move_to(tx - 45, ty - th * 0.3); c.line_to(tx + 40, ty - th * 0.6); c.move_to(tx + 45, ty - th * 0.3); c.line_to(tx - 40, ty - th * 0.6); c.stroke()
        c.rectangle(tx - 60, ty - th - 70, 120, 70); fill(c, (0.25, 0.18, 0.12))
        c.move_to(tx - 75, ty - th - 70); c.line_to(tx, ty - th - 120); c.line_to(tx + 75, ty - th - 70); c.close_path(); fill(c, (0.18, 0.13, 0.09))
        c.rectangle(tx - 40, ty - th - 55, 80, 26); fill(c, (0.08, 0.06, 0.05))
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    for k in range(5): spike(c, 340 + k * 100, 1350, 1.4, -0.25 + k * 0.12 + 0.03 * math.sin(t * 2 + k))
    D.caption_bar(c, 'УКРАЇНА · 1932', 300, t, 0.0)
    D.counter(c, 10, 540, 600, 170, t, -0.2, d=0.8, suffix=' РОКІВ')
    D.slam(c, 'ЗА 5 КОЛОСКІВ', 540, 710, 76, t, 0.9, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'СЕРПЕНЬ 1932', 350, 130, 52, INK, 0.9, mono=True)
    D.text(c, '7', 350, 480, 300, RED, clamp(lt / 0.3))
    c.restore()

def s_law(c, t):
    lt = t - T['law']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 560, 800, 860, rot=0.02, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ПОСТАНОВА', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['за розкрадання', 'колгоспного майна —', 'розстріл', 'або 10 років'], 70, 280, 54, lt, 0.2, cps=22, cursor=False)
    c.restore()
    D.stamp(c, 540, 1300, '«5 КОЛОСКІВ»', lt, 2.6, 70)

def s_prop(c, t):
    lt = t - T['prop']; D.desk(c, t)
    c.save(); c.translate(540, 1050)
    c.move_to(-230, 300); c.curve_to(-300, 0, -200, -260, -120, -300); c.line_to(120, -300); c.curve_to(200, -260, 300, 0, 230, 300); c.close_path()
    fill(c, (0.78, 0.7, 0.55)); c.rectangle(-140, -340, 280, 60); fill(c, (0.7, 0.6, 0.45))
    for k in range(30):
        c.arc(-130 + (k * 37) % 260, -330 + (k % 3) * 8, 9, 0, 6.283); fill(c, GOLD)
    D.text(c, 'ЗЕРНО', 0, 40, 80, INK, 0.9)
    c.restore()
    D.stamp(c, 540, 1180, 'ВЛАСНІСТЬ ДЕРЖАВИ', lt, 0.8, 66)
    D.slam(c, 'НЕ ЧІПАТИ', 540, 460, 110, t, T['prop'] + 0.4)

def s_tower(c, t):
    lt = t - T['tower']; D.desk(c, t, 540, 900)
    field(c, t, tower=clamp((lt - 0.2) / 1.0))
    D.slam(c, 'ВАРТОВІ НА ВИШКАХ', 540, 440, 84, t, T['tower'] + 0.4)

def s_cnt(c, t):
    lt = t - T['cnt']; D.desk(c, t)
    D.folder(c, 150, 760, 780, 700, t, title='СПРАВИ', num='1932–33', open_p=0.0, mark='ЦІЛКОМ ТАЄМНО')
    D.counter(c, 54645, 540, 470, 170, t, T['cnt'] + 0.6, d=1.0)
    D.slam(c, 'ЗАСУДЖЕНО', 540, 590, 70, t, T['cnt'] + 1.4, bar=None, col=WHITE)

def s_kids(c, t):
    lt = t - T['kids']; D.desk(c, t)
    D.sheet(c, 150, 560, 780, 820, rot=-0.02, seed=9)
    D.text(c, 'ВИРОК', 390, 110, 66, INK, 0.9, mono=True)
    for k, age in enumerate([12, 14, 11, 13, 15, 10, 12]):
        D.redact(c, 60, 196 + k * 80, 420, 44, (lt - 0.1 - k * 0.08) / 0.25, k)
        D.text(c, f'вік: {age}', 640, 232 + k * 80, 46, RED, clamp((lt - 0.3 - k * 0.1) / 0.2), mono=True)
    c.restore()
    D.slam(c, 'СЕРЕД НИХ — ДІТИ', 540, 440, 90, t, T['kids'] + 0.3, col=AMB)

def s_till(c, t):
    lt = t - T['till']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 700, rot=-0.02, seed=4, holes=False)
    yr = 1932 + int(15 * eo(clamp((lt - 0.3) / 2.0)))
    D.text(c, 'ДІЯВ ДО', 350, 140, 60, INK, 0.9, mono=True)
    D.text(c, str(yr), 350, 440, 220, RED if yr == 1947 else INK, 1.0, mono=True)
    c.restore()

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t); D.dust(c, t)
    for k in range(5): spike(c, 340 + k * 100, 1450, 1.2, -0.25 + k * 0.12 + 0.03 * math.sin(t * 2 + k))
    D.slam(c, 'А ЩО Б ЗРОБИЛИ ВИ?', 540, 430, 88, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 820, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1000, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_law, s_prop, s_tower, s_cnt, s_kids, s_till, s_q]
SCENES = [0, T['date'], T['law'], T['prop'], T['tower'], T['cnt'], T['kids'], T['till'], T['q']]
HITS = [0.9, T['law'] + 2.6, T['prop'] + 0.8, T['tower'] + 0.4, T['cnt'] + 1.4, T['kids'] + 0.3, T['till'] + 2.3, T['sbs'] + 0.2]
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
