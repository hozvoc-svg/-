"""Reel ua/014 — 1979 mid-air collision over Dniprodzerzhynsk; FC Pakhtakor lost; every top club gave players. No harmed people on screen.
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
T = dict(team=t_of('В одному'), date=t_of('Одинадцяте'), sky=t_of('Небо над'), two=t_of('Два пасажирські'), atc=t_of('Диспетчери'),
         radio=t_of('Але через'), hit=t_of('Літаки зіткнулися'), board=t_of('На борту'), top=t_of('Команда вищої'), players=t_of('Гравці'),
         total=t_of('А загалом'), gone=t_of('Команди більше'), then=t_of('І тоді'), clubs=t_of('Кожен клуб'), rebuilt=t_of('Команду зібрали'),
         field=t_of('І вона'), ask=t_of('А ви чули'), more=t_of('Більше засекречених'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; PAKH = hx('1E7A3A'); SKY1 = hx('3E7CB8'); SKY2 = hx('A9CBE6')
S = F.S

def sky(c, dark=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *[lerp(a, b, dark) for a, b in zip(SKY1, hx('1A2030'))]); g.add_color_stop_rgb(1, *[lerp(a, b, dark) for a, b in zip(SKY2, hx('3A4050'))])
    c.set_source(g); c.paint()
    for k in range(5):
        x = (k * 260 + 80) % W; y = 1300 + (k % 3) * 160
        for j in range(4): circle(c, x + j * 60, y + (j % 2) * 20, 60 + j * 8, WHITE, 0.6 * (1 - dark))

def plane(c, x, y, s, flip=False, col=hx('E8E8EC')):
    c.save(); c.translate(x, y); S(c, s)
    if flip: c.scale(-1, 1)
    rrect(c, -260, -32, 520, 64, 32); fill(c, col)
    c.move_to(250, -30); c.curve_to(300, -20, 300, 20, 250, 30); fill(c, col)
    c.move_to(-40, 0); c.line_to(-140, 150); c.line_to(-80, 150); c.line_to(40, 0); c.close_path(); fill(c, hx('B8BCC4'))
    c.move_to(-220, -20); c.line_to(-280, -140); c.line_to(-230, -140); c.line_to(-170, -20); c.close_path(); fill(c, hx('B8BCC4'))
    for k in range(9): circle(c, -150 + k * 40, -6, 8, hx('3A4A60'))
    line(c, -250, 14, 240, 14, 5, hx('2A5AA0'))
    c.restore()

def jersey(c, x, y, s, num, col=PAKH):
    c.save(); c.translate(x, y); S(c, s)
    c.move_to(-60, -100); c.line_to(-110, -70); c.line_to(-90, -20); c.line_to(-60, -40); c.line_to(-60, 100); c.line_to(60, 100); c.line_to(60, -40)
    c.line_to(90, -20); c.line_to(110, -70); c.line_to(60, -100); c.curve_to(30, -80, -30, -80, -60, -100); c.close_path(); fill(c, col)
    text_c(c, str(num), 0, 20, 70, WHITE); c.restore()

def ball(c, x, y, r):
    circle(c, x, y, r, WHITE)
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2; circle(c, x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6, r * 0.18, INK)
    circle(c, x, y, r * 0.25, INK)

def scene0(c, t):                 # hook: two planes in the sky over Ukraine
    sky(c)
    plane(c, lerp(-200, 230, eo(t / 4)), 820, 0.55)
    plane(c, lerp(W + 200, 850, eo(t / 4)), 820, 0.55, flip=True)
    F.label(c, W / 2, 330, 'ДВА ЛІТАКИ', pop(t, 0.3, 0.3), 70)
    if t > T['team']:
        ball(c, W / 2, 1300, 90 * min(1, pop(t, T['team'] + 0.4, 0.35)))
        F.label(c, W / 2, 470, 'І ЦІЛА ФУТБОЛЬНА КОМАНДА', pop(t, T['team'] + 0.6, 0.3), 54, F.FIRE2)

def scene1(c, t):                 # date, sky over Dniprodzerzhynsk
    if t < T['sky']:
        c.set_source_rgb(*hx('0B0A09')); c.paint()
        F.typewriter(c, '11 СЕРПНЯ', W / 2, 780, 120, WHITE, t, T['date'] + 0.05, cps=14)
        F.typewriter(c, '1979', W / 2, 980, 220, F.FIRE2, t, T['date'] + 1.0, cps=8)
    else:
        sky(c); rrect(c, 0, 1550, W, 370, 0); fill(c, hx('5A6A4A'))
        for k in range(8): rrect(c, 60 + k * 125, 1450 - (k % 3) * 60, 90, 100 + (k % 3) * 60, 3); fill(c, hx('4A4A50'))
        F.label(c, W / 2, 330, 'НЕБО НАД ДНІПРОДЗЕРЖИНСЬКОМ', pop(t, T['sky'] + 0.2, 0.3), 46)

def scene2(c, t):                 # two airliners at the same altitude
    sky(c)
    c.set_dash([30, 20]); line(c, 0, 820, W, 820, 6, F.FIRE2, 0.8); c.set_dash([])
    plane(c, lerp(80, 260, (t - T['two']) / 3), 820, 0.7); plane(c, lerp(W - 80, 820, (t - T['two']) / 3), 820, 0.7, flip=True)
    F.label(c, W / 2, 330, 'ОДНА ВИСОТА', pop(t, T['two'] + 1.0, 0.3), 70, F.FIRE2)

def scene3(c, t):                 # the controllers' command is lost in radio interference
    c.set_source_rgb(*hx('10141A')); c.paint()
    rrect(c, 140, 700, 800, 500, 20); fill(c, hx('2A3038'))
    for k in range(5):
        r = 80 + ((t * 120 + k * 80) % 400); c.arc(540, 950, r, -0.6, 0.6); c.set_line_width(8); c.set_source_rgba(0.4, 1, 0.6, 0.6 * (1 - r / 480)); c.stroke()
    if t > T['radio']:
        random.seed(int(t * 20))
        for k in range(40): line(c, random.uniform(160, 920), random.uniform(720, 1180), random.uniform(160, 920), random.uniform(720, 1180), 3, WHITE, 0.4)
        F.stamp(c, W / 2, 1350, pop(t, T['radio'] + 1.6, 0.22), 'КОМАНДУ НЕ ПОЧУЛИ', RED, 64, -0.05, True)
    F.label(c, W / 2, 330, 'ДИСПЕТЧЕРИ', pop(t, T['atc'] + 0.2, 0.3), 64)

def scene4(c, t):                 # the collision, above 8 km (flash only)
    sky(c, dark=0.4)
    k = clamp((t - T['hit']) / 1.4)
    if k < 1:
        plane(c, lerp(260, 470, k), 820, 0.7); plane(c, lerp(820, 610, k), 820, 0.7, flip=True)
    else:
        circle(c, 540, 820, 260 * min(1, (t - T['hit'] - 1.4) * 2), WHITE, 0.8 * max(0, 1 - (t - T['hit'] - 1.4)))
        F.smoke(c, 540, 900, t, n=8, a=0.6)
    F.label(c, W / 2, 330, '> 8 КМ', pop(t, T['hit'] + 1.6, 0.3), 90, F.FIRE2)

def scene5(c, t):                 # Pakhtakor Tashkent, top league
    c.set_source_rgb(*hx('0E1A12')); c.paint()
    circle(c, W / 2, 900, 260, PAKH); circle(c, W / 2, 900, 220, WHITE); circle(c, W / 2, 900, 200, PAKH)
    text_c(c, 'ПАХТАКОР', W / 2, 880, 64, WHITE); text_c(c, 'ТАШКЕНТ', W / 2, 960, 40, WHITE)
    F.label(c, W / 2, 330, '«ПАХТАКОР» · ВИЩА ЛІГА СРСР', pop(t, T['top'] + 0.3, 0.3), 50, F.FIRE2)

def scene6(c, t):                 # 17 from the team, 178 people in total (empty jerseys)
    c.set_source_rgb(*hx('121412')); c.paint()
    n = int(17 * eo((t - T['players'] - 0.3) / 2.5))
    for k in range(n):
        jersey(c, 160 + (k % 5) * 190, 640 + (k // 5) * 260, 0.7, k + 1)
    if t > T['total']:
        rrect(c, W / 2 - 320, 260, 640, 200, 20); fill(c, (0, 0, 0), 0.8)
        text_c(c, '178', W / 2, 340, 120, F.FIRE2); text_c(c, 'ЗАГИНУЛИХ ЗАГАЛОМ', W / 2, 420, 34, WHITE)
    else:
        F.label(c, W / 2, 330, '17 ІЗ КОМАНДИ', pop(t, T['players'] + 1.5, 0.3), 64)

def scene7(c, t):                 # no team anymore
    c.set_source_rgb(*hx('0B0A09')); c.paint()
    jersey(c, W / 2, 900, 2.0, '', col=hx('3A3A3A'))
    F.stamp(c, W / 2, 1300, pop(t, T['gone'] + 0.4, 0.22), 'КОМАНДИ НЕМАЄ', RED, 76, -0.05, True)

def scene8(c, t):                 # every top club gave players
    c.set_source_rgb(*hx('0E1A12')); c.paint()
    circle(c, W / 2, 1050, 160, PAKH); text_c(c, 'ПАХТАКОР', W / 2, 1060, 44, WHITE)
    cols = [hx('B3121B'), hx('1A4FA0'), hx('E0B04A'), hx('4A4A4A'), hx('6A2A8A'), hx('2A8A8A'), hx('C97A20'), hx('8A1A1A')]
    for k in range(8):
        a = -math.pi + k * math.pi / 7; x = W / 2 + math.cos(a) * 420; y = 1050 + math.sin(a) * 420
        if t > T['clubs']:
            circle(c, x, y, 70, cols[k])
            f = clamp((t - T['clubs'] - 0.3 - k * 0.15) / 1.0)
            if f > 0: jersey(c, lerp(x, W / 2, f), lerp(y, 1050, f), 0.35, '', col=cols[k])
    F.label(c, W / 2, 330, 'І ТОДІ СТАЛОСЯ НЕЙМОВІРНЕ', pop(t, T['then'] + 0.2, 0.3), 50, F.FIRE2)
    if t > T['clubs']: F.label(c, W / 2, 450, 'КОЖЕН КЛУБ ВІДДАВ ГРАВЦІВ', pop(t, T['clubs'] + 0.8, 0.3), 50)

def scene9(c, t):                 # the team was rebuilt and took the field
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('1A2030')); g.add_color_stop_rgb(1, *hx('3A4050')); c.set_source(g); c.paint()
    c.move_to(0, 1000); c.line_to(W, 1000); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('2E7A3A'))
    for k in range(6): rrect(c, 0, 1000 + k * 160, W, 80, 0); fill(c, hx('348A42'))
    for k in range(4):
        x = 180 + k * 240; line(c, x, 200, x, 1000, 6, hx('8A8A8A')); circle(c, x, 200, 40, WHITE, 0.9)
    n = 11; f = eo((t - T['field']) / 2.0)
    for k in range(n):
        x = lerp(-100, 100 + k * 85, f); y = 1400 + (k % 2) * 40
        rrect(c, x - 24, y - 110, 48, 80, 14); fill(c, PAKH); circle(c, x, y - 135, 22, hx('C9A98A'))
        rrect(c, x - 22, y - 30, 18, 60, 6); fill(c, WHITE); rrect(c, x + 4, y - 30, 18, 60, 6); fill(c, WHITE)
    F.label(c, W / 2, 330, 'КОМАНДУ ЗІБРАЛИ ЗНОВУ', pop(t, T['rebuilt'] + 0.3, 0.3), 58, F.FIRE2)
    if t > T['field']: F.label(c, W / 2, 450, 'У ТОМУ Ж СЕЗОНІ', pop(t, T['field'] + 0.6, 0.3), 54)

def scene10(c, t):
    scene9(c, t)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЧУЛИ ЦЮ ІСТОРІЮ?', W / 2, 700, 62 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['date'], T['two'], T['atc'], T['hit'], T['board'], T['players'], T['gone'], T['then'], T['rebuilt'], T['ask'], DUR + 1]
HITS = [T['radio'] + 1.6, T['hit'] + 1.4, T['gone'] + 0.4]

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
