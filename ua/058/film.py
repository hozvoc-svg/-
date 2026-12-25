"""Reel ua/058 — Slovo writers' house, Kharkiv: 40 of 63 flats emptied by 1938. Dossier style.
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
T = dict(city=t_of('Харків'), build=t_of('Для'), plan=t_of('Згори'), life=t_of('Світлі'), raid=t_of('А через'), car=t_of('Чорна'), empty=t_of('До тридцять'), q=t_of('Чому'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SKY = (0.12, 0.14, 0.22)
import random
OUT = list(range(63)); random.Random(3).shuffle(OUT); OUT = set(OUT[:40]); ORDER = sorted(OUT, key=lambda k: random.Random(k).random())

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


def house(c, w, h, t, dark=0.0, night=True):
    """фасад: 7 поверхів x 9 вікон = 63 квартири; dark 0..1 — частка згаслих із 40"""
    c.rectangle(0, 0, w, h); fill(c, SKY if night else (0.62, 0.7, 0.78))
    bx, by, bw, bh = w * 0.1, h * 0.18, w * 0.8, h * 0.82
    c.rectangle(bx, by, bw, bh); fill(c, (0.55, 0.5, 0.45))
    c.rectangle(bx - 10, by - 14, bw + 20, 18); fill(c, (0.4, 0.36, 0.32))
    n = int(round(40 * clamp(dark)))
    off = set(ORDER[:n])
    cw, chh = bw / 9, bh / 7.4
    for k in range(63):
        i, j = k % 9, k // 9
        x = bx + i * cw + cw * 0.22; y = by + 12 + j * chh + chh * 0.2
        lit = k not in off
        fl = 0.85 + 0.15 * math.sin(t * 3 + k)
        c.rectangle(x, y, cw * 0.56, chh * 0.6)
        fill(c, (1.0, 0.82, 0.4) if lit else (0.08, 0.08, 0.1), fl if lit else 1)

def car(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-160, -70, 320, 70); fill(c, (0.06, 0.06, 0.07))
    c.move_to(-100, -70); c.line_to(-60, -130); c.line_to(80, -130); c.line_to(120, -70); c.close_path(); fill(c, (0.06, 0.06, 0.07))
    for dx in (-90, 90):
        c.arc(dx, 0, 34, 0, 6.283); fill(c, (0.02, 0.02, 0.02)); c.arc(dx, 0, 14, 0, 6.283); fill(c, (0.4, 0.4, 0.4))
    c.arc(160, -40, 12, 0, 6.283); fill(c, (1, 0.9, 0.6))
    c.restore()

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'ХАРКІВ · 63 КВАРТИРИ', lambda w, h: house(c, w, h, t, dark=clamp((t - 1.0) / 2.6)))
    D.counter(c, 40, 540, 470, 140, t, 0.8, d=2.4, suffix=' / 63')
    D.slam(c, 'КВАРТИР СПОРОЖНІЛИ', 540, 570, 64, t, 3.3, bar=None, col=AMB)

def s_city(c, t):
    lt = t - T['city']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ХАРКІВ', 350, 140, 70, INK, 0.9, mono=True)
    D.text(c, '1930', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_build(c, t):
    lt = t - T['build']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'БУДИНОК «СЛОВО»', lambda w, h: house(c, w, h, t, night=False))
    D.slam(c, 'ДЛЯ ПИСЬМЕННИКІВ', 540, 470, 76, t, T['build'] + 0.2)

def s_plan(c, t):
    lt = t - T['plan']; D.desk(c, t)
    D.sheet(c, 140, 600, 800, 800, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'ПЛАН · ВИГЛЯД ЗГОРИ', 400, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    k = clamp(lt / 1.6)
    c.set_source_rgba(0.1, 0.2, 0.45, 0.9); c.set_line_width(70)
    c.arc(400, 430, 220, 0.75, 0.75 + (2 * math.pi - 1.5) * max(k, 0.01)); c.stroke()
    c.restore()
    D.slam(c, 'ЛІТЕРА «С»', 540, 470, 90, t, T['plan'] + 1.2, col=AMB)

def s_life(c, t):
    lt = t - T['life']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 760, rot=0.02, seed=5, holes=False)
    D.text(c, 'ОРДЕР НА КВАРТИРУ', 350, 110, 52, INK, 0.9)
    D.typed(c, ['+ 4 кімнати', '+ телефон', '+ ванна', '+ балкон'], 70, 260, 60, lt, 0.3, cps=18, cursor=False)
    c.restore()
    D.stamp(c, 560, 1300, 'ВИДАНО', t, T['life'] + 1.6, 110)

def s_raid(c, t):
    lt = t - T['raid']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, '1933 · НІЧ', lambda w, h: house(c, w, h, t, dark=0.15 * clamp(lt / 1.5)))
    D.slam(c, 'НІЧНІ РЕЙДИ', 540, 470, 100, t, T['raid'] + 0.3)

def s_car(c, t):
    lt = t - T['car']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ВХІД · 2-ГА НОЧІ', lambda w, h: (house(c, w, h, t, dark=0.15 + 0.35 * clamp(lt / 2.5)), car(c, -200 + 240 * eo(clamp(lt / 1.2)) * 2.2, h - 30, 1.0)))
    D.slam(c, 'ЗНОВУ І ЗНОВУ', 540, 470, 90, t, T['car'] + 0.8, col=AMB)

def s_empty(c, t):
    lt = t - T['empty']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 700, 880, 760, '1938', lambda w, h: house(c, w, h, t, dark=0.5 + 0.5 * clamp(lt / 2.0)))
    D.counter(c, 40, 540, 470, 140, t, T['empty'] + 0.2, d=1.8, suffix=' / 63')
    D.stamp(c, 560, 1550, 'СПОРОЖНІЛИ', t, T['empty'] + 2.0, 100)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, '«СЛОВО» · 1938', lambda w, h: house(c, w, h, t, dark=1.0))
    D.slam(c, 'ЧОМУ ПІД ОДНИМ ДАХОМ?', 540, 440, 58, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_city, s_build, s_plan, s_life, s_raid, s_car, s_empty, s_q]
SCENES = [0, T['city'], T['build'], T['plan'], T['life'], T['raid'], T['car'], T['empty'], T['q']]
HITS = [3.3, T['build'] + 0.2, T['plan'] + 1.2, T['life'] + 1.6, T['raid'] + 0.3, T['car'] + 0.8, T['empty'] + 2.0, T['sbs'] + 0.2]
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
