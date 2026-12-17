"""Reel ua/034 — Korystivka 06.11.1986: Kryvyi Rih–Kyiv train ran red signals (crew asleep), head-on collision; long silence.
Classic vector style. No harmed person shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
N = _load('film028', os.path.join(HERE, '..', '028', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(cab=t_of('А в кабіні'), d6=t_of('Шосте'), hol=t_of('Напередодні'), st=t_of('Третя'), kr=t_of('Поїзд Кривий'), slp=t_of('Машиніст і'),
         sig=t_of('Поїзд проходить'), s2=t_of('другий'), s3=t_of('третій'), opp=t_of('А назустріч'), hit=t_of('Лобове'), n44=t_of('Сорок'),
         jud=t_of('Машиністу'), sil=t_of('Але про'), dec=t_of('Лише згодом'), tod=t_of('Сьогодні'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); PAPER = hx('E8DFC4'); LOCO = hx('2E6A4A'); LOCO2 = hx('C8B040'); CAR = hx('3A5A3A')
TY = 1300

def night(c, t):
    sky(c, hx('060A16'), hx('1A2440'))
    for k in range(50): circle(c, (k * 211) % W, (k * 97) % 900, 2, WHITE, 0.3 + 0.3 * abs(math.sin(t + k)))
    c.rectangle(0, TY + 40, W, H - TY - 40); fill(c, hx('141A14'))

def rails(c, y=TY):
    c.rectangle(0, y + 40, W, 30); fill(c, hx('3A3630'))
    for k in range(0, W, 50): c.rectangle(k, y + 36, 30, 38); fill(c, hx('2A2016'))
    c.rectangle(0, y + 34, W, 6); fill(c, hx('9A9A9A'))

def train(c, x, y, d=1, cars=4, lit=True, s=1.0, tilt=0.0):
    """side view; d=1 faces right, loco front at x"""
    c.save(); c.translate(x, y); S(c, s); c.scale(d, 1); c.rotate(tilt)
    # loco
    c.move_to(0, 30); c.line_to(0, -120); c.curve_to(-10, -160, -40, -170, -70, -170); c.line_to(-330, -170); c.line_to(-330, 30); c.close_path(); fill(c, LOCO)
    c.rectangle(-330, -60, 330, 18); fill(c, LOCO2)
    c.rectangle(-90, -150, 70, 60); fill(c, hx('0A1018') if lit else hx('8AA0B0'))
    if lit: circle(c, -6, -20, 14, (1, 0.95, 0.7))
    for wx in (-280, -220, -110, -50): circle(c, wx, 30, 22, hx('101010'))
    for k in range(cars):
        x0 = -350 - k * 360; c.rectangle(x0 - 330, -150, 330, 180); fill(c, CAR)
        for w in range(6): c.rectangle(x0 - 310 + w * 52, -120, 36, 44); fill(c, (1, 0.85, 0.5) if lit else hx('8AA0B0'), 0.85)
        for wx in (x0 - 290, x0 - 230, x0 - 100, x0 - 40): circle(c, wx, 30, 20, hx('101010'))
    c.restore()
    if lit and d == 1:
        g = cairo.LinearGradient(x, 0, x + 500 * s, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.35); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        c.set_source(g); c.move_to(x, y - 20 * s); c.line_to(x + 500 * s, y - 120 * s); c.line_to(x + 500 * s, y + 80 * s); c.close_path(); c.fill()

def signal(c, x, y, col=(1, 0.15, 0.1), s=1.0):
    c.rectangle(x - 6 * s, y, 12 * s, 260 * s); fill(c, hx('3A3A3A'))
    rrect(c, x - 36 * s, y - 150 * s, 72 * s, 160 * s, 14); fill(c, hx('121212'))
    circle(c, x, y - 105 * s, 24 * s, col); circle(c, x, y - 105 * s, 70 * s, col, 0.25); circle(c, x, y - 40 * s, 22 * s, hx('2A2A2A'))

def calendar(c, x, y, s, mon, day, col=RED, ds=240):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -260, -300, 520, 600, 18); fill(c, WHITE); c.rectangle(-260, -300, 520, 140); fill(c, col)
    text_c(c, mon, 0, -230, 48, WHITE); text_c(c, day, 0, 40, ds, INKC)
    for k in range(2): circle(c, -150 + k * 300, -300, 24, hx('3A3A3A'))
    c.restore()

def scene0(c, t):                 # train passes red lights
    night(c, t); rails(c)
    for k in range(3): signal(c, (300 + k * 420 - t * 260) % (W + 400) - 100, TY - 240)
    train(c, 820, TY, 1, 3)
    topshade(c)
    F.label(c, W / 2, 300, 'УСІ СВІТЛОФОРИ — ЧЕРВОНІ', pop(t, 0.2), 54, WHITE, RED)
    if t > T['cab']: F.label(c, W / 2, 420, 'НІХТО НЕ КЕРУВАВ', pop(t, T['cab'] + 0.5), 60)

def scene1(c, t):                 # 6 Nov 1986, eve of holiday
    c.set_source_rgb(*hx('2A2420')); c.paint()
    for k in range(5):
        x = 120 + k * 210; c.rectangle(x, 1250, 8, 300); fill(c, hx('8A8A8A'))
        c.move_to(x + 8, 1250); c.line_to(x + 130, 1270 + 8 * math.sin(t * 3 + k)); c.line_to(x + 8, 1330); fill(c, RED)
    calendar(c, W / 2, 900, 0.75 * pop(t, T['d6'] + 0.2, 0.3) + 0.001, 'ЛИСТОПАД 1986', '6')
    F.label(c, W / 2, 300, '6 ЛИСТОПАДА 1986', pop(t, T['d6'] + 0.3), 58, ORANGE)
    if t > T['hol']: F.label(c, W / 2, 420, 'НАПЕРЕДОДНІ СВЯТА', pop(t, T['hol'] + 0.2), 58, WHITE, RED)

def scene2(c, t):                 # 3 a.m., station Korystivka
    night(c, t); rails(c)
    c.rectangle(140, 900, 800, 320); fill(c, hx('C8B890')); c.move_to(100, 900); c.line_to(540, 760); c.line_to(980, 900); c.close_path(); fill(c, hx('6A3A2A'))
    for k in range(5): c.rectangle(200 + k * 150, 1000, 80, 110); fill(c, (1, 0.85, 0.5), 0.7)
    rrect(c, 300, 820, 480, 70, 6); fill(c, hx('1A3A6A')); text_c(c, 'КОРИСТІВКА', 540, 855, 50, WHITE)
    N.clock(c, 880, 650, 100, t)
    topshade(c)
    F.label(c, W / 2, 300, '03:00 · КІРОВОГРАДЩИНА', pop(t, T['st'] + 0.4), 54, ORANGE)

def scene3(c, t):                 # Kryvyi Rih – Kyiv rushes
    lt = t - SCENES[3]; night(c, t); rails(c)
    train(c, 420 + lt * 150, TY, 1, 4)
    topshade(c)
    F.label(c, W / 2, 300, 'КРИВИЙ РІГ — КИЇВ', pop(t, T['kr'] + 0.4), 60, ORANGE)

def scene4(c, t):                 # crew asleep
    lt = t - SCENES[4]; c.set_source_rgb(*hx('0A0E16')); c.paint()
    rrect(c, 140, 700, 800, 560, 30); fill(c, LOCO); rrect(c, 220, 780, 640, 380, 20); fill(c, hx('050810'))
    c.rectangle(260, 1080, 560, 60); fill(c, hx('2A2E34'))
    for k in range(3):
        ph = (t * 0.5 + k / 3) % 1; text_c(c, 'Z', 640 + ph * 160, 1000 - ph * 260, 40 + 50 * ph, WHITE)
    F.label(c, W / 2, 300, 'МАШИНІСТ І ПОМІЧНИК', pop(t, T['slp'] + 0.2), 54)
    F.label(c, W / 2, 420, 'ЗАСНУЛИ', pop(t, T['slp'] + 1.4), 66, WHITE, RED)

def scene5(c, t):                 # red signals one by one
    night(c, t); rails(c)
    for k, key in enumerate(['sig', 's2', 's3']):
        if t > T[key] - 0.2: signal(c, 220 + k * 320, TY - 260, s=1.1 * min(1, pop(t, T[key], 0.3)) + 0.001)
    topshade(c)
    n = 1 + (t > T['s2']) + (t > T['s3'])
    F.label(c, W / 2, 300, f'ЧЕРВОНИЙ №{n}', pop(t, T['sig'] + 0.2), 62, WHITE, RED)

def scene6(c, t):                 # oncoming train
    lt = t - SCENES[6]; night(c, t); rails(c)
    k = eio(clamp(lt / 2.6))
    train(c, 100 + 300 * k, TY, 1, 3, s=0.8); train(c, 980 - 300 * k, TY, -1, 3, s=0.8)
    topshade(c)
    F.label(c, W / 2, 300, 'НАЗУСТРІЧ', pop(t, T['opp'] + 0.2), 62, ORANGE)
    F.label(c, W / 2, 420, 'КИЇВ — ДОНЕЦЬК', pop(t, T['opp'] + 1.2), 58, WHITE, RED)

def scene7(c, t):                 # collision (no people), then 44
    lt = t - SCENES[7]; night(c, t); rails(c)
    if t < T['n44']:
        train(c, 470, TY, 1, 3, lit=False, s=0.8, tilt=-0.08); train(c, 610, TY, -1, 3, lit=False, s=0.8, tilt=0.1)
        N.splash(c, 540, TY - 80, clamp(lt / 1.6)); F.smoke(c, 540, TY - 60, t, 8, 1.0, 0.5)
        topshade(c)
        F.label(c, W / 2, 300, 'ЛОБОВЕ ЗІТКНЕННЯ', pop(t, T['hit'] + 0.2), 60, WHITE, RED)
    else:
        c.set_source_rgba(0, 0, 0, 0.75); c.paint()
        text_c(c, '44', W / 2, 950, 330 * min(1, pop(t, T['n44'] + 0.2, 0.35)) + 1, ORANGE)
        F.label(c, W / 2, 300, 'ЗАГИНУЛИ', pop(t, T['n44'] + 0.8), 64, WHITE, RED)
        F.label(c, W / 2, 420, 'ПОНАД 100 ПОРАНЕНИХ', pop(t, T['n44'] + 2.2), 54)

def scene8(c, t):                 # verdict
    lt = t - SCENES[8]; c.set_source_rgb(*hx('2A2420')); c.paint()
    c.save(); c.translate(W / 2, 1000); c.rotate(-0.03); rrect(c, -380, -440, 760, 880, 8); fill(c, PAPER)
    text_c(c, 'ВИРОК', 0, -340, 76, INKC)
    text_c(c, 'МАШИНІСТ', 0, -180, 50, INKC); text_c(c, '15 РОКІВ', 0, -100, 72, RED)
    if t > T['jud'] + 2.0: text_c(c, 'ПОМІЧНИК', 0, 60, 50, INKC); text_c(c, '12 РОКІВ', 0, 140, 72, RED)
    for k in range(3): c.rectangle(-300, 260 + k * 50, 600 - k * 120, 12); fill(c, hx('5A5A5A'), 0.5)
    c.restore()
    F.label(c, W / 2, 300, 'СУД', pop(t, T['jud'] + 0.2), 64)

def scene9(c, t):                 # silence; brief notes in December
    lt = t - SCENES[9]; c.set_source_rgb(*hx('15110D')); c.paint()
    N.paper(c, W / 2, 1050, 1.15, t)
    if lt > 1.0: F.stamp(c, W / 2, 1250, pop(t, t - lt + 1.0, 0.25), 'МОВЧАННЯ', RED, 90, -0.08)
    F.label(c, W / 2, 300, 'ГАЗЕТИ МОВЧАЛИ', pop(t, T['sil'] + 0.4), 60)
    if t > T['dec']: F.label(c, W / 2, 420, 'ЛИШЕ ЗГОДОМ — ЗАМІТКИ', pop(t, T['dec'] + 0.4), 52, WHITE, RED)

def scene10(c, t):                # remembered only locally
    c.set_source_rgb(*hx('0B0A09')); c.paint()
    N.candle(c, 380, 1350, t, 1.4); N.candle(c, 540, 1370, t + 1, 1.6); N.candle(c, 700, 1350, t + 2, 1.4)
    text_c(c, 'КОРИСТІВКА · 1986', W / 2, 950, 64, ORANGE)
    F.label(c, W / 2, 300, 'ПАМ\'ЯТАЮТЬ ЛИШЕ', pop(t, T['tod'] + 0.4), 58)
    F.label(c, W / 2, 420, 'НА КІРОВОГРАДЩИНІ', pop(t, T['tod'] + 1.6), 56, WHITE, RED)

def scene11(c, t):                # question + subscribe
    night(c, t); rails(c); train(c, 700, TY, 1, 3); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'КОРИСТІВКА · 1986', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧОМУ МОВЧАЛИ?', W / 2, 640, 90 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.0), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['d6'], T['st'], T['kr'], T['slp'], T['sig'], T['opp'], T['hit'], T['jud'], T['sil'], T['tod'], T['ask'], DUR + 1]
HITS = [T['cab'] + 0.5, T['hol'] + 0.2, T['slp'] + 1.4, T['hit'] + 0.1, T['n44'] + 0.2, T['sil'] + 1.0]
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
        NF = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
