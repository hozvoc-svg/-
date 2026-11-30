"""Reel ua/004 — Kurenivka tragedy (Kyiv, 13 March 1961). Twist: the ravine being filled was Babyn Yar.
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
T = dict(country=t_of('А країна'), date=t_of('Тринадцяте'), kur=t_of('Куренівка'), years=t_of('Роками'), dam=t_of('Їх стримувала'),
         burst=t_of('Того ранку'), off=t_of('Офіційно'), hist=t_of('Історики'), phone=t_of('Того ж дня'), graves=t_of('Загиблих'),
         worst=t_of('Але найстрашніше'), name=t_of('Цей яр'), place=t_of('Місце'), erase=t_of('Влада'), ask=t_of('Ви знали'))
BREACH = T['burst'] + 1.0
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER
MUD, MUD2, MUD3 = hx('4A3A2A'), hx('6B5640'), hx('2E241A')
S = F.S

def mud_wave(c, front, t, base=1500, height=520):
    """liquid mud wave moving right; front = x of the leading edge"""
    c.move_to(-50, H)
    c.line_to(-50, base - height * 0.55)
    n = 40
    for i in range(n + 1):
        x = -50 + (front + 50) * i / n
        y = base - height * (0.55 + 0.12 * math.sin(i * 0.7 + t * 3)) - (height * 0.45) * (i / n) ** 3
        c.line_to(x, y)
    c.curve_to(front + 60, base - height * 1.05, front + 140, base - height * 0.4, front + 90, base)
    c.line_to(front + 90, H); c.close_path()
    g = cairo.LinearGradient(0, base - height, 0, H); g.add_color_stop_rgb(0, *MUD2); g.add_color_stop_rgb(1, *MUD3)
    c.set_source(g); c.fill()
    for k in range(14):   # foam / debris streaks
        x = (k * 97 + t * 160) % max(front, 1); y = base - height * 0.5 + (k % 5) * 40
        line(c, x, y, x + 60, y - 10, 6, MUD, 0.8)

def houses(c, t, base=1500, n=6, lit=True):
    for k in range(n):
        x = 90 + k * 170; w = 130
        F.house(c, x, base + (k % 2) * 8, w, lit and k % 3 != 1, t)

def tram(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -230, -170, 460, 170, 22); fill(c, hx('C9A227'))
    rrect(c, -230, -60, 460, 30, 0); fill(c, hx('8E2A1E'))
    for k in range(5): rrect(c, -205 + k * 85, -150, 65, 70, 8); fill(c, hx('FFE9A8'), 0.85)
    line(c, 0, -170, 60, -260, 6, INK); line(c, 60, -260, 140, -260, 6, INK)
    for k in (-150, 150): circle(c, k, 5, 28, INK)
    c.restore()

def sky_morning(c, t, dark=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('5A6C80')); g.add_color_stop_rgb(1, *hx('C8B79A'))
    c.set_source(g); c.paint()
    if dark > 0: c.set_source_rgba(0.05, 0.04, 0.03, 0.6 * dark); c.paint()

def ravine(c, t, fill_k=1.0, crack=0.0, breach=0.0):
    """cross-section: ravine on the left full of slurry, dam on the right, the district below"""
    sky_morning(c, t, 0.35)
    c.move_to(0, 700); c.line_to(120, 700); c.curve_to(260, 1300, 420, 1350, 560, 1320); c.line_to(620, 760); c.line_to(W, 760)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3B3225'))
    # slurry inside the ravine
    lvl = lerp(1300, 820, clamp(fill_k)) + breach * 400
    c.save(); c.move_to(120, 700); c.curve_to(260, 1300, 420, 1350, 560, 1320); c.line_to(620, 760); c.line_to(120, 700); c.close_path(); c.clip()
    rrect(c, 0, lvl, 700, H, 0); fill(c, MUD2)
    for k in range(8): line(c, 140 + k * 60, lvl + 10 + 4 * math.sin(t * 3 + k), 180 + k * 60, lvl + 10, 4, MUD, 0.9)
    c.restore()
    # dam
    rrect(c, 560, 760, 80, 580, 4); fill(c, hx('8C7F6E'))
    if crack > 0:
        c.set_line_width(7); c.set_source_rgb(*INK)
        c.move_to(600, 790); c.line_to(585, 900 * crack + 0); c.line_to(615, 1000); c.line_to(590, 790 + 520 * crack); c.stroke()
    # pipes pouring waste
    line(c, 40, 640, 300, 640, 22, hx('5A5A5A')); line(c, 300, 640, 300, 700, 22, hx('5A5A5A'))
    for k in range(6):
        y = 700 + ((t * 300 + k * 40) % 200); circle(c, 300 + math.sin(k) * 6, y, 9, MUD2)
    # district below on the right
    for k in range(4): F.house(c, 720 + k * 95, 1360, 80, True, t)
    if breach > 0:
        mud_wave(c, lerp(620, W + 200, breach), t, base=1400, height=380)

def scene0(c, t):          # hook: a wave of mud buries a district
    sky_morning(c, t, dark=0.8)
    for k in range(4):
        F.house(c, 150 + k * 260, 1520 + (k % 2) * 10, 210, k != 2, t)
    front = lerp(180, W + 300, eio(t / 4.6))
    mud_wave(c, front, t, base=1560, height=900)
    for k in range(18):   # foam on the crest
        x = front - 40 + k * 9 + math.sin(t * 9 + k) * 6; y = 1560 - 900 * 1.0 + 60 + abs(k - 9) * 14
        circle(c, x, y, 12 + (k % 3) * 4, hx('9C8A70'), 0.9)
    F.typewriter(c, 'ОДНОГО РАНКУ…', W / 2, 360, 80, WHITE, t, 0.4, cps=18)
    if t > T['country']: F.stamp(c, W / 2, 560, pop(t, T['country'] + 0.2, 0.25), 'КРАЇНА НЕ ДІЗНАЛАСЯ', RED, 56, -0.05, True)

def scene1(c, t):          # date, Kurenivka morning, tram
    if t < T['kur']:
        c.set_source_rgb(*hx('0A0908')); c.paint()
        F.typewriter(c, '13 БЕРЕЗНЯ', W / 2, 820, 116, WHITE, t, T['date'] + 0.05, cps=14)
        F.typewriter(c, '1961', W / 2, 1010, 210, F.FIRE2, t, T['date'] + 0.8, cps=8)
    else:
        sky_morning(c, t); houses(c, t, 1400)
        rrect(c, 0, 1400, W, 520, 0); fill(c, hx('4A4A48'))
        line(c, 0, 1470, W, 1470, 6, hx('2A2A2A')); line(c, 0, 1530, W, 1530, 6, hx('2A2A2A'))
        tram(c, lerp(-300, 560, eo((t - T['kur']) / 1.2)), 1500, 1.1)
        F.label(c, W / 2, 340, 'КУРЕНІВКА · КИЇВ', pop(t, T['kur'] + 0.05, 0.3), 64, F.FIRE2)

def scene2(c, t):          # years of brick-factory waste, held by a dam
    ravine(c, t, fill_k=eo((t - T['years']) / 3.0))
    F.label(c, W / 2, 330, 'ВІДХОДИ ЦЕГЕЛЬНИХ ЗАВОДІВ', pop(t, T['years'] + 0.3, 0.35), 52, F.FIRE2)
    if t > T['dam']: F.label(c, 600, 700, 'ДАМБА', pop(t, T['dam'] + 0.1, 0.3), 54, WHITE, RED)

def scene3(c, t):          # the dam fails
    b = eio((t - BREACH) / 1.4) if t > BREACH else 0
    ravine(c, t, 1.0, crack=clamp((t - T['burst']) / 1.0), breach=b)
    if t > BREACH: F.stamp(c, W / 2, 340, pop(t, BREACH, 0.22), 'ДАМБУ ПРОРВАЛО', RED, 70, -0.05, True)

def scene4(c, t):          # official 145, historians up to 1500
    c.set_source_rgb(*hx('0C0B0A')); c.paint()
    F.smoke(c, W / 2, 1600, t, n=8, spread=1.5, a=0.35)
    n = int(145 * eo((t - T['off'] - 0.2) / 1.3))
    text_c(c, str(n), W / 2, 760, 280, WHITE)
    F.label(c, W / 2, 950, 'ОФІЦІЙНО', pop(t, T['off'] + 0.2, 0.3), 56)
    if t > T['hist']:
        F.stamp(c, W / 2, 1200, pop(t, T['hist'] + 0.6, 0.22), 'ДО 1500', RED, 110, -0.06, True)
        F.label(c, W / 2, 1380, 'ЗА ОЦІНКАМИ ІСТОРИКІВ', pop(t, T['hist'] + 0.9, 0.3), 46, F.FIRE2)

def phone(c, x, y, s, cut):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -220, -60, 440, 220, 40); fill(c, hx('3C3C44'))
    rrect(c, -250, -150, 500, 110, 55); fill(c, hx('5A5A66'))
    circle(c, 0, 60, 80, hx('7A7A86')); circle(c, 0, 60, 30, hx('2A2A30'))
    c.set_line_width(12); c.set_source_rgb(*hx('8A8A96'))
    c.move_to(220, 80); c.curve_to(330, 120, 300, 260, 380 if not cut else 340, 300); c.stroke()
    if cut:
        c.move_to(400, 330); c.curve_to(450, 380, 500, 360, 560, 420); c.stroke()
        for a in range(6):
            ang = a * math.pi / 3
            line(c, 370, 315, 370 + math.cos(ang) * 40, 315 + math.sin(ang) * 40, 4, F.FIRE2)
    c.restore()

def scene5(c, t):          # comms cut, graves with different dates
    c.set_source_rgb(*hx('121010')); c.paint()
    if t < T['graves']:
        phone(c, W / 2 - 60, 900, 1.3, t > T['phone'] + 1.6)
        F.stamp(c, W / 2, 400, pop(t, T['phone'] + 1.7, 0.22), "ЗВ'ЯЗОК ВИМКНЕНО", RED, 60, -0.05, True)
    else:
        F.steppe(c, 1300, hx('1B1A18'))
        random.seed(3)
        for k in range(7):
            x = 100 + k * 150; y = 1300 - (k % 2) * 30; s = pop(t, T['graves'] + k * 0.15, 0.3)
            if s <= 0: continue
            c.save(); c.translate(x, y); S(c, s)
            rrect(c, -10, -230, 20, 230, 3); fill(c, hx('6E6A62')); rrect(c, -60, -180, 120, 18, 3); fill(c, hx('6E6A62'))
            c.restore()
            d = random.choice(['12.III', '14.III', '17.III', '20.III', '26.III', '2.IV', '9.IV'])
            text_c(c, d, x, y + 50, 34, (0.85, 0.82, 0.75))
        F.label(c, W / 2, 400, 'РІЗНІ ДАТИ СМЕРТІ', pop(t, T['graves'] + 1.0, 0.3), 60, F.FIRE2)

def scene6(c, t):          # twist: it was Babyn Yar
    c.set_source_rgb(*hx('050505')); c.paint()
    # ravine silhouette under a dark sky
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, *hx('0A0B10')); g.add_color_stop_rgb(1, *hx('1D1A20'))
    c.set_source(g); c.rectangle(0, 0, W, 1200); c.fill()
    c.move_to(0, 1100); c.curve_to(300, 1100, 380, 1500, 540, 1500); c.curve_to(700, 1500, 780, 1100, W, 1100)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('141210'))
    if t < T['place']:
        F.label(c, W / 2, 420, 'ЩО САМЕ ЗАСИПАЛИ?', pop(t, T['worst'] + 0.2, 0.3), 60)
        if t > T['name']:
            s = pop(t, T['name'] + 0.5, 0.25)
            text_c(c, 'БАБИН ЯР', W / 2, 760, 150 * min(1, s) + 1, WHITE)
    else:
        for k in range(9):   # candles along the ravine
            x = 120 + k * 105; y = 1180 + abs(k - 4) * -18
            rrect(c, x - 14, y, 28, 70, 5); fill(c, PAPER)
            fl = 1 + 0.15 * math.sin(t * 12 + k)
            c.save(); c.translate(x, y - 8); c.scale(fl, fl)
            c.move_to(0, -40); c.curve_to(15, -20, 12, 0, 0, 4); c.curve_to(-12, 0, -15, -20, 0, -40); fill(c, F.FIRE); c.restore()
            rg = cairo.RadialGradient(x, y - 20, 0, x, y - 20, 140); rg.add_color_stop_rgba(0, *F.FIRE, 0.22); rg.add_color_stop_rgba(1, *F.FIRE, 0)
            c.set_source(rg); c.arc(x, y - 20, 140, 0, 2 * math.pi); c.fill()
        text_c(c, 'БАБИН ЯР', W / 2, 520, 130, WHITE)
        F.label(c, W / 2, 680, 'МІСЦЕ МАСОВИХ РОЗСТРІЛІВ, 1941', pop(t, T['place'] + 0.4, 0.3), 44, F.FIRE2)
        if t > T['erase']: F.stamp(c, W / 2, 900, pop(t, T['erase'] + 0.8, 0.22), "СТЕРТИ З ПАМ'ЯТІ", RED, 64, -0.06, True)

def scene7(c, t):
    scene6(c, t)
    c.set_source_rgba(0, 0, 0, 0.55 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШИ В КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['date'], T['years'], T['burst'], T['off'], T['phone'], T['worst'], T['ask'], DUR + 1]
HITS = [T['country'] + 0.2, BREACH, T['hist'] + 0.6, T['phone'] + 1.7, T['name'] + 0.5, T['erase'] + 0.8]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t)
    lt = t - SCENES[idx]
    z = 1.0 + 0.06 * eio(lt / 5)
    shake = 0
    for h in HITS:
        if 0 <= t - h < 0.4: shake = 18 * (1 - (t - h) / 0.4)
    if 0 <= t - BREACH < 1.2: shake = max(shake, 35 * (1 - (t - BREACH) / 1.2))
    c.save(); c.translate(W / 2 + math.sin(t * 61) * shake + math.sin(t * 0.9) * 3, H / 2 + math.cos(t * 53) * shake + math.cos(t * 0.7) * 3)
    c.scale(z, z); c.translate(-W / 2, -H / 2)
    SC[idx](c, t); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32)
    img = img * F.VIG + F.GRAIN[int(t * 24) % 6]
    for h in HITS:
        if 0 <= t - h < 0.25:
            sh = int(10 * (1 - (t - h) / 0.25)) + 1
            img[:, sh:, 0] = img[:, :-sh, 0]; img[:, :-sh, 2] = img[:, sh:, 2]
    fl = 0.45 * (1 - lt / 0.16) if (idx > 0 and lt < 0.16) else 0.0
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
