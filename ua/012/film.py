"""Reel ua/012 — Stebnyk 1983: brine reservoir dam fails, millions of m3 of brine poison the Dniester. No harmed people.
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
T = dict(sep=t_of('Вересень'), steb=t_of('Стебник'), plant=t_of('Тут працює'), waste=t_of('Відходи'), brine=t_of('Це концентрована'),
         fail=t_of('І одного'), vol=t_of('За деякими'), salty=t_of('Вода в'), fish=t_of('Риба'), odesa=t_of('А нижче'), papers=t_of('Радянські'),
         time=t_of('Зате'), risk=t_of('І ризик'), today=t_of('Такі сховища'), ask=t_of('Як думаєте'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
RIVER = hx('2E6A86'); BRINE = hx('C9D6C2'); BRINE2 = hx('9FB59A'); EARTH = hx('6A5638')
S = F.S
UA = [(22.1, 48.4), (22.9, 49.0), (22.6, 49.6), (23.9, 50.4), (24.1, 50.9), (23.6, 51.5), (25.3, 51.9), (27.2, 51.6), (28.6, 51.4), (30.2, 51.5),
      (30.6, 51.3), (31.8, 52.1), (33.2, 52.3), (34.4, 51.8), (34.2, 51.2), (35.3, 51.0), (35.6, 50.4), (37.4, 50.4), (38.2, 50.0), (40.0, 49.6),
      (40.2, 48.9), (39.7, 48.0), (38.8, 47.8), (38.2, 47.1), (37.4, 46.9), (35.9, 46.6), (35.0, 46.1), (35.5, 45.4), (36.6, 45.4), (35.3, 44.6),
      (33.6, 44.4), (32.5, 45.4), (33.5, 45.9), (31.7, 46.3), (30.8, 46.5), (30.0, 45.8), (29.6, 45.3), (28.2, 45.5), (28.9, 46.5), (30.1, 46.4),
      (29.6, 47.0), (29.1, 47.9), (27.5, 48.5), (26.6, 48.3), (24.9, 47.7), (23.1, 48.0)]
DNI = [(23.4, 49.35), (24.0, 49.25), (24.7, 49.12), (25.4, 48.85), (25.75, 48.65), (26.5, 48.52), (27.4, 48.48), (27.9, 48.3), (28.6, 47.8),
       (29.2, 47.3), (29.5, 46.85), (29.9, 46.5), (30.3, 46.2)]

def P(lon, lat, k=46, cx=W / 2, cy=900): return cx + (lon - 31) * k, cy + (48.5 - lat) * k * 1.45

def ua_map(c, t, river_k=1.0, salt=0.0, pins=()):
    c.set_source_rgb(*hx('0E1116')); c.paint()
    c.move_to(*P(*UA[0]))
    for p in UA[1:]: c.line_to(*P(*p))
    c.close_path(); c.set_source_rgb(*hx('2A3340')); c.fill_preserve(); c.set_line_width(4); c.set_source_rgb(*hx('8FA0B4')); c.stroke()
    n = max(2, int(len(DNI) * river_k))
    c.move_to(*P(*DNI[0]))
    for p in DNI[1:n]: c.line_to(*P(*p))
    c.set_line_width(10); c.set_source_rgb(*RIVER); c.stroke()
    if salt > 0:
        m = max(2, int(len(DNI) * salt)); c.move_to(*P(*DNI[0]))
        for p in DNI[1:m]: c.line_to(*P(*p))
        c.set_line_width(12); c.set_source_rgb(*BRINE); c.stroke()
    for i, (lon, lat, txt, t0) in enumerate(pins):
        F.pin(c, *P(lon, lat), pop(t, t0, 0.35), txt)

def night_river(c, t, white=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('05070D')); g.add_color_stop_rgb(1, *hx('141A26')); c.set_source(g); c.paint()
    random.seed(2)
    for k in range(80): circle(c, random.uniform(0, W), random.uniform(0, 800), random.uniform(1, 2.5), WHITE, 0.4)
    c.move_to(0, 1050); c.curve_to(300, 980, 700, 1120, W, 1020); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('1A2016'))
    col = [lerp(a, b, white) for a, b in zip(RIVER, BRINE)]
    c.move_to(0, 1250); c.curve_to(350, 1180, 700, 1380, W, 1260); c.line_to(W, 1600); c.curve_to(700, 1700, 350, 1520, 0, 1640); c.close_path(); fill(c, col)
    for k in range(8):
        y = 1300 + k * 40; line(c, (k * 140 + t * 60) % W, y + 30, (k * 140 + t * 60) % W + 120, y + 30, 4, WHITE, 0.15)

def factory(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('7E8A96')); g.add_color_stop_rgb(1, *hx('C9C2B0')); c.set_source(g); c.paint()
    rrect(c, 0, 1350, W, 570, 0); fill(c, hx('5A5240'))
    rrect(c, 140, 900, 520, 450, 6); fill(c, hx('4A4A50'))
    for k in range(3): rrect(c, 180 + k * 150, 600 - k * 40, 70, 300 + k * 40, 4); fill(c, hx('3A3A40')); F.smoke(c, 215 + k * 150, 560 - k * 40, t + k, n=5, a=0.4)
    c.set_line_width(10); c.set_source_rgb(*hx('2A2A2E'))
    c.move_to(760, 1350); c.line_to(830, 700); c.line_to(900, 1350); c.stroke(); circle(c, 830, 720, 50, hx('2A2A2E'))
    for k in range(3):
        c.move_to(700 + k * 120, 1350); c.line_to(760 + k * 120, 1230); c.line_to(820 + k * 120, 1350); fill(c, hx('E8E4DA'))

def reservoir(c, t, crack=0.0, breach=0.0, level=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('6F8796')); g.add_color_stop_rgb(1, *hx('B9B4A0')); c.set_source(g); c.paint()
    rrect(c, 0, 1150, W, 770, 0); fill(c, hx('6A6A48'))
    by = 1150 - 380 * level * (1 - 0.7 * breach)
    rrect(c, 0, by, 620, 1150 - by + 2, 0); fill(c, BRINE); rrect(c, 0, by, 620, 20, 0); fill(c, WHITE, 0.4)
    c.move_to(600, 1150); c.line_to(650, 700); c.line_to(760, 700); c.line_to(860, 1150); c.close_path(); fill(c, EARTH)
    if crack > 0:
        random.seed(6)
        for k in range(8):
            y0 = random.uniform(760, 1100); line(c, 660 + (y0 - 700) * 0.1, y0, 660 + (y0 - 700) * 0.1 + 160 * crack, y0 + random.uniform(-60, 60) * crack, 5, hx('2A1E12'))
    if breach > 0:
        c.move_to(640, 1150); c.line_to(680, 820); c.line_to(740, 820); c.line_to(800, 1150); c.close_path(); fill(c, BRINE)
        c.move_to(700, 1150)
        for k in range(12): c.line_to(800 + k * 30 * (1 + breach * 3), 1150 + 40 * math.sin(k + t * 6))
        c.line_to(W, 1350); c.line_to(700, 1350); c.close_path(); fill(c, BRINE, 0.9)

def scene0(c, t):                 # hook: the river turns white overnight
    night_river(c, t, white=clamp((t - 1.0) / 2.0))
    F.label(c, W / 2, 330, 'ЗА ОДНУ НІЧ', pop(t, 0.3, 0.3), 76)
    F.stamp(c, W / 2, 520, pop(t, 2.6, 0.25), 'РІЧКУ ОТРУЇЛИ', RED, 84, -0.05, True)

def scene1(c, t):                 # Sept 1983, Stebnyk
    if t < T['steb']:
        c.set_source_rgb(*hx('0B0A09')); c.paint()
        F.typewriter(c, 'ВЕРЕСЕНЬ', W / 2, 780, 120, WHITE, t, T['sep'] + 0.05, cps=14)
        F.typewriter(c, '1983', W / 2, 980, 220, F.FIRE2, t, T['sep'] + 0.9, cps=8)
    else:
        ua_map(c, t, pins=[(23.55, 49.3, 'СТЕБНИК', T['steb'] + 0.1)])

def scene2(c, t):                 # potash plant
    factory(c, t)
    F.label(c, W / 2, 330, 'КАЛІЙНИЙ КОМБІНАТ', pop(t, T['plant'] + 0.3, 0.3), 64)
    F.label(c, W / 2, 450, 'СОЛІ ДЛЯ ДОБРИВ', pop(t, T['plant'] + 2.4, 0.3), 52, F.FIRE2)

def scene3(c, t):                 # the waste reservoir behind a dam: brine
    reservoir(c, t)
    F.label(c, W / 2, 330, 'СХОВИЩЕ ЗА ДАМБОЮ', pop(t, T['waste'] + 0.6, 0.3), 60)
    if t > T['brine']: F.label(c, 310, 900, 'РОПА', pop(t, T['brine'] + 0.4, 0.3), 80, INK, WHITE)

def scene4(c, t):                 # the dam fails
    k = clamp((t - T['fail'] - 0.8) / 1.2)
    reservoir(c, t, crack=min(1, k * 2), breach=max(0, k * 2 - 1))
    F.stamp(c, W / 2, 380, pop(t, T['fail'] + 1.5, 0.22), 'ДАМБА НЕ ВИТРИМАЛА', RED, 66, -0.05, True)

def scene5(c, t):                 # ~5 million m3 into the river
    reservoir(c, t, crack=1.0, breach=1.0, level=lerp(1.0, 0.2, clamp((t - T['vol']) / 4)))
    v = lerp(0, 5, eo((t - T['vol'] - 0.8) / 2.5))
    rrect(c, W / 2 - 330, 260, 660, 220, 20); fill(c, (0, 0, 0), 0.75)
    text_c(c, f'~{v:.1f} МЛН М³'.replace('.', ','), W / 2, 350, 96, BRINE); text_c(c, 'ЗА ДЕЯКИМИ ОЦІНКАМИ', W / 2, 440, 34, WHITE)

def scene6(c, t):                 # the river turns salty, fish die for hundreds of km
    if t < T['fish']:
        ua_map(c, t, salt=eo((t - T['salty']) / 2.0) * 0.7)
        F.label(c, W / 2, 330, 'ДНІСТЕР СТАЄ СОЛОНИМ', pop(t, T['salty'] + 0.3, 0.3), 60, BRINE)
    else:
        night_river(c, t, white=1.0)
        random.seed(8)
        for k in range(14):
            x = (random.uniform(0, W) + t * 40) % W; y = random.uniform(1300, 1560)
            c.save(); c.translate(x, y); c.rotate(math.pi); c.scale(1, 0.5)
            c.move_to(-50, 0); c.curve_to(-20, -40, 30, -40, 50, 0); c.curve_to(30, 40, -20, 40, -50, 0); fill(c, hx('B8C2C8'))
            c.move_to(50, 0); c.line_to(80, -25); c.line_to(80, 25); c.close_path(); fill(c, hx('B8C2C8')); c.restore()
        F.label(c, W / 2, 330, 'СОТНІ КІЛОМЕТРІВ', pop(t, T['fish'] + 0.8, 0.3), 64, F.FIRE2)

def scene7(c, t):                 # Odesa takes water from the Dniester downstream
    ua_map(c, t, salt=0.7, pins=[(30.73, 46.48, 'ОДЕСА', T['odesa'] + 1.2)])
    F.label(c, W / 2, 330, 'ВОДА ДЛЯ ОДЕСИ', pop(t, T['odesa'] + 1.8, 0.3), 60, F.FIRE2)

def scene8(c, t):                 # Soviet papers almost silent
    c.set_source_rgb(*hx('15110D')); c.paint()
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -420, -520, 840, 1040, 6); fill(c, hx('E8E0CC')); c.restore()
    text_c(c, 'ГАЗЕТА', W / 2, 470, 90, INK); line(c, 140, 540, W - 140, 540, 6, INK)
    for k in range(6):
        rrect(c, 160, 600 + k * 80, 360, 30, 3); fill(c, hx('8A8270'))
    rrect(c, 560, 600, 360, 460, 3); c.set_line_width(4); c.set_source_rgb(*hx('8A8270')); c.stroke()
    F.stamp(c, W / 2 + 120, 830, pop(t, T['papers'] + 1.0, 0.22), 'НІ СЛОВА', RED, 70, -0.08)

def scene9(c, t):                 # an American magazine wrote about it
    c.set_source_rgb(*hx('0E0D10')); c.paint()
    s = pop(t, T['time'] + 0.4, 0.35)
    c.save(); c.translate(W / 2, 900); S(c, s); c.rotate(0.03)
    rrect(c, -330, -460, 660, 920, 6); fill(c, hx('F2EEE4')); rrect(c, -330, -460, 660, 920, 6); c.set_line_width(36); c.set_source_rgb(*RED); c.stroke()
    text_c(c, 'ЖУРНАЛ · США · 1983', 0, -340, 40, INK)
    c.move_to(-260, 80); c.curve_to(-100, 0, 100, 160, 260, 60); c.set_line_width(40); c.set_source_rgb(*BRINE2); c.stroke()
    for k in range(4): rrect(c, -260, 220 + k * 50, 520 - k * 60, 22, 3); fill(c, hx('8A8270'))
    c.restore()
    F.label(c, W / 2, 330, 'ПИСАЛИ В США', pop(t, T['time'] + 1.2, 0.3), 64, F.FIRE2)

def scene10(c, t):                # the risk remains today
    reservoir(c, t, level=0.9)
    c.save(); c.translate(860, 600); c.move_to(0, -130); c.line_to(120, 90); c.line_to(-120, 90); c.close_path(); fill(c, hx('FFD23F'))
    text_c(c, '!', 0, 30, 140, INK); c.restore(); line(c, 860, 690, 860, 1150, 10, hx('4A4A4A'))
    F.label(c, W / 2, 330, 'РИЗИК НІКУДИ НЕ ЗНИК', pop(t, T['risk'] + 0.3, 0.3), 58, F.FIRE2)
    if t > T['today']: F.label(c, W / 2, 450, 'СХОВИЩА Є Й СЬОГОДНІ', pop(t, T['today'] + 0.3, 0.3), 52)

def scene11(c, t):
    night_river(c, t, white=1.0)
    c.set_source_rgba(0, 0, 0, 0.62 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'ЧОМУ ПРО ЦЕ МОВЧАЛИ?', W / 2, 700, 62 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['sep'], T['plant'], T['waste'], T['fail'], T['vol'], T['salty'], T['odesa'], T['papers'], T['time'], T['risk'], T['ask'], DUR + 1]
HITS = [2.6, T['fail'] + 1.5, T['papers'] + 1.0]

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
