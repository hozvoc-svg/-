"""Reel ua/025 — Kyiv Sea (Kyiv reservoir, 1960s): ~50 villages flooded, Teremtsi evacuated after Chornobyl, radioactive silt on the bottom.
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
T = dict(sea=t_of('Під Києвом'), und=t_of('А під цим'), y60=t_of('У шістдесятих'), two=t_of('За два'), vil=t_of('Під воду'),
         fam=t_of('Тисячі родин'), dz=t_of('Розповідають'), ter=t_of('Одне село'), y86=t_of('Але в тисяча'), chb=t_of('Через Чорнобиль'),
         mark=t_of('А Чорнобиль'), bot=t_of('На дні'), sci=t_of('Учені'), mem=t_of('Тож коли'), ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
WATER = hx('1C4A6E'); DEEP = hx('0A1E30'); INKC = hx('0E1A24')

def hut(c, x, y, s, col=hx('D8CFB8'), roof=hx('6A4A2A'), a=1.0, win=True):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-110, -150, 220, 150); fill(c, col, a)
    c.move_to(-140, -150); c.line_to(0, -270); c.line_to(140, -150); c.close_path(); fill(c, roof, a)
    if win:
        c.rectangle(-70, -110, 50, 50); fill(c, hx('3A5A7A'), a); c.rectangle(25, -110, 50, 50); fill(c, hx('3A5A7A'), a)
    c.restore()

def church(c, x, y, s, col=hx('E8E2D0'), dome=hx('C8A040'), a=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-90, -260, 180, 260); fill(c, col, a); c.rectangle(-50, -360, 100, 100); fill(c, col, a)
    c.move_to(-60, -360); c.curve_to(-60, -440, 0, -470, 0, -500); c.curve_to(0, -470, 60, -440, 60, -360); c.close_path(); fill(c, dome, a)
    c.rectangle(-4, -560, 8, 60); fill(c, dome, a); c.rectangle(-22, -540, 44, 8); fill(c, dome, a)
    c.rectangle(-25, -90, 50, 90); fill(c, hx('5A3A2A'), a)
    c.restore()

def surface(c, t, y, col=WATER):
    c.rectangle(0, y, W, H - y); fill(c, col)
    for k in range(22):
        xx = (k * 83 + t * (25 + k % 3 * 8)) % (W + 120) - 60; c.rectangle(xx, y + 10 + (k % 5) * 18, 60, 4); fill(c, WHITE, 0.25)

def boat(c, x, y, s, t):
    c.save(); c.translate(x, y + math.sin(t * 2) * 6); S(c, s); c.rotate(math.sin(t * 1.6) * 0.04)
    c.move_to(-120, -30); c.line_to(120, -30); c.line_to(90, 20); c.line_to(-90, 20); c.close_path(); fill(c, hx('F0F0F0'))
    c.rectangle(-4, -230, 8, 200); fill(c, hx('3A3A3A'))
    c.move_to(4, -220); c.line_to(110, -50); c.line_to(4, -50); c.close_path(); fill(c, WHITE)
    c.restore()

def underwater(c, t, top=0):
    g = cairo.LinearGradient(0, top, 0, H); g.add_color_stop_rgb(0, *hx('1E5A80')); g.add_color_stop_rgb(1, *DEEP)
    c.set_source(g); c.rectangle(0, top, W, H - top); c.fill()
    for k in range(6):                       # light rays
        x0 = 100 + k * 190 + math.sin(t * 0.5 + k) * 30
        c.move_to(x0, top); c.line_to(x0 + 60, top); c.line_to(x0 + 220, H); c.line_to(x0 + 120, H); c.close_path(); fill(c, WHITE, 0.04)
    for k in range(14):                      # bubbles
        ph = (t * 0.25 + k / 14) % 1; circle(c, 80 + k * 70 + math.sin(t + k) * 15, H - ph * (H - top), 5 + k % 4 * 2, WHITE, 0.25 * (1 - ph))

def silt(c, t, y, glow=0.0):
    c.move_to(0, y)
    for x in range(0, W + 60, 60): c.line_to(x, y + 20 * math.sin(x * 0.02))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3A3424'))
    if glow > 0:
        for k in range(40):
            x = (k * 137) % W; yy = y + 40 + (k * 53) % 300
            circle(c, x, yy, 6 + k % 3 * 3, hx('B8FF40'), glow * (0.35 + 0.35 * math.sin(t * 4 + k)))

def drowned_village(c, t, y, a=0.75):
    church(c, 540, y, 1.0, hx('6A8A9A'), hx('8A9A70'), a)
    for (x, s) in ((180, 0.9), (330, 0.7), (760, 0.8), (930, 0.95)): hut(c, x, y, s, hx('5A7A8A'), hx('3A5060'), a, False)
    for k in range(4): c.rectangle(80 + k * 280, y - 6, 120, 4); fill(c, hx('2A4050'), a)

def geiger(c, x, y, s, t, on=0.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -170, -120, 340, 240, 22); fill(c, hx('D8B040')); rrect(c, -130, -90, 260, 130, 10); fill(c, hx('F0EAD0'))
    c.set_line_width(4); c.set_source_rgb(*INKC); c.arc(0, 30, 100, math.pi * 1.15, math.pi * 1.85); c.stroke()
    a = math.pi * 1.2 + (0.55 * on + 0.08 * on * math.sin(t * 23)) * math.pi * 0.6
    c.set_line_width(6); c.set_source_rgb(*RED); c.move_to(0, 30); c.line_to(105 * math.cos(a), 30 + 105 * math.sin(a)); c.stroke()
    text_c(c, 'мкЗв/год', 0, 80, 26, INKC)
    c.set_line_width(10); c.set_source_rgb(*hx('2A2A2A')); c.move_to(170, 0); c.curve_to(260, 0, 260, 200, 200, 260); c.stroke()
    rrect(c, 160, 240, 80, 200, 18); fill(c, hx('4A4A4A'))
    c.restore()

def bulldozer(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -220, -110, 320, 70, 20); fill(c, hx('2A2A2A'))
    for k in range(5): circle(c, -190 + k * 65, -75, 22, hx('5A5A5A'))
    rrect(c, -180, -230, 220, 120, 10); fill(c, hx('E0A020')); rrect(c, -150, -340, 130, 110, 8); fill(c, hx('E0A020'))
    rrect(c, -130, -320, 90, 60, 6); fill(c, hx('9EC8E0'), 0.85); c.rectangle(-30, -300, 14, 70); fill(c, hx('2A2A2A'))
    c.rectangle(100, -160, 80, 14); fill(c, hx('3A3A3A'))
    c.move_to(180, -260); c.line_to(220, -260); c.line_to(240, -30); c.line_to(180, -30); c.close_path(); fill(c, hx('C89018'))
    c.restore()

def sign(c, x, y, s, txt, cross=0.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-170, -40, 12, 300); fill(c, hx('3A3A3A')); c.rectangle(158, -40, 12, 300); fill(c, hx('3A3A3A'))
    rrect(c, -230, -130, 460, 120, 8); fill(c, WHITE); c.set_line_width(8); c.set_source_rgb(*INKC); rrect(c, -220, -120, 440, 100, 6); c.stroke()
    text_c(c, txt, 0, -70, 58, INKC)
    if cross > 0:
        c.set_line_width(16); c.set_source_rgba(*RED, 1); k = cross
        c.move_to(-210, -20); c.line_to(-210 + 420 * k, -20 - 100 * k); c.stroke()
    c.restore()

def vmap(c, t, k_fill):
    c.set_source_rgb(*hx('D8D0B0')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    # Dnipro river line
    c.set_line_width(22); c.set_source_rgb(*hx('4A80B0')); c.move_to(560, 300)
    c.curve_to(520, 600, 600, 900, 520, 1200); c.curve_to(480, 1400, 560, 1550, 540, 1700); c.stroke()
    # reservoir blob growing from the dam at y=1250
    if k_fill > 0:
        c.save(); c.translate(540, 1250); c.scale(1.0, 1.0)
        rx, ry = 420 * k_fill + 20, 720 * k_fill + 20
        c.move_to(0, 0); c.curve_to(-rx, -ry * 0.2, -rx * 0.9, -ry, -rx * 0.2, -ry * 1.05); c.curve_to(rx * 0.4, -ry * 1.1, rx, -ry * 0.6, rx * 0.6, -ry * 0.1)
        c.close_path(); fill(c, hx('4A80B0'), 0.92); c.restore()
    rnd = np.random.RandomState(7)
    for i in range(50):
        x = 540 + (rnd.rand() - 0.5) * 520; y = 1200 - rnd.rand() * 580
        drown = clamp((k_fill - rnd.rand() * 0.9) * 6)
        circle(c, x, y, 12, INKC, 1 - drown); circle(c, x, y, 6, RED, (1 - drown))
    c.rectangle(440, 1240, 200, 26); fill(c, hx('5A5A5A')); text_c(c, 'ВИШГОРОД', 540, 1310, 34, INKC)
    text_c(c, 'КИЇВ ▼', 540, 1480, 34, INKC)

def scene0(c, t):                 # calm sea → camera dips: village below
    lt = t - SCENES[0]; dip = eio((t - T['und']) / 1.2) if t > T['und'] else 0
    off = -900 * dip
    c.save(); c.translate(0, off)
    sky(c, hx('7AA8D0'), hx('E8D8B8')); M.clouds(c, t, 400, (1, 1, 1), 0.3, 40)
    c.rectangle(0, 1000, W, 30); fill(c, hx('5A6A50'))
    surface(c, t, 1030); boat(c, 700, 1030, 0.9, t)
    c.restore()
    if dip > 0:
        underwater(c, t, 1030 + off); drowned_village(c, t, 1950 + off * 0.62, 0.85)
    topshade(c)
    F.label(c, W / 2, 300, 'ПІД КИЄВОМ — МОРЕ', pop(t, 0.3), 66)
    if t > T['und']: F.label(c, W / 2, 420, 'А ПІД НИМ — СЕЛА', pop(t, T['und'] + 0.6), 64, WHITE, RED)

def scene1(c, t):                 # dam at Vyshhorod, water rises over huts
    lt = t - SCENES[1]; sky(c, hx('9AB8D0'), hx('E8D8A8'))
    c.rectangle(0, 1300, W, H); fill(c, hx('6A8A3A'))
    for (x, s) in ((140, 0.7), (330, 0.85), (520, 0.65)): hut(c, x, 1330, s)
    church(c, 400, 1300, 0.55)
    c.move_to(680, 1700); c.line_to(740, 900); c.line_to(820, 900); c.line_to(900, 1700); c.close_path(); fill(c, hx('8A8A84'))
    for k in range(5): c.rectangle(745 + k * 0, 950 + k * 140, 70, 8); fill(c, hx('6A6A64'))
    k = eio((t - T['two'] + 0.3) / 4.0)
    lvl = 1500 - 560 * k
    c.rectangle(0, lvl, 760 - (lvl - 900) * 0.07, H - lvl); fill(c, WATER, 0.88)
    for i in range(10): c.rectangle((i * 90 + t * 30) % 700, lvl + 12 + (i % 3) * 16, 50, 4); fill(c, WHITE, 0.25)
    c.rectangle(900, 1600, W - 900, 300); fill(c, hx('4A80B0'))
    topshade(c, 700, 0.5)
    F.label(c, W / 2, 300, 'ВИШГОРОД · 1960-ті', pop(t, T['y60'] + 0.4), 60)
    F.label(c, W / 2, 420, 'ДНІПРО ПЕРЕКРИЛИ', pop(t, T['y60'] + 2.4), 56, ORANGE)
    if t > T['two']: F.label(c, W / 2, 540, 'ПОНАД 900 КМ² ПІД ВОДОЮ', pop(t, T['two'] + 1.6), 52, WHITE, RED)

def scene2(c, t):                 # map: ~50 villages disappear
    k = clamp((t - T['vil']) / 3.5); vmap(c, t, eio(k))
    topshade(c, 600, 0.45)
    n = int(50 * eio(k))
    F.label(c, W / 2, 300, f'ЗНИКЛО СІЛ: {n}', pop(t, T['vil'] + 0.2), 64, WHITE, RED)
    if t > T['fam']: F.label(c, W / 2, 420, 'ТИСЯЧІ РОДИН ПЕРЕСЕЛИЛИ', pop(t, T['fam'] + 0.6), 52, ORANGE)

def scene3(c, t):                 # bulldozer at an empty hut
    lt = t - SCENES[3]; sky(c, hx('5A6470'), hx('A8A890')); c.rectangle(0, 1420, W, H); fill(c, hx('5A5A3A'))
    push = clamp((t - T['dz'] - 2.5) / 3.5)
    c.save(); c.translate(700, 1430); c.rotate(0.5 * eio(push)); hut(c, 0, 0, 1.1); c.restore()
    bulldozer(c, -200 + 600 * eio(clamp((t - T['dz']) / 3.0)) + 40 * push, 1440, 1.2, t)
    topshade(c)
    F.label(c, W / 2, 300, 'ХТО ВІДМОВЛЯВСЯ…', pop(t, T['dz'] + 1.0), 62)
    if push > 0: F.stamp(c, W / 2, 470, pop(t, T['dz'] + 2.9, 0.3), 'ХАТУ ЗНЕСЛИ', RED, 76)

def scene4(c, t):                 # Teremtsi: stayed, then 1986
    lt = t - SCENES[4]; late = t > T['y86']
    sky(c, hx('8AA8C0') if not late else hx('3A3A40'), hx('E0D8B0') if not late else hx('7A6A50'))
    c.rectangle(0, 1400, W, H); fill(c, hx('6A8A3A') if not late else hx('4A5A3A'))
    for (x, s) in ((180, 0.8), (880, 0.75)): hut(c, x, 1420, s)
    sign(c, W / 2, 1180, 1.1, 'ТЕРЕМЦІ', clamp((t - T['y86'] - 1.5) / 0.6))
    topshade(c)
    F.label(c, W / 2, 300, 'ОДНЕ СЕЛО ВІДСТОЯЛИ', pop(t, T['ter'] + 0.3), 58)
    if late:
        F.label(c, W / 2, 420, '1986 — ВИСЕЛЕНО', pop(t, T['y86'] + 1.5), 62, WHITE, RED)
    if t > T['chb']:
        F.trefoil(c, W / 2, 640, 90 * min(1, pop(t, T['chb'] + 0.2, 0.35)) + 0.1)
        F.label(c, W / 2, 790, 'ЧОРНОБИЛЬ', pop(t, T['chb'] + 0.4), 58, ORANGE)

def scene5(c, t):                 # bottom silt, caesium
    lt = t - SCENES[5]; underwater(c, t, 0)
    drowned_village(c, t, 1180, 0.4)
    silt(c, t, 1200, clamp((t - T['bot'] - 0.6) / 1.5))
    geiger(c, 540, 800, 1.1 * pop(t, T['sci'] - 0.2, 0.4) + 0.001, t, clamp((t - T['sci'] - 0.8) / 1.2))
    topshade(c, 600, 0.5)
    F.label(c, W / 2, 300, 'СЛІД ЧОРНОБИЛЯ', pop(t, T['mark'] + 0.4), 62)
    if t > T['bot']: F.label(c, W / 2, 420, 'РАДІОАКТИВНИЙ МУЛ', pop(t, T['bot'] + 1.2), 58, WHITE, RED)
    if t > T['sci']: F.stamp(c, W / 2, 1060, pop(t, T['sci'] + 2.2, 0.3), 'ЦЕЗІЙ', RED, 80)

def scene6(c, t):                 # sunset sea, ghost village beneath
    lt = t - SCENES[6]; sky(c, hx('3A2A50'), hx('F0904A'))
    circle(c, W / 2, 1000, 140, hx('FFC060'), 0.9)
    surface(c, t, 1030, hx('2A3A5A'))
    for k in range(12): c.rectangle(W / 2 - 120 + (k % 3) * 40, 1050 + k * 28, 240 - k * 14, 6); fill(c, hx('FFC060'), 0.5)
    drowned_village(c, t, 1720, 0.35 * clamp(lt / 2))
    topshade(c)
    F.label(c, W / 2, 300, 'ПІД ВОДОЮ —', pop(t, T['mem'] + 1.6), 60)
    F.label(c, W / 2, 420, 'ЗНИКЛИЙ СВІТ', pop(t, T['mem'] + 2.6), 66, ORANGE)

def scene7(c, t):                 # question + subscribe
    underwater(c, t, 0); drowned_village(c, t, 1500, 0.5); c.set_source_rgba(0, 0, 0, 0.55); c.paint()
    F.label(c, W / 2, 500, 'КИЇВСЬКЕ МОРЕ', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧИ ВАРТО БУЛО?', W / 2, 640, 92 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 3.0), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['y60'], T['vil'], T['dz'], T['ter'], T['mark'], T['mem'], T['ask'], DUR + 1]
HITS = [T['und'] + 0.6, T['two'] + 1.6, T['dz'] + 2.9, T['chb'] + 0.2, T['sci'] + 2.2]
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
