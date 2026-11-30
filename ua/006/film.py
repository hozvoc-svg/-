"""Reel ua/006 — Pirogov's embalmed body in Vinnytsia (1881). Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
T = dict(look=t_of('І виглядає'), y1881=t_of('Тисяча'), surg=t_of('Хірург'), wife=t_of('Його дружина'), crypt=t_of('Тіло кладуть'),
         sov=t_of('За радянських'), mold=t_of('У тисяча'), war=t_of('А тоді'), saved=t_of('Тіло врятували'), odd=t_of('Але найдивніше'),
         lenin=t_of('Пирогова забальзамували'), still=t_of('І він'), see=t_of('Його можна'), ask=t_of('Ви знали'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; GOLD = hx('E0B04A'); MOLD = hx('6E8B3D')
S = F.S

def crypt_bg(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('0D0B0A')); g.add_color_stop_rgb(1, *hx('2A2119')); c.set_source(g); c.paint()
    for k in range(7):                                   # stone blocks
        for j in range(5):
            rrect(c, j * 240 - (k % 2) * 120, 300 + k * 150, 230, 140, 6); fill(c, hx('231C16'), 0.8)
    c.move_to(140, 300); c.curve_to(140, -60, W - 140, -60, W - 140, 300); c.set_line_width(26); c.set_source_rgb(*hx('3A2E24')); c.stroke()

def candle(c, x, y, t, k=0):
    rrect(c, x - 14, y, 28, 90, 4); fill(c, PAPER)
    F.flame(c, x, y, 70, 26, t, seed=k)
    rg = cairo.RadialGradient(x, y - 30, 0, x, y - 30, 260); rg.add_color_stop_rgba(0, *GOLD, 0.25); rg.add_color_stop_rgba(1, *GOLD, 0)
    c.set_source(rg); c.arc(x, y - 30, 260, 0, 2 * math.pi); c.fill()

def body(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -330, -40, 660, 90, 40); fill(c, hx('1C1C24'))            # dark coat
    circle(c, -360, -10, 62, hx('D9C7A8'))                              # face
    c.move_to(-410, 20); c.curve_to(-400, 90, -330, 90, -310, 20); fill(c, hx('E6E2DA'))   # grey beard
    rrect(c, -150, -55, 120, 40, 12); fill(c, hx('D9C7A8'))               # folded hands
    c.restore()

def sarcophagus(c, x, y, s, t, mold=0.0, glow=0.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -460, -60, 920, 260, 20); fill(c, hx('3B2F25'))
    for k in range(4): rrect(c, -440 + k * 230, 120, 190, 60, 8); fill(c, GOLD, 0.6)
    c.restore()
    body(c, x, y - 20 * s, s)
    if mold > 0:
        random.seed(9)
        for k in range(40):
            px = x + random.uniform(-420, 420) * s; py = y + random.uniform(-90, 40) * s
            circle(c, px, py, random.uniform(6, 22) * s * mold, MOLD, 0.75 * mold)
    c.save(); c.translate(x, y); S(c, s)                                # glass lid
    rrect(c, -470, -200, 940, 220, 24); c.set_source_rgba(0.75, 0.85, 0.95, 0.12 + 0.1 * glow); c.fill_preserve()
    c.set_line_width(6); c.set_source_rgba(*GOLD, 0.8); c.stroke()
    line(c, -380, -170, -200, -40, 8, WHITE, 0.25); c.restore()

def church(c, x, y, s, t, ruined=False):
    c.save(); c.translate(x, y); S(c, s)
    wall = hx('8F8676') if ruined else hx('E8E2D4')
    rrect(c, -260, -420, 520, 420, 6); fill(c, wall)
    rrect(c, -120, -620, 240, 220, 6); fill(c, wall)
    c.move_to(-130, -620); c.curve_to(-130, -780, 130, -780, 130, -620); fill(c, hx('5A7A4A') if not ruined else hx('4A4A40'))
    line(c, 0, -770, 0, -870, 8, GOLD); line(c, -35, -830, 35, -830, 8, GOLD)
    for k in (-160, 160):
        c.move_to(k - 50, -160); c.line_to(k - 50, -300); c.curve_to(k - 50, -360, k + 50, -360, k + 50, -300); c.line_to(k + 50, -160); c.close_path()
        fill(c, hx('20242C') if not ruined else hx('0A0A0A'))
        if ruined: line(c, k - 40, -300, k + 30, -190, 4, hx('8F8676'))
    rrect(c, -60, -170, 120, 170, 50); fill(c, hx('4A3424'))
    c.restore()

def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()

def scene0(c, t):                       # hook: a man lying in a glass sarcophagus
    crypt_bg(c, t)
    sarcophagus(c, W / 2, 1250, 1.0, t, glow=0.5 + 0.3 * math.sin(t * 2))
    candle(c, 150, 1050, t, 1); candle(c, W - 150, 1050, t, 2)
    F.typewriter(c, '140+ РОКІВ', W / 2, 420, 140, GOLD, t, 0.3, cps=10)
    if t > T['look']: F.stamp(c, W / 2, 620, pop(t, T['look'] + 0.4, 0.25), 'ЯК ЖИВИЙ', RED, 80, -0.05, True)

def scene1(c, t):                       # 1881, Pirogov
    c.set_source_rgb(*hx('0B0A09')); c.paint()
    F.typewriter(c, '1881', W / 2, 760, 230, GOLD, t, T['y1881'] + 0.1, cps=8)
    if t > T['y1881'] + 1.6:
        s = pop(t, T['y1881'] + 1.6, 0.35)
        c.save(); c.translate(W / 2, 1250); S(c, s)
        circle(c, 0, 0, 150, hx('D9C7A8')); c.move_to(-130, 40); c.curve_to(-120, 260, 120, 260, 130, 40); fill(c, hx('E6E2DA'))
        rrect(c, -200, 200, 400, 300, 80); fill(c, hx('1C1C24')); c.restore()
        F.label(c, W / 2, 960, 'МИКОЛА ПИРОГОВ', s, 64, WHITE)

def scene2(c, t):                       # surgeon, anaesthesia on the battlefield
    sky(c, hx('2A1E18'), hx('5A3A24'))
    c.move_to(80, 1500); c.line_to(W / 2, 700); c.line_to(W - 80, 1500); c.close_path(); fill(c, hx('B8A684'))   # tent
    c.move_to(330, 1500); c.line_to(W / 2, 1000); c.line_to(W - 330, 1500); c.close_path(); fill(c, hx('3A2A1C'))
    rrect(c, 220, 1450, 640, 60, 10); fill(c, hx('6A5038'))                               # stretcher
    c.save(); c.translate(W / 2 + 80, 1460); S(c, 0.6); body(c, 0, 0); c.restore()
    for k in range(5): circle(c, 560 + k * 50 + math.sin(t * 2 + k) * 10, 1380 - k * 40 - (t * 30 % 40), 18 + k * 4, WHITE, 0.15)   # ether vapour
    F.label(c, W / 2, 380, 'НАРКОЗ НА ПОЛІ БОЮ', pop(t, T['surg'] + 1.5, 0.3), 60, GOLD)
    F.label(c, W / 2, 500, 'ОДНИМ ІЗ ПЕРШИХ У СВІТІ', pop(t, T['surg'] + 2.4, 0.3), 48)

def scene3(c, t):                       # wife's request, doctor Vyvodtsev
    c.set_source_rgb(*hx('15110D')); c.paint()
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'Прошу зберегти', 220, 700, 56, INK, t, T['wife'] + 0.4, cps=20, align='left')
    F.typewriter(c, 'тіло мого чоловіка', 220, 790, 56, INK, t, T['wife'] + 1.3, cps=20, align='left')
    F.label(c, W / 2, 1450, 'ЛІКАР ДАВИД ВИВОДЦЕВ', pop(t, T['wife'] + 2.0, 0.3), 56, GOLD)
    for k in range(3):
        x = 330 + k * 210; rrect(c, x - 40, 1580, 80, 160, 14); fill(c, hx('6FA3B8'), 0.6); rrect(c, x - 20, 1550, 40, 40, 6); fill(c, hx('3A2E24'))

def scene4(c, t):                       # crypt, church built over it
    sky(c, hx('7E93A6'), hx('D9D0BC'))
    k = eo((t - T['crypt'] - 0.8) / 1.4)
    c.save(); c.translate(0, (1 - k) * 900); church(c, W / 2, 1450, 1.15, t); c.restore()
    rrect(c, 0, 1450, W, H - 1450, 0); fill(c, hx('3E4A2C'))

    F.label(c, W / 2, 330, 'СКЛЕП → ЦЕРКВА', pop(t, T['crypt'] + 0.3, 0.3), 60)

def scene5(c, t):                       # soviet neglect
    sky(c, hx('3A3E44'), hx('7A7A72'))
    church(c, W / 2, 1450, 1.15, t, ruined=True)
    rrect(c, 0, 1450, W, H - 1450, 0); fill(c, hx('34382A'))
    F.stamp(c, W / 2, 420, pop(t, T['sov'] + 0.6, 0.22), 'ЗАНЕДБАНО', RED, 90, -0.06, True)

def scene6(c, t):                       # 1941 mould
    crypt_bg(c, t)
    sarcophagus(c, W / 2, 1150, 1.05, t, mold=clamp((t - T['mold'] - 1.0) / 1.5))
    F.typewriter(c, '1941', W / 2, 560, 170, WHITE, t, T['mold'] + 0.1, cps=8)
    F.label(c, W / 2, 780, 'ПЛІСНЯВА', pop(t, T['mold'] + 2.2, 0.3), 70, MOLD)

def scene7(c, t):                       # war
    sky(c, hx('1A0606'), hx('6A1A0E'))
    for k in range(3):
        a = -1.2 + k * 0.6 + 0.3 * math.sin(t * 0.8 + k)
        c.move_to(300 + k * 240, H); c.line_to(300 + k * 240 + math.cos(a) * 2200 - 80, H + math.sin(a) * 2200); c.line_to(300 + k * 240 + math.cos(a) * 2200 + 80, H + math.sin(a) * 2200)
        c.close_path(); fill(c, hx('FFE9B0'), 0.12)
    church(c, W / 2, 1600, 0.9, t)
    F.stamp(c, W / 2, 500, pop(t, T['war'] + 0.2, 0.22), 'ВІЙНА', RED, 120, -0.05, True)

def scene8(c, t):                       # saved after the war
    crypt_bg(c, t)
    sarcophagus(c, W / 2, 1200, 1.05, t, mold=1 - clamp((t - T['saved'] - 0.5) / 1.2), glow=1.0)
    F.label(c, W / 2, 500, 'ВРЯТУВАЛИ ПІСЛЯ ВІЙНИ · 1945', pop(t, T['saved'] + 0.4, 0.3), 54, GOLD)

def scene9(c, t):                       # twist: 43 years before Lenin
    c.set_source_rgb(*hx('0E0C0B')); c.paint()
    if t < T['lenin']:
        text_c(c, 'НАЙДИВНІШЕ', W / 2, 900, 110 * min(1, pop(t, T['odd'] + 0.1, 0.35)) + 1, GOLD); return
    k = eo((t - T['lenin'] - 0.3) / 1.6)
    line(c, 160, 960, lerp(160, 920, k), 960, 14, GOLD)
    circle(c, 160, 960, 30, GOLD); text_c(c, '1881', 220, 860, 80, WHITE); F.label(c, 260, 1090, 'ПИРОГОВ', pop(t, T['lenin'] + 0.4, 0.3), 54, GOLD)
    if k > 0.95:
        circle(c, 920, 960, 30, RED); text_c(c, '1924', 860, 860, 80, WHITE); F.label(c, 830, 1090, 'ЛЕНІН', pop(t, T['lenin'] + 1.9, 0.3), 54, RED)
    F.stamp(c, W / 2, 560, pop(t, T['lenin'] + 2.4, 0.22), 'НА 43 РОКИ РАНІШЕ', RED, 74, -0.05, True)

def scene10(c, t):                      # still in Vinnytsia, you can see him
    sky(c, hx('7E93A6'), hx('D9D0BC'))
    church(c, W / 2, 1450, 1.15, t); rrect(c, 0, 1450, W, H - 1450, 0); fill(c, hx('3E4A2C'))
    F.pin(c, W / 2, 520, pop(t, T['still'] + 0.3, 0.35), 'ВІННИЦЯ · ВИШНЯ')
    if t > T['see']:
        for k in range(4): F.house  # placeholder for people
        for k in range(5):
            x = 200 + k * 170; rrect(c, x - 30, 1560, 60, 150, 20); fill(c, hx('1A1A1E')); circle(c, x, 1530, 32, hx('1A1A1E'))

def scene11(c, t):
    scene0(c, t)
    c.set_source_rgba(0, 0, 0, 0.62 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, GOLD)
    F.label(c, W / 2, 920, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['y1881'], T['surg'], T['wife'], T['crypt'], T['sov'], T['mold'], T['war'], T['saved'], T['odd'], T['still'], T['ask'], DUR + 1]
HITS = [T['look'] + 0.4, T['sov'] + 0.6, T['war'] + 0.2, T['lenin'] + 2.4]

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
