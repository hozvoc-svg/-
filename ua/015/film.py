"""Reel ua/015 — Totskoye 1954: a real atomic bomb dropped near the USSR's own troops during an exercise. No harmed people on screen.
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
T = dict(only=t_of('І це'), date=t_of('Чотирнадцяте'), place=t_of('Тоцький'), code=t_of('Навчання під'), zhukov=t_of('Командує'),
         n45=t_of('Близько сорока п'), bomber=t_of('Бомбардувальник'), boom=t_of('О дев'), adv=t_of('А потім'), through=t_of('Прямо'),
         told=t_of('Багатьом'), pravda=t_of('Газета'), nothing=t_of('Про солдатів'), secret=t_of('Подробиці'), ask=t_of('Як думаєте'),
         more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; KHAKI = hx('4E5A3A'); GAS = hx('8C8478')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def field(c, t, sky_top=hx('6F8796'), sky_bot=hx('D8D0B8'), y=1100):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *sky_top); g.add_color_stop_rgb(1, *sky_bot); c.set_source(g); c.paint()
    c.move_to(0, y)
    for x in range(0, W + 60, 60): c.line_to(x, y - 10 * math.sin(x * 0.01))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('6A6A40'))

def trenches(c, t, rows=3, n=9, y0=1250):
    for r in range(rows):
        y = y0 + r * 170
        rrect(c, 40, y, W - 80, 60, 12); fill(c, hx('3A3222'))
        for k in range(n):
            x = 100 + k * (W - 200) / (n - 1)
            c.save(); c.translate(x, y + 8 + 3 * math.sin(t * 2 + k + r)); c.move_to(-34, 0); c.curve_to(-34, -46, 34, -46, 34, 0); c.close_path(); fill(c, KHAKI); c.restore()

def bomber(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -260, -26, 520, 52, 26); fill(c, hx('2A2C30'))
    c.move_to(-60, 0); c.line_to(-30, -260); c.line_to(30, -260); c.line_to(60, 0); c.line_to(30, 260); c.line_to(-30, 260); c.close_path(); fill(c, hx('2A2C30'))
    c.move_to(-240, 0); c.line_to(-280, -90); c.line_to(-230, -90); c.line_to(-200, 0); c.line_to(-230, 90); c.line_to(-280, 90); c.close_path(); fill(c, hx('2A2C30'))
    c.restore()

def mushroom(c, x, y, k, t):
    sh = 150 + 650 * k
    rrect(c, x - 70, y - sh, 140, sh, 40); fill(c, GAS, 0.95)
    random.seed(4)
    for j in range(28):
        a = random.uniform(0, 2 * math.pi); rr = random.uniform(40, 300) * k
        circle(c, x + math.cos(a) * rr * 1.5, y - sh + math.sin(a) * rr * 0.55, 100 * k + 20, random.choice([GAS, hx('6E6458'), hx('B8A890'), hx('D89A5A')]), 0.95)

def scene0(c, t):                 # hook: a bomber over troops in trenches
    field(c, t); trenches(c, t, rows=2, y0=1350)
    bomber(c, lerp(-300, W + 300, (t % 6) / 6), 520, 0.55)
    F.label(c, W / 2, 300, 'СПРАВЖНЯ АТОМНА БОМБА', pop(t, 0.3, 0.3), 58)
    if t > T['only']: F.stamp(c, W / 2, 460, pop(t, T['only'] + 0.6, 0.25), 'І ЦЕ БУЛИ НАВЧАННЯ', RED, 64, -0.05, True)

def scene1(c, t):                 # 14 Sept 1954, Totskoye range
    if t < T['place']:
        dark(c)
        F.typewriter(c, '14 ВЕРЕСНЯ', W / 2, 780, 120, WHITE, t, T['date'] + 0.05, cps=14)
        F.typewriter(c, '1954', W / 2, 980, 220, F.FIRE2, t, T['date'] + 1.0, cps=8)
    else:
        field(c, t)
        F.label(c, W / 2, 330, 'ТОЦЬКИЙ ПОЛІГОН', pop(t, T['place'] + 0.1, 0.3), 70, F.FIRE2)

def scene2(c, t):                 # code name Snowball, Marshal Zhukov
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'НАВЧАННЯ «СНІЖОК»', 200, 620, 54, INK, t, T['code'] + 0.3, cps=20, align='left')
    for k in range(3): rrect(c, 200, 690 + k * 60, 600 - k * 120, 26, 4); fill(c, hx('B9AE96'))
    if t > T['zhukov']: F.typewriter(c, 'КЕРІВНИК: МАРШАЛ ЖУКОВ', 200, 920, 44, INK, t, T['zhukov'] + 0.2, cps=22, align='left')
    F.stamp(c, W / 2, 1140, pop(t, T['code'] + 1.8, 0.22), 'ЦІЛКОМ ТАЄМНО', RED, 74, -0.08)

def scene3(c, t):                 # ~45,000 troops in trenches
    field(c, t, y=900); trenches(c, t, rows=4, n=10, y0=1000)
    v = int(45000 * eo((t - T['n45'] - 0.2) / 2.0))
    rrect(c, W / 2 - 330, 260, 660, 200, 20); fill(c, (0, 0, 0), 0.75)
    text_c(c, f'~{v:,}'.replace(',', ' '), W / 2, 340, 110, F.FIRE2); text_c(c, 'ВІЙСЬКОВИХ', W / 2, 420, 40, WHITE)

def scene4(c, t):                 # Tu-4 drops a ~40 kt bomb
    field(c, t, sky_top=hx('4E6A82'))
    x = lerp(-300, W + 200, (t - T['bomber']) / 4.5); bomber(c, x, 520, 0.7)
    k = clamp((t - T['bomber'] - 1.5) / 3.0)
    if k > 0:
        bx = x - 250 * k; by = 560 + 700 * k * k
        c.save(); c.translate(bx, by); rrect(c, -22, -60, 44, 120, 22); fill(c, hx('1A1A1A')); c.restore()
    F.label(c, W / 2, 300, 'ТУ-4 · ~40 КІЛОТОНН', pop(t, T['bomber'] + 0.5, 0.3), 58, F.FIRE2)

def scene5(c, t):                 # 09:33 — the blast
    if t < T['boom'] + 1.8:
        dark(c); rrect(c, W / 2 - 330, 760, 660, 260, 26); fill(c, hx('161212'))
        text_c(c, '09:33', W / 2, 890, 200, RED)
    else:
        k = eo((t - T['boom'] - 1.8) / 1.5)
        field(c, t, sky_top=hx('8A6A4A'), sky_bot=hx('E8C08A')); mushroom(c, W / 2, 1100, k, t)
        c.set_source_rgba(1, 1, 1, 0.6 * max(0, 1 - (t - T['boom'] - 1.8) / 0.5)); c.paint()

def scene6(c, t):                 # troops ordered forward, through the blast area
    field(c, t, sky_top=hx('8A6A4A'), sky_bot=hx('E8C08A')); mushroom(c, W / 2, 1100, 1.0, t)
    f = clamp((t - T['adv']) / 4.5)
    for k in range(7):
        x = 120 + k * 140; y = lerp(1800, 1350, f) + (k % 2) * 30
        rrect(c, x - 70, y - 50, 140, 60, 10); fill(c, hx('3A4632')); circle(c, x + 30, y - 60, 22, hx('3A4632')); line(c, x + 30, y - 60, x + 110, y - 70, 8, hx('3A4632'))
    F.label(c, W / 2, 300, 'ВПЕРЕД', pop(t, T['adv'] + 1.0, 0.3), 76, F.FIRE2)
    if t > T['through']: F.label(c, W / 2, 430, 'ЧЕРЕЗ РАЙОН ВИБУХУ', pop(t, T['through'] + 0.3, 0.3), 56)

def scene7(c, t):                 # many were not told the bomb was real
    dark(c, hx('1A1A16'))
    c.save(); c.translate(W / 2, 1050); S(c, 3.5); c.move_to(-80, 0); c.curve_to(-80, -110, 80, -110, 80, 0); c.close_path(); fill(c, KHAKI)
    line(c, -90, 0, 90, 0, 6, hx('2A3020')); c.restore()
    text_c(c, '?', W / 2, 650, 260 * min(1, pop(t, T['told'] + 0.6, 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 330, 'НЕ КАЗАЛИ, ЩО БОМБА СПРАВЖНЯ', pop(t, T['told'] + 0.3, 0.3), 48)

def scene8(c, t):                 # Pravda: a few lines, nothing about soldiers
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -420, -520, 840, 1040, 6); fill(c, hx('E8E0CC')); c.restore()
    text_c(c, 'ПРАВДА', W / 2, 470, 100, hx('8A1A1A')); line(c, 140, 540, W - 140, 540, 6, INK)
    for k in range(8): rrect(c, 160, 600 + k * 70, 760 - (k % 3) * 120, 26, 3); fill(c, hx('8A8270'))
    rrect(c, 160, 1180, 360, 120, 4); c.set_line_width(5); c.set_source_rgb(*RED); c.stroke()
    if t > T['nothing']: F.stamp(c, W / 2, 1450, pop(t, T['nothing'] + 0.3, 0.22), 'ПРО СОЛДАТІВ — НІ СЛОВА', RED, 58, -0.05, True)

def scene9(c, t):                 # classified until the USSR collapsed
    dark(c, hx('15110D'))
    yr = int(lerp(1954, 1991, eo((t - T['secret'] - 0.3) / 2.5)))
    c.save(); c.translate(W / 2, 950); c.rotate(0.03)
    rrect(c, -380, -300, 760, 600, 10); fill(c, hx('B9925A')); rrect(c, -380, -360, 260, 80, 10); fill(c, hx('B9925A'))
    text_c(c, '«СНІЖОК» · 1954', 0, -120, 56, INK); c.restore()
    F.stamp(c, W / 2, 1100, 1.0, 'ЗАСЕКРЕЧЕНО', RED, 76, -0.08)
    rrect(c, W / 2 - 220, 300, 440, 150, 20); fill(c, (0, 0, 0), 0.8); text_c(c, str(yr), W / 2, 378, 110, F.FIRE2)

def scene10(c, t):
    scene6(c, t)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'НАВІЩО ЦЕ РОБИЛИ?', W / 2, 700, 78 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['date'], T['code'], T['n45'], T['bomber'], T['boom'], T['adv'], T['told'], T['pravda'], T['secret'], T['ask'], DUR + 1]
HITS = [T['only'] + 0.6, T['boom'] + 1.8, T['nothing'] + 0.3]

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
