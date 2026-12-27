"""Reel ua/063 — Lviv Vertep 1971/72 and KGB operation 'Blok': 19 arrested. Dossier style.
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
T = dict(city=t_of('Львів'), walk=t_of('Близько'), names=t_of('Колядують'), kgb=t_of('А КДБ'), op=t_of('Дванадцятого'), arr=t_of('Арешти'), q=t_of('Хто'), sbs=t_of('Підпишись'))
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



def star(c, x, y, r, rot, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(8):
        ang = k * math.pi / 4
        c.move_to(0, 0); c.line_to(r * math.cos(ang - 0.18), r * math.sin(ang - 0.18)); c.line_to(r * 1.0 * math.cos(ang), r * math.sin(ang)); c.line_to(r * math.cos(ang + 0.18), r * math.sin(ang + 0.18)); c.close_path()
        fill(c, (0.95, 0.75, 0.25) if k % 2 == 0 else RED, a)
    c.arc(0, 0, r * 0.3, 0, 6.283); fill(c, (1, 0.95, 0.75), a)
    c.restore()

def street(c, w, h, t, sx=None, lit=1.0):
    c.rectangle(0, 0, w, h); fill(c, SKY)
    for k in range(40):
        x = (k * 97 + 13) % w; y = (k * 61 + t * (30 + k % 4 * 15)) % (h * 0.75)
        c.arc(x, y, 3, 0, 6.283); fill(c, (1, 1, 1), 0.7)
    c.rectangle(0, h * 0.8, w, h); fill(c, (0.88, 0.9, 0.95))
    for i in range(4):
        x = 30 + i * (w - 60) / 4
        c.rectangle(x, h * 0.5, w / 4 - 40, h * 0.3); fill(c, (0.4, 0.33, 0.28))
        c.move_to(x - 10, h * 0.5); c.line_to(x + (w / 4 - 40) / 2, h * 0.36); c.line_to(x + w / 4 - 30, h * 0.5); c.close_path(); fill(c, (0.92, 0.93, 0.97))
        on = lit if (i + int(t)) % 4 != 3 else lit * 0.4
        c.rectangle(x + 30, h * 0.58, 50, 50); fill(c, (1, 0.82, 0.4), on)
    if sx is not None:
        c.rectangle(sx - 3, h * 0.45, 6, h * 0.35); fill(c, (0.35, 0.25, 0.15))
        star(c, sx, h * 0.42, 50, t * 1.2)

def phone(c, t, t0):
    D.sheet(c, 190, 640, 700, 640, rot=0.02, seed=5, holes=False)
    c.rectangle(250, 260, 200, 120); fill(c, (0.1, 0.1, 0.1)); c.arc(350, 300, 40, 0, 6.283); fill(c, (0.3, 0.3, 0.3))
    c.rectangle(230, 200, 240, 50); fill(c, (0.1, 0.1, 0.1))
    c.set_source_rgba(*RED, 1); c.set_line_width(6)
    c.move_to(470, 320)
    for k in range(12): c.line_to(480 + k * 15, 320 + 25 * math.sin(k + t * 6))
    c.stroke()
    D.text(c, 'ПРОСЛУХОВУВАННЯ', 350, 520, 50, INK, clamp((t - t0) / 0.4), mono=True)
    c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'ЛЬВІВ · НОВОРІЧНА НІЧ', lambda w, h: street(c, w, h, t, sx=150 + 120 * t))
    D.counter(c, 19, 540, 470, 150, t, 0.1, d=1.6, suffix=' АРЕШТІВ')
    D.slam(c, 'ЧЕРЕЗ ОДНУ КОЛЯДКУ', 540, 570, 64, t, 2.0, bar=None, col=AMB)

def s_city(c, t):
    lt = t - T['city']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ЛЬВІВ · 31.12', 350, 140, 66, INK, 0.9, mono=True)
    D.text(c, '1971', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_walk(c, t):
    lt = t - T['walk']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ВЕРТЕП · ВІД ХАТИ ДО ХАТИ', lambda w, h: street(c, w, h, t, sx=80 + 220 * lt))
    D.counter(c, 50, 540, 470, 120, t, T['walk'] + 0.2, d=1.2, suffix=' ЛЮДЕЙ')

def s_names(c, t):
    lt = t - T['names']; D.desk(c, t)
    D.sheet(c, 160, 560, 760, 860, rot=-0.02, seed=9, holes=False)
    D.text(c, 'СПИСОК КОЛЯДНИКІВ', 380, 110, 54, INK, 0.9)
    D.typed(c, ['Чорновіл В.', 'Стус В.', 'Калинець Ігор', 'Калинець Ірина', 'Шабатура С.'], 80, 240, 70, lt, 0.0, cps=40, cursor=False)
    c.restore()
    star(c, 860, 1500, 70, t)

def s_kgb(c, t):
    lt = t - T['kgb']; D.desk(c, t)
    phone(c, t, T['kgb'] + 0.6)
    D.stamp(c, 560, 1380, 'КДБ', t, T['kgb'] + 1.4, 140)

def s_op(c, t):
    lt = t - T['op']; D.desk(c, t)
    D.folder(c, 190, 640, 700, 860, t, title='ОПЕРАЦІЯ', num='«БЛОК»', rot=0.02 - 0.02 * eo(clamp(lt / 0.8)))
    D.slam(c, '12 СІЧНЯ 1972', 540, 470, 90, t, T['op'] + 0.6, col=AMB)

def s_arr(c, t):
    lt = t - T['arr']; D.desk(c, t)
    D.sheet(c, 140, 620, 800, 700, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'АРЕШТИ · СІЧЕНЬ 1972', 400, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    for (x, y, lab, d) in ((180, 400, 'ЛЬВІВ', 0.2), (620, 300, 'КИЇВ', 0.5)):
        a = clamp((lt - d) / 0.3)
        c.arc(x, y, 26, 0, 6.283); fill(c, RED, a); D.text(c, lab, x, y + 70, 44, INK, a, mono=True)
    c.restore()
    D.counter(c, 19, 540, 470, 140, t, T['arr'] + 0.2, d=0.8)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'ВЕРТЕП · 1972', lambda w, h: street(c, w, h, t, sx=w / 2, lit=0.6))
    D.slam(c, 'ЧОМУ КОЛЯДА НАЛЯКАЛА?', 540, 440, 60, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_city, s_walk, s_names, s_kgb, s_op, s_arr, s_q]
SCENES = [0, T['city'], T['walk'], T['names'], T['kgb'], T['op'], T['arr'], T['q']]
HITS = [2.0, T['walk'] + 0.2, T['kgb'] + 1.4, T['op'] + 0.6, T['arr'] + 0.3, T['sbs'] + 0.2]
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
