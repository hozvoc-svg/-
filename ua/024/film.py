"""Reel ua/024 — closed city Dnipropetrovsk: Pivdenmash / Yangel design bureau ballistic missiles behind a "tractor" factory.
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
T = dict(big=t_of('Велике'), may=t_of('І майже'), dnp=t_of('Дніпропетровськ'), off=t_of('Офіційно'), tr=t_of('Тут робили трактори'),
         but=t_of('Але за'), bal=t_of('Тут будували'), kb=t_of('Конструкторське'), sat=t_of('Одну з'), space=t_of('А з шістдесятих'),
         close=t_of('Тому місто'), few=t_of('А що насправді'), joke=t_of('Кажуть'), fly=t_of('Просто вони'),
         ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
BLUE = hx('1E4E8C')

def skyline(c, t, y, col=hx('0E1218'), lights=True, seed=2):
    rnd = np.random.RandomState(seed); x = -20
    while x < W + 40:
        w = 60 + rnd.rand() * 90; h = 120 + rnd.rand() * 300
        c.rectangle(x, y - h, w, h); fill(c, col)
        if lights:
            for yy in range(int(y - h + 20), int(y - 20), 34):
                for xx in range(int(x + 10), int(x + w - 14), 24):
                    if rnd.rand() < 0.45: c.rectangle(xx, yy, 10, 14); fill(c, (1, 0.82, 0.45), 0.4 + 0.4 * abs(math.sin(t * 0.7 + xx * yy)))
        x += w + 6
    c.rectangle(0, y, W, H - y); fill(c, col)

def river(c, t, y):
    c.rectangle(0, y, W, 160); fill(c, hx('0E2238'))
    for k in range(18):
        xx = (k * 90 + t * 30) % (W + 100) - 50; c.rectangle(xx, y + 30 + (k % 4) * 30, 50, 4); fill(c, (1, 0.8, 0.45), 0.35)

def barrier(c, x, y, s, t, closed=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-360, -160, 60, 160); fill(c, hx('3A3A3A')); rrect(c, -380, -260, 100, 100, 10); fill(c, hx('5A5A5A'))
    circle(c, -330, -210, 22, (1, 0.15, 0.1), 0.5 + 0.5 * (math.sin(t * 6) > 0))
    c.save(); c.translate(-330, -120); c.rotate(-1.2 * (1 - closed))
    for k in range(8): c.rectangle(k * 90, -14, 90, 28); fill(c, RED if k % 2 == 0 else WHITE)
    c.restore()
    rrect(c, 160, -460, 380, 220, 12); fill(c, hx('E8E2CC')); c.set_line_width(10); c.set_source_rgb(*RED); rrect(c, 160, -460, 380, 220, 12); c.stroke()
    text_c(c, 'ІНОЗЕМЦЯМ', 350, -385, 44, RED); text_c(c, 'В\'ЇЗД ЗАБОРОНЕНО', 350, -320, 34, hx('1A1A1A'))
    c.rectangle(340, -240, 20, 240); fill(c, hx('3A3A3A'))
    c.restore()

def tractor(c, x, y, s, t, flame=0.0):
    c.save(); c.translate(x, y); S(c, s)
    if flame > 0:
        for k in range(8):
            ph = (t * 3 + k / 8) % 1
            circle(c, -260 - ph * 260, -60 + math.sin(k * 2 + t * 9) * 30 * ph, (50 - 30 * ph) * flame, (1, 0.5 + 0.4 * (1 - ph), 0.1), 0.85 * (1 - ph))
    rrect(c, -200, -170, 300, 120, 14); fill(c, hx('C8302C'))
    rrect(c, 40, -330, 180, 200, 14); fill(c, hx('C8302C')); rrect(c, 70, -300, 120, 110, 8); fill(c, hx('9EC8E0'), 0.85)
    c.rectangle(-150, -260, 24, 100); fill(c, hx('2A2A2A'))
    text_c(c, 'ЮМЗ', -50, -110, 52, WHITE)
    for (wx, r) in ((-130, 70), (150, 120)):
        c.save(); c.translate(wx, 0); c.rotate(t * (0 if flame > 0 else 2)); circle(c, 0, 0, r, hx('1A1A1A')); circle(c, 0, 0, r * 0.45, hx('E0B030'))
        for k in range(6): c.rotate(1.047); c.rectangle(-6, r * 0.55, 12, r * 0.4); fill(c, hx('333333'))
        c.restore()
    c.restore()

def rocket(c, x, y, s, t, flame=0.0, col=hx('D8DDE2')):
    c.save(); c.translate(x, y); S(c, s)
    if flame > 0:
        for k in range(10):
            ph = (t * 4 + k / 10) % 1
            circle(c, math.sin(k * 3 + t * 13) * 20 * ph, 40 + ph * 320, (60 - 30 * ph) * flame, (1, 0.55 + 0.4 * (1 - ph), 0.15), 0.85 * (1 - ph))
    c.move_to(-50, 40); c.line_to(-50, -420); c.curve_to(-50, -520, 0, -600, 0, -600); c.curve_to(0, -600, 50, -520, 50, -420); c.line_to(50, 40); c.close_path(); fill(c, col)
    c.rectangle(-50, -260, 100, 26); fill(c, hx('2A2E34')); c.rectangle(-50, -60, 100, 26); fill(c, hx('2A2E34'))
    for sx in (-1, 1): c.move_to(50 * sx, -40); c.line_to(110 * sx, 60); c.line_to(50 * sx, 40); c.close_path(); fill(c, hx('8A9098'))
    c.restore()

def fence(c, y, t):
    c.rectangle(0, y - 360, W, 360); fill(c, hx('8A877C'))
    for k in range(0, W, 180):
        c.rectangle(k, y - 360, 6, 360); fill(c, hx('6A675C'))
        for j in range(3): c.rectangle(k + 30, y - 320 + j * 110, 120, 70); fill(c, hx('7A776C'))
    c.set_line_width(3); c.set_source_rgb(*hx('2A2A2A'))
    for k in range(0, W + 40, 40):
        c.move_to(k, y - 380); c.line_to(k + 20, y - 400); c.line_to(k + 40, y - 380); c.stroke()
    for k in range(0, W, 180): c.rectangle(k + 88, y - 420, 4, 60); fill(c, hx('2A2A2A'))

def blueprint(c, t, k_arc=0.0):
    c.set_source_rgb(*BLUE); c.paint(); c.set_line_width(1.5); c.set_source_rgba(1, 1, 1, 0.18)
    for i in range(0, W, 60): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 60): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.9)
    c.save(); c.translate(300, 1350); S(c, 1.1)
    c.move_to(-50, 40); c.line_to(-50, -420); c.curve_to(-50, -520, 0, -600, 0, -600); c.curve_to(0, -600, 50, -520, 50, -420); c.line_to(50, 40); c.close_path(); c.stroke()
    c.move_to(-50, -260); c.line_to(50, -260); c.move_to(-50, -60); c.line_to(50, -60); c.stroke()
    c.move_to(90, -600); c.line_to(90, 40); c.stroke(); text_c(c, '34 м', 150, -280, 30, WHITE)
    c.restore()
    c.save(); c.translate(720, 1250); c.set_line_width(3); c.set_source_rgba(1, 1, 1, 0.7); c.arc(0, 0, 230, 0, 2 * math.pi); c.stroke()
    if k_arc > 0:
        c.set_line_width(6); c.set_source_rgba(*ORANGE, 0.95); a0 = math.pi + 0.5; a1 = -0.5
        c.move_to(230 * math.cos(a0), 230 * math.sin(a0))
        n = int(40 * k_arc)
        for i in range(1, n + 1):
            a = a0 + (2 * math.pi - (a0 - a1)) * 0 + (a1 + 2 * math.pi - a0) * i / 40
            r = 230 + 160 * math.sin(math.pi * i / 40); c.line_to(r * math.cos(a), r * math.sin(a))
        c.stroke()
    c.restore()

def stars(c, t, n=80, seed=4):
    rnd = np.random.RandomState(seed)
    for i in range(n): circle(c, rnd.rand() * W, rnd.rand() * H * 0.7, 1.5 + rnd.rand() * 2, WHITE, 0.3 + 0.5 * abs(math.sin(t + i)))

def satellite(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(math.sin(t) * 0.2)
    circle(c, 0, 0, 40, hx('C8CCD0'))
    for sx in (-1, 1):
        c.rectangle(sx * 50 - (120 if sx < 0 else 0), -24, 120, 48); fill(c, hx('2A4A8A'))
    c.set_line_width(3); c.set_source_rgb(*WHITE); c.move_to(0, -40); c.line_to(30, -100); c.stroke()
    c.restore()

def scene0(c, t):                 # big city on the Dnipro, closed to foreigners
    lt = t - SCENES[0]; sky(c, hx('0A1020'), hx('24304A')); stars(c, t, 50)
    skyline(c, t, 1300); river(c, t, 1300)
    if t > T['may']: barrier(c, W / 2 - 40, 1420, 0.9, t)
    topshade(c)
    F.label(c, W / 2, 300, 'МІСТО НА ДНІПРІ', pop(t, 0.3), 64)
    F.label(c, W / 2, 420, 'МАЙЖЕ 20 РОКІВ', pop(t, T['may'] + 1.0), 56, ORANGE)
    if t > T['dnp']: F.stamp(c, W / 2, 620, pop(t, T['dnp'] + 0.2, 0.3), 'ЗАКРИТЕ МІСТО', RED, 70)

def scene1(c, t):                 # officially: tractors YuMZ
    lt = t - SCENES[1]; sky(c, hx('9AB8D0'), hx('E8D8A8')); c.rectangle(0, 1350, W, H); fill(c, hx('6A8A3A'))
    for k in range(8): c.move_to(0, 1380 + k * 70); c.line_to(W, 1360 + k * 75); c.set_line_width(6); c.set_source_rgba(0.3, 0.4, 0.15, 0.5); c.stroke()
    tractor(c, 200 + 350 * eio(lt / 7), 1420, 1.4, t); topshade(c, 600, 0.35)
    F.label(c, W / 2, 300, 'ОФІЦІЙНО', pop(t, T['off'] + 0.2), 64)
    F.label(c, W / 2, 420, 'ТРАКТОРИ ЮМЗ', pop(t, T['tr'] + 1.4), 64, ORANGE)

def scene2(c, t):                 # behind the fence: missiles
    lt = t - SCENES[2]; sky(c, hx('2A3040'), hx('6A6E70'))
    rise = clamp((t - T['bal'] + 0.4) / 2.0)
    rocket(c, W / 2, 1500 - 300 * rise, 1.25, t)
    fence(c, 1520, t); c.rectangle(0, 1520, W, H); fill(c, hx('3A3A36'))
    rrect(c, 300, 1040, 480, 90, 8); fill(c, hx('1A2A4A')); text_c(c, '«ПІВДЕНМАШ»', W / 2, 1085, 50, WHITE)
    topshade(c)
    F.label(c, W / 2, 300, 'А ЗА ПАРКАНОМ…', pop(t, T['but'] + 0.6), 62)
    if t > T['bal']: F.label(c, W / 2, 420, 'БАЛІСТИЧНІ РАКЕТИ', pop(t, T['bal'] + 0.6), 64, WHITE, RED)

def scene3(c, t):                 # Yangel KB: intercontinental, "Satan", then space
    lt = t - SCENES[3]
    if t < T['space']:
        blueprint(c, t, clamp((t - T['kb'] - 2.5) / 2.5))
        F.label(c, W / 2, 300, 'КБ МИХАЙЛА ЯНГЕЛЯ', pop(t, T['kb'] + 0.6), 60)
        F.label(c, W / 2, 420, 'ДО ІНШОГО КОНТИНЕНТУ', pop(t, T['kb'] + 3.0), 54, ORANGE)
        if t > T['sat']: F.stamp(c, W / 2, 640, pop(t, T['sat'] + 1.6, 0.3), '«САТАНА»', RED, 96)
    else:
        sky(c, hx('02040A'), hx('101A30')); stars(c, t, 120)
        k = eio((t - T['space']) / 4); rocket(c, 380, 1600 - 900 * k, 0.9, t, 1.0)
        satellite(c, 780, 700, 1.2 * pop(t, T['space'] + 2.0, 0.4) + 0.001, t)
        F.label(c, W / 2, 300, 'А З 1960-Х — КОСМОС', pop(t, T['space'] + 0.3), 60, ORANGE)

def scene4(c, t):                 # closed from strangers' eyes
    lt = t - SCENES[4]; sky(c, hx('0A1020'), hx('24304A')); stars(c, t, 40)
    skyline(c, t, 1300, lights=True); c.set_source_rgba(0, 0, 0, 0.35); c.paint()
    barrier(c, W / 2 - 40, 1420, 0.9, t)
    topshade(c)
    F.label(c, W / 2, 300, 'ВІД ЧУЖИХ ОЧЕЙ', pop(t, T['close'] + 0.6), 64)
    if t > T['few']: F.label(c, W / 2, 420, 'ПРАВДУ ЗНАЛИ ОДИНИЦІ', pop(t, T['few'] + 1.0), 56, ORANGE)

def scene5(c, t):                 # the joke: tractors that fly
    lt = t - SCENES[5]; sky(c, hx('7AA8D0'), hx('D8E8F0'))
    M.clouds(c, t, 900, (1, 1, 1), 0.35, 60)
    fl = t > T['fly']; k = eio((t - T['fly']) / 3) if fl else 0
    if not fl: c.rectangle(0, 1350, W, H); fill(c, hx('6A8A3A'))
    tractor(c, 300 + 350 * k, 1420 - 700 * k + (math.sin(t * 6) * 8 if fl else 0), 1.2, t, 1.0 if fl else 0.0)
    topshade(c, 600, 0.35)
    F.label(c, W / 2, 300, 'ХОДИВ ЖАРТ…', pop(t, T['joke'] + 0.4), 62)
    if fl: F.label(c, W / 2, 420, 'ТРАКТОРИ, ЩО ЛІТАЮТЬ', pop(t, T['fly'] + 0.6), 58, WHITE, RED)

def scene6(c, t):                 # question + subscribe
    sky(c, hx('2A3040'), hx('6A6E70')); rocket(c, W / 2, 1300, 1.25, t); fence(c, 1520, t)
    c.rectangle(0, 1520, W, H); fill(c, hx('3A3A36')); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, '«ПІВДЕНМАШ»', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЯКІ ЩЕ СЕКРЕТИ?', W / 2, 640, 92 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.6), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6]
SCENES = [0, T['off'], T['but'], T['kb'], T['close'], T['joke'], T['ask'], DUR + 1]
HITS = [T['dnp'] + 0.2, T['bal'] + 0.6, T['sat'] + 1.6, T['fly'] + 0.2]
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
