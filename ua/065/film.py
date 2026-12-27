"""Reel ua/065 — 4 098 peasant revolts in Ukraine in 1930 (GPU data), hidden for 60 years. Dossier style.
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
T = dict(date=t_of('Україна'), kol=t_of('Селян'), wom=t_of('І першими'), vol=t_of('Ці бунти'), mar=t_of('Лише за'), pav=t_of('А у квітні'), q=t_of('Як влада'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SKY = (0.62, 0.72, 0.8)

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




def cow(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-70, -50, 140, 70); fill(c, (0.95, 0.93, 0.9))
    c.arc(-20, -20, 18, 0, 6.283); fill(c, (0.15, 0.12, 0.1)); c.arc(35, -5, 14, 0, 6.283); fill(c, (0.15, 0.12, 0.1))
    c.rectangle(70, -70, 45, 40); fill(c, (0.95, 0.93, 0.9))
    for dx in (-60, -30, 30, 55): c.rectangle(dx, 20, 12, 40); fill(c, (0.3, 0.25, 0.2))
    c.restore()

def village(c, w, h, t, cx=None):
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.rectangle(0, h * 0.72, w, h); fill(c, (0.5, 0.55, 0.32))
    for i in range(3):
        x = 40 + i * (w - 80) / 3
        c.rectangle(x, h * 0.48, w / 3 - 60, h * 0.25); fill(c, (0.93, 0.91, 0.85))
        c.move_to(x - 20, h * 0.48); c.line_to(x + (w / 3 - 60) / 2, h * 0.3); c.line_to(x + w / 3 - 40, h * 0.48); c.close_path(); fill(c, (0.75, 0.62, 0.3))
        c.rectangle(x + 40, h * 0.55, 50, 50); fill(c, (0.25, 0.35, 0.45))
    if cx is not None: cow(c, cx, h * 0.82, 0.9)

def paper_red(c, t, t0):
    D.sheet(c, 140, 600, 800, 780, rot=-0.02, seed=4, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ГАЗЕТА · 1930', 400, 90, 52, INK, 0.9, mono=True)
    c.rectangle(40, 130, 720, 6); fill(c, INK, 0.8)
    D.text(c, 'КОЛГОСПИ РОСТУТЬ!', 400, 220, 66, INK, 1.0)
    for k in range(6):
        c.rectangle(60 + (k % 2) * 370, 300 + (k // 2) * 130, 320, 14); fill(c, INK, 0.25)
        c.rectangle(60 + (k % 2) * 370, 330 + (k // 2) * 130, 260, 14); fill(c, INK, 0.25)
    c.restore()
    for k in range(3): D.redact(c, 200, 920 + k * 130, 680, 40, (t - t0 - k * 0.3) / 0.3, k)

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    paper_red(c, t, 0.6)
    D.counter(c, 4098, 540, 420, 105, t, -0.3, d=1.0, suffix=' БУНТІВ')
    D.slam(c, 'І ЖОДНОГО РЯДКА', 540, 1480, 70, t, 2.4, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'УКРАЇНА · УСРР', 350, 140, 60, INK, 0.9, mono=True)
    D.text(c, '1930', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_kol(c, t):
    lt = t - T['kol']; D.desk(c, t)
    D.sheet(c, 160, 600, 760, 760, rot=-0.02, seed=9, holes=False)
    D.text(c, 'НАКАЗ · 1930', 380, 110, 50, INK, 0.9, mono=True)
    D.typed(c, ['Усуспільнити:', '— землю', '— худобу', '— інвентар'], 70, 250, 62, lt, 0.1, cps=70, cursor=False)
    c.restore()
    D.stamp(c, 540, 1280, 'ПРИМУСОВО', t, T['kol'] + 1.6, 110)

def s_wom(c, t):
    lt = t - T['wom']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'СЕЛО · ВЕСНА 1930', lambda w, h: village(c, w, h, t, cx=w + 100 - 260 * lt))
    D.slam(c, 'ЖІНОЧІ БУНТИ', 540, 470, 100, t, T['wom'] + 0.4, col=AMB)

def s_vol(c, t):
    lt = t - T['vol']; D.desk(c, t)
    D.folder(c, 190, 640, 700, 860, t, title='ДОПОВІДЬ', num='№ 1930', org='ДПУ УСРР', rot=0.02 - 0.02 * eo(clamp(lt / 0.8)))
    D.stamp(c, 540, 470, '«ВОЛИНКИ»', t, T['vol'] + 1.0, 90)

def s_mar(c, t):
    lt = t - T['mar']; D.desk(c, t)
    D.counter(c, 2945, 540, 820, 200, t, T['mar'] + 0.3, d=1.4)
    D.slam(c, 'ЛИШЕ ЗА БЕРЕЗЕНЬ', 540, 470, 80, t, T['mar'] + 0.2, col=AMB)
    D.text(c, 'ВИСТУПІВ', 540, 1080, 80, WHITE, clamp((lt - 1.2) / 0.3), mono=True)

def s_pav(c, t):
    lt = t - T['pav']; D.desk(c, t)
    D.sheet(c, 140, 620, 800, 700, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'ДНІПРОПЕТРОВЩИНА', 400, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    c.set_source_rgba(0.1, 0.2, 0.45, 0.6); c.set_line_width(5)
    c.move_to(80, 200); c.curve_to(300, 160, 500, 260, 720, 220); c.line_to(700, 600); c.curve_to(500, 640, 300, 560, 100, 620); c.close_path(); c.stroke()
    al = clamp((lt - 0.6) / 0.3)
    c.arc(520, 380, 34 + 8 * math.sin(t * 6), 0, 6.283); fill(c, RED, al)
    D.text(c, 'ПАВЛОГРАД', 520, 470, 46, INK, al, mono=True)
    c.restore()
    D.slam(c, 'КВІТЕНЬ 1930 · ЗБРОЯ', 540, 470, 70, t, T['pav'] + 1.0)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'СЕЛО · 1930', lambda w, h: village(c, w, h, t))
    D.slam(c, 'ЧОМУ МОВЧАЛИ 60 РОКІВ?', 540, 440, 58, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_kol, s_wom, s_vol, s_mar, s_pav, s_q]
SCENES = [0, T['date'], T['kol'], T['wom'], T['vol'], T['mar'], T['pav'], T['q']]
HITS = [2.4, T['kol'] + 1.6, T['wom'] + 0.4, T['vol'] + 1.0, T['mar'] + 0.3, T['pav'] + 1.0, T['sbs'] + 0.2]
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
