"""Reel ua/008 — Kramatorsk radioactive wall (caesium capsule in a concrete panel, 1980-1989). No bodies on screen (IG rule).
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
D = _load('film002', os.path.join(HERE, '..', '002', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(why=t_of('І ніхто'), y80=t_of('Тисяча'), grav=t_of('Щебінь'), lost=t_of('Але в цьому'), cs=t_of('Усередині'), wall=t_of('І ця капсула'),
         crib=t_of('Прямо'), nine=t_of('Дев'), doc=t_of('Лікарі'), father=t_of('Лише коли'), off=t_of('Прилад зашкалив'), cut=t_of('Частину'),
         inside=t_of('А всередині'), ask=t_of('Ви знали'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; GREEN = hx('7CFF6B'); CONC = hx('8C8A84'); CONC2 = hx('6E6C66')
S = F.S

def dark(c, col=hx('0B0A0C')): c.set_source_rgb(*col); c.paint()

def glow(c, x, y, r, a=1.0, col=GREEN):
    rg = cairo.RadialGradient(x, y, 0, x, y, r); rg.add_color_stop_rgba(0, *col, 0.55 * a); rg.add_color_stop_rgba(1, *col, 0)
    c.set_source(rg); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

def panel_block(c, t, x0=140, y0=520, cols=5, rows=9, lit=None, night=True):
    rrect(c, x0, y0, cols * 160, rows * 130, 4); fill(c, hx('3A3C40') if night else hx('A8A49A'))
    for r in range(rows):
        for k in range(cols):
            on = lit(r, k) if lit else ((r * 7 + k * 3) % 5 == 0)
            rrect(c, x0 + 30 + k * 160, y0 + 30 + r * 130, 100, 70, 4)
            fill(c, hx('FFD27A') if (on and night) else (hx('1C1E22') if night else hx('5E6E7A')), 0.95)
        line(c, x0, y0 + (r + 1) * 130, x0 + cols * 160, y0 + (r + 1) * 130, 3, hx('2A2C30') if night else hx('8C887E'))

def capsule(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -40, -18, 80, 36, 18); fill(c, hx('C9CDD2')); line(c, -20, -18, -20, 18, 3, hx('8A8F96'))
    c.restore(); glow(c, x, y, 120 * s, a)

def wall_section(c, t, cap=True, rays=0.0):
    rrect(c, 0, 300, W, 1300, 0); fill(c, CONC)
    random.seed(4)
    for k in range(260): circle(c, random.uniform(0, W), random.uniform(300, 1600), random.uniform(3, 12), random.choice([CONC2, hx('A09D96'), hx('5C5A55')]))
    if cap:
        capsule(c, 620, 900, 1.0, 0.8 + 0.2 * math.sin(t * 4))
        if rays > 0:
            for k in range(10):
                a = -math.pi / 2 + (k - 4.5) * 0.25; L = 900 * rays
                c.set_dash([18, 14]); line(c, 620, 900, 620 + math.cos(a + math.pi / 2) * L, 900 + math.sin(a + math.pi / 2) * L * 0.4, 4, GREEN, 0.5)
            c.set_dash([])

def room(c, t, crib=True, rays=0.0):
    rrect(c, 0, 0, W, H, 0); fill(c, hx('2E3A3A'))
    for k in range(9): rrect(c, k * 130, 0, 60, 1500, 0); fill(c, hx('344242'))     # wallpaper stripes
    rrect(c, 0, 1500, W, 420, 0); fill(c, hx('4A3626'))
    if rays > 0:
        for k in range(6):
            y = 980 + k * 70; c.set_dash([20, 14]); line(c, 0, y, lerp(0, 900, rays), y + 40, 5, GREEN, 0.45); c.set_dash([])
        glow(c, 0, 1150, 500, rays * 0.8)
    if crib:
        rrect(c, 120, 1040, 640, 40, 8); fill(c, hx('C9A26A')); rrect(c, 120, 1380, 640, 40, 8); fill(c, hx('C9A26A'))
        for k in range(12): line(c, 150 + k * 52, 1080, 150 + k * 52, 1380, 10, hx('C9A26A'))
        rrect(c, 140, 1300, 600, 80, 20); fill(c, hx('E8E2D6')); line(c, 140, 1420, 140, 1520, 14, hx('C9A26A')); line(c, 740, 1420, 740, 1520, 14, hx('C9A26A'))
        circle(c, 680, 1290, 40, hx('D98C8C'))                                         # toy

def scene0(c, t):                 # hook: one apartment window among many
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('05070D')); g.add_color_stop_rgb(1, *hx('1A1F2E')); c.set_source(g); c.paint()
    panel_block(c, t, lit=lambda r, k: (r, k) == (5, 2) or (r * 7 + k * 3) % 6 == 0)
    x, y = 140 + 30 + 2 * 160 + 50, 520 + 30 + 5 * 130 + 35
    glow(c, x, y, 220, 0.7 + 0.3 * math.sin(t * 3))
    F.label(c, W / 2, 300, 'ХВОРІЛИ ОДИН ЗА ОДНИМ', pop(t, 0.4, 0.3), 56)
    if t > T['why']: F.stamp(c, W / 2, 430, pop(t, T['why'] + 0.9, 0.25), 'ЧОМУ?', RED, 90, -0.05, True)

def scene1(c, t):                 # 1980, new building
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('7E93A6')); g.add_color_stop_rgb(1, *hx('D9D0BC')); c.set_source(g); c.paint()
    k = eo((t - T['y80'] - 1.0) / 3.0); rows = max(1, int(9 * k))
    panel_block(c, t, y0=520 + (9 - rows) * 130, rows=rows, night=False)
    line(c, 900, 1700, 900, 300, 16, hx('E0A020')); line(c, 600, 320, 1060, 320, 14, hx('E0A020')); line(c, 700, 320, 700, 520 + (9 - rows) * 130 - 40, 4, INK)
    F.typewriter(c, '1980', W / 2, 260, 150, WHITE, t, T['y80'] + 0.1, cps=8)
    F.label(c, W / 2, 400, 'КРАМАТОРСЬК', pop(t, T['y80'] + 2.4, 0.3), 60)

def scene2(c, t):                 # gravel from a local quarry
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('9AA8B0')); g.add_color_stop_rgb(1, *hx('C9BEA6')); c.set_source(g); c.paint()
    for k, col in enumerate(('A89A80', '9A8C72', '8A7C62', '7A6C54')):
        c.move_to(0, 700 + k * 200); c.line_to(W, 760 + k * 200); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx(col))
    x = lerp(-300, W + 300, ((t - T['grav']) / 3.0) % 1)
    c.save(); c.translate(x, 1400); rrect(c, -200, -150, 260, 120, 8); fill(c, hx('C97A20')); rrect(c, 60, -130, 110, 100, 10); fill(c, hx('B36A18'))
    c.move_to(-200, -150); c.line_to(-160, -200); c.line_to(40, -200); c.line_to(60, -150); fill(c, hx('8A7C62'))
    for xx in (-150, 20, 120): circle(c, xx, -20, 34, INK)
    c.restore()
    F.label(c, W / 2, 380, "ЩЕБІНЬ ІЗ КАР'ЄРУ", pop(t, T['grav'] + 0.3, 0.3), 64)

def scene3(c, t):                 # a lost capsule in the gravel
    dark(c, hx('2A2520'))
    random.seed(7)
    for k in range(500): circle(c, random.uniform(0, W), random.uniform(0, H), random.uniform(8, 30), random.choice([hx('6E6458'), hx('857A6C'), hx('5A5248'), hx('9A8E7E')]))
    s = 1 + 1.5 * eo((t - T['lost']) / 3.0)
    capsule(c, W / 2, 980, s, 0.9)
    F.label(c, W / 2, 380, 'ЗАГУБЛЕНА КАПСУЛА', pop(t, T['lost'] + 1.2, 0.3), 62, F.FIRE2)

def scene4(c, t):                 # caesium inside
    dark(c)
    F.trefoil(c, W / 2, 820, 220 * min(1, pop(t, T['cs'] + 0.2, 0.4)), 0.95, col=GREEN)
    text_c(c, 'ЦЕЗІЙ-137', W / 2, 1220, 110 * min(1, pop(t, T['cs'] + 0.9, 0.35)) + 1, GREEN)

def scene5(c, t):                 # into the concrete wall
    dark(c, hx('1A1A1C'))
    wall_section(c, t, rays=clamp((t - T['wall'] - 1.2) / 1.5))
    F.label(c, W / 2, 230, 'У БЕТОННІЙ СТІНІ', pop(t, T['wall'] + 0.8, 0.3), 64)

def scene6(c, t):                 # a child's bed right by the wall
    room(c, t, rays=clamp((t - T['crib'] - 0.8) / 1.2))
    F.label(c, W / 2, 350, 'ДИТЯЧЕ ЛІЖКО — БІЛЯ СТІНИ', pop(t, T['crib'] + 0.5, 0.3), 54, F.FIRE2)

def scene7(c, t):                 # nine years
    dark(c)
    yr = 1980 + min(9, int((t - T['nine']) * 3.0))
    rrect(c, W / 2 - 300, 560, 600, 520, 20); fill(c, PAPER); rrect(c, W / 2 - 300, 560, 600, 130, 20); fill(c, RED)
    text_c(c, str(yr), W / 2, 880, 190, INK)
    F.label(c, W / 2, 1250, '9 РОКІВ', pop(t, T['nine'] + 1.8, 0.3), 90, F.FIRE2)

def scene8(c, t):                 # diagnosis
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    F.typewriter(c, 'МЕДИЧНА КАРТКА', 220, 620, 46, INK, t, T['doc'] + 0.1, cps=24, align='left')
    for k in range(3): rrect(c, 220, 680 + k * 70, 600 - k * 120, 30, 4); fill(c, hx('B9AE96'))
    F.typewriter(c, 'ДІАГНОЗ:', 220, 1000, 52, INK, t, T['doc'] + 0.6, cps=20, align='left')
    F.stamp(c, W / 2, 1120, pop(t, T['doc'] + 1.3, 0.22), 'ЛЕЙКЕМІЯ', RED, 80, -0.06)

def scene9(c, t):                 # a father checks the wall with a dosimeter
    room(c, t, crib=True, rays=0.3)
    c.save(); c.translate(1500 - 600 * eo((t - T['father']) / 2.5), 1500); S(c, 1.5)
    rrect(c, -60, -330, 120, 230, 40); fill(c, hx('1A1A1E')); circle(c, 0, -380, 50, hx('1A1A1E'))
    rrect(c, -50, -100, 45, 110, 14); fill(c, hx('1A1A1E')); rrect(c, 5, -100, 45, 110, 14); fill(c, hx('1A1A1E')); c.restore()
    lvl = clamp((t - T['father'] - 2.0) / 3.0) * 0.8
    D.geiger(c, 760, 600, 1.4, lvl)
    F.label(c, W / 2, 330, 'БАТЬКО ШУКАЄ ПРИЧИНУ', pop(t, T['father'] + 0.4, 0.3), 54)

def scene10(c, t):                # off the scale
    room(c, t, crib=True, rays=1.0)
    D.geiger(c, W / 2, 800, 2.0, 1.0)
    c.set_source_rgba(*RED, 0.18 * (0.5 + 0.5 * math.sin(t * 18))); c.paint()
    F.stamp(c, W / 2, 400, pop(t, T['off'] + 0.4, 0.22), 'ЗАШКАЛИВ', RED, 100, -0.06, True)

def scene11(c, t):                # the wall piece cut out, tiny capsule inside
    dark(c, hx('1A1A1C'))
    if t < T['inside']:
        k = eo((t - T['cut'] - 0.3) / 1.2)
        wall_section(c, t, cap=False)
        c.save(); c.translate(0, -300 * k); rrect(c, 420, 700, 400, 400, 0); fill(c, hx('A09D96')); c.restore()
        c.set_dash([24, 14]); c.set_line_width(8); c.set_source_rgb(*RED); c.rectangle(420, 700, 400, 400); c.stroke(); c.set_dash([])
        F.label(c, W / 2, 230, 'СТІНУ ВИРІЗАЛИ', pop(t, T['cut'] + 0.3, 0.3), 64)
    else:
        capsule(c, W / 2, 900, 3.0, 1.0)
        line(c, W / 2 - 120, 1120, W / 2 + 120, 1120, 8, WHITE); line(c, W / 2 - 120, 1100, W / 2 - 120, 1140, 8, WHITE); line(c, W / 2 + 120, 1100, W / 2 + 120, 1140, 8, WHITE)
        text_c(c, '< 1 СМ', W / 2, 1210, 70, WHITE)
        F.label(c, W / 2, 400, 'МЕНША ЗА НІГОТЬ', pop(t, T['inside'] + 1.5, 0.3), 70, GREEN)

def scene12(c, t):
    scene5(c, t)
    c.set_source_rgba(0, 0, 0, 0.62 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
SCENES = [0, T['y80'], T['grav'], T['lost'], T['cs'], T['wall'], T['crib'], T['nine'], T['doc'], T['father'], T['off'], T['cut'], T['ask'], DUR + 1]
HITS = [T['why'] + 0.9, T['cs'] + 0.2, T['doc'] + 1.3, T['off'] + 0.4]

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
