"""Reel ua/029 — Red Forest, Chornobyl 1986: pines turned red, forest bulldozed and buried, 2022 trenches.
Classic vector style. No people harmed. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
M = _load('film020', os.path.join(HERE, '..', '020', 'film.py'))
Z = _load('film025', os.path.join(HERE, '..', '025', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(apr=t_of('Квітень'), wind=t_of('Після вибуху'), pine=t_of('Сосни не'), hv=t_of('Їхня хвоя'), name=t_of('Так з'),
         ten=t_of('Близько десяти'), nl=t_of('Його не можна'), nb=t_of('І не можна'), cut=t_of('Тому ліс'), sand=t_of('Дерева засипали'),
         yrs=t_of('Минули'), now=t_of('Тут знов'), under=t_of('Але під'), dirty=t_of('І це досі'), y22=t_of('А в дві'),
         ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); GREEN_P = hx('2E5A2A'); RUST = hx('B8501E'); SOIL = hx('5A4632'); SAND = hx('C8B078')

def mix(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))

def pine(c, x, y, s, col, trunk=hx('4A3020'), a=1.0, lean=0.0):
    c.save(); c.translate(x, y); S(c, s); c.rotate(lean)
    c.rectangle(-10, -60, 20, 60); fill(c, trunk, a)
    for i in range(4):
        w = 90 - i * 18; yy = -60 - i * 55
        c.move_to(-w, yy); c.line_to(0, yy - 110); c.line_to(w, yy); c.close_path(); fill(c, mix(col, (0, 0, 0), i * 0.06), a)
    c.restore()

def forest(c, t, y, k_red, n=14, seed=5, scale=1.0):
    rnd = np.random.RandomState(seed)
    items = sorted([(rnd.rand() * W, y + rnd.rand() * 160, 0.8 + rnd.rand() * 0.6) for _ in range(n)], key=lambda q: q[1])
    for (x, yy, s) in items: pine(c, x, yy, s * scale, mix(GREEN_P, RUST, clamp(k_red * (0.8 + 0.4 * (x / W)))))

def plant(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-300, -220, 600, 220); fill(c, hx('6A6A68')); c.rectangle(-180, -320, 260, 100); fill(c, hx('5A5A58'))
    c.rectangle(60, -560, 60, 340); fill(c, hx('D8D8D0'))
    for k in range(4): c.rectangle(60, -540 + k * 80, 60, 30); fill(c, RED)
    c.rectangle(-80, -340, 120, 40); fill(c, hx('3A3A38'))
    c.restore()

def cloud(c, t, x, y, k, a=0.6):
    for i in range(9):
        circle(c, x + i * 70 * (0.5 + k), y + math.sin(i * 1.3 + t) * 30, 70 + 30 * math.sin(i), hx('8A8A70'), a)

def fire_x(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    F.flame(c, 0, 0, 200, 120, t, a=0.9)
    c.set_line_width(26); c.set_source_rgb(*RED); c.move_to(-140, -220); c.line_to(140, 40); c.move_to(140, -220); c.line_to(-140, 40); c.stroke()
    c.restore()

def ground_cut(c, y):
    c.rectangle(0, y, W, H - y); fill(c, SOIL)
    for j in range(5): c.rectangle(0, y + 70 + j * 110, W, 3); fill(c, hx('3E3022'), 0.6)

def buried(c, y, a=1.0):
    rnd = np.random.RandomState(9)
    for i in range(10):
        x = 80 + i * 95; yy = y + 120 + rnd.rand() * 200
        c.save(); c.translate(x, yy); c.rotate(-0.3 + rnd.rand() * 0.6); pine(c, 0, 0, 0.55, RUST, a=a, lean=1.57); c.restore()

def elk(c, x, y, s, col=hx('2A2018')):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -110, -170, 220, 90, 40); fill(c, col)
    for lx in (-80, -50, 60, 90): c.rectangle(lx, -90, 16, 90); fill(c, col)
    c.move_to(100, -160); c.line_to(170, -230); c.line_to(200, -200); c.line_to(130, -130); c.close_path(); fill(c, col)
    c.set_line_width(8); c.set_source_rgb(*col)
    for sx in (-1, 1): c.move_to(170, -230); c.line_to(170 + 50 * sx, -290); c.move_to(170 + 25 * sx, -260); c.line_to(170 + 50 * sx, -250)
    c.stroke(); c.restore()

def scene0(c, t):                 # forest changes colour
    lt = t - SCENES[0]; sky(c, hx('8AB0D0'), hx('E8E0C0'))
    c.rectangle(0, 1250, W, H); fill(c, hx('5A6A3A')); forest(c, t, 1150, clamp((t - 1.2) / 2.2), 18)
    topshade(c)
    F.label(c, W / 2, 300, 'ЛІС БІЛЯ ЧАЕС', pop(t, 0.3), 66)
    if t > 1.6: F.label(c, W / 2, 420, 'ЗА КІЛЬКА ДНІВ ЗМІНИВ КОЛІР', pop(t, 1.6), 52, WHITE, RED)

def scene1(c, t):                 # explosion, wind carries dust
    lt = t - SCENES[1]; sky(c, hx('5A6070'), hx('C8B890'))
    c.rectangle(0, 1250, W, H); fill(c, hx('5A6A3A'))
    plant(c, 260, 1260, 0.8); forest(c, t, 1180, 0.0, 9, seed=3, scale=0.8)
    k = clamp((t - T['wind'] - 0.5) / 4.0); cloud(c, t, 240 + 420 * k, 760, k, 0.55)
    topshade(c, 600, 0.45)
    F.label(c, W / 2, 300, 'КВІТЕНЬ 1986', pop(t, T['apr'] + 0.1), 64, ORANGE)
    if t > T['wind']: F.label(c, W / 2, 420, 'ВІТЕР ПОНІС ПИЛ', pop(t, T['wind'] + 1.2), 58, WHITE, RED)

def scene2(c, t):                 # needles turned red → name
    lt = t - SCENES[2]; sky(c, hx('7A6A5A'), hx('D8B890'))
    c.rectangle(0, 1400, W, H); fill(c, hx('6A5A3A'))
    k = clamp((t - T['hv'] - 0.3) / 2.0)
    for (x, s) in ((200, 2.2), (560, 2.8), (900, 2.1)): pine(c, x, 1500, s, mix(GREEN_P, RUST, k))
    topshade(c)
    F.label(c, W / 2, 300, 'ХВОЯ ПОРУДІЛА', pop(t, T['hv'] + 0.6), 62)
    if t > T['name']: F.label(c, W / 2, 420, '«РУДИЙ ЛІС»', pop(t, T['name'] + 1.2), 70, WHITE, RED)

def scene3(c, t):                 # 10 km², can't leave, can't burn
    lt = t - SCENES[3]; c.set_source_rgb(*hx('D8D0B0')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    rrect(c, 290, 640, 500, 500, 20); fill(c, RUST, 0.85); text_c(c, '≈ 10 КМ²', W / 2, 890, 90, WHITE)
    plant(c, 160, 1420, 0.35)
    if t > T['nb']: fire_x(c, W / 2 + 120, 1420, 0.9 * pop(t, T['nb'] + 0.8, 0.4) + 0.001, t)
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'НЕ ЗАЛИШИТИ', pop(t, T['nl'] + 0.4), 60)
    if t > T['nb']: F.label(c, W / 2, 420, 'І НЕ СПАЛИТИ', pop(t, T['nb'] + 0.6), 60, WHITE, RED)

def scene4(c, t):                 # bulldozed and buried
    lt = t - SCENES[4]; sky(c, hx('6A6458'), hx('B8A880'))
    ground_cut(c, 1350)
    c.rectangle(500, 1350, 520, 260); fill(c, hx('2A2018'))
    buried(c, 1250, 1.0)
    sk = clamp((t - T['sand'] - 0.4) / 2.5)
    if sk > 0: c.rectangle(500, 1610 - 260 * sk, 520, 260 * sk); fill(c, SAND)
    bx = -300 + 650 * eio(clamp((t - T['cut'] - 0.5) / 3.0))
    Z.bulldozer(c, bx, 1350, 1.2, t)
    topshade(c)
    F.label(c, W / 2, 300, 'ЛІС ЗРУБАЛИ', pop(t, T['cut'] + 0.3), 62)
    F.label(c, W / 2, 420, 'І ПОХОВАЛИ', pop(t, T['cut'] + 1.6), 62, WHITE, RED)
    if sk > 0: F.label(c, W / 2, 540, 'ПІД ПІСКОМ', pop(t, T['sand'] + 0.6), 56, ORANGE)

def scene5(c, t):                 # young forest above, buried forest below
    lt = t - SCENES[5]; sky(c, hx('8AB0D0'), hx('E8E0C0'))
    xr = clamp((t - T['under'] - 0.2) / 1.0)
    c.rectangle(0, 1150, W, H); fill(c, hx('5A7A3A'))
    forest(c, t, 1050, 0.0, 12, seed=8, scale=0.8)
    elk(c, 300 + 40 * math.sin(t * 0.4), 1230, 1.1)
    if xr > 0: ground_cut(c, 1260); buried(c, 1240, xr)
    topshade(c)
    F.label(c, W / 2, 300, 'МИНУЛИ ДЕСЯТИЛІТТЯ', pop(t, T['yrs'] + 0.3), 58)
    if t > T['under']: F.label(c, W / 2, 420, 'А ПІД ЗЕМЛЕЮ…', pop(t, T['under'] + 0.4), 60, WHITE, RED)
    if t > T['dirty']:
        F.trefoil(c, W / 2, 640, 80 * min(1, pop(t, T['dirty'] + 0.3, 0.35)) + 0.1)
        F.label(c, W / 2, 790, 'ОДНЕ З НАЙБРУДНІШИХ МІСЦЬ', pop(t, T['dirty'] + 1.0), 50, ORANGE)

def scene6(c, t):                 # 2022 trenches
    lt = t - SCENES[6]; sky(c, hx('5A6070'), hx('A8A890'))
    c.rectangle(0, 1150, W, H); fill(c, hx('5A6A3A')); forest(c, t, 1050, 0.0, 10, seed=12, scale=0.75)
    k = clamp((t - T['y22'] - 0.6) / 3.0)
    pts = [(60 + i * 120, 1330 + (60 if i % 2 else -20)) for i in range(9)]
    n = k * 8
    for i in range(int(n) + 1):
        if i >= 8: break
        f = min(1, n - i); (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        xe, ye = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        c.set_line_width(70); c.set_source_rgb(*hx('8A7048')); c.move_to(x0, y0 - 30); c.line_to(xe, ye - 30); c.stroke()
        c.set_line_width(44); c.set_source_rgb(*hx('2A1E12')); c.move_to(x0, y0); c.line_to(xe, ye); c.stroke()
    if k > 0.3:
        c.save(); c.translate(W / 2, 1100); S(c, min(1, (k - 0.3) * 3)); F.trefoil(c, 0, 0, 70); c.restore()
    topshade(c)
    F.label(c, W / 2, 300, '2022', pop(t, T['y22'] + 0.4), 70, ORANGE)
    F.label(c, W / 2, 420, 'ОКОПИ В РУДОМУ ЛІСІ', pop(t, T['y22'] + 2.4), 56, WHITE, RED)

def scene7(c, t):                 # question + subscribe
    sky(c, hx('7A6A5A'), hx('D8B890')); c.rectangle(0, 1250, W, H); fill(c, hx('5A6A3A')); forest(c, t, 1150, 1.0, 16)
    c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    F.label(c, W / 2, 500, 'РУДИЙ ЛІС', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ВОНИ ЗНАЛИ?', W / 2, 640, 92 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['apr'], T['pine'], T['ten'], T['cut'], T['yrs'], T['y22'], T['ask'], DUR + 1]
HITS = [1.6, T['wind'] + 1.2, T['name'] + 1.2, T['nb'] + 0.6, T['cut'] + 1.6, T['under'] + 0.4]
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5); shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * 3, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * 3)
    c.scale(z, z); c.translate(-W / 2, -H / 2); SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32) * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1; img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.45 * (1 - lt / 0.16) if (idx > 0 and lt < 0.16) else 0.0
    if fl > 0: img = img * (1 - fl) + 255 * fl
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); captions(pil, t)
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 10, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        N = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
