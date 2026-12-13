"""Reel ua/022 — Kurenivka mudslide, Kyiv, 13 March 1961 (Babyn Yar pulp dam). Classic vector style. No people harmed on screen.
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
M = _load('film020', os.path.join(HERE, '..', '020', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(d13=t_of('Тринадцятого'), call=t_of('Подзвонити з'), bo=t_of('Бо того'), dam=t_of('Над районом'), pulp=t_of('За нею'),
         park=t_of('Яр хотіли'), brk=t_of('Того ранку дамба'), wall=t_of('Стіна'), cover=t_of('Вона накрила'), mins=t_of('За лічені'),
         off=t_of('Офіційно'), hist=t_of('Історики'), news=t_of('Газетам'), kin=t_of('Рідним'), city=t_of('А з Києва'),
         kom=t_of('Комісія'), but=t_of('Але є'), yar=t_of('Бабин Яр засипали'), y41=t_of('Там у'), forget=t_of('І радянська'),
         ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255)
MUD = hx('6B4A2B'); MUD2 = hx('4A321C'); sky = M.sky; topshade = M.topshade

def phone(c, x, y, s, t, cut=0.0, ring=False):
    c.save(); c.translate(x, y); S(c, s)
    rr = math.sin(t * 40) * 6 if ring else 0
    c.move_to(-220, 120); c.line_to(-170, -60); c.line_to(170, -60); c.line_to(220, 120); c.close_path(); fill(c, hx('1A1A1A'))
    circle(c, 0, 20, 85, hx('2A2A2A')); circle(c, 0, 20, 30, hx('D9CBA3'))
    for k in range(10):
        a = -2.4 + k * 0.48; circle(c, 60 * math.cos(a), 20 + 60 * math.sin(a), 13, hx('0E0E0E'))
    c.save(); c.translate(rr, -110 - abs(rr)); rrect(c, -230, -30, 460, 60, 30); fill(c, hx('1A1A1A'))
    circle(c, -200, 0, 48, hx('1A1A1A')); circle(c, 200, 0, 48, hx('1A1A1A')); c.restore()
    c.set_line_width(10); c.set_source_rgb(*hx('1A1A1A')); c.move_to(-210, 100); c.curve_to(-380, 160, -300, 320, -460 if cut <= 0 else -330, 360)
    c.stroke()
    if cut > 0:
        c.move_to(-400, 380); c.curve_to(-480, 420, -520, 460, -620, 470); c.stroke()
        for k in range(5):
            a = k * 1.3 + t * 8; circle(c, -365 + 20 * math.cos(a), 370 + 20 * math.sin(a), 5, ORANGE, 0.8 * (0.5 + 0.5 * math.sin(t * 20 + k)))
    c.restore()

def houses(c, x0, y, t, n=6, col=hx('2A2620'), win=True, seed=3):
    rnd = np.random.RandomState(seed); x = x0
    for i in range(n):
        w = 110 + rnd.rand() * 60; h = 90 + rnd.rand() * 90
        c.rectangle(x, y - h, w, h); fill(c, col)
        c.move_to(x - 10, y - h); c.line_to(x + w / 2, y - h - 60); c.line_to(x + w + 10, y - h); c.close_path(); fill(c, hx('3A2018'))
        if win:
            for k in range(2): c.rectangle(x + 18 + k * (w - 60), y - h + 25, 26, 32); fill(c, (1, 0.8, 0.45), 0.6 + 0.3 * math.sin(t * 2 + i + k))
        x += w + 18

def ravine(c, t, level=0.6, broken=0.0, pipes=True):
    """cross-section: Babyn Yar ravine (left/top) held by an earth dam, Kurenivka below (right)"""
    sky(c, hx('2E3442'), hx('8A8E8E'))
    c.move_to(0, 760); c.line_to(140, 780); c.line_to(250, 1180); c.line_to(560, 1180); c.line_to(620, 900); c.line_to(W, 1250); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3A3022'))
    ly = 1180 - 380 * level
    c.move_to(140 + (1180 - ly) * -0.0, ly); c.line_to(250 - (1180 - ly) * 0.27 + 0, ly)
    c.move_to(250 - (1180 - ly) * 0.27, ly); c.line_to(560 + (1180 - ly) * 0.15, ly); c.line_to(560, 1180); c.line_to(250, 1180); c.close_path(); fill(c, MUD)
    for k in range(4): c.move_to(260 + k * 70 + math.sin(t * 2 + k) * 10, ly + 6); c.line_to(300 + k * 70 + math.sin(t * 2 + k) * 10, ly + 6); c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.15); c.stroke()
    # dam
    c.move_to(540, 1180); c.line_to(600, 760 if broken < 0.5 else 760 + 300 * (broken - 0.5) * 2); c.line_to(680, 760 + 340 * broken); c.line_to(760, 1290); c.close_path(); fill(c, hx('5A4A34'))
    if broken > 0:
        c.set_line_width(8); c.set_source_rgba(0.1, 0.06, 0.03, 0.9); c.move_to(640, 780); c.line_to(615, 880); c.line_to(660, 960); c.line_to(630, 1060); c.stroke()
    if pipes:
        c.set_line_width(18); c.set_source_rgb(*hx('2A2A2A')); c.move_to(0, 640); c.line_to(330, 660); c.stroke()
        for k in range(8):
            ph = (t * 1.6 + k / 8) % 1; circle(c, 330 + 10 * ph, 660 + ph * (ly - 660), 10, MUD)
    houses(c, 790, 1380, t, 3, seed=5)

def wave(c, t, k, y0=1500):
    """mud wall advancing left->right along a street"""
    xf = -300 + (W + 700) * k; h = 520
    c.move_to(-50, y0 + 60); c.line_to(-50, y0 - h * 0.7)
    for i in range(12):
        xx = -50 + (xf + 50) * i / 11; c.line_to(xx, y0 - h * (0.7 + 0.25 * math.sin(i * 1.7 + t * 4)) * (0.6 + 0.4 * i / 11))
    c.curve_to(xf + 120, y0 - h * 0.9, xf + 200, y0 - h * 0.2, xf + 160, y0 + 60); c.close_path(); fill(c, MUD)
    for i in range(10):
        xx = (xf - 60 - i * 90); yy = y0 - h * 0.75 + math.sin(t * 5 + i) * 30
        circle(c, xx, yy, 28 + 10 * math.sin(i), MUD2, 0.8)
    for i in range(12):
        ph = (t * 1.3 + i / 12) % 1; circle(c, xf + 150 + ph * 120, y0 - h * 0.8 + ph * ph * 500, 14 * (1 - ph), MUD, 0.9)

def tram(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -220, -170, 440, 160, 20); fill(c, hx('C9302C')); rrect(c, -220, -60, 440, 50, 10); fill(c, hx('E8D9A8'))
    for k in range(5): rrect(c, -195 + k * 82, -150, 60, 70, 8); fill(c, hx('20283A'))
    circle(c, -130, 0, 26, hx('111111')); circle(c, 130, 0, 26, hx('111111'))
    c.set_line_width(5); c.set_source_rgb(*hx('222222')); c.move_to(0, -170); c.line_to(-60, -280); c.stroke()
    c.restore()

def depot(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-330, -300, 660, 300); fill(c, hx('6A5442'))
    for k in range(3): c.rectangle(-290 + k * 210, -220, 160, 220); fill(c, hx('2A2420'))
    c.move_to(-350, -300); c.line_to(0, -400); c.line_to(350, -300); c.close_path(); fill(c, hx('4A3A2E'))
    text_c(c, 'ДЕПО ІМ. КРАСІНА', 0, -330, 38, hx('E8D9A8'))
    c.restore()

def newspaper(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(-0.05)
    rrect(c, -380, -500, 760, 1000, 6); fill(c, hx('E6DFC8'))
    text_c(c, 'ВЕЧІРНІЙ КИЇВ', 0, -420, 64, hx('1A1A1A')); c.rectangle(-340, -380, 680, 6); fill(c, hx('1A1A1A'))
    text_c(c, '14 березня 1961', 0, -345, 28, hx('3A3A3A'))
    for col in range(3):
        for k in range(16):
            c.rectangle(-340 + col * 235, -300 + k * 42, 200 - (k % 4) * 25, 12); fill(c, hx('3A3A3A'), 0.5)
    rrect(c, -110, -60, 220, 300, 4); fill(c, hx('E6DFC8'))
    c.set_line_width(4); c.set_source_rgba(0.5, 0.5, 0.5, 0.7); c.rectangle(-110, -60, 220, 300); c.stroke()
    text_c(c, '?', 0, 90, 140, hx('9A9A9A'))
    c.restore()

def bignum(c, x, y, txt, cap, s, col):
    if s <= 0: return
    c.save(); c.translate(x, y); S(c, s); text_c(c, txt, 0, 0, 190, col); text_c(c, cap, 0, 130, 46, WHITE); c.restore()

def scene0(c, t):                 # Kyiv 13.03.1961 — long-distance calls cut
    sky(c, hx('6A5640'), hx('3A2C20')); phone(c, W / 2, 1080, 1.35, t, cut=clamp((t - T['call'] - 0.4) / 0.4), ring=t < T['call'])
    topshade(c)
    F.typewriter(c, 'КИЇВ · 13 БЕРЕЗНЯ 1961', W / 2, 300, 64, WHITE, t, 0.2, 14)
    F.label(c, W / 2, 420, 'МІЖМІСЬКИЙ ЗВ\'ЯЗОК', pop(t, T['d13'] + 3.6), 58, ORANGE)
    F.stamp(c, W / 2, 620, pop(t, T['call'] + 0.4, 0.3), 'ВІДКЛЮЧЕНО', RED, 74)
    if t > T['bo']: F.label(c, W / 2, 1500, 'КУРЕНІВКА', pop(t, T['bo'] + 1.2), 66, WHITE, RED)

def scene1(c, t):                 # Babyn Yar dam filled with pulp
    lt = t - SCENES[1]; ravine(c, t, 0.35 + 0.35 * eio(lt / 10)); topshade(c)
    F.label(c, W / 2, 300, 'БАБИН ЯР · ДАМБА', pop(t, T['dam'] + 1.2), 62)
    F.label(c, W / 2, 420, 'ПУЛЬПА — ВІДХОДИ ЦЕГЕЛЬНИХ ЗАВОДІВ', pop(t, T['pulp'] + 1.6), 40, ORANGE)
    if t > T['park']: F.label(c, W / 2, 540, 'ПЛАН: ЗАСИПАТИ І ЗРОБИТИ ПАРК', pop(t, T['park'] + 0.3), 44)

def scene2(c, t):                 # dam breaks, mud wall floods the streets
    lt = t - SCENES[2]
    if t < T['wall']:
        sh = 8 * math.sin(t * 50) * clamp((t - T['brk'] - 1.0) / 0.4)
        c.save(); c.translate(sh, 0); ravine(c, t, 0.72, clamp((t - T['brk'] - 1.0) / 1.2), pipes=False); c.restore(); topshade(c)
        F.label(c, W / 2, 300, 'ДАМБА НЕ ВИТРИМАЛА', pop(t, T['brk'] + 1.0), 62, ORANGE)
    else:
        sky(c, hx('3A3A40'), hx('7A7468')); c.rectangle(0, 1500, W, H); fill(c, hx('2A2826'))
        houses(c, -20, 1500, t, 7, hx('3A342C'), seed=8); depot(c, 820, 1500, 0.8, t) if t > T['cover'] else None
        tram(c, 300, 1560, 0.8)
        wave(c, t, clamp((t - T['wall']) / 6.5)); topshade(c)
        F.label(c, W / 2, 300, 'СТІНА РІДКОЇ ГЛИНИ', pop(t, T['wall'] + 0.2), 60)
        F.label(c, W / 2, 420, 'КІЛЬКА МЕТРІВ ЗАВВИШКИ', pop(t, T['wall'] + 2.0), 54, ORANGE)
        if t > T['mins']: F.label(c, W / 2, 540, 'ЗА ЛІЧЕНІ ХВИЛИНИ', pop(t, T['mins'] + 0.2), 56, WHITE, RED)

def scene3(c, t):                 # 145 officially vs up to 1500
    sky(c, hx('120E0C'), hx('241C16'))
    n = round(145 * clamp((t - T['off'] - 0.8) / 1.2))
    bignum(c, W / 2, 760, str(n), 'ОФІЦІЙНО', pop(t, T['off'] + 0.6, 0.35), WHITE)
    m = round(1500 * clamp((t - T['hist'] - 1.0) / 1.4))
    bignum(c, W / 2, 1200, f'ДО {m}', 'ЗА ОЦІНКАМИ ІСТОРИКІВ', pop(t, T['hist'] + 0.8, 0.35), ORANGE)

def scene4(c, t):                 # press ban, phone lines cut
    lt = t - SCENES[4]
    if t < T['city']:
        sky(c, hx('201A14'), hx('0E0B08')); newspaper(c, W / 2, 1050, 1.0 + 0.05 * eio(lt / 6), t)
        F.stamp(c, W / 2, 1000, pop(t, T['news'] + 0.9, 0.3), 'НЕ ПИСАТИ', RED, 80)
        F.label(c, W / 2, 330, 'ПРО ТРАГЕДІЮ — МОВЧАННЯ', pop(t, T['news'] + 0.3), 52)
        if t > T['kin']: F.label(c, W / 2, 1650 - 1100, 'РІДНИМ — НЕ ВСЮ ПРАВДУ', pop(t, T['kin'] + 0.5), 52, ORANGE)
    else:
        sky(c, hx('6A5640'), hx('3A2C20')); phone(c, W / 2, 1080, 1.35, t, cut=1.0)
        F.label(c, W / 2, 330, 'КИЇВ ВІДРІЗАНИЙ', pop(t, T['city'] + 0.3), 64, ORANGE)

def scene5(c, t):                 # commission: design errors... but
    lt = t - SCENES[5]; sky(c, hx('201A14'), hx('0E0B08')); M.folder(c, W / 2, 1050, 1.0 + 0.05 * eio(lt / 5), t)
    F.label(c, W / 2, 330, 'ВИСНОВОК КОМІСІЇ', pop(t, T['kom'] + 0.2), 60)
    F.stamp(c, W / 2, 1000, pop(t, T['kom'] + 1.6, 0.3), 'ПОМИЛКИ В ПРОЕКТІ', RED, 60)
    if t > T['but']: F.label(c, W / 2, 1450 - 900, 'АЛЕ Є ЩЕ ОДНА ДЕТАЛЬ', pop(t, T['but'] + 0.2), 52, ORANGE)

def scene6(c, t):                 # Babyn Yar 1941 — they wanted it forgotten
    lt = t - SCENES[6]; sky(c, hx('0C1018'), hx('1E2430'))
    rnd = np.random.RandomState(9)
    for i in range(60):
        circle(c, rnd.rand() * W, rnd.rand() * 800, 1.5 + rnd.rand() * 2, WHITE, 0.3 + 0.4 * abs(math.sin(t + i)))
    c.move_to(0, 1050); c.curve_to(300, 1060, 380, 1500, 540, 1520); c.curve_to(700, 1500, 780, 1060, W, 1050); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('0A0C10'))
    for x in (80, 200, 880, 990): M.an10 if False else None; c.move_to(x - 40, 1060); c.line_to(x, 860 + (x % 70)); c.line_to(x + 40, 1060); c.close_path(); fill(c, hx('06080A'))
    fl = 0.8 + 0.2 * math.sin(t * 9) * math.sin(t * 4.3)
    g = cairo.RadialGradient(540, 1460, 0, 540, 1460, 200); g.add_color_stop_rgba(0, 1, 0.75, 0.35, 0.5 * fl); g.add_color_stop_rgba(1, 1, 0.75, 0.35, 0); c.set_source(g); c.paint()
    rrect(c, 528, 1440, 24, 60, 4); fill(c, hx('E8E0C8')); circle(c, 540, 1428, 9 * fl, (1, 0.8, 0.4))
    topshade(c)
    F.label(c, W / 2, 300, 'БАБИН ЯР', pop(t, T['yar'] + 0.2), 72, ORANGE)
    if t > T['y41']: F.label(c, W / 2, 420, '1941 · ДЕСЯТКИ ТИСЯЧ ЛЮДЕЙ', pop(t, T['y41'] + 0.6), 50)
    F.stamp(c, W / 2, 680, pop(t, T['forget'] + 2.2, 0.3), 'ЗАБУТИ', RED, 84)

def scene7(c, t):                 # question + subscribe
    sky(c, hx('3A3A40'), hx('7A7468')); c.rectangle(0, 1500, W, H); fill(c, MUD)
    houses(c, -20, 1500, t, 7, hx('3A342C'), seed=8); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'КУРЕНІВКА · 1961', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧОМУ МОВЧАЛИ?', W / 2, 640, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.8), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['dam'], T['brk'], T['off'], T['news'], T['kom'], T['yar'], T['ask'], DUR + 1]
HITS = [T['call'] + 0.4, T['brk'] + 1.0, T['news'] + 0.9, T['forget'] + 2.2]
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
