"""Reel ua/059 — Vinnytsia 1937-38: NKVD burials under a city park (9 439 found in 1943). Dossier style.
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
T = dict(city=t_of('Вінниця'), truck=t_of('Уночі'), fence=t_of('Сад обносять'), park=t_of('А за'), music=t_of('Грає'), dance=t_of('Люди'), graves=t_of("Дев'яносто п"), q=t_of('Чому'), sbs=t_of('Підпишись'))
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

def scene(c, w, h, t, night=True, fence=0.0, park=0.0, spin=0.0, garden=1.0):
    c.rectangle(0, 0, w, h); fill(c, SKY if night else (0.62, 0.72, 0.8))
    if night: c.arc(w * 0.85, h * 0.15, 30, 0, 6.283); fill(c, (0.9, 0.9, 0.8))
    c.rectangle(0, h * 0.72, w, h); fill(c, (0.18, 0.22, 0.14) if night else (0.38, 0.5, 0.3))
    for i in range(6):
        tree(c, 60 + i * (w - 120) / 5, h * 0.74 - (i % 2) * 20, 0.9 if garden else 0.7)
    if fence > 0:
        k = clamp(fence)
        for i in range(int(30 * k)):
            c.rectangle(i * w / 29 - 6, h * 0.48, 12, h * 0.3); fill(c, (0.35, 0.28, 0.2))
        c.rectangle(0, h * 0.52, w * k, 10); fill(c, (0.3, 0.24, 0.17))
    if park > 0:
        a = clamp(park)
        c.rectangle(w * 0.08, h * 0.78, w * 0.5, h * 0.12); fill(c, (0.6, 0.45, 0.3), a)
        D.text(c, 'ТАНЦМАЙДАНЧИК', w * 0.33, h * 0.86, 26, (0.15, 0.1, 0.05), a, mono=True)
        cx, cy = w * 0.78, h * 0.62
        c.move_to(cx - 90, cy); c.line_to(cx, cy - 80); c.line_to(cx + 90, cy); c.close_path(); fill(c, RED, a)
        c.rectangle(cx - 5, cy, 10, 120); fill(c, (0.8, 0.8, 0.8), a)
        for j in range(6):
            ang = spin + j * 1.047
            c.arc(cx + 85 * math.cos(ang), cy + 70 + 18 * math.sin(ang), 14, 0, 6.283); fill(c, AMB, a)
        for i in range(14):
            x = 20 + i * (w - 40) / 13; y = h * 0.3 + 30 * math.sin(i / 13 * math.pi)
            on = 0.6 + 0.4 * math.sin(t * 6 + i)
            c.arc(x, y, 9, 0, 6.283); fill(c, (1, 0.85, 0.4), a * on)

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'МІСЬКИЙ ПАРК', lambda w, h: scene(c, w, h, t, night=False, park=1, spin=t * 1.5))
    D.counter(c, 9439, 540, 470, 130, t, 0.3, d=2.6)
    D.slam(c, 'ПІД ТАНЦМАЙДАНЧИКОМ', 540, 570, 62, t, 3.0, bar=None, col=AMB)

def s_city(c, t):
    lt = t - T['city']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ВІННИЦЯ', 350, 140, 70, INK, 0.9, mono=True)
    D.text(c, '1937', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_truck(c, t):
    lt = t - T['truck']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ФРУКТОВИЙ САД · НІЧ', lambda w, h: (scene(c, w, h, t), car(c, -200 + 600 * eo(clamp(lt / 2.0)), h * 0.8, 0.9)))
    D.slam(c, 'НІЧНІ ВАНТАЖІВКИ', 540, 470, 80, t, T['truck'] + 0.6)

def s_fence(c, t):
    lt = t - T['fence']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ВХІД ЗАБОРОНЕНО', lambda w, h: scene(c, w, h, t, fence=lt / 1.5))
    D.stamp(c, 560, 1500, 'НКВС', t, T['fence'] + 1.2, 130)

def s_park(c, t):
    lt = t - T['park']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ПАРК КУЛЬТУРИ І ВІДПОЧИНКУ', lambda w, h: scene(c, w, h, t, night=False, park=lt / 1.0, spin=t * 1.5))
    D.slam(c, 'ВІДКРИТТЯ ПАРКУ', 540, 470, 80, t, T['park'] + 0.8, col=AMB)

def s_music(c, t):
    D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'НЕДІЛЯ · ВЕЧІР', lambda w, h: scene(c, w, h, t, night=True, park=1, spin=t * 2.5))
    D.slam(c, 'ГРАЄ МУЗИКА', 540, 470, 90, t, T['music'] + 0.3)

def s_dance(c, t):
    lt = t - T['dance']; D.desk(c, t)
    D.sheet(c, 190, 600, 700, 760, rot=0.02, seed=5, holes=False)
    D.text(c, 'АФІША', 350, 110, 60, INK, 0.9)
    D.typed(c, ['ТАНЦІ щосуботи', 'ОРКЕСТР', 'вхід вільний'], 70, 280, 58, lt, 0.2, cps=18, cursor=False)
    c.restore()
    D.slam(c, 'І НІХТО НЕ ЗНАЄ', 540, 470, 80, t, T['dance'] + 1.0, col=AMB)

def s_graves(c, t):
    lt = t - T['graves']; D.desk(c, t)
    D.sheet(c, 140, 600, 800, 800, rot=-0.02, seed=7, col=(0.86, 0.9, 0.95), holes=False)
    D.text(c, 'СХЕМА ПАРКУ · 1943', 400, 90, 46, (0.1, 0.2, 0.45), 0.9, mono=True)
    for k in range(95):
        a = clamp((lt - k * 0.02) / 0.1)
        x = 90 + (k % 12) * 52 + (k // 12 % 2) * 20; y = 180 + (k // 12) * 62
        c.rectangle(x, y, 30, 40); fill(c, RED, a * 0.85)
    c.restore()
    D.counter(c, 95, 540, 470, 140, t, T['graves'] + 0.1, d=1.8, suffix=' МОГИЛ')

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'ВІННИЦЯ · ПАРК', lambda w, h: scene(c, w, h, t, night=True, park=1, spin=t))
    D.slam(c, 'ЧОМУ МІСТО МОВЧАЛО?', 540, 440, 66, t, T['q'] + 0.2, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_city, s_truck, s_fence, s_park, s_music, s_dance, s_graves, s_q]
SCENES = [0, T['city'], T['truck'], T['fence'], T['park'], T['music'], T['dance'], T['graves'], T['q']]
HITS = [3.0, T['truck'] + 0.6, T['fence'] + 1.2, T['park'] + 0.8, T['music'] + 0.3, T['dance'] + 1.0, T['graves'] + 0.1, T['sbs'] + 0.2]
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
