"""Reel ua/003 — the Nedelin catastrophe (Baikonur, 24 Oct 1960). Hook: one cigarette saved his life.
Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))      # palette, stamp, typewriter, label, grade
D = _load('film002', os.path.join(HERE, '..', '002', 'film.py'))      # figure, beam
os.chdir(HERE)
t_of, DUR = load_timing('align.json')                                     # must come after the module loads
T = dict(dozens=t_of('А десятки'), oct=t_of('Жовтень'), bay=t_of('Байконур'), pad=t_of('На старті'), rush=t_of('Її готують'),
         near=t_of('Поруч'), ign=t_of('Раптом'), hell=t_of('За секунди'), dead=t_of('Загинули'), lie=t_of('А країні'),
         truth=t_of('Правду'), chief=t_of('А головний'), smoke=t_of('За спогадами'), ask=t_of('Ви знали'))
BOOM = T['hell'] + 0.25
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
S = F.S

def ember(c, x, y, t, s=1.0):
    fl = 0.75 + 0.25 * math.sin(t * 7) + 0.1 * math.sin(t * 23)
    rg = cairo.RadialGradient(x, y, 0, x, y, 90 * s); rg.add_color_stop_rgba(0, 1, 0.55, 0.15, 0.7 * fl); rg.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
    c.set_source(rg); c.arc(x, y, 90 * s, 0, 2 * math.pi); c.fill()
    circle(c, x, y, 9 * s, (1, 0.75 * fl, 0.3))
    for k in range(5):  # smoke wisps
        ph = (t * 0.35 + k / 5) % 1
        c.set_line_width(4 * s); c.set_source_rgba(0.8, 0.8, 0.85, 0.25 * (1 - ph))
        c.move_to(x, y - 10); c.curve_to(x + 30 * math.sin(t + k), y - 80 * ph, x - 40 * math.sin(t * 0.7 + k), y - 160 * ph, x + 20 * math.sin(k), y - 260 * ph); c.stroke()

def profile(c, x, y, s, col=hx('050506')):
    """man in profile with a hat, holding a cigarette at the mouth"""
    c.save(); c.translate(x, y); S(c, s)
    circle(c, 0, -420, 70, col)
    rrect(c, -95, -480, 190, 30, 10); fill(c, col); rrect(c, -60, -560, 120, 90, 25); fill(c, col)   # hat
    c.move_to(55, -420); c.line_to(85, -400); c.line_to(55, -380); fill(c, col)                        # nose
    rrect(c, -110, -350, 220, 360, 60); fill(c, col)                                                    # coat
    line(c, 60, -250, 120, -390, 34, col)                                                                # arm to mouth
    line(c, 112, -392, 150, -396, 6, (0.9, 0.9, 0.88))                                                  # cigarette
    c.restore()

def rocket(c, x, base, h, t, lights=True, ignite=0.0):
    w = h * 0.075
    c.save()
    # service tower
    c.set_line_width(5); c.set_source_rgba(0.25, 0.27, 0.3, 1)
    for k in range(9):
        y = base - k * h / 9; c.move_to(x + w * 1.6, y); c.line_to(x + w * 3.4, y - h / 9); c.move_to(x + w * 3.4, y); c.line_to(x + w * 1.6, y - h / 9)
    c.stroke(); line(c, x + w * 1.6, base, x + w * 1.6, base - h, 7, (0.25, 0.27, 0.3)); line(c, x + w * 3.4, base, x + w * 3.4, base - h, 7, (0.25, 0.27, 0.3))
    # body: two stages
    g = cairo.LinearGradient(x - w, 0, x + w, 0); g.add_color_stop_rgb(0, 0.55, 0.57, 0.55); g.add_color_stop_rgb(0.4, 0.86, 0.87, 0.84); g.add_color_stop_rgb(1, 0.35, 0.36, 0.36)
    c.set_source(g); rrect(c, x - w, base - h, 2 * w, h, 8); c.fill()
    c.move_to(x - w, base - h); c.line_to(x, base - h - w * 2.2); c.line_to(x + w, base - h); c.close_path(); c.set_source(g); c.fill()
    line(c, x - w, base - h * 0.55, x + w, base - h * 0.55, 6, (0.2, 0.2, 0.22))
    rrect(c, x - w * 0.9, base - h * 0.3, w * 1.8, h * 0.05, 3); fill(c, RED, 0.85)
    for k in (-1, 1): c.move_to(x + k * w, base - h * 0.12); c.line_to(x + k * w * 1.9, base); c.line_to(x + k * w, base); c.close_path(); fill(c, (0.4, 0.42, 0.42))
    c.restore()
    if ignite > 0:  # second-stage engine fires mid-rocket
        F.flame(c, x, base - h * 0.55 + 10, -0.0001, 0, t)  # no-op keeps API symmetrical
        yy = base - h * 0.55
        for k in range(3):
            fl = 1 + 0.2 * math.sin(t * 30 + k)
            c.save(); c.translate(x, yy); c.scale(fl, fl)
            c.move_to(-w, 0); c.curve_to(-w * 2, 80 * ignite, -w * 0.5, 260 * ignite, 0, 340 * ignite); c.curve_to(w * 0.5, 260 * ignite, w * 2, 80 * ignite, w, 0)
            fill(c, [F.EMBER, F.FIRE, F.FIRE2][k], 0.9); c.restore()
    if lights:
        for k, lx in enumerate((x - 420, x + 420)):
            D.beam(c, lx, base - 40, x + (k * 2 - 1) * -w, base - h * 0.6, 0.18)

def steppe_night(c, t, glow=0.0):
    F.sky(c, t, top=hx('04050A'), bot=hx('141622'), glow=glow)
    F.steppe(c, 1420, hx('08090B'))

def people(c, t, n=9, base=1440, s=0.32, xs=None):
    random.seed(9)
    for k in range(n):
        x = xs[k] if xs else 160 + k * 95 + random.uniform(-20, 20)
        D.figure(c, x, base + random.uniform(-6, 6), s * random.uniform(0.9, 1.1), t + k)

# ---------- scenes ----------
def scene0(c, t):                 # hook: a cigarette in the dark
    c.set_source_rgb(*hx('030304')); c.paint()
    rg = cairo.RadialGradient(820, 900, 0, 820, 900, 600)
    a = 0.10 + (0.25 if t > T['dozens'] else 0) * (0.5 + 0.5 * math.sin(t * 9))
    rg.add_color_stop_rgba(0, *F.EMBER, a); rg.add_color_stop_rgba(1, *F.EMBER, 0); c.set_source(rg); c.paint()
    bl = cairo.RadialGradient(470, 1000, 0, 470, 1000, 620)   # cold back-light so the silhouette reads
    bl.add_color_stop_rgba(0, 0.45, 0.5, 0.6, 0.55); bl.add_color_stop_rgba(1, 0.45, 0.5, 0.6, 0)
    c.set_source(bl); c.paint()
    profile(c, 360, 1560, 1.45)
    ember(c, 360 + 150 * 1.45 + 4, 1560 - 396 * 1.45, t, 2.0)
    F.typewriter(c, 'ОДНА СИГАРЕТА…', W / 2, 360, 76, WHITE, t, 0.6, cps=20)

def scene1(c, t):                 # date, place
    if t < T['bay']:
        c.set_source_rgb(*hx('050608')); c.paint()
        F.typewriter(c, 'ЖОВТЕНЬ', W / 2, 820, 120, WHITE, t, T['oct'] + 0.05, cps=14)
        F.typewriter(c, '1960', W / 2, 1010, 210, F.FIRE2, t, T['oct'] + 0.6, cps=8)
    else:
        steppe_night(c, t); rocket(c, W / 2, 1420, 760, t)
        F.label(c, W / 2, 330, 'КОСМОДРОМ БАЙКОНУР', pop(t, T['bay'] + 0.1, 0.35), 62, F.FIRE2)

def scene2(c, t):                 # new rocket made in Dnipro, rushed
    steppe_night(c, t)
    rocket(c, W / 2, 1420, 860 + 30 * eio((t - T['pad']) / 4), t)
    F.label(c, W / 2, 300, 'РАКЕТА Р-16', pop(t, T['pad'] + 0.1, 0.35), 64, WHITE)
    F.label(c, W / 2, 400, 'КБ ЯНГЕЛЯ · ДНІПРО', pop(t, T['pad'] + 0.8, 0.35), 50, F.FIRE2)
    if t > T['rush']:
        F.stamp(c, 260, 640, pop(t, T['rush'] + 0.2, 0.25), 'ПОСПІХ', RED, 76, -0.1, True)
        # fast-spinning clock
        cx, cy, r = 830, 640, 110
        circle(c, cx, cy, r, PAPER); c.set_line_width(8); c.set_source_rgb(*INK); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()
        a1 = (t - T['rush']) * 9; a2 = (t - T['rush']) * 0.9
        line(c, cx, cy, cx + math.cos(a1) * r * 0.85, cy + math.sin(a1) * r * 0.85, 6, RED)
        line(c, cx, cy, cx + math.cos(a2) * r * 0.55, cy + math.sin(a2) * r * 0.55, 10, INK)

def scene3(c, t):                 # engineers, soldiers, the marshal
    steppe_night(c, t)
    rocket(c, W / 2, 1420, 900, t)
    people(c, t, n=9)
    F.pin(c, 640, 1250, pop(t, T['near'] + 1.2), 'МАРШАЛ НЄДЄЛІН')
    F.label(c, W / 2, 330, 'ІНЖЕНЕРИ · ВІЙСЬКОВІ', pop(t, T['near'] + 0.2, 0.35), 54)

def scene4(c, t):                 # the engine fires
    steppe_night(c, t, glow=0.5 * clamp((t - T['ign']) / 1.2))
    rocket(c, W / 2, 1420, 900, t, ignite=eo((t - T['ign'] - 0.3) / 0.8))
    people(c, t, n=9)
    c.set_source_rgba(*RED, 0.22 * (0.5 + 0.5 * math.sin(t * 12))); c.paint()
    F.stamp(c, W / 2, 330, pop(t, T['ign'] + 0.4, 0.22), 'ДВИГУН УВІМКНУВСЯ', RED, 62, -0.05, True)

def scene5(c, t):                 # fireball
    k = eo((t - BOOM) / 1.6) if t > BOOM else 0
    steppe_night(c, t, glow=1.0)
    if t < BOOM: rocket(c, W / 2, 1420, 900, t, ignite=1.0)
    F.smoke(c, W / 2, 1300, t, n=14, spread=1.8, a=0.75)
    for i, (col, sc) in enumerate([(F.EMBER, 1.0), (F.FIRE, 0.7), (F.FIRE2, 0.4)]):
        r = (260 + 640 * k) * sc
        rg = cairo.RadialGradient(W / 2, 1150, r * 0.2, W / 2, 1150, r)
        rg.add_color_stop_rgba(0, *col, 0.95); rg.add_color_stop_rgba(1, *col, 0)
        c.set_source(rg); c.arc(W / 2, 1150, r, 0, 2 * math.pi); c.fill()
    F.rocks(c, W / 2, 1300, BOOM, t, n=34)
    F.steppe(c, 1420, hx('08090B'))

def scene6(c, t):                 # the dead
    c.set_source_rgb(*hx('0A0908')); c.paint()
    F.smoke(c, W / 2, 1500, t, n=10, spread=1.6, a=0.5)
    n = int(78 * eo((t - T['dead'] - 0.3) / 1.6))
    text_c(c, str(n), W / 2, 820, 300, WHITE, True, clamp((t - T['dead']) / 0.3))
    F.label(c, W / 2, 1040, 'ЗА РІЗНИМИ ДАНИМИ', pop(t, T['dead'] + 0.3, 0.35), 50)
    if t > T['dead'] + 2.3:
        F.stamp(c, W / 2, 560, pop(t, T['dead'] + 2.3, 0.25), 'ДО 126 ЛЮДЕЙ', RED, 70, -0.05, True)

def scene7(c, t):                 # the lie and 29 years
    c.set_source_rgb(*hx('121010')); c.paint()
    if t < T['truth']:
        c.save(); c.translate(W / 2, 950); c.rotate(-0.025)
        rrect(c, -460, -520, 920, 1040, 4); fill(c, PAPER)
        text_c(c, 'ГАЗЕТА', 0, -440, 70, INK); line(c, -420, -390, 420, -390, 6, INK)
        for k in range(12): line(c, -420 + (k % 2) * 450, -60 + (k // 2) * 70, -40 + (k % 2) * 450, -60 + (k // 2) * 70, 6, INK, 0.25)
        c.restore()
        F.typewriter(c, 'МАРШАЛ ЗАГИНУВ', W / 2, 700, 66, INK, t, T['lie'] + 0.6, cps=20)
        F.typewriter(c, 'В АВІАКАТАСТРОФІ', W / 2, 790, 66, INK, t, T['lie'] + 1.4, cps=20)
        F.stamp(c, W / 2, 1080, pop(t, T['lie'] + 3.2, 0.22), 'НЕПРАВДА', RED, 96, -0.12)
    else:
        yrs = 1960 + int(29 * eio((t - T['truth'] - 0.2) / 1.6))
        text_c(c, str(yrs), W / 2, 900, 240, F.FIRE2 if yrs < 1989 else WHITE)
        if yrs >= 1989: F.label(c, W / 2, 1110, 'ПРАВДУ ВИЗНАЛИ', pop(t, T['truth'] + 1.9, 0.3), 60, F.FIRE2)

def scene8(c, t):                 # twist: the chief designer behind a bunker, smoking
    c.set_source_rgb(*hx('050505')); c.paint()
    rg = cairo.RadialGradient(820, 800, 0, 820, 800, 900); rg.add_color_stop_rgba(0, *F.FIRE, 0.55); rg.add_color_stop_rgba(1, *F.EMBER, 0)
    c.set_source(rg); c.paint()
    F.smoke(c, 820, 1100, t, n=10, spread=1.2, a=0.55)
    rrect(c, 520, 1040, 560, 500, 10); fill(c, hx('1B1C1F'))                       # concrete bunker
    line(c, 520, 1040, 1080, 1040, 10, hx('2E3034'))
    profile(c, 330, 1540, 1.25)
    ember(c, 330 + 150 * 1.25 + 4, 1540 - 396 * 1.25, t, 1.7)
    F.label(c, W / 2, 330, 'МИХАЙЛО ЯНГЕЛЬ', pop(t, T['chief'] + 0.2, 0.35), 64, WHITE)
    F.stamp(c, W / 2, 470, pop(t, T['chief'] + 1.0, 0.22), 'ВИЖИВ', hx('1F8A4C'), 90, -0.06, True)
    if t > T['smoke']: F.label(c, W / 2, 610, 'за спогадами — відійшов покурити', pop(t, T['smoke'] + 0.3, 0.3), 40, F.FIRE2)

def scene9(c, t):
    scene8(c, t)
    c.set_source_rgba(0, 0, 0, 0.6 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШИ В КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]
SCENES = [0, T['oct'], T['pad'], T['near'], T['ign'], T['hell'], T['dead'], T['lie'], T['chief'], T['ask'], DUR + 1]
HITS = [T['rush'] + 0.2, T['ign'] + 0.4, BOOM, T['dead'] + 2.3, T['lie'] + 3.2, T['chief'] + 1.0]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t)
    lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5)
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    if 0 <= t - BOOM < 1.5: shake = max(shake, 45 * (1 - (t - BOOM) / 1.5))
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * 3, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * 3)
    c.scale(z, z); c.translate(-W / 2, -H / 2)
    SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32)
    img = img * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS + [BOOM]:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1
            img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.0
    if idx > 0 and lt < 0.16: fl = 0.45 * (1 - lt / 0.16)
    if 0 <= t - BOOM < 0.5: fl = max(fl, 1.0 - (t - BOOM) / 0.5)
    if fl > 0: img = img * (1 - fl) + 255 * fl
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    captions(pil, t)
    d = ImageDraw.Draw(pil); d.rectangle([0, H - 10, int(W * t / DUR), H], fill=(255, 178, 56))
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for s in sys.argv[1:]:
            frame(float(s)).resize((540, 960)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c_{s}.png'))
    else:
        N = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
