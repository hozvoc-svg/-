"""Reel ua/026 — Balaklava, Object 825 GTS: secret submarine base inside a mountain, closed town, 2025 barriers.
Classic vector style. No people harmed. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(bal=t_of('Балаклава'), map=t_of('Але в радянські'), cl=t_of('Місто зробили'), rel=t_of('Навіть родичі'),
         tun=t_of('А в горі'), sub=t_of('Підводний човен'), doc=t_of('У документах'), nuke=t_of('Розрахунок'), hit=t_of('Сховище'),
         end=t_of('Після розпаду'), loot=t_of('Її розграбили'), y25=t_of('Але у дві'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
SEA = hx('1C4A6E'); ROCK = hx('6A6258'); ROCK2 = hx('4A443C'); INKC = hx('0E1A24')

def sea(c, t, y, col=SEA):
    c.rectangle(0, y, W, H - y); fill(c, col)
    for k in range(22):
        xx = (k * 83 + t * (25 + k % 3 * 8)) % (W + 120) - 60; c.rectangle(xx, y + 10 + (k % 5) * 18, 60, 4); fill(c, WHITE, 0.25)

def mountain(c, y, col=ROCK, xray=0.0, t=0.0, sub_k=None):
    """Big mountain from x=-40..W+40 with peak; optional x-ray tunnel with a submarine moving inside."""
    c.move_to(-60, y); c.line_to(120, y - 520); c.line_to(380, y - 760); c.line_to(560, y - 640); c.line_to(820, y - 820); c.line_to(W + 60, y - 420); c.line_to(W + 60, y)
    c.close_path(); fill(c, col)
    c.move_to(380, y - 760); c.line_to(440, y - 700); c.line_to(330, y - 690); c.close_path(); fill(c, WHITE, 0.15)
    for k in range(9):
        c.move_to(80 + k * 110, y - 80 - (k * 37) % 200); c.line_to(130 + k * 110, y - 120 - (k * 37) % 200); c.set_line_width(5); c.set_source_rgba(*ROCK2, 0.8); c.stroke()
    if xray > 0:
        rrect(c, -20, y - 300, W + 40, 190, 40); fill(c, hx('1A2430'), xray)
        rrect(c, -20, y - 200, W + 40, 90, 10); fill(c, hx('2A5A80'), xray)
        for k in range(8): c.rectangle(60 + k * 130, y - 290, 40, 10); fill(c, hx('FFD060'), xray * (0.6 + 0.4 * math.sin(t * 3 + k)))
        if sub_k is not None: submarine(c, -260 + (W + 520) * sub_k, y - 190, 0.95, xray)

def submarine(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.move_to(-230, 0); c.curve_to(-230, -50, -180, -60, -120, -60); c.line_to(170, -60); c.curve_to(240, -60, 260, -20, 260, 0)
    c.curve_to(260, 20, 240, 40, 170, 40); c.line_to(-120, 40); c.curve_to(-180, 40, -230, 30, -230, 0); c.close_path(); fill(c, hx('22262C'), a)
    rrect(c, -10, -120, 110, 64, 10); fill(c, hx('22262C'), a); c.rectangle(40, -160, 8, 44); fill(c, hx('22262C'), a)
    text_c(c, 'С-', -60, -10, 34, hx('8A9098'), a=a)
    c.restore()

def town(c, t, y, a=1.0):
    rnd = np.random.RandomState(3)
    for k in range(9):
        x = 60 + k * 115; h = 110 + rnd.rand() * 90
        c.rectangle(x, y - h, 95, h); fill(c, hx('E8DCC0'), a); c.move_to(x - 8, y - h); c.line_to(x + 47, y - h - 50); c.line_to(x + 103, y - h); c.close_path(); fill(c, hx('B8583A'), a)
        for j in range(2): c.rectangle(x + 15 + j * 40, y - h + 30, 24, 30); fill(c, hx('3A5A7A'), a)
    for k in range(4): boat_y = y + 60; c.move_to(100 + k * 250, boat_y); c.line_to(200 + k * 250, boat_y); c.line_to(180 + k * 250, boat_y + 24); c.line_to(120 + k * 250, boat_y + 24); c.close_path(); fill(c, WHITE, a)

def cmap(c, t, erase=0.0):
    c.set_source_rgb(*hx('D8D0B0')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    c.rectangle(0, 1250, W, H); fill(c, hx('8AB0D0'))
    c.move_to(-20, 1250); c.curve_to(200, 1150, 380, 900, 560, 980); c.curve_to(760, 1060, 900, 1000, W + 20, 900); c.line_to(W + 20, 1250); c.close_path(); fill(c, hx('C8B888'))
    for (x, y, nm) in ((820, 960, 'СЕВАСТОПОЛЬ'), ):
        circle(c, x, y, 14, INKC); text_c(c, nm, x, y - 40, 34, INKC)
    a = 1 - erase
    circle(c, 520, 1150, 14, INKC, a); text_c(c, 'БАЛАКЛАВА', 520, 1110, 36, INKC, a=a)
    if erase > 0.6:
        rrect(c, 420, 1080, 200, 110, 8); fill(c, hx('D8D0B0'), clamp((erase - 0.6) * 3)); 
        text_c(c, '?', 520, 1150, 90, RED, a=clamp((erase - 0.6) * 3))

def barrier(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-360, -160, 60, 160); fill(c, hx('3A3A3A')); rrect(c, -380, -260, 100, 100, 10); fill(c, hx('5A5A5A'))
    circle(c, -330, -210, 22, (1, 0.15, 0.1), 0.5 + 0.5 * (math.sin(t * 6) > 0))
    for k in range(8): c.rectangle(-330 + k * 90, -134, 90, 28); fill(c, RED if k % 2 == 0 else WHITE)
    rrect(c, 160, -460, 380, 220, 12); fill(c, hx('E8E2CC')); c.set_line_width(10); c.set_source_rgb(*RED); rrect(c, 160, -460, 380, 220, 12); c.stroke()
    text_c(c, 'СТОП', 350, -385, 50, RED); text_c(c, 'ПРЕД\'ЯВІТЬ ПЕРЕПУСТКУ', 350, -320, 26, hx('1A1A1A'))
    c.rectangle(340, -240, 20, 240); fill(c, hx('3A3A3A'))
    c.restore()

def pass_card(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(-0.05)
    rrect(c, -260, -170, 520, 340, 16); fill(c, hx('C8D8B0')); rrect(c, -240, -150, 480, 300, 10); fill(c, hx('E8F0D8'))
    text_c(c, 'ПЕРЕПУСТКА', 0, -100, 46, INKC)
    c.rectangle(-210, -50, 120, 150); fill(c, hx('A8B098'))
    for k in range(5): c.rectangle(-60, -40 + k * 34, 260 - (k % 2) * 60, 10); fill(c, INKC, 0.5)
    c.restore()

def document(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(0.04)
    rrect(c, -360, -470, 720, 940, 16); fill(c, hx('B89B5E')); rrect(c, -330, -440, 660, 880, 10); fill(c, hx('E8DFC6'))
    text_c(c, 'ОБ\'ЄКТ', 0, -330, 60, hx('2A2A2A')); text_c(c, '825 ГТС', 0, -240, 84, hx('2A2A2A'))
    for k in range(9):
        c.rectangle(-270, -140 + k * 50, 540 - (k % 3) * 90, 12); fill(c, hx('3A3A3A'), 0.55)
    c.restore()

def flash(c, t, k):
    sky(c, hx('2A1A10'), hx('F0A050')); 
    circle(c, 760, 520, 120 + 260 * k, hx('FFF0C0'), 0.9 * (1 - k * 0.5))
    circle(c, 760, 520, 80 + 140 * k, WHITE, 0.9)

def buoys(c, t, y, n=14):
    c.set_line_width(6); c.set_source_rgb(*hx('2A2A2A')); c.move_to(0, y); c.line_to(W, y); c.stroke()
    for k in range(n):
        x = 30 + k * (W - 60) / (n - 1); yy = y + math.sin(t * 2 + k) * 6
        rrect(c, x - 26, yy - 24, 52, 40, 10); fill(c, hx('E8A020') if k % 2 else hx('D8D8D0'))

def scene0(c, t):                 # mountain → x-ray: submarine inside
    lt = t - SCENES[0]; sky(c, hx('6A90B8'), hx('E0D0B0'))
    xr = eio((t - 1.2) / 1.0)
    mountain(c, 1450, ROCK, xr, t, ((t - 1.6) / 4.0) % 1 if xr > 0 else None)
    sea(c, t, 1450)
    topshade(c)
    F.label(c, W / 2, 300, 'ГОРА В КРИМУ', pop(t, 0.3), 66)
    if xr > 0: F.label(c, W / 2, 420, 'А ВСЕРЕДИНІ — ЧОВНИ', pop(t, 1.6), 62, WHITE, RED)

def scene1(c, t):                 # quiet town → erased from maps
    lt = t - SCENES[1]
    if t < T['map']:
        sky(c, hx('7AA8D0'), hx('E8D8B8')); mountain(c, 1100, hx('8A8070')); sea(c, t, 1220); town(c, t, 1220)
        topshade(c, 600, 0.45)
        F.label(c, W / 2, 300, 'БАЛАКЛАВА', pop(t, T['bal'] + 0.1), 70)
        F.label(c, W / 2, 420, 'ТИХЕ МІСТЕЧКО', pop(t, T['bal'] + 1.0), 56, ORANGE)
    else:
        cmap(c, t, clamp((t - T['map'] - 1.5) / 2.0)); topshade(c, 600, 0.4)
        F.label(c, W / 2, 300, 'А НА КАРТАХ…', pop(t, T['map'] + 0.2), 62)
        if t > T['map'] + 2.4: F.label(c, W / 2, 420, 'ЙОГО НЕ БУЛО', pop(t, T['map'] + 2.4), 64, WHITE, RED)

def scene2(c, t):                 # closed town, passes
    lt = t - SCENES[2]; sky(c, hx('5A6470'), hx('B8B0A0')); c.rectangle(0, 1420, W, H); fill(c, hx('5A5A4A'))
    mountain(c, 1420, hx('7A7266'))
    barrier(c, W / 2 - 40, 1440, 0.9, t)
    topshade(c)
    F.stamp(c, W / 2, 330, pop(t, T['cl'] + 0.6, 0.3), 'ЗАКРИТЕ МІСТО', RED, 76)
    if t > T['rel']:
        pass_card(c, W / 2, 700, 0.9 * pop(t, T['rel'] + 0.6, 0.4) + 0.001, t)
        F.label(c, W / 2, 940, 'НАВІТЬ ДЛЯ РОДИЧІВ', pop(t, T['rel'] + 1.6), 56, ORANGE)

def scene3(c, t):                 # tunnel ~600 m, sub enters and vanishes
    lt = t - SCENES[3]; sky(c, hx('6A90B8'), hx('E0D0B0'))
    k = clamp((t - T['sub']) / 4.0)
    mountain(c, 1500, ROCK, clamp((t - T['tun'] - 1.0) / 1.0), t, -0.1 + 0.9 * k if t > T['sub'] else None)
    sea(c, t, 1500)
    topshade(c)
    F.label(c, W / 2, 300, 'ТУНЕЛЬ КРІЗЬ ГОРУ', pop(t, T['tun'] + 0.5), 62)
    F.label(c, W / 2, 420, '≈ 600 МЕТРІВ', pop(t, T['tun'] + 2.6), 62, ORANGE)
    if t > T['sub']: F.label(c, W / 2, 540, 'ЧОВЕН ЗНИКАВ У СКЕЛІ', pop(t, T['sub'] + 2.0), 54, WHITE, RED)

def scene4(c, t):                 # boring name
    lt = t - SCENES[4]; c.set_source_rgb(*hx('2A241C')); c.paint()
    document(c, W / 2, 1000, 0.95, t)
    F.stamp(c, W / 2, 1300, pop(t, T['doc'] + 2.6, 0.3), 'ЦІЛКОМ ТАЄМНО', RED, 66)
    topshade(c, 500, 0.5)
    F.label(c, W / 2, 300, 'НУДНА НАЗВА', pop(t, T['doc'] + 0.6), 62)

def scene5(c, t):                 # nuclear war
    lt = t - SCENES[5]; k = clamp((t - T['hit']) / 2.0)
    if t > T['hit']: flash(c, t, k)
    else: sky(c, hx('2A3040'), hx('6A6E70'))
    mountain(c, 1500, ROCK2 if t > T['hit'] else ROCK, 0.0, t); sea(c, t, 1500, hx('14304A'))
    topshade(c)
    F.label(c, W / 2, 300, 'РОЗРАХУНОК НА', pop(t, T['nuke'] + 0.3), 60)
    F.trefoil(c, W / 2, 520, 90 * min(1, pop(t, T['nuke'] + 1.0, 0.35)) + 0.1)
    F.label(c, W / 2, 680, 'ЯДЕРНУ ВІЙНУ', pop(t, T['nuke'] + 1.0), 62, ORANGE)
    if t > T['hit']: F.label(c, W / 2, 820, 'ВИТРИМАТИ ПРЯМИЙ УДАР', pop(t, T['hit'] + 1.6), 54, WHITE, RED)

def scene6(c, t):                 # abandoned, looted, museum
    lt = t - SCENES[6]; c.set_source_rgb(*hx('262C34')); c.paint()
    rrect(c, -20, 900, W + 40, 520, 60); fill(c, hx('3A424C'))
    rrect(c, -20, 1240, W + 40, 180, 10); fill(c, hx('1A3A50'))
    rnd = np.random.RandomState(5)
    for k in range(10): c.rectangle(80 + k * 100, 950 + rnd.rand() * 40, 30, 10); fill(c, hx('FFD060'), 0.25 if k % 3 else 0.8)
    for k in range(7): c.move_to(rnd.rand() * W, 1240); c.line_to(rnd.rand() * W, 1200 - rnd.rand() * 60); c.set_line_width(8); c.set_source_rgb(*hx('3A3430')); c.stroke()
    topshade(c)
    F.label(c, W / 2, 300, 'БАЗУ ПОКИНУЛИ', pop(t, T['end'] + 1.4), 62)
    if t > T['loot']: F.label(c, W / 2, 420, 'РОЗГРАБУВАЛИ', pop(t, T['loot'] + 0.3), 60, WHITE, RED)
    if t > T['loot'] + 1.4: F.label(c, W / 2, 540, 'ПОТІМ — МУЗЕЙ', pop(t, T['loot'] + 1.4), 56, ORANGE)

def scene7(c, t):                 # 2025: barriers at the bay entrance
    lt = t - SCENES[7]; sky(c, hx('3A4050'), hx('8A8A80'))
    mountain(c, 1250, hx('5A544A')); sea(c, t, 1250, hx('1A3A50'))
    buoys(c, t, 1330 + 0 * pop(t, T['y25'] + 2.0))
    if t < T['y25'] + 2.0: c.set_source_rgba(*hx('1A3A50'), 1); c.rectangle(0, 1300, W * (1 - clamp((t - T['y25']) / 2.0)), 80); c.fill()
    topshade(c)
    F.label(c, W / 2, 300, '2025', pop(t, T['y25'] + 0.4), 70, ORANGE)
    F.label(c, W / 2, 420, 'БУХТУ ЗНОВУ ЗАКРИВАЮТЬ', pop(t, T['y25'] + 2.6), 54, WHITE, RED)

def scene8(c, t):                 # question + subscribe
    sky(c, hx('2A3040'), hx('6A6E70')); mountain(c, 1500, ROCK, 1.0, t, 0.45); sea(c, t, 1500)
    c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    F.label(c, W / 2, 500, 'ОБ\'ЄКТ 825', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'НАВІЩО ЇМ ГОРА?', W / 2, 640, 88 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['bal'], T['cl'], T['tun'], T['doc'], T['nuke'], T['end'], T['y25'], T['ask'], DUR + 1]
HITS = [1.6, T['map'] + 2.4, T['cl'] + 0.6, T['doc'] + 2.6, T['hit'], T['loot'] + 0.3]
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
