"""Reel ua/030 — Zhovti Vody, «Mailbox 28»: secret uranium town off the maps (1951–1957), plant still works.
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
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(inst=t_of('Замість'), y50=t_of('Тисяча'), dev=t_of('Але прилади'), ur=t_of('Уран. Уже') , nxt=t_of('Уже наступного'), cls=t_of('Місто закривають'),
         let=t_of('Листи'), prog=t_of('Уранову'), quiet=t_of('А про те'), y57=t_of('У тисяча'), name=t_of('Жовті Води'), now=t_of('А тепер'),
         works=t_of('Комбінат'), npp=t_of('Тільки тепер'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); PAPER = hx('E8DFC4'); YEL = hx('E8C020')

def mapsheet(c, t, lt, erase=0.0):
    c.set_source_rgb(*PAPER); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    c.set_line_width(14); c.set_source_rgb(*hx('6A9AC8')); c.move_to(-20, 700)
    c.curve_to(300, 800, 500, 600, 1100, 760); c.stroke()
    c.set_line_width(8); c.set_source_rgb(*hx('B05A3A'))
    for (a, b) in (((100, 1500), (540, 1100)), ((540, 1100), (980, 1450)), ((540, 1100), (540, 600))): c.move_to(*a); c.line_to(*b)
    c.stroke()
    for (x, y, n) in ((100, 1500, 'П\'ЯТИХАТКИ'), (980, 1450, 'КРИВИЙ РІГ'), (540, 600, 'ДНІПРО')):
        circle(c, x, y, 18, INKC); text_c(c, n, x + (120 if x < 500 else -120 if x > 900 else 0), y - 50, 34, INKC)
    k = clamp(erase)
    c.set_line_width(6); c.set_source_rgba(*RED, k); c.set_dash([20, 14]); c.new_sub_path(); c.arc(540, 1100, 120, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    if k > 0: text_c(c, '?', 540, 1110, 130 * k + 1, RED)

def envelope(c, t, lt):
    c.set_source_rgb(*hx('2A2420')); c.paint()
    c.save(); c.translate(W / 2, 1000); c.rotate(-0.04)
    rrect(c, -420, -280, 840, 560, 10); fill(c, PAPER)
    c.set_line_width(4); c.set_source_rgb(*hx('8A7A5A')); c.move_to(-420, -280); c.line_to(0, 40); c.line_to(420, -280); c.stroke()
    c.rectangle(240, -240, 130, 160); fill(c, hx('C8302C'), 0.85); star(c, 305, -160, 40, YEL)
    c.restore()
    if lt > 0.8: F.stamp(c, W / 2, 1150, pop(t, t - lt + 0.8, 0.25), 'П/С № 28', RED, 96, -0.08)

def geiger(c, x, y, s, t, k):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -220, -170, 440, 340, 30); fill(c, hx('3A4A3A')); rrect(c, -180, -140, 360, 190, 16); fill(c, hx('F0E8D0'))
    for i in range(9):
        a = math.pi + i / 8 * math.pi; c.set_line_width(4); c.set_source_rgb(*(RED if i > 5 else INKC))
        c.move_to(150 * math.cos(a), 30 + 150 * math.sin(a)); c.line_to(130 * math.cos(a), 30 + 130 * math.sin(a)); c.stroke()
    a = math.pi + (0.1 + 0.8 * k + 0.04 * math.sin(t * 20) * k) * math.pi
    c.set_line_width(8); c.set_source_rgb(*RED); c.move_to(0, 30); c.line_to(120 * math.cos(a), 30 + 120 * math.sin(a)); c.stroke()
    circle(c, 0, 30, 14, INKC)
    c.set_line_width(14); c.set_source_rgb(*hx('1A1A1A')); c.move_to(220, 60); c.curve_to(380, 120, 380, 300, 260, 380); c.stroke()
    rrect(c, 200, 360, 180, 70, 30); fill(c, hx('5A5A5A'))
    c.restore()

def steppe(c, t, day=True):
    sky(c, hx('8AB0D0'), hx('F0D8A8')) if day else sky(c, hx('1A2030'), hx('5A5048'))
    c.rectangle(0, 1250, W, H); fill(c, hx('A89A5A'))

def headframe(c, x, y, s, t, lit=False):
    c.save(); c.translate(x, y); S(c, s); col = hx('2A2A30')
    c.set_line_width(14); c.set_source_rgb(*col)
    c.move_to(-120, 0); c.line_to(-40, -560); c.line_to(40, -560); c.line_to(120, 0)
    c.move_to(-40, -560); c.line_to(-260, 0)
    for k in range(5): yy = -100 - k * 100; c.move_to(-120 + k * 16, yy); c.line_to(120 - k * 16, yy)
    c.stroke()
    for sx in (-1, 1): circle(c, 26 * sx, -580, 46, col); circle(c, 26 * sx, -580, 26, hx('6A6A70'))
    rrect(c, -200, -140, 220, 140, 6); fill(c, hx('4A4440'))
    if lit: circle(c, 0, -620, 14, RED, 0.6 + 0.4 * math.sin(t * 4))
    c.restore()

def factory(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-260, -220, 520, 220); fill(c, hx('5A5450'))
    for k in range(3): c.move_to(-260 + k * 173, -220); c.line_to(-260 + k * 173 + 86, -300); c.line_to(-260 + (k + 1) * 173, -220); fill(c, hx('4A4440'))
    c.rectangle(170, -560, 50, 340); fill(c, hx('6A625A'))
    c.restore()
    F.smoke(c, x + 195 * s, y - 560 * s, t, n=6, spread=0.8, a=0.4)

def fence(c, y, k):
    for i in range(int(14 * k)):
        x = 40 + i * 76; c.rectangle(x, y - 160, 10, 160); fill(c, hx('3A3A3A'))
    if k > 0:
        c.set_line_width(4); c.set_source_rgb(*hx('3A3A3A'))
        for j in range(4): c.move_to(40, y - 30 - j * 40); c.line_to(40 + 1000 * k, y - 30 - j * 40)
        c.stroke()

def barrel(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -60, -160, 120, 160, 12); fill(c, YEL)
    for yy in (-120, -40): c.rectangle(-60, yy, 120, 8); fill(c, hx('A88A10'))
    F.trefoil(c, 0, -80, 34)
    c.restore()

def wagon(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-300, -40, 600, 40); fill(c, hx('3A3A3A'))
    for wx in (-220, -120, 120, 220): circle(c, wx, 10, 34, hx('1A1A1A'))
    c.restore()
    for k in range(4): barrel(c, x + (-210 + k * 140) * s, y - 40 * s, s * 0.9)

def npp(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    for (cx, w) in ((-180, 1.0), (180, 0.9)):
        c.move_to(cx - 170 * w, 0); c.curve_to(cx - 90 * w, -200, cx - 110 * w, -380, cx - 120 * w, -480)
        c.line_to(cx + 120 * w, -480); c.curve_to(cx + 110 * w, -380, cx + 90 * w, -200, cx + 170 * w, 0); c.close_path(); fill(c, hx('C8C8C0'))
    c.restore()
    F.smoke(c, x - 180 * s, y - 500 * s, t, n=6, spread=1.0, a=0.35); F.smoke(c, x + 180 * s, y - 480 * s, t + 2, n=6, spread=1.0, a=0.35)

def scene0(c, t):                 # map without a town
    mapsheet(c, t, t, clamp((t - 0.8) / 1.0))
    topshade(c, 500, 0.35)
    F.label(c, W / 2, 300, 'МІСТО, ЯКОГО НЕ БУЛО', pop(t, 0.2), 62)
    if t > 1.5: F.label(c, W / 2, 420, 'НА ЖОДНІЙ КАРТІ', pop(t, 1.5), 58, WHITE, RED)

def scene1(c, t):                 # mailbox number
    lt = t - SCENES[1]; envelope(c, t, lt)
    F.label(c, W / 2, 300, 'ЗАМІСТЬ НАЗВИ — НОМЕР', pop(t, T['inst'] + 0.2), 58)

def scene2(c, t):                 # 1950 geologists, then the device
    lt = t - SCENES[2]; steppe(c, t)
    F.derrick(c, 760, 1260, 380)
    k = clamp((t - T['dev'] - 0.4) / 1.5)
    geiger(c, 400, 1150, 0.9, t, k)
    F.label(c, W / 2, 300, '1950', pop(t, T['y50'] + 0.2), 72, ORANGE)
    F.label(c, W / 2, 420, 'ШУКАЛИ ЗАЛІЗНУ РУДУ', pop(t, T['y50'] + 1.6), 54)
    if t > T['ur']: F.label(c, W / 2, 560, 'А ЗНАЙШЛИ УРАН', pop(t, T['ur']), 66, WHITE, RED)

def scene3(c, t):                 # mine + factory + closed
    lt = t - SCENES[3]; steppe(c, t, day=False)
    headframe(c, 300, 1260, 1.0, t); factory(c, 760, 1260, 1.0, t)
    fence(c, 1400, clamp((t - T['cls']) / 1.2))
    F.label(c, W / 2, 300, 'ШАХТА І ЗАВОД', pop(t, T['nxt'] + 0.6), 60)
    if t > T['cls']: F.label(c, W / 2, 420, 'МІСТО ЗАКРИТО', pop(t, T['cls'] + 0.2), 62, WHITE, RED)
    if t > T['let']: F.label(c, W / 2, 540, 'ПОШТА — ЛИШЕ НА П/С № 28', pop(t, T['let'] + 0.3), 48, ORANGE)

def scene4(c, t):                 # uranium leaves for the atomic programme
    lt = t - SCENES[4]; steppe(c, t, day=False)
    c.set_line_width(10); c.set_source_rgb(*hx('3A3A3A')); c.move_to(0, 1330); c.line_to(W, 1330); c.stroke()
    wagon(c, 300 + 500 * eio(clamp(lt / 4)), 1300, 1.0, t)
    F.label(c, W / 2, 300, 'УРАНОВА СИРОВИНА', pop(t, T['prog'] + 0.3), 58)
    F.label(c, W / 2, 420, 'ДЛЯ АТОМНОЇ ПРОГРАМИ СРСР', pop(t, T['prog'] + 1.6), 50, WHITE, RED)

def scene5(c, t):                 # silence
    lt = t - SCENES[5]; c.set_source_rgb(*hx('2A2420')); c.paint()
    c.save(); c.translate(W / 2, 1000); c.rotate(0.03); rrect(c, -380, -480, 760, 960, 8); fill(c, PAPER)
    text_c(c, 'ПІДПИСКА', 0, -380, 56, INKC); text_c(c, 'ПРО НЕРОЗГОЛОШЕННЯ', 0, -310, 44, INKC)
    for k in range(9): c.rectangle(-300, -220 + k * 60, 600 - (k % 3) * 120, 14); fill(c, hx('5A5A5A'), 0.5)
    c.restore()
    if lt > 1.0: F.stamp(c, W / 2, 1250, pop(t, t - lt + 1.0, 0.25), 'ТАЄМНО', RED, 100, -0.1)
    F.label(c, W / 2, 300, 'ПРО ЦЕ НЕ ГОВОРИЛИ', pop(t, T['quiet'] + 0.3), 58)

def scene6(c, t):                 # 1957 new name sign
    lt = t - SCENES[6]; steppe(c, t)
    c.rectangle(530, 1000, 20, 300); fill(c, hx('3A3A3A'))
    k = clamp((t - T['name']) / 0.5)
    rrect(c, 200, 840, 680, 200, 10); fill(c, WHITE); c.set_line_width(8); c.set_source_rgb(*INKC); rrect(c, 200, 840, 680, 200, 10); c.stroke()
    if k > 0: text_c(c, 'ЖОВТІ ВОДИ', W / 2, 945, 84 * k + 1, INKC)
    else: text_c(c, 'ЖОВТА РІЧКА', W / 2, 945, 76, INKC)
    F.label(c, W / 2, 300, '1957', pop(t, T['y57'] + 0.4), 72, ORANGE)
    F.label(c, W / 2, 420, 'НОВА НАЗВА', pop(t, T['name'] + 0.3), 58, WHITE, RED)

def scene7(c, t):                 # works today → Ukrainian NPPs
    lt = t - SCENES[7]; steppe(c, t)
    if t < T['npp']:
        headframe(c, 540, 1300, 1.3, t, lit=True)
        F.label(c, W / 2, 300, 'А НАЙЦІКАВІШЕ…', pop(t, T['now'] + 0.2), 58)
        if t > T['works']: F.label(c, W / 2, 420, 'КОМБІНАТ ПРАЦЮЄ ДОСІ', pop(t, T['works'] + 0.3), 56, WHITE, RED)
    else:
        npp(c, 540, 1300, 1.1, t)
        c.rectangle(860, 900, 8, 300); fill(c, hx('3A3A3A')); c.rectangle(868, 900, 150, 50); fill(c, hx('2A5AC8')); c.rectangle(868, 950, 150, 50); fill(c, YEL)
        F.label(c, W / 2, 300, 'УРАН — ДЛЯ', pop(t, T['npp'] + 0.3), 58)
        F.label(c, W / 2, 420, 'УКРАЇНСЬКИХ АЕС', pop(t, T['npp'] + 1.0), 62, WHITE, RED)

def scene8(c, t):                 # question + subscribe
    mapsheet(c, t, 0, 1.0); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'П/С № 28', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'СКІЛЬКИ ЇХ БУЛО?', W / 2, 640, 84 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['inst'], T['y50'], T['nxt'], T['prog'], T['quiet'], T['y57'], T['now'], T['ask'], DUR + 1]
HITS = [1.5, T['inst'] + 1.2, T['ur'], T['cls'] + 0.2, T['name'], T['works'] + 0.3]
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
