"""Reel ua/018 — Klivazh 1979: an underground nuclear explosion in the Yunkom coal mine, Yenakiieve; flooded in 2018. No harmed people on screen.
Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(after=t_of('І вона'), date=t_of('Шістнадцяте'), city=t_of('Єнакієве'), danger=t_of('Це одна'), bursts=t_of('Тут часто'), sci=t_of('Науковці'),
         nuke=t_of('Ядерний'), op=t_of('Операцію'), charge=t_of('Заряд'), up=t_of('Шахтарів'), boom=t_of('І під землею'), power=t_of('Потужність'),
         works=t_of('Після вибуху'), town=t_of('А місто'), open_=t_of('Відкрито'), y2018=t_of('А у дві'), flood=t_of('Шахту'), ua=t_of('Україна'),
         water=t_of('Бо вода'), ask=t_of('А ви знали'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; COAL = hx('1A1816'); ROCK = hx('4A3E32'); YEL = hx('F2C230'); WATER = hx('2A6A9A')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def surface(c, t, y=700):
    g = cairo.LinearGradient(0, 0, 0, y); g.add_color_stop_rgb(0, *hx('3A4250')); g.add_color_stop_rgb(1, *hx('9A9080')); c.set_source(g); c.rectangle(0, 0, W, y); c.fill()
    c.rectangle(0, y, W, H - y); fill(c, ROCK)
    for k in range(6): c.rectangle(0, y + 120 + k * 190, W, 40); fill(c, COAL)

def headframe(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    for a, b in [(-120, -10), (120, 10)]: line(c, a, 0, b, -420, 16, hx('2A2A2E'))
    line(c, -90, -140, 90, -140, 10, hx('2A2A2E')); line(c, -60, -280, 60, -280, 10, hx('2A2A2E'))
    circle(c, 0, -430, 60, hx('2A2A2E')); circle(c, 0, -430, 40, hx('6A6A70')); line(c, 0, -430, 160, 0, 6, hx('2A2A2E'))
    rrect(c, 120, -120, 220, 120, 6); fill(c, hx('5A3A2A')); circle(c, 0, -560, 16, RED); c.restore()

def shaft(c, x=W / 2, y0=700, y1=1800):
    c.rectangle(x - 40, y0, 80, y1 - y0); fill(c, hx('0E0C0A'))

def trefoil(c, x, y, r, col=YEL):
    circle(c, x, y, r * 1.15, hx('111111'))
    for a in (math.pi / 2, math.pi / 2 + 2.094, math.pi / 2 + 4.189):
        c.move_to(x, y); c.arc(x, y, r, a - 0.52, a + 0.52); c.close_path(); fill(c, col)
    circle(c, x, y, r * 0.28, hx('111111')); circle(c, x, y, r * 0.18, col)

def scene0(c, t):                 # hook: a coal mine with an atomic bomb
    surface(c, t); headframe(c, 300, 700, 1.0); shaft(c, 300, 700, 1400)
    trefoil(c, 300, 1350, 70 * min(1, pop(t, 0.6, 0.4)) + 1)
    F.label(c, W / 2, 300, 'АТОМНИЙ ВИБУХ У ШАХТІ', pop(t, 0.2, 0.3), 60, F.FIRE2)
    if t > T['after']: F.stamp(c, 700, 1000, pop(t, T['after'] + 1.0, 0.25), 'І ВОНА ПРАЦЮВАЛА', RED, 56, -0.06, True)

def scene1(c, t):                 # 16 Sept 1979, Yenakiieve, Yunkom
    if t < T['city']:
        dark(c); F.typewriter(c, '16.09.1979', W / 2, 950, 150, F.FIRE2, t, T['date'] + 0.2, cps=7)
    else:
        surface(c, t); headframe(c, W / 2, 700, 1.2)
        F.label(c, W / 2, 300, 'ЄНАКІЄВЕ', pop(t, T['city'] + 0.1, 0.3), 76, F.FIRE2)
        F.label(c, W / 2, 1100, 'ШАХТА «ЮНКОМ»', pop(t, T['city'] + 0.8, 0.3), 64)

def scene2(c, t):                 # dangerous mine: gas & coal outbursts
    surface(c, t, 400); shaft(c, 200, 400)
    for k in range(3):
        y = 900 + k * 300; c.rectangle(200, y, W - 200, 80); fill(c, hx('0E0C0A'))
        if t > T['bursts']:
            ph = ((t - T['bursts']) * 0.9 + k * 0.33) % 1
            for j in range(8): circle(c, 600 + 300 * ph + j * 20, y + 40 + 30 * math.sin(j + t * 5), 20 + 40 * ph, hx('9A9A90'), 0.6 * (1 - ph))
    if t < T['bursts']: F.label(c, W / 2, 230, 'ОДНА З НАЙНЕБЕЗПЕЧНІШИХ', pop(t, T['danger'] + 0.3, 0.3), 54, F.FIRE2)
    if t > T['bursts']: F.label(c, W / 2, 330, 'ВИКИДИ ГАЗУ І ВУГІЛЛЯ', pop(t, T['bursts'] + 0.8, 0.3), 54)

def scene3(c, t):                 # scientists' idea: a nuclear blast
    dark(c, hx('121416'))
    if t < T['nuke']:
        c.save(); c.translate(W / 2, 950); c.rotate(-0.03); rrect(c, -380, -360, 760, 720, 8); fill(c, PAPER); c.restore()
        F.typewriter(c, 'ПРОПОЗИЦІЯ', 220, 720, 56, INK, t, T['sci'] + 0.3, cps=16, align='left')
        for k in range(5): rrect(c, 220, 800 + k * 70, 600 - (k % 2) * 160, 26, 4); fill(c, hx('B9AE96'))
        text_c(c, '?', W / 2, 1250, 140, RED)
    else:
        trefoil(c, W / 2, 950, 330 * min(1, pop(t, T['nuke'], 0.35)) + 1)
        F.label(c, W / 2, 330, 'ЯДЕРНИЙ ВИБУХ', pop(t, T['nuke'] + 0.1, 0.3), 80, YEL)

def scene4(c, t):                 # operation Klivazh, charge at 903 m
    if t < T['charge']:
        dark(c, hx('15110D'))
        c.save(); c.translate(W / 2, 950); c.rotate(0.03)
        rrect(c, -380, -300, 760, 600, 10); fill(c, hx('B9925A')); rrect(c, -380, -360, 260, 80, 10); fill(c, hx('B9925A'))
        text_c(c, 'ОПЕРАЦІЯ', 0, -150, 50, INK); text_c(c, '«КЛИВАЖ»', 0, -40, 100, INK); c.restore()
        F.stamp(c, W / 2, 1120, pop(t, T['op'] + 1.0, 0.22), 'ЦІЛКОМ ТАЄМНО', RED, 70, -0.08)
    else:
        surface(c, t, 400); shaft(c, W / 2, 400, 1400)
        k = eo((t - T['charge'] - 0.3) / 3.0); y = lerp(420, 1350, k)
        trefoil(c, W / 2, y, 40)
        rrect(c, W / 2 + 90, y - 60, 330, 120, 16); fill(c, (0, 0, 0), 0.8); text_c(c, f'{int(903 * k)} м', W / 2 + 255, y + 25, 72, YEL)
        F.label(c, W / 2, 230, 'МАЙЖЕ КІЛОМЕТР ПІД ЗЕМЛЕЮ', pop(t, T['charge'] + 0.3, 0.3), 50)

def scene5(c, t):                 # miners lifted up, then the blast
    surface(c, t, 600); shaft(c, W / 2, 600, 1800); headframe(c, W / 2, 600, 0.9)
    if t < T['boom']:
        y = lerp(1350, 700, eo((t - T['up']) / 1.6))
        rrect(c, W / 2 - 34, y - 60, 68, 120, 6); fill(c, YEL)
        F.label(c, W / 2, 230, 'ШАХТАРІВ ПІДНІМАЮТЬ', pop(t, T['up'] + 0.2, 0.3), 58, F.FIRE2)
    else:
        k = clamp((t - T['boom']) / 1.2)
        circle(c, W / 2, 1350, 60 + 500 * k, hx('FFF2B0'), 0.9 * (1 - k)); circle(c, W / 2, 1350, 40 + 200 * k, WHITE, 1 - k)
        trefoil(c, W / 2, 1350, 50)

def scene6(c, t):                 # ~300 t TNT
    dark(c, hx('10120E'))
    v = round(300 * eo((t - T['power'] - 0.3) / 2.0))
    rrect(c, W / 2 - 380, 700, 760, 320, 24); fill(c, (0, 0, 0), 0.8)
    text_c(c, f'~{v} т', W / 2, 880, 180, YEL); text_c(c, 'У ТРОТИЛОВОМУ ЕКВІВАЛЕНТІ', W / 2, 980, 40, WHITE)
    F.label(c, W / 2, 330, 'ЗА РІЗНИМИ ОЦІНКАМИ', pop(t, T['power'] + 0.3, 0.3), 54)

def scene7(c, t):                 # the mine keeps working; the town knows almost nothing
    surface(c, t)
    f = ((t - T['works']) / 3.0) % 1
    for k in range(4):
        x = lerp(-300, W + 300, f) - k * 230; c.rectangle(x - 90, 1050, 180, 90); fill(c, hx('3A3A40'))
        for j in range(5): circle(c, x - 60 + j * 30, 1045, 24, COAL)
        circle(c, x - 50, 1150, 20, hx('111111')); circle(c, x + 50, 1150, 20, hx('111111'))
    headframe(c, 850, 700, 0.8)
    F.label(c, W / 2, 300, 'ШАХТА ПРАЦЮЄ ДАЛІ', pop(t, T['works'] + 0.4, 0.3), 62, F.FIRE2)
    if t > T['town']: F.label(c, W / 2, 430, 'МІСТО НІЧОГО НЕ ЗНАЄ', pop(t, T['town'] + 0.3, 0.3), 54)

def scene8(c, t):                 # only after the USSR collapsed
    dark(c, hx('15110D'))
    yr = int(lerp(1979, 1991, eo((t - T['open_'] - 0.3) / 2.5)))
    c.save(); c.translate(W / 2, 950); c.rotate(0.03)
    rrect(c, -380, -300, 760, 600, 10); fill(c, hx('B9925A')); rrect(c, -380, -360, 260, 80, 10); fill(c, hx('B9925A'))
    text_c(c, '«КЛИВАЖ» · 1979', 0, -120, 56, INK); c.restore()
    F.stamp(c, W / 2, 1100, 1.0, 'ЗАСЕКРЕЧЕНО', RED, 76, -0.08)
    rrect(c, W / 2 - 220, 300, 440, 150, 20); fill(c, (0, 0, 0), 0.8); text_c(c, str(yr), W / 2, 378, 110, F.FIRE2)

def scene9(c, t):                 # 2018: pumping stopped, mine flooded
    surface(c, t, 600); shaft(c, W / 2, 600, 1800); headframe(c, W / 2, 600, 0.9)
    trefoil(c, W / 2, 1650, 50)
    k = clamp((t - T['y2018'] - 1.5) / 6.0); y = lerp(1800, 700, k)
    c.rectangle(W / 2 - 40, y, 80, 1800 - y); fill(c, WATER, 0.85)
    for j in range(4): c.rectangle(0, 1700 - j * 40, W, 20); fill(c, WATER, 0.35 * k)
    rrect(c, W / 2 - 200, 230, 400, 140, 20); fill(c, (0, 0, 0), 0.8); text_c(c, '2018', W / 2, 330, 110, F.FIRE2)
    F.label(c, W / 2, 470, 'ВІДКАЧУВАННЯ ЗУПИНЕНО', pop(t, T['y2018'] + 1.5, 0.3), 52)
    if t > T['flood']: F.stamp(c, W / 2, 1000, pop(t, T['flood'] + 0.3, 0.22), 'ЗАТОПЛЕНО', RED, 76, -0.06, True)

def scene10(c, t):                # Ukraine asks the IAEA; groundwater risk
    c.rectangle(0, 0, W, 600); fill(c, hx('3A4250')); c.rectangle(0, 600, W, 1320); fill(c, ROCK)
    c.rectangle(0, 1450, W, 220); fill(c, WATER)
    shaft(c, 300, 600, 1300); c.rectangle(260, 900, 80, 400); fill(c, WATER, 0.85); trefoil(c, 300, 1250, 40)
    if t > T['water']:
        k = eo((t - T['water'] - 0.3) / 2.0)
        for j in range(5): line(c, 300 + j * 20, 1300, 300 + j * 60 + 300 * k, 1300 + 160 * k, 10, hx('9BFF4A'), 0.5)
    F.label(c, W / 2, 300, 'УКРАЇНА → МАГАТЕ', pop(t, T['ua'] + 0.3, 0.3), 66, F.FIRE2)
    if t > T['water']: F.label(c, W / 2, 440, 'ҐРУНТОВІ ВОДИ', pop(t, T['water'] + 0.8, 0.3), 58, hx('7AC8FF'))

def scene11(c, t):
    scene0(c, T['after'] - 0.1)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 700, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['date'], T['danger'], T['sci'], T['op'], T['up'], T['power'], T['works'], T['open_'], T['y2018'], T['ua'], T['ask'], DUR + 1]
HITS = [T['after'] + 1.0, T['boom'], T['flood'] + 0.3]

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
