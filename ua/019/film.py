"""Reel ua/019 — Kyiv, 1 May 1986: the May Day parade went ahead five days after Chornobyl. No harmed people on screen.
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
T = dict(street=t_of('Хрещатик повний'), air=t_of('А в повітрі'), five=t_of('Лише п'), kyiv=t_of('Київ за'), told=t_of('Але киянам'),
         pravda=t_of('Тридцятого'), parade=t_of('І демонстрацію'), crowd=t_of('За деякими'), kids=t_of('Багато з'), dosi=t_of('Дозиметри'),
         silent=t_of('Але про'), race=t_of('Ще за'), teams=t_of('Багато інозем'), gorb=t_of('А звернення'), d17=t_of('Через сімнадцять'),
         ask=t_of('Як думаєте'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; GLOW = hx('9BFF4A'); YEL = hx('F2C230')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def street(c, t, glow=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('6AA8DA')); g.add_color_stop_rgb(1, *hx('E8DCC0')); c.set_source(g); c.paint()
    circle(c, 820, 260, 90, hx('FFE9A0'))
    for side in (0, 1):
        for k in range(5):
            x0 = 0 if side == 0 else W; d = 1 if side == 0 else -1
            top = 500 + k * 110; xa = x0 + d * (k * 60); xb = x0 + d * (k * 60 + 240 - k * 30)
            c.move_to(xa, top); c.line_to(xb, top + 40); c.line_to(xb, 1250); c.line_to(xa, 1250); c.close_path(); fill(c, hx('C8B8A0') if k % 2 else hx('B8A890'))
            for r in range(4): c.rectangle(min(xa, xb) + 30, top + 90 + r * 140, abs(xb - xa) - 60, 50); fill(c, hx('5A6A7A'), 0.7)
    c.move_to(0, 1250); c.line_to(W, 1250); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('6A6660'))
    if glow > 0:
        random.seed(5)
        for j in range(40):
            x = random.uniform(0, W); y = (random.uniform(0, H) - t * 40 * random.uniform(0.5, 1.5)) % H
            circle(c, x, y, random.uniform(5, 14), GLOW, 0.35 * glow)

def crowd(c, t, y=1300, n=12, rows=4):
    random.seed(2)
    for r in range(rows):
        for k in range(n):
            x = 40 + k * (W - 80) / (n - 1) + (r % 2) * 40; yy = y + r * 130 + 8 * math.sin(t * 3 + k + r)
            col = random.choice([RED, RED, hx('C8202A'), YEL])
            line(c, x, yy, x, yy - 160, 6, hx('3A3028'))
            c.move_to(x, yy - 160); c.line_to(x + 80 + 8 * math.sin(t * 5 + k), yy - 140); c.line_to(x, yy - 110); c.close_path(); fill(c, col)

def balloons(c, t, n=9, y0=1100):
    random.seed(8)
    for k in range(n):
        x = 100 + k * 110 + 20 * math.sin(t + k); y = y0 - 30 * math.sin(t * 1.3 + k)
        line(c, x, y + 50, x + 10, y + 260, 3, hx('333333'))
        c.save(); c.translate(x, y); c.scale(1, 1.2); c.arc(0, 0, 44, 0, 2 * math.pi); c.restore()
        fill(c, random.choice([RED, YEL, hx('3A8ADA'), WHITE]))

def reactor(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -380, -260, 760, 260, 4); fill(c, hx('B8B8B0'))
    c.move_to(-150, -260); c.line_to(-90, -380); c.line_to(-20, -300); c.line_to(60, -420); c.line_to(140, -260); c.close_path(); fill(c, hx('1A1A1A'))
    rrect(c, 180, -560, 70, 300, 6); fill(c, hx('D8D8D0'))
    for b in range(3): c.rectangle(180, -540 + b * 90, 70, 22); fill(c, RED)
    for j in range(8):
        ph = (t * 0.4 + j / 8) % 1
        circle(c, -20 + 120 * ph, -380 - 380 * ph, 40 + 90 * ph, hx('6A6A64'), 0.55 * (1 - ph))
    c.restore()

def scene0(c, t):                 # hook: May Day on Khreshchatyk
    street(c, t, clamp((t - T['air']) / 1.0)); crowd(c, t)
    F.label(c, W / 2, 330, '1 ТРАВНЯ 1986', pop(t, 0.2, 0.3), 80, F.FIRE2)
    F.label(c, W / 2, 460, 'ХРЕЩАТИК', pop(t, T['street'] + 0.2, 0.3), 58)
    if t > T['air']: F.label(c, W / 2, 1000, 'ТЕ, ЧОГО НЕ ВИДНО', pop(t, T['air'] + 0.8, 0.3), 56, GLOW)

def scene1(c, t):                 # 5 days earlier: reactor 4
    dark(c, hx('1A2028')); c.rectangle(0, 1150, W, H - 1150); fill(c, hx('2A2A24'))
    reactor(c, W / 2, 1150, 1.15, t)
    F.label(c, W / 2, 330, '5 ДНІВ ТОМУ', pop(t, T['five'] + 0.2, 0.3), 80, F.FIRE2)
    F.label(c, W / 2, 460, 'ЧЕТВЕРТИЙ ЕНЕРГОБЛОК ЧАЕС', pop(t, T['five'] + 1.5, 0.3), 50)

def scene2(c, t):                 # Kyiv ~100 km; people told almost nothing
    dark(c, hx('0E1620'))
    c.move_to(560, 400); c.curve_to(520, 800, 640, 1100, 600, 1700); c.set_line_width(40); c.set_source_rgb(*hx('1E4A6E')); c.stroke()
    ax, ay, bx, by = 360, 600, 640, 1250
    circle(c, ax, ay, 26, RED); circle(c, bx, by, 26, YEL)
    k = eo((t - T['kyiv'] - 0.2) / 1.5)
    c.set_dash([20, 16]); line(c, ax, ay, lerp(ax, bx, k), lerp(ay, by, k), 6, WHITE); c.set_dash([])
    F.label(c, ax, ay - 70, 'ЧОРНОБИЛЬ', 1.0, 44); F.label(c, bx, by + 80, 'КИЇВ', pop(t, T['kyiv'] + 0.3, 0.3), 52, YEL)
    F.label(c, 700, 900, '~100 КМ', pop(t, T['kyiv'] + 1.2, 0.3), 56, F.FIRE2)
    if t > T['told']: F.stamp(c, W / 2, 300, pop(t, T['told'] + 0.5, 0.25), 'МАЙЖЕ НІЧОГО НЕ КАЖУТЬ', RED, 54, -0.05, True)

def scene3(c, t):                 # Pravda 30 April; parade not cancelled
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -420, -520, 840, 1040, 6); fill(c, hx('E8E0CC')); c.restore()
    text_c(c, 'ПРАВДА', W / 2, 490, 100, hx('8A1A1A')); text_c(c, '30 КВІТНЯ 1986', W / 2, 570, 36, INK); line(c, 140, 600, W - 140, 600, 6, INK)
    for k in range(6): rrect(c, 160, 660 + k * 70, 760 - (k % 3) * 120, 26, 3); fill(c, hx('8A8270'))
    text_c(c, '«ЗАГРОЗИ НЕМАЄ»', W / 2, 1180, 72 * min(1, pop(t, T['pravda'] + 2.0, 0.3)) + 1, INK)
    if t > T['parade']: F.stamp(c, W / 2, 1440, pop(t, T['parade'] + 0.8, 0.22), 'ДЕМОНСТРАЦІЮ НЕ СКАСОВАНО', RED, 52, -0.05, True)

def scene4(c, t):                 # 100,000+ people, many with children
    street(c, t, 0.6); crowd(c, t, 1150, 13, 5)
    if t > T['kids']: balloons(c, t)
    v = int(100000 * eo((t - T['crowd'] - 0.3) / 2.0))
    rrect(c, W / 2 - 360, 250, 720, 210, 20); fill(c, (0, 0, 0), 0.78)
    text_c(c, f'{v:,}+'.replace(',', ' '), W / 2, 350, 110, F.FIRE2); text_c(c, 'ЛЮДЕЙ', W / 2, 430, 40, WHITE)
    if t > T['kids']: F.label(c, W / 2, 560, 'БАГАТО — З ДІТЬМИ', pop(t, T['kids'] + 0.3, 0.3), 56, YEL)

def scene5(c, t):                 # dosimeters show elevated levels; silence
    dark(c, hx('121418'))
    c.save(); c.translate(W / 2, 950); S(c, 2.0)
    rrect(c, -150, -240, 300, 400, 30); fill(c, YEL); rrect(c, -115, -205, 230, 140, 12); fill(c, hx('1A2A1A'))
    v = 0.1 + 2.2 * eo((t - T['dosi'] - 0.3) / 2.5) + 0.05 * math.sin(t * 9)
    text_c(c, f'{v:.2f}', 0, -110, 76, GLOW); circle(c, -60, 60, 32, hx('2A2A2A')); circle(c, 60, 60, 32, hx('2A2A2A')); c.restore()
    F.label(c, W / 2, 330, 'ПІДВИЩЕНИЙ ФОН', pop(t, T['dosi'] + 1.0, 0.3), 70, GLOW)
    if t > T['silent']: F.stamp(c, W / 2, 1450, pop(t, T['silent'] + 0.6, 0.22), 'НЕ ПОВІДОМЛЯЮТЬ', RED, 66, -0.06, True)

def wheel(c, x, y, r, a):
    circle(c, x, y, r, hx('1A1A1A')); circle(c, x, y, r - 10, hx('6A6660'))
    for k in range(8): line(c, x, y, x + (r - 10) * math.cos(a + k * 0.785), y + (r - 10) * math.sin(a + k * 0.785), 3, hx('CCCCCC'))

def scene6(c, t):                 # Peace Race on Khreshchatyk; foreign teams refuse
    street(c, t, 0.5)
    for k in range(3):
        x = (lerp(-200, W + 200, ((t - T['race']) / 2.5 + k * 0.33) % 1)); wheel(c, x - 70, 1350, 70, t * 8); wheel(c, x + 90, 1350, 70, t * 8)
        line(c, x - 70, 1350, x + 10, 1250, 8, RED); line(c, x + 10, 1250, x + 90, 1350, 8, RED); line(c, x - 70, 1350, x + 90, 1350, 8, RED)
    F.label(c, W / 2, 330, 'ВЕЛОГОНКА МИРУ', pop(t, T['race'] + 1.0, 0.3), 72, F.FIRE2)
    F.label(c, W / 2, 450, '6 ТРАВНЯ', pop(t, T['race'] + 1.4, 0.3), 54)
    if t > T['teams']:
        for k, col in enumerate([hx('2A5AAA'), hx('DA3A3A'), hx('2A8A4A'), hx('E8C020')]):
            a = pop(t, T['teams'] + 0.3 + k * 0.25, 0.3)
            if a <= 0: continue
            x = 200 + k * 230; rrect(c, x - 80, 640, 160, 100, 6); fill(c, col)
            line(c, x - 90, 630, x + 90, 750, 12, RED); line(c, x + 90, 630, x - 90, 750, 12, RED)
        F.label(c, W / 2, 840, 'БАГАТО КОМАНД ВІДМОВИЛИСЬ', pop(t, T['teams'] + 1.2, 0.3), 48)

def scene7(c, t):                 # Gorbachev speaks only on 14 May — 17 days later
    dark(c, hx('15110D'))
    day = 26 + int(18 * eo((t - T['gorb'] - 0.5) / 3.0))
    d, m = (day, 'КВІТНЯ') if day <= 30 else (day - 30, 'ТРАВНЯ')
    rrect(c, W / 2 - 300, 620, 600, 620, 30); fill(c, WHITE); rrect(c, W / 2 - 300, 620, 600, 150, 30); fill(c, RED)
    text_c(c, m, W / 2, 725, 66, WHITE); text_c(c, str(d), W / 2, 1110, 300, INK)
    F.label(c, W / 2, 330, 'ЗВЕРНЕННЯ ГОРБАЧОВА', pop(t, T['gorb'] + 0.3, 0.3), 62, F.FIRE2)
    if t > T['d17']: F.stamp(c, W / 2, 1450, pop(t, T['d17'] + 0.3, 0.22), 'ЧЕРЕЗ 17 ДНІВ', RED, 76, -0.06, True)

def scene8(c, t):
    scene0(c, T['air'] + 1.5)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'ЧОМУ НЕ СКАСУВАЛИ?', W / 2, 700, 80 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['five'], T['kyiv'], T['pravda'], T['crowd'], T['dosi'], T['race'], T['gorb'], T['ask'], DUR + 1]
HITS = [T['told'] + 0.5, T['parade'] + 0.8, T['d17'] + 0.3]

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
