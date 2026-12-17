"""Reel ua/035 — Feodosia-13: Soviet nuclear warhead depot inside Kyzyltash mountain, Crimea (1950s–1992), partially restored by Russia.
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
T = dict(out=t_of('А ззовні'), y50=t_of('Початок'), loc=t_of('Між Феодосією'), six=t_of('Цілих'), hall=t_of('Усередині гори'), war=t_of('З середини'),
         code=t_of("Об'єкт отримує"), noent=t_of('Сторонніх'), y92=t_of("У дев'яносто"), emp=t_of("і об'єкт"), occ=t_of('Але після'), gur=t_of('росіяни'),
         now=t_of('Що там'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); PAPER = hx('E8DFC4'); ROCK = hx('8A7A62'); ROCK2 = hx('6A5C48'); GRASS = hx('5A7A3A')
GY = 1450
MT = [(-40, GY), (120, 1100), (260, 960), (420, 760), (560, 700), (700, 780), (860, 940), (1000, 1080), (1120, GY)]

def mountain(c, cut=0.0, tun=1.0, war=0.0, empty=False, t=0.0):
    c.move_to(*MT[0])
    for p in MT[1:]: c.line_to(*p)
    c.close_path(); fill(c, ROCK)
    c.move_to(260, 960); c.line_to(420, 760); c.line_to(560, 700); c.line_to(520, 820); c.line_to(400, 900); c.close_path(); fill(c, hx('A8987E'))
    for k in range(9): circle(c, 80 + k * 120, GY - 30 - (k % 3) * 40, 40, GRASS)
    c.rectangle(0, GY, W, H - GY); fill(c, hx('6A7A3A'))
    if cut > 0:
        c.save(); c.move_to(*MT[0])
        for p in MT[1:]: c.line_to(*p)
        c.close_path(); c.clip()
        c.rectangle(0, 0, W, H); fill(c, ROCK2, cut)
        a = cut
        # tunnels grow with tun
        L = 760 * tun
        c.rectangle(160, 1330, L, 60); fill(c, hx('141210'), a)
        if tun > 0.4:
            k = (tun - 0.4) / 0.6
            for i in range(3):
                x = 260 + i * 240; c.rectangle(x, 1330 - 260 * k, 50, 260 * k); fill(c, hx('141210'), a)
                if k > 0.9:
                    rrect(c, x - 70, 1060, 190, 140, 10); fill(c, hx('1E1C1A'), a)
                    c.set_line_width(3); c.set_source_rgba(1, 0.85, 0.4, 0.6 * a); rrect(c, x - 70, 1060, 190, 140, 10); c.stroke()
                    if war > 0 and not empty:
                        for j in range(3):
                            c.save(); c.translate(x - 40 + j * 55, 1160); S(c, min(1, war))
                            rrect(c, -16, -70, 32, 70, 14); fill(c, hx('C8CCD0')); c.rectangle(-16, -20, 32, 8); fill(c, RED); c.restore()
        c.restore()
    c.rectangle(130, 1300, 40, 100); fill(c, hx('2A2826'))     # portal
    c.rectangle(118, 1290, 64, 14); fill(c, hx('4A4844'))

def crimea_map(c, t):
    c.set_source_rgb(*hx('2A5A8A')); c.paint()
    c.set_line_width(2); c.set_source_rgba(1, 1, 1, 0.12)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    pts = [(120, 820), (260, 700), (420, 690), (560, 640), (700, 700), (820, 760), (930, 720), (1020, 760), (980, 840), (860, 880), (760, 960),
           (640, 1080), (520, 1180), (420, 1210), (330, 1150), (270, 1040), (180, 960)]
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); fill(c, hx('D8C890'))
    circle(c, 760, 950, 14, INKC); text_c(c, 'ФЕОДОСІЯ', 860, 1010, 34, INKC)
    circle(c, 610, 1090, 14, INKC); text_c(c, 'СУДАК', 560, 1150, 34, INKC)
    circle(c, 390, 1180, 12, INKC); text_c(c, 'ЯЛТА', 330, 1240, 30, INKC)

def scene0(c, t):                 # inside the mountain: warheads; outside: ordinary
    sky(c, hx('7AA8D8'), hx('F0E6C8'))
    inside = t < T['out'] + 0.3
    mountain(c, cut=1.0 if inside else 0.0, tun=1.0, war=1.0, t=t)
    if inside: F.trefoil(c, 840, 1000, 70, 0.9)
    topshade(c)
    F.label(c, W / 2, 300, 'ЯДЕРНІ БОЄГОЛОВКИ', pop(t, 0.2), 60, WHITE, RED)
    if t > T['out']: F.label(c, W / 2, 420, 'А ЗЗОВНІ — ПРОСТО ГОРА', pop(t, T['out'] + 0.3), 56)

def scene1(c, t):                 # map, Kyzyltash
    crimea_map(c, t)
    k = pop(t, T['loc'] + 1.0, 0.3)
    if t > T['loc'] + 1.0:
        circle(c, 690, 1000, 30 * min(1, k) + 1, RED); circle(c, 690, 1000, 60 + 20 * math.sin(t * 5), RED, 0.25)
        F.label(c, 690, 880, 'КИЗИЛТАШ', k, 48, WHITE, RED)
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ПОЧАТОК 1950-Х', pop(t, T['y50'] + 0.2), 60, ORANGE)
    if t > T['loc'] + 2.5: F.label(c, W / 2, 420, 'ТАЄМНЕ БУДІВНИЦТВО', pop(t, T['loc'] + 2.6), 56, WHITE, RED)

def scene2(c, t):                 # six years into the rock
    lt = t - SCENES[2]; sky(c, hx('7AA8D8'), hx('F0E6C8'))
    mountain(c, cut=1.0, tun=0.15 + 0.85 * eio(clamp(lt / 6.5)), t=t)
    x = 160 + 760 * (0.15 + 0.85 * eio(clamp(lt / 6.5)))
    for k in range(6): circle(c, x + math.sin(t * 20 + k) * 20, 1360 + math.cos(t * 17 + k) * 20, 8, hx('C8B890'), 0.8)
    topshade(c)
    F.label(c, W / 2, 300, '6 РОКІВ У СКЕЛІ', pop(t, T['six'] + 0.4), 62, ORANGE)
    if t > T['hall']: F.label(c, W / 2, 420, 'ТУНЕЛІ · ЗАЛИ · СХОВИЩА', pop(t, T['hall'] + 0.6), 52, WHITE, RED)

def scene3(c, t):                 # warheads inside
    lt = t - SCENES[3]; c.set_source_rgb(*hx('141210')); c.paint()
    c.rectangle(0, 1400, W, 200); fill(c, hx('2A2622'))
    for i in range(5):
        x = 160 + i * 190
        c.save(); c.translate(x, 1390); S(c, 1.6 * min(1, pop(t, T['war'] + 0.4 + i * 0.25, 0.3)) + 0.001)
        rrect(c, -40, -220, 80, 220, 36); fill(c, hx('C8CCD0')); c.rectangle(-40, -80, 80, 16); fill(c, RED)
        c.move_to(-40, -40); c.line_to(-70, 0); c.line_to(-40, 0); fill(c, hx('8A9090')); c.move_to(40, -40); c.line_to(70, 0); c.line_to(40, 0); fill(c, hx('8A9090'))
        c.restore()
    for k in range(4): c.rectangle(80 + k * 280, 700, 120, 10); fill(c, (1, 0.9, 0.6), 0.6); circle(c, 140 + k * 280, 720, 120, (1, 0.9, 0.6), 0.06)
    F.trefoil(c, W / 2, 980, 90, 0.85)
    F.label(c, W / 2, 300, 'ЗБИРАЮТЬ І ЗБЕРІГАЮТЬ', pop(t, T['war'] + 0.4), 56)
    F.label(c, W / 2, 420, 'ЯДЕРНІ БОЄГОЛОВКИ', pop(t, T['war'] + 2.0), 58, WHITE, RED)

def scene4(c, t):                 # code name + no entry
    lt = t - SCENES[4]; c.set_source_rgb(*hx('2A2420')); c.paint()
    if t < T['noent']:
        c.save(); c.translate(W / 2, 1000); c.rotate(-0.03); rrect(c, -380, -360, 760, 720, 8); fill(c, PAPER)
        text_c(c, 'КОДОВА НАЗВА', 0, -250, 50, INKC); text_c(c, 'ФЕОДОСІЯ-13', 0, -100, 92, RED)
        for k in range(5): c.rectangle(-300, 40 + k * 55, 600 - (k % 3) * 120, 12); fill(c, hx('5A5A5A'), 0.5)
        c.restore()
        if lt > 1.4: F.stamp(c, W / 2, 1330, pop(t, t - lt + 1.4, 0.25), 'ЦІЛКОМ ТАЄМНО', RED, 80, -0.1)
        F.label(c, W / 2, 300, "ОБ'ЄКТ БЕЗ ІМЕНІ", pop(t, T['code'] + 0.2), 58)
    else:
        sky(c, hx('7AA8D8'), hx('F0E6C8')); mountain(c, t=t)
        c.rectangle(100, 1380, 880, 18); fill(c, WHITE); 
        for k in range(8): c.rectangle(100 + k * 110, 1380, 55, 18); fill(c, RED)
        c.rectangle(90, 1380, 20, 120); fill(c, hx('3A3A3A'))
        rrect(c, 340, 1180, 400, 160, 10); fill(c, WHITE); c.set_line_width(10); c.set_source_rgb(*RED); rrect(c, 340, 1180, 400, 160, 10); c.stroke()
        text_c(c, 'ВХІД', 540, 1230, 54, RED); text_c(c, 'ЗАБОРОНЕНО', 540, 1300, 48, RED)
        topshade(c)
        F.label(c, W / 2, 300, 'СТОРОННІМ — НІ КРОКУ', pop(t, T['noent'] + 0.2), 56, WHITE, RED)

def truck(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-200, -140, 240, 130); fill(c, hx('4A5A3A')); c.rectangle(40, -120, 90, 110); fill(c, hx('3A4A2A')); c.rectangle(60, -110, 50, 40); fill(c, hx('A8C0D0'))
    F.trefoil(c, -80, -75, 40, 0.9)
    for wx in (-150, -60, 90): circle(c, wx, -6, 26, hx('1A1A1A'))
    c.restore()

def scene5(c, t):                 # 1992: warheads out, empty
    lt = t - SCENES[5]; sky(c, hx('8AA0B8'), hx('E8DCC0'))
    if t < T['emp']:
        mountain(c, t=t); truck(c, 300 + lt * 220, 1470, 1.0)
        c.set_line_width(16); c.set_source_rgb(*RED); c.move_to(620, 1560); c.line_to(980, 1560); c.stroke()
        c.move_to(1000, 1560); c.line_to(960, 1530); c.line_to(960, 1590); c.close_path(); fill(c, RED)
        topshade(c)
        F.label(c, W / 2, 300, '1992', pop(t, T['y92'] + 0.2), 72, ORANGE)
        F.label(c, W / 2, 420, 'БОЄГОЛОВКИ — ДО РОСІЇ', pop(t, T['y92'] + 1.6), 54, WHITE, RED)
    else:
        mountain(c, cut=1.0, tun=1.0, empty=True, t=t)
        topshade(c)
        F.label(c, W / 2, 300, "ОБ'ЄКТ ПОРОЖНІЄ", pop(t, T['emp'] + 0.3), 60)

def scene6(c, t):                 # after occupation: partially restored; unknown
    lt = t - SCENES[6]; sky(c, hx('2A3040'), hx('7A6A60'))
    mountain(c, cut=0.85 if t > T['gur'] else 0.0, tun=1.0, war=0.0, empty=True, t=t)
    if t > T['now']:
        text_c(c, '???', 560, 1160, 160 * min(1, pop(t, T['now'] + 0.3, 0.35)) + 1, ORANGE)
    topshade(c)
    F.label(c, W / 2, 300, 'ПІСЛЯ ОКУПАЦІЇ', pop(t, T['occ'] + 0.3), 58)
    if t > T['gur'] and t < T['now']: F.label(c, W / 2, 420, 'РОЗВІДКА: ЧАСТКОВО ВІДНОВИЛИ', pop(t, T['gur'] + 0.3), 46, WHITE, RED)
    if t >= T['now']: F.label(c, W / 2, 420, 'ЩО ТАМ ЗАРАЗ — НЕВІДОМО', pop(t, T['now'] + 0.2), 50, WHITE, RED)

def scene7(c, t):                 # question + subscribe
    sky(c, hx('7AA8D8'), hx('F0E6C8')); mountain(c, t=t); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'КРИМ · ФЕОДОСІЯ-13', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'НАВІЩО ЇМ', W / 2, 640, 90 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    text_c(c, 'ЦЯ ГОРА?', W / 2, 745, 90 * min(1, pop(t, T['ask'] + 0.2, 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 880, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.0), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 1020, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1150, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['y50'], T['six'], T['war'], T['code'], T['y92'], T['occ'], T['ask'], DUR + 1]
HITS = [T['out'] + 0.3, T['loc'] + 1.0, T['war'] + 2.0, T['code'] + 1.4, T['noent'] + 0.2, T['gur'] + 0.3]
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
