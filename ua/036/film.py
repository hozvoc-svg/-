"""Reel ua/036 — Kopachi: village near ChNPP bulldozed and buried after 1986; only the kindergarten remains.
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
T = dict(bur=t_of('Його закопали'), apr=t_of('Квітень'), kop=t_of('Село Копачі'), fall=t_of('Після вибуху'), evac=t_of('Людей'), doz=t_of('а потім до'),
         hut=t_of('Хату за'), mnd=t_of('Замість'), sign=t_of('І на кожному'), und=t_of('Під кожним'), kg=t_of('Стоїть лише'), res=t_of('А жителів'),
         wat=t_of('Згодом'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); PAPER = hx('E8DFC4'); GRASS = hx('5A7A3A'); SOIL = hx('6A5038'); YEL = hx('F0C020')
GY = 1300

def field(c, col=GRASS):
    c.rectangle(0, GY, W, H - GY); fill(c, col)

def house(c, x, y, s=1.0, sink=0.0):
    c.save(); c.translate(x, y + 220 * s * sink); S(c, s)
    c.rectangle(-90, -150, 180, 150); fill(c, hx('E8E0C8')); c.move_to(-110, -150); c.line_to(0, -240); c.line_to(110, -150); c.close_path(); fill(c, hx('8A5A3A'))
    c.rectangle(-35, -110, 70, 60); fill(c, hx('3A5A7A')); c.set_line_width(4); c.set_source_rgb(*hx('E8E0C8')); c.move_to(0, -110); c.line_to(0, -50); c.stroke()
    c.restore()

def mound(c, x, y, s=1.0, sign=False, k=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.move_to(-150, 0); c.curve_to(-100, -130 * k, 100, -130 * k, 150, 0); c.close_path(); fill(c, hx('7A8A4A'))
    if sign:
        c.rectangle(-4, -230, 8, 130); fill(c, hx('3A3A3A'))
        c.move_to(0, -330); c.line_to(60, -230); c.line_to(-60, -230); c.close_path(); fill(c, YEL)
        F.trefoil(c, 0, -262, 24, 1.0, INKC)
    c.restore()

def village(c, t, sink=0.0):
    sky(c, hx('8AB8E0'), hx('E8F0D8')); field(c)
    for k in range(4): circle(c, 120 + k * 280, GY - 60, 70, hx('3A6A2A'))
    for i, x in enumerate([180, 430, 680, 930]): house(c, x, GY + 40 + (i % 2) * 30, 0.9, sink)
    if sink > 0:
        c.rectangle(0, GY + 40, W, H); fill(c, GRASS)
        for i, x in enumerate([180, 430, 680, 930]): mound(c, x, GY + 60 + (i % 2) * 30, 0.9, False, sink)

def bulldozer(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -160, -60, 260, 60, 20); fill(c, hx('2A2A2A'))
    for k in range(5): circle(c, -130 + k * 55, -30, 18, hx('5A5A5A'))
    c.rectangle(-120, -170, 180, 110); fill(c, YEL); c.rectangle(-90, -240, 110, 80); fill(c, YEL); c.rectangle(-75, -225, 80, 50); fill(c, hx('A8C0D0'))
    c.rectangle(100, -130, 20, 110); fill(c, hx('8A7A3A')); c.rectangle(120, -150, 30, 150); fill(c, hx('C8A030'))
    c.restore()

def chnpp(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-150, -120, 300, 120); fill(c, hx('C8C4BC')); c.rectangle(60, -320, 50, 200); fill(c, hx('D8D4CC'))
    for k in range(5): c.rectangle(60, -320 + k * 40, 50, 18); fill(c, RED)
    c.restore()

def calendar(c, x, y, s, mon, day, col=RED, ds=240):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -260, -300, 520, 600, 18); fill(c, WHITE); c.rectangle(-260, -300, 520, 140); fill(c, col)
    text_c(c, mon, 0, -230, 48, WHITE); text_c(c, day, 0, 40, ds, INKC)
    for k in range(2): circle(c, -150 + k * 300, -300, 24, hx('3A3A3A'))
    c.restore()

def scene0(c, t):                 # not destroyed — buried
    village(c, t, sink=eio(clamp((t - T['bur'] - 0.4) / 1.6)))
    topshade(c)
    F.label(c, W / 2, 300, 'ЦЕ СЕЛО НЕ ЗРУЙНУВАЛИ', pop(t, 0.2), 56)
    if t > T['bur']: F.label(c, W / 2, 420, 'ЙОГО ЗАКОПАЛИ', pop(t, T['bur'] + 0.4), 64, WHITE, RED)

def scene1(c, t):                 # April 1986
    c.set_source_rgb(*hx('2A2420')); c.paint()
    calendar(c, W / 2, 980, 0.8 * pop(t, T['apr'] + 0.2, 0.3) + 0.001, 'КВІТЕНЬ', '1986', RED, 170)
    F.label(c, W / 2, 300, 'ЧОРНОБИЛЬ', pop(t, T['apr'] + 0.5), 64, ORANGE)

def scene2(c, t):                 # map: Kopachi near the plant
    c.set_source_rgb(*hx('D8D0B0')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    c.set_line_width(80); c.set_source_rgba(*hx('6A90B8'), 0.9); c.move_to(900, 500); c.curve_to(840, 900, 980, 1200, 880, 1600); c.stroke()
    chnpp(c, 420, 950, 0.9); text_c(c, 'ЧАЕС', 420, 1010, 44, INKC)
    k = pop(t, T['kop'] + 0.3, 0.3)
    circle(c, 560, 1250, 26 * min(1, k) + 1, RED); circle(c, 560, 1250, 55 + 15 * math.sin(t * 5), RED, 0.25)
    if t > T['kop'] + 0.3: F.label(c, 560, 1340, 'КОПАЧІ', k, 50, WHITE, RED)
    c.set_line_width(5); c.set_dash([16, 12]); c.set_source_rgb(*INKC); c.move_to(440, 1000); c.line_to(550, 1220); c.stroke(); c.set_dash([])
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'КІЛЬКА КМ ВІД СТАНЦІЇ', pop(t, T['kop'] + 1.5), 54)

def scene3(c, t):                 # fallout
    sky(c, hx('6A7060'), hx('B8B8A0')); field(c)
    for i, x in enumerate([180, 430, 680, 930]): house(c, x, GY + 40 + (i % 2) * 30, 0.9)
    for k in range(60):
        ph = (t * 0.25 + k / 60) % 1; circle(c, (k * 137) % W + math.sin(t + k) * 20, 500 + ph * 900, 5, (0.8, 1, 0.5), 0.6 * (1 - ph * 0.5))
    F.trefoil(c, 880, 760, 70, 0.9)
    topshade(c)
    F.label(c, W / 2, 300, 'РАДІОАКТИВНІ ОПАДИ', pop(t, T['fall'] + 0.4), 58, WHITE, RED)

def bus(c, x, y):
    rrect(c, x - 180, y - 150, 360, 140, 20); fill(c, hx('E0A030'))
    for k in range(5): c.rectangle(x - 160 + k * 66, y - 130, 50, 50); fill(c, hx('8AB0D0'))
    circle(c, x - 110, y - 10, 26, hx('1A1A1A')); circle(c, x + 110, y - 10, 26, hx('1A1A1A'))

def scene4(c, t):                 # evacuation, then bulldozers
    lt = t - SCENES[4]; sky(c, hx('8AA0B8'), hx('E8DCC0')); field(c)
    for i, x in enumerate([180, 430, 680, 930]): house(c, x, GY + 40 + (i % 2) * 30, 0.9)
    if t < T['doz']:
        bus(c, 540 + lt * 260, GY + 200)
        F.label(c, W / 2, 300, 'ЕВАКУАЦІЯ', pop(t, T['evac'] + 0.2), 64)
    else:
        bulldozer(c, -150 + (t - T['doz']) * 230, GY + 230, 1.1)
        F.label(c, W / 2, 300, 'ЕВАКУАЦІЯ', 1, 64)
        F.label(c, W / 2, 420, 'ПРИЙШЛИ БУЛЬДОЗЕРИ', pop(t, T['doz'] + 1.2), 56, WHITE, RED)
    topshade(c, 520, 0.35)

def scene5(c, t):                 # house by house buried
    lt = t - SCENES[5]; sky(c, hx('8AA0B8'), hx('E8DCC0')); field(c)
    k = eio(clamp(lt / 3.0))
    house(c, 600, GY + 120, 1.6, k * 0.9)
    c.rectangle(0, GY + 120, W, H); fill(c, GRASS)
    mound(c, 600, GY + 130, 1.6, False, k)
    bulldozer(c, 160 + 120 * math.sin(lt * 2), GY + 300, 1.1)
    for j in range(8): circle(c, 330 + j * 20 + math.sin(t * 9 + j) * 10, GY + 180 - j * 6, 22, SOIL, 0.8)
    topshade(c)
    F.label(c, W / 2, 300, 'ХАТУ ЗА ХАТОЮ', pop(t, T['hut'] + 0.3), 62, ORANGE)
    F.label(c, W / 2, 420, 'ПІД ЗЕМЛЮ', pop(t, T['hut'] + 1.6), 62, WHITE, RED)

def scene6(c, t):                 # mounds with radiation signs; under each a house
    sky(c, hx('9AA8B0'), hx('E0DCC8')); field(c)
    if t < T['und']:
        for i, x in enumerate([180, 430, 680, 930]): mound(c, x, GY + 120 + (i % 2) * 40, 1.0, t > T['sign'] + 0.2)
        topshade(c)
        F.label(c, W / 2, 300, 'ЗАМІСТЬ ВУЛИЦЬ — ПАГОРБИ', pop(t, T['mnd'] + 0.3), 52)
        if t > T['sign']: F.label(c, W / 2, 420, 'НА КОЖНОМУ — ЗНАК', pop(t, T['sign'] + 0.2), 56, WHITE, RED)
    else:
        c.rectangle(0, GY + 120, W, H); fill(c, SOIL)
        house(c, 540, GY + 300, 1.1); mound(c, 540, GY + 125, 1.9, True)
        c.set_line_width(4); c.set_dash([14, 10]); c.set_source_rgba(1, 1, 1, 0.6); c.move_to(0, GY + 122); c.line_to(W, GY + 122); c.stroke(); c.set_dash([])
        topshade(c)
        F.label(c, W / 2, 300, 'ПІД КОЖНИМ — БУДИНОК', pop(t, T['und'] + 0.3), 54, WHITE, RED)

def kindergarten(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-300, -260, 600, 260); fill(c, hx('B8604A'))
    for k in range(5):
        c.rectangle(-260 + k * 110, -210, 70, 90); fill(c, hx('2A2A30'))
    c.rectangle(-40, -110, 80, 110); fill(c, hx('2A2A30'))
    c.rectangle(-320, -290, 640, 30); fill(c, hx('6A6A6A'))
    c.restore()

def scene7(c, t):                 # only the kindergarten stands
    sky(c, hx('9AA8B0'), hx('E0DCC8')); field(c)
    for i, x in enumerate([120, 960]): mound(c, x, GY + 140, 0.8, True)
    kindergarten(c, 540, GY + 120, 1.0)
    topshade(c)
    F.label(c, W / 2, 300, 'ВЦІЛІВ ДИТСАДОК', pop(t, T['kg'] + 0.6), 60, ORANGE)
    F.label(c, W / 2, 420, 'І ЩЕ ОДНА БУДІВЛЯ', pop(t, T['kg'] + 2.4), 54)

def scene8(c, t):                 # residents resettled far away
    lt = t - SCENES[8]; c.set_source_rgb(*hx('2A2420')); c.paint()
    c.save(); c.translate(380 + lt * 60, 1100); rrect(c, -150, -110, 300, 220, 18); fill(c, hx('8A5A3A'))
    c.rectangle(-150, -20, 300, 14); fill(c, hx('5A3A2A')); c.set_line_width(14); c.set_source_rgb(*hx('3A2A1A')); c.arc(0, -110, 50, math.pi, 2 * math.pi); c.stroke(); c.restore()
    c.set_line_width(14); c.set_source_rgb(*ORANGE); c.set_dash([30, 20]); c.move_to(600, 1100); c.line_to(950, 1100); c.stroke(); c.set_dash([])
    c.move_to(980, 1100); c.line_to(930, 1060); c.line_to(930, 1140); c.close_path(); fill(c, ORANGE)
    F.label(c, W / 2, 300, 'ЖИТЕЛІВ ПЕРЕСЕЛИЛИ', pop(t, T['res'] + 0.3), 58)
    F.label(c, W / 2, 420, 'ДАЛЕКО ВІД ДОМУ', pop(t, T['res'] + 1.6), 58, WHITE, RED)

def scene9(c, t):                 # groundwater risk
    c.set_source_rgb(*hx('8AA0B8')); c.paint()
    c.rectangle(0, 900, W, H - 900); fill(c, SOIL)
    c.rectangle(0, 1300, W, 300); fill(c, hx('3A6A9A'), 0.85)
    house(c, 540, 1120, 1.2); mound(c, 540, 905, 1.6, True)
    for k in range(10):
        ph = (t * 0.4 + k / 10) % 1; circle(c, 460 + (k % 5) * 40, 1130 + ph * 200, 8, (0.7, 1, 0.4), 0.8 * (1 - ph))
    for k in range(14):
        xx = (k * 83 + t * 50) % (W + 80) - 40; c.rectangle(xx, 1340 + (k % 4) * 60, 50, 4); fill(c, WHITE, 0.3)
    topshade(c)
    F.label(c, W / 2, 300, 'ЗГОДОМ ПОПЕРЕДЖАЛИ', pop(t, T['wat'] + 0.3), 56)
    F.label(c, W / 2, 420, 'ҐРУНТОВІ ВОДИ', pop(t, T['wat'] + 2.0), 60, WHITE, RED)

def scene10(c, t):                # question + subscribe
    sky(c, hx('9AA8B0'), hx('E0DCC8')); field(c)
    for i, x in enumerate([180, 430, 680, 930]): mound(c, x, GY + 120 + (i % 2) * 40, 1.0, True)
    c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'КОПАЧІ · 1986', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧИ ПРАВИЛЬНО', W / 2, 640, 86 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    text_c(c, 'ЦЕ БУЛО?', W / 2, 745, 86 * min(1, pop(t, T['ask'] + 0.2, 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 880, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 1020, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1150, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['apr'], T['kop'], T['fall'], T['evac'], T['hut'], T['mnd'], T['kg'], T['res'], T['wat'], T['ask'], DUR + 1]
HITS = [T['bur'] + 0.4, T['fall'] + 0.4, T['doz'] + 1.2, T['hut'] + 1.6, T['sign'] + 0.2, T['wat'] + 2.0]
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
