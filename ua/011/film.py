"""Reel ua/011 — post-war Germany turned steel helmets into pots, colanders and ladles. No harmed people.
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
T = dict(soup=t_of('А вже'), y45=t_of('Тисяча'), ruins=t_of('Німеччина'), metal=t_of('Металу'), shops=t_of('Каструль'), depot=t_of('Зате'),
         then=t_of('І тоді'), plant=t_of('На заводі'), items=t_of('Так з'), museum=t_of('Деякі'), egg=t_of('Там є'), helm=t_of('Шолом, у'),
         ask=t_of('А у вашій'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
FIELD = hx('4E5640'); FIELD2 = hx('3A4030'); STEEL = hx('8C9096')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def helmet(c, x, y, s, flip=0.0, col=FIELD, holes=False, handles=False, rim=True):
    """side-view steel helmet; flip=1 turns it upside down into a pot"""
    c.save(); c.translate(x, y); c.rotate(math.pi * flip); S(c, s)
    c.move_to(-200, 40); c.curve_to(-200, -230, 200, -230, 200, 40)
    c.line_to(240, 70); c.line_to(230, 95); c.line_to(150, 60); c.line_to(-150, 60); c.line_to(-230, 95); c.line_to(-240, 70); c.close_path()
    fill(c, col)
    c.move_to(-150, -120); c.curve_to(-80, -190, 60, -190, 120, -140); c.set_line_width(14); c.set_source_rgba(1, 1, 1, 0.12); c.stroke()
    if rim: line(c, -205, 40, 205, 40, 8, FIELD2)
    if holes:
        for r in range(3):
            for k in range(7 - r * 2):
                circle(c, -120 + r * 40 + k * 40, -40 - r * 50, 9, hx('1A1A1A'))
    if handles:
        for d in (-1, 1): c.arc(d * 245, 10, 40, 0, 2 * math.pi); c.set_line_width(14); c.set_source_rgb(*hx('3A3A3A')); c.stroke()
    c.restore()

def steam(c, x, y, t, a=1.0):
    for k in range(6):
        ph = (t * 0.6 + k / 6) % 1
        c.move_to(x - 120 + k * 50, y - ph * 400); c.curve_to(x - 150 + k * 50, y - 60 - ph * 400, x - 90 + k * 50, y - 120 - ph * 400, x - 120 + k * 50, y - 180 - ph * 400)
        c.set_line_width(10); c.set_source_rgba(1, 1, 1, 0.35 * (1 - ph) * a); c.stroke()

def ruins(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('5A5650')); g.add_color_stop_rgb(1, *hx('A89E8C')); c.set_source(g); c.paint()
    random.seed(4)
    x = 0
    while x < W:
        w = random.uniform(90, 200); h = random.uniform(200, 700)
        c.move_to(x, 1500); c.line_to(x, 1500 - h); c.line_to(x + w * 0.3, 1500 - h - random.uniform(-60, 80)); c.line_to(x + w * 0.6, 1500 - h * random.uniform(0.6, 1.0))
        c.line_to(x + w, 1500 - h * random.uniform(0.4, 0.9)); c.line_to(x + w, 1500); c.close_path(); fill(c, hx('2E2B28'))
        for k in range(int(h / 120)): rrect(c, x + w * 0.3, 1500 - h + 60 + k * 120, w * 0.3, 50, 2); fill(c, hx('A89E8C'), 0.6)
        x += w + random.uniform(5, 30)
    rrect(c, 0, 1500, W, 420, 0); fill(c, hx('3A3632'))

def scene0(c, t):                 # hook: helmet -> soup pot
    dark(c, hx('121110'))
    k = eo((t - T['soup'] - 0.2) / 0.9)
    helmet(c, W / 2, 1000 - 60 * k, 1.5, flip=k, handles=k > 0.9)
    if k > 0.9: steam(c, W / 2, 880, t)
    F.label(c, W / 2, 330, 'ВЧОРА — НА ГОЛОВІ СОЛДАТА', pop(t, 0.3, 0.3), 54)
    if t > T['soup']: F.stamp(c, W / 2, 500, pop(t, T['soup'] + 0.9, 0.25), 'СЬОГОДНІ — СУП', RED, 80, -0.05, True)

def scene1(c, t):                 # 1945, Germany in ruins
    ruins(c, t)
    F.typewriter(c, '1945', W / 2, 400, 220, WHITE, t, T['y45'] + 0.1, cps=8)
    F.label(c, W / 2, 560, 'НІМЕЧЧИНА В РУЇНАХ', pop(t, T['ruins'] + 0.1, 0.3), 60)

def scene2(c, t):                 # no metal, no pots in shops
    dark(c, hx('2A2622'))
    for r in range(4):
        rrect(c, 120, 600 + r * 240, 840, 24, 4); fill(c, hx('6A5A44'))
    if t < T['shops']:
        F.label(c, W / 2, 330, 'МЕТАЛУ БРАКУЄ', pop(t, T['metal'] + 0.2, 0.3), 64, F.FIRE2)
    else:
        F.stamp(c, W / 2, 380, pop(t, T['shops'] + 0.4, 0.22), 'КАСТРЮЛЬ НЕМАЄ', RED, 76, -0.05, True)

def scene3(c, t):                 # mountains of helmets in depots
    dark(c, hx('1E1C1A'))
    random.seed(9)
    pts = sorted([(random.uniform(60, W - 60), random.uniform(900, 1500)) for _ in range(70)], key=lambda p: p[1])
    n = int(len(pts) * eo((t - T['depot']) / 2.0))
    for x, y in pts[:n]: helmet(c, x, y, 0.38 + (y - 900) / 2400, col=random.choice([FIELD, hx('5A6048'), hx('46503A')]))
    F.label(c, W / 2, 330, 'ГОРИ ШОЛОМІВ НА СКЛАДАХ', pop(t, T['depot'] + 0.5, 0.3), 56)

def gear(c, x, y, r, a, col):
    c.save(); c.translate(x, y); c.rotate(a)
    for k in range(10): c.save(); c.rotate(k * math.pi / 5); rrect(c, -18, -r - 30, 36, 50, 6); fill(c, col); c.restore()
    circle(c, 0, 0, r, col); circle(c, 0, 0, r * 0.35, hx('121110')); c.restore()

def scene4(c, t):                 # and then: recycling
    dark(c, hx('121110'))
    gear(c, 420, 900, 160, t * 0.8, hx('8C9096')); gear(c, 700, 1100, 110, -t * 1.1, hx('C9A24A'))
    F.label(c, W / 2, 400, 'ПЕРЕРОБКА', pop(t, T['then'] + 0.3, 0.3), 76, F.FIRE2)

def scene5(c, t):                 # factory in Fulda: cut, flatten, handles
    dark(c, hx('1A1816'))
    rrect(c, 0, 1300, W, 60, 0); fill(c, hx('3A3632'))
    for k in range(6):
        x = (k * 240 + (t - T['plant']) * 160) % (W + 240) - 120
        done = x > W / 2
        helmet(c, x, 1240, 0.45, flip=1.0 if done else 0.0, col=STEEL if done else FIELD, handles=done)
    py = 700 + 380 * max(0, math.sin((t - T['plant']) * 3))
    rrect(c, W / 2 - 140, 300, 280, py - 300, 0); fill(c, hx('5A5650')); rrect(c, W / 2 - 180, py, 360, 80, 8); fill(c, hx('2E2B28'))
    if math.sin((t - T['plant']) * 3) > 0.95:
        random.seed(int(t * 10))
        for k in range(12): a = random.uniform(-math.pi, 0); line(c, W / 2, 1200, W / 2 + math.cos(a) * 160, 1200 + math.sin(a) * 160, 4, F.FIRE2)
    F.label(c, W / 2, 230, 'ФУЛЬДА · 1946', pop(t, T['plant'] + 0.3, 0.3), 62, F.FIRE2)

def ladle(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    c.arc(0, 0, 90, 0, math.pi); fill(c, STEEL); line(c, 80, 0, 260, -220, 18, hx('6A6E74')); c.restore()

def scene6(c, t):                 # pots, colanders, ladles, chamber pots
    dark(c, hx('2A2622'))
    labels = ['КАСТРУЛЯ', 'ДРУШЛЯК', 'КІВШ', 'НІЧНИЙ ГОРЩИК']
    for k in range(4):
        s = pop(t, T['items'] + 0.4 + k * 0.7, 0.3)
        if s <= 0: continue
        x = 290 + (k % 2) * 500; y = 780 + (k // 2) * 560
        if k == 2: ladle(c, x - 40, y - 40, 0.9 * min(1, s))
        else: helmet(c, x, y - 60, 0.75 * min(1, s), flip=1.0, col=STEEL if k != 3 else hx('D8D4C8'), holes=k == 1, handles=k == 0)
        F.label(c, x, y + 170, labels[k], s, 40)

def scene7(c, t):                 # museums keep them today
    dark(c, hx('0E0D0C'))
    rg = cairo.RadialGradient(W / 2, 600, 0, W / 2, 600, 700); rg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.25); rg.add_color_stop_rgba(1, 1, 0.95, 0.8, 0); c.set_source(rg); c.paint()
    rrect(c, W / 2 - 320, 1200, 640, 300, 10); fill(c, hx('3A3228'))
    helmet(c, W / 2, 1080, 0.9, flip=1.0, col=STEEL, holes=True)
    rrect(c, W / 2 - 300, 650, 600, 560, 8); c.set_source_rgba(0.75, 0.85, 0.95, 0.12); c.fill_preserve(); c.set_line_width(5); c.set_source_rgba(1, 1, 1, 0.4); c.stroke()
    rrect(c, W / 2 - 160, 1300, 320, 70, 6); fill(c, PAPER); text_c(c, 'ДРУШЛЯК · 1946', W / 2, 1340, 30, INK)
    F.label(c, W / 2, 380, 'ЗБЕРІГАЮТЬСЯ В МУЗЕЯХ', pop(t, T['museum'] + 0.5, 0.3), 58)

def scene8(c, t):                 # even an egg cup
    dark(c, hx('1E1A16'))
    rrect(c, 0, 1250, W, 670, 0); fill(c, hx('6A4A30'))
    c.save(); c.translate(W / 2, 1200); S(c, 1.4)
    c.move_to(-110, -120); c.curve_to(-110, 20, 110, 20, 110, -120); c.close_path(); fill(c, STEEL)
    rrect(c, -30, 0, 60, 50, 6); fill(c, STEEL); rrect(c, -90, 40, 180, 26, 8); fill(c, STEEL)
    c.save(); c.translate(0, -200); c.scale(0.8, 1); circle(c, 0, 0, 110, hx('F2E6D0')); c.restore(); c.restore()
    F.label(c, W / 2, 380, 'ПІДСТАВКА ДЛЯ ЯЙЦЯ', pop(t, T['egg'] + 0.6, 0.3), 62, F.FIRE2)
    F.label(c, W / 2, 500, 'ЗІ СТАЛЕВОГО ШОЛОМА', pop(t, T['egg'] + 1.6, 0.3), 50)

def scene9(c, t):                 # the helmet became a kitchen pot
    dark(c, hx('1A1714'))
    rrect(c, 160, 1150, 760, 360, 12); fill(c, hx('E8E2D4')); rrect(c, 160, 1150, 760, 40, 12); fill(c, hx('3A3A3A'))
    for d in (-1, 1):
        for k in range(10): F.flame(c, W / 2 + d * 30 + k * 6 - 30, 1150, 60, 24, t, seed=k, a=0.8)
    helmet(c, W / 2, 1020, 1.0, flip=1.0, col=STEEL, handles=True); steam(c, W / 2, 900, t)
    F.label(c, W / 2, 380, 'ВІД ВІЙНИ — ДО КУХНІ', pop(t, T['helm'] + 0.8, 0.3), 62, F.FIRE2)

def scene10(c, t):
    scene9(c, t)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А У ВАШІЙ РОДИНІ?', W / 2, 700, 84 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['y45'], T['metal'], T['depot'], T['then'], T['plant'], T['items'], T['museum'], T['egg'], T['helm'], T['ask'], DUR + 1]
HITS = [T['soup'] + 0.9, T['shops'] + 0.4]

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
