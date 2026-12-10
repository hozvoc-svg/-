"""Reel ua/016 — Prydniprovsky Chemical Plant, Kamianske: Soviet uranium processing and ~40 Mt of radioactive tailings beside the city. No harmed people on screen.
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
T = dict(once=t_of('І колись'), year=t_of('Тисяча'), city=t_of('Дніпродзержинськ'), plant=t_of('Тут запускають'), half=t_of('За деякими'),
         secret=t_of('Робота заводу'), dump=t_of('Відходи звалюють'), pits=t_of('Це відкриті'), n40=t_of('За сорок'), stop=t_of('На початку'),
         stay=t_of('А відходи'), radon=t_of('Вони виділяють'), water=t_of('А небезпечні'), dnipro=t_of('І все це'), iaea=t_of('Сьогодні'),
         ask=t_of('А ви знали'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; GLOW = hx('9BFF4A'); SLUDGE = hx('5E6B3A')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def sky(c, top=hx('2A3442'), bot=hx('8A8A78')):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def city(c, y=1000, col=hx('1C2028'), lit=True):
    random.seed(7); x = 0
    while x < W:
        w = random.randint(90, 170); h = random.randint(180, 480)
        rrect(c, x, y - h, w - 10, h + 40, 4); fill(c, col)
        if lit:
            for r in range(int(h / 60)):
                for q in range(int((w - 30) / 40)):
                    if random.random() < 0.45: c.rectangle(x + 14 + q * 40, y - h + 20 + r * 60, 18, 26); fill(c, hx('E8C870'), 0.8)
        x += w

def ground(c, y=1000, col=hx('3E3A2A')):
    c.rectangle(0, y, W, H - y); fill(c, col)

def pit(c, x, y, w, h, t, glow=0.6):
    c.save(); c.translate(x, y); c.scale(w / 2, h / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, SLUDGE)
    c.save(); c.translate(x, y); c.scale(w / 2 * 0.8, h / 2 * 0.7); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    fill(c, GLOW, glow * (0.55 + 0.25 * math.sin(t * 3 + x)))

def factory(c, x, y, s, t, smoke=True):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -360, -260, 720, 260, 6); fill(c, hx('3A3C40'))
    for k in range(5): c.move_to(-360 + k * 144, -260); c.line_to(-288 + k * 144, -330); c.line_to(-216 + k * 144, -260); c.close_path(); fill(c, hx('34363A'))
    for k, cx in enumerate([-250, -120, 210]):
        rrect(c, cx - 28, -620, 56, 380, 6); fill(c, hx('4A4A4C'))
        for b in range(3): c.rectangle(cx - 28, -600 + b * 120, 56, 22); fill(c, hx('A8322A'))
        if smoke:
            for j in range(6):
                ph = (t * 0.6 + j / 6 + k * 0.3) % 1
                circle(c, cx + 60 * ph, -640 - 260 * ph, 30 + 60 * ph, hx('8A8A84'), 0.5 * (1 - ph))
    for k in range(8): c.rectangle(-320 + k * 85, -170, 40, 60); fill(c, hx('E8C870'), 0.7)
    c.restore()

def barrel(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -60, -90, 120, 180, 14); fill(c, hx('C8A21A'))
    for yy in (-50, 50): line(c, -60, yy, 60, yy, 6, hx('8A6E10'))
    circle(c, 0, 0, 34, hx('1A1A1A'))
    for a in (0, 2.094, 4.189):
        c.move_to(0, 0); c.arc(0, 0, 30, a - 0.5, a + 0.5); c.close_path(); fill(c, hx('C8A21A'))
    circle(c, 0, 0, 8, hx('C8A21A')); c.restore()

def scene0(c, t):                 # hook: glowing pits beside a city
    sky(c); city(c, 1000); ground(c, 1000)
    pit(c, 300, 1350, 520, 220, t); pit(c, 800, 1600, 460, 200, t)
    F.label(c, W / 2, 300, 'ДЕСЯТКИ МІЛЬЙОНІВ ТОНН', pop(t, 0.3, 0.3), 60)
    F.label(c, W / 2, 420, 'РАДІОАКТИВНИХ ВІДХОДІВ', pop(t, 0.9, 0.3), 56, GLOW)
    if t > T['once']: F.stamp(c, W / 2, 620, pop(t, T['once'] + 0.5, 0.25), 'ЗАБОРОНЕНА ТЕМА', RED, 66, -0.05, True)

def scene1(c, t):                 # 1948, Dniprodzerzhynsk
    if t < T['city']:
        dark(c); F.typewriter(c, '1948', W / 2, 980, 240, F.FIRE2, t, T['year'] + 0.1, cps=8)
    else:
        sky(c, hx('3A4656'), hx('B8B098')); city(c, 1150); ground(c, 1150)
        F.label(c, W / 2, 330, 'ДНІПРОДЗЕРЖИНСЬК', pop(t, T['city'] + 0.1, 0.3), 70, F.FIRE2)
        F.label(c, W / 2, 460, "НИНІ — КАМ'ЯНСЬКЕ", pop(t, T['city'] + 1.0, 0.3), 54)

def scene2(c, t):                 # secret plant processes uranium ore
    sky(c, hx('2A3038'), hx('6A6458')); ground(c, 1300, hx('2E2B22'))
    factory(c, W / 2, 1300, 1.25, t)
    for k in range(4): barrel(c, 200 + k * 230, 1560 + (k % 2) * 40, 0.9 * min(1, pop(t, T['plant'] + 2.5 + k * 0.25, 0.25)) + 0.001)
    F.label(c, W / 2, 300, 'СЕКРЕТНИЙ ЗАВОД', pop(t, T['plant'] + 0.2, 0.3), 70, F.FIRE2)
    F.label(c, W / 2, 420, 'УРАНОВА РУДА', pop(t, T['plant'] + 2.0, 0.3), 54)

def scene3(c, t):                 # more than half of Soviet weapons yellowcake
    dark(c, hx('121410'))
    k = eo((t - T['half'] - 0.3) / 2.0)
    c.arc(W / 2, 950, 330, 0, 2 * math.pi); fill(c, hx('2A2C26'))
    c.move_to(W / 2, 950); c.arc(W / 2, 950, 330, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.55 * k); c.close_path(); fill(c, hx('E8C21A'))
    text_c(c, '> 1/2', W / 2, 990, 130, WHITE)
    F.label(c, W / 2, 380, 'УРАНОВОГО КОНЦЕНТРАТУ', pop(t, T['half'] + 0.6, 0.3), 54, hx('E8C21A'))
    F.label(c, W / 2, 1450, 'ДЛЯ РАДЯНСЬКОЇ ЗБРОЇ', pop(t, T['half'] + 2.5, 0.3), 56)

def scene4(c, t):                 # classified, nothing in newspapers
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'ПРИДНІПРОВСЬКИЙ', 200, 620, 54, INK, t, T['secret'] + 0.2, cps=20, align='left')
    F.typewriter(c, 'ХІМІЧНИЙ ЗАВОД', 200, 690, 54, INK, t, T['secret'] + 1.0, cps=20, align='left')
    for k in range(4): rrect(c, 200, 770 + k * 60, 600 - k * 110, 26, 4); fill(c, hx('B9AE96'))
    F.stamp(c, W / 2, 1140, pop(t, T['secret'] + 1.6, 0.22), 'ЦІЛКОМ ТАЄМНО', RED, 74, -0.08)
    if t > T['secret'] + 2.6: F.label(c, W / 2, 1500, 'У ГАЗЕТАХ — НІ СЛОВА', pop(t, T['secret'] + 2.6, 0.3), 56)

def scene5(c, t):                 # waste dumped right next to the city, open pits
    sky(c, hx('3A4252'), hx('9A9480')); city(c, 900, hx('262A32')); ground(c, 900)
    pit(c, 330, 1250, 560 * min(1, pop(t, T['dump'] + 0.5, 0.4)) + 1, 240, t, 0.45)
    pit(c, 780, 1520, 520 * min(1, pop(t, T['dump'] + 1.2, 0.4)) + 1, 220, t, 0.45)
    f = ((t - T['dump']) / 3.0) % 1
    c.save(); c.translate(lerp(-200, W + 200, f), 1050); rrect(c, -110, -70, 220, 80, 10); fill(c, hx('6A5A2A')); rrect(c, 60, -110, 70, 120, 8); fill(c, hx('4A4A40'))
    circle(c, -70, 20, 26, hx('111111')); circle(c, 80, 20, 26, hx('111111')); c.restore()
    F.label(c, W / 2, 300, 'ПРЯМО ПОРУЧ', pop(t, T['dump'] + 0.2, 0.3), 70, F.FIRE2)
    if t > T['pits']: F.label(c, W / 2, 1780, 'ВІДКРИТІ ХВОСТОСХОВИЩА', pop(t, T['pits'] + 0.1, 0.3), 54, GLOW)

def scene6(c, t):                 # ~40 million tonnes
    dark(c, hx('10120E'))
    n = int(40 * eo((t - T['n40'] - 0.3) / 2.2))
    for k in range(min(n, 40)):
        barrel(c, 140 + (k % 8) * 115, 1480 - (k // 8) * 160, 0.62)
    rrect(c, W / 2 - 400, 260, 800, 230, 20); fill(c, (0, 0, 0), 0.8)
    text_c(c, f'~{n} 000 000', W / 2, 360, 100, GLOW); text_c(c, 'ТОНН', W / 2, 450, 46, WHITE)
    F.label(c, W / 2, 640, 'ЗА 40 РОКІВ', pop(t, T['n40'] + 0.2, 0.3), 56)

def scene7(c, t):                 # plant stops, the waste stays
    sky(c, hx('1E222A'), hx('5A5650')); ground(c, 1300, hx('2E2B22'))
    factory(c, W / 2, 1300, 1.25, t, smoke=False)
    c.set_source_rgba(0, 0, 0, 0.45); c.paint()
    pit(c, W / 2, 1600, 760, 260, t, 0.8)
    F.label(c, W / 2, 300, 'ЗАВОД ЗУПИНЕНО', pop(t, T['stop'] + 0.6, 0.3), 66)
    if t > T['stay']: F.stamp(c, W / 2, 470, pop(t, T['stay'] + 0.3, 0.22), 'ВІДХОДИ ЛИШИЛИСЬ', RED, 64, -0.05, True)

def scene8(c, t):                 # radon + groundwater
    dark(c, hx('14120E'))
    if t < T['water']:
        ground(c, 1150, hx('3E3A2A')); pit(c, W / 2, 1150, 780, 200, t, 0.7)
        for j in range(26):
            ph = (t * 0.35 + j / 26) % 1; x = W / 2 + 330 * math.sin(j * 2.4) + 30 * math.sin(t * 2 + j)
            circle(c, x, 1100 - 700 * ph, 14 + 26 * ph, GLOW, 0.55 * (1 - ph))
        F.label(c, W / 2, 300, 'РАДІОАКТИВНИЙ ГАЗ', pop(t, T['radon'] + 0.2, 0.3), 58)
        text_c(c, 'РАДОН', W / 2, 600, 150 * min(1, pop(t, T['radon'] + 1.4, 0.35)) + 1, GLOW)
    else:
        c.rectangle(0, 600, W, 1320); fill(c, hx('4A3E2C'))
        for k in range(5): c.rectangle(0, 760 + k * 120, W, 6); fill(c, hx('3A3022'))
        c.rectangle(0, 1380, W, 260); fill(c, hx('2A5A8A'))
        pit(c, W / 2, 620, 700, 140, t, 0.7)
        k = eo((t - T['water'] - 0.3) / 2.5)
        for j in range(9):
            x = W / 2 - 280 + j * 70; line(c, x, 640, x + 20 * math.sin(j), 640 + 760 * k, 14, GLOW, 0.5)
        F.label(c, W / 2, 300, 'ҐРУНТОВІ ВОДИ', pop(t, T['water'] + 0.8, 0.3), 64, hx('7AC8FF'))

def scene9(c, t):                 # on the Dnipro bank
    sky(c, hx('2E3A4E'), hx('A8A898'))
    c.move_to(0, 1200)
    for x in range(0, W + 40, 40): c.line_to(x, 1200 + 30 * math.sin(x * 0.006 + t))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('2A5A8A'))
    city(c, 1100, hx('20242C')); c.rectangle(0, 1100, W, 100); fill(c, hx('3E3A2A'))
    pit(c, 820, 1150, 300, 90, t, 0.8)
    F.label(c, W / 2, 330, 'НА БЕРЕЗІ ДНІПРА', pop(t, T['dnipro'] + 0.3, 0.3), 72, F.FIRE2)

def scene10(c, t):                # IAEA experts today
    sky(c, hx('2A3442'), hx('8A8A78')); ground(c, 1100); pit(c, W / 2, 1450, 800, 300, t, 0.5)
    c.save(); c.translate(W / 2, 950); S(c, 1.6)
    rrect(c, -120, -200, 240, 320, 26); fill(c, hx('E8C21A')); rrect(c, -90, -170, 180, 110, 10); fill(c, hx('1A2A1A'))
    v = 0.35 + 0.15 * math.sin(t * 7); text_c(c, f'{v:.2f}', 0, -100, 60, GLOW)
    circle(c, -50, 40, 26, hx('2A2A2A')); circle(c, 50, 40, 26, hx('2A2A2A')); c.restore()
    F.label(c, W / 2, 300, 'ЕКСПЕРТИ МАГАТЕ', pop(t, T['iaea'] + 0.5, 0.3), 70, F.FIRE2)
    F.label(c, W / 2, 420, 'СЬОГОДНІ', pop(t, T['iaea'] + 0.1, 0.3), 52)

def scene11(c, t):
    scene0(c, T['once'] - 0.1)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 700, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['year'], T['plant'], T['half'], T['secret'], T['dump'], T['n40'], T['stop'], T['radon'], T['dnipro'], T['iaea'], T['ask'], DUR + 1]
HITS = [T['once'] + 0.5, T['secret'] + 1.6, T['stay'] + 0.3]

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
