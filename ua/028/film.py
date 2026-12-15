"""Reel ua/028 — battleship Novorossiysk, Sevastopol bay, 29.10.1955: night explosion, capsized, cause still disputed.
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
T = dict(pos=t_of('А посеред'), lk=t_of('Лінкор'), was=t_of('Колись'), after=t_of('Після війни'), date=t_of('Двадцять дев'), half=t_of('Пів на другу'),
         boom=t_of('Під носом'), hole=t_of('У корпусі'), held=t_of('Корабель ще'), dead=t_of('Загинули'), res=t_of('Серед них'),
         off=t_of('Офіційна'), mil=t_of('Але військові'), one=t_of('Одні'), oth=t_of('Інші'), news=t_of('А газети'), tru=t_of('Правди'),
         ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); HULL = hx('5A626C'); DECK = hx('7A828C')

def bay(c, t, y, col=hx('0E2238'), lights=True):
    c.rectangle(0, y - 120, W, 120); fill(c, hx('0A0E14'))
    if lights:
        for k in range(26): c.rectangle(20 + k * 41, y - 40 - (k * 37) % 70, 8, 8); fill(c, (1, 0.82, 0.45), 0.5 + 0.4 * math.sin(t + k))
    c.rectangle(0, y, W, H - y); fill(c, col)
    for k in range(20):
        xx = (k * 83 + t * 20) % (W + 120) - 60; c.rectangle(xx, y + 14 + (k % 5) * 20, 60, 4); fill(c, (1, 0.85, 0.5), 0.2)

def ship(c, x, y, s, t, rot=0.0, lit=True, name=None, ensign=None, hole=0.0):
    c.save(); c.translate(x, y); S(c, s); c.rotate(rot)
    c.move_to(-520, -40); c.line_to(560, -40); c.line_to(500, 60); c.line_to(-470, 60); c.close_path(); fill(c, HULL)
    c.rectangle(-500, -60, 1040, 22); fill(c, DECK)
    for (tx, n) in ((-380, 3), (-250, 2), (260, 2), (400, 3)):
        rrect(c, tx - 50, -100, 100, 44, 10); fill(c, hx('4A525C'))
        for g in range(n): c.rectangle(tx + (0 if tx > 0 else -130), -88 + g * 10 - n * 3, 130, 7); fill(c, hx('3A424C'))
    rrect(c, -150, -230, 280, 175, 8); fill(c, hx('6A727C')); rrect(c, -110, -330, 120, 110, 6); fill(c, hx('6A727C'))
    c.rectangle(-60, -460, 14, 140); fill(c, hx('3A424C'))
    for fx in (60, 160): rrect(c, fx - 30, -300, 60, 100, 6); fill(c, hx('4A525C'))
    if lit:
        for k in range(18): circle(c, -470 + k * 56, -10, 6, (1, 0.85, 0.4), 0.8)
        for k in range(5): circle(c, -120 + k * 50, -190, 6, (1, 0.85, 0.4), 0.8)
    if name: text_c(c, name, 0, 22, 30, WHITE)
    if ensign:
        c.rectangle(-520, -170, 6, 130); fill(c, hx('2A2A2A'))
        if ensign == 'it':
            for i, col in enumerate((hx('2A8A3A'), WHITE, hx('C8302C'))): c.rectangle(-514 + i * 30, -170, 30, 60); fill(c, col)
        else:
            c.rectangle(-514, -170, 90, 60); fill(c, WHITE); c.rectangle(-514, -122, 90, 12); fill(c, hx('2A5AC8')); star(c, -480, -150, 12, RED)
    if hole > 0:
        c.save(); c.translate(430, 20); c.scale(hole, hole); c.move_to(-60, -40)
        for i in range(12): a = i / 12 * 2 * math.pi; r = 60 + 18 * (i % 2); c.line_to(r * math.cos(a), r * math.sin(a) * 0.7)
        c.close_path(); fill(c, hx('0A0A0A')); c.restore()
    c.restore()

def splash(c, x, y, k):
    if k <= 0 or k >= 1: return
    h = 700 * math.sin(math.pi * min(1, k * 1.3))
    for i in range(14):
        xx = x + (i - 7) * 18; hh = h * (0.6 + 0.4 * math.sin(i * 1.7))
        c.move_to(xx - 20, y); c.curve_to(xx - 10, y - hh * 0.6, xx + 10, y - hh * 0.6, xx, y - hh); c.curve_to(xx + 10, y - hh * 0.5, xx + 30, y - hh * 0.3, xx + 20, y); c.close_path(); fill(c, hx('D8E8F0'), 0.85 * (1 - k))
    circle(c, x, y - 40, 160 * k + 40, (1, 0.7, 0.3), 0.7 * (1 - k))

def calendar(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -260, -300, 520, 600, 18); fill(c, WHITE); c.rectangle(-260, -300, 520, 140); fill(c, RED)
    text_c(c, 'ЖОВТЕНЬ 1955', 0, -230, 48, WHITE); text_c(c, '29', 0, 30, 260, INKC)
    for k in range(2): circle(c, -150 + k * 300, -300, 24, hx('3A3A3A'))
    c.restore()

def clock(c, x, y, r, t):
    circle(c, x, y, r, WHITE); c.set_line_width(8); c.set_source_rgb(*INKC); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    for k in range(12): a = k / 12 * 2 * math.pi; c.move_to(x + r * 0.85 * math.sin(a), y - r * 0.85 * math.cos(a)); c.line_to(x + r * 0.95 * math.sin(a), y - r * 0.95 * math.cos(a)); c.stroke()
    ah = (1.5 / 12) * 2 * math.pi; am = math.pi
    c.set_line_width(12); c.move_to(x, y); c.line_to(x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah)); c.stroke()
    c.set_line_width(7); c.move_to(x, y); c.line_to(x + r * 0.78 * math.sin(am), y - r * 0.78 * math.cos(am)); c.stroke()

def anchor(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); S(c, s); c.set_line_width(26); c.set_source_rgba(*hx('C8CCD0'), a)
    c.arc(0, -250, 50, 0, 2 * math.pi); c.stroke(); c.move_to(0, -200); c.line_to(0, 200); c.stroke(); c.move_to(-130, -120); c.line_to(130, -120); c.stroke()
    c.arc(0, 60, 180, 0.2, math.pi - 0.2); c.stroke()
    c.restore()

def candle(c, x, y, t, s=1.0):
    rrect(c, x - 18 * s, y - 120 * s, 36 * s, 120 * s, 6); fill(c, hx('F0E8D0'))
    fl = 1 + 0.15 * math.sin(t * 9 + x)
    c.move_to(x, y - 120 * s - 46 * s * fl); c.curve_to(x + 18 * s, y - 130 * s, x + 12 * s, y - 118 * s, x, y - 118 * s); c.curve_to(x - 12 * s, y - 118 * s, x - 18 * s, y - 130 * s, x, y - 120 * s - 46 * s * fl); fill(c, (1, 0.75, 0.3))
    circle(c, x, y - 140 * s, 60 * s, (1, 0.7, 0.3), 0.12)

def mine(c, x, y, s, t):
    c.save(); c.translate(x, y + math.sin(t * 1.3) * 6); S(c, s)
    c.set_line_width(4); c.set_source_rgb(*hx('2A2A2A')); c.move_to(0, 120); c.line_to(0, 500); c.stroke()
    for k in range(10): a = k / 10 * 2 * math.pi; c.save(); c.rotate(a); c.rectangle(-10, -150, 20, 50); fill(c, hx('3A3630')); c.restore()
    circle(c, 0, 0, 120, hx('4A443A')); circle(c, -40, -40, 30, hx('6A6458'), 0.6)
    c.restore()

def seabed(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('1E4A6A')); g.add_color_stop_rgb(1, *hx('081420'))
    c.set_source(g); c.paint()
    c.move_to(0, 1450)
    for x in range(0, W + 60, 60): c.line_to(x, 1450 + 20 * math.sin(x * 0.02))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3A3424'))
    for k in range(12):
        ph = (t * 0.25 + k / 12) % 1; circle(c, 80 + k * 85, H - ph * H, 5 + k % 3 * 2, WHITE, 0.2 * (1 - ph))

def card(c, x, y, s, txt, col, rot=0.0):
    c.save(); c.translate(x, y); S(c, s); c.rotate(rot)
    rrect(c, -230, -150, 460, 300, 16); fill(c, hx('EFE8D2')); c.set_line_width(8); c.set_source_rgb(*col); rrect(c, -230, -150, 460, 300, 16); c.stroke()
    text_c(c, txt, 0, 0, 52, col); c.restore()

def paper(c, x, y, s, t):
    c.save(); c.translate(x, y); S(c, s); c.rotate(0.05)
    rrect(c, -330, -420, 660, 840, 8); fill(c, hx('E8E2CC')); text_c(c, 'ПРАВДА', 0, -340, 80, INKC)
    c.rectangle(-290, -280, 580, 6); fill(c, INKC)
    for k in range(11): c.rectangle(-290, -230 + k * 50, 580 - (k % 4) * 70, 12); fill(c, hx('5A5A5A'), 0.5)
    rrect(c, -200, 60, 400, 180, 6); fill(c, hx('E8E2CC')); c.set_line_width(4); c.set_source_rgb(*hx('8A8A8A')); c.set_dash([14, 10]); rrect(c, -200, 60, 400, 180, 6); c.stroke(); c.set_dash([])
    text_c(c, '…', 0, 150, 90, hx('8A8A8A'))
    c.restore()

def scene0(c, t):                 # night bay, the flagship
    lt = t - SCENES[0]; sky(c, hx('03060E'), hx('162236')); R_stars(c, t)
    bay(c, t, 1300); ship(c, W / 2 + 20, 1290, 0.88, t)
    topshade(c)
    F.label(c, W / 2, 300, 'НАЙБІЛЬШИЙ КОРАБЕЛЬ', pop(t, 0.3), 64)
    if t > T['pos']: F.label(c, W / 2, 420, 'ЗАТОНУВ У БУХТІ', pop(t, T['pos'] + 0.3), 62, WHITE, RED)

def R_stars(c, t, n=60):
    rnd = np.random.RandomState(4)
    for i in range(n): circle(c, rnd.rand() * W, rnd.rand() * H * 0.55, 1.5 + rnd.rand() * 2, WHITE, 0.3 + 0.5 * abs(math.sin(t + i)))

def scene1(c, t):                 # Giulio Cesare → Novorossiysk
    lt = t - SCENES[1]; sky(c, hx('6A90B8'), hx('E0D0B0')); M.clouds(c, t, 500, (1, 1, 1), 0.3, 30)
    c.rectangle(0, 1300, W, H); fill(c, hx('1C4A6E'))
    sov = t > T['after'] + 0.5
    ship(c, W / 2 + 20, 1290, 0.88, t, lit=False, name='НОВОРОСІЙСЬК' if sov else 'GIULIO CESARE', ensign='su' if sov else 'it')
    topshade(c, 600, 0.45)
    F.label(c, W / 2, 300, 'ЛІНКОР «НОВОРОСІЙСЬК»', pop(t, T['lk'] + 0.2), 58)
    if t > T['was']: F.label(c, W / 2, 420, 'КОЛИСЬ — ІТАЛІЙСЬКИЙ', pop(t, T['was'] + 0.6), 56, ORANGE)
    if sov: F.label(c, W / 2, 540, 'ПЕРЕДАЛИ СРСР', pop(t, T['after'] + 0.6), 56, WHITE, RED)

def scene2(c, t):                 # date, 1:30, explosion under the bow
    lt = t - SCENES[2]
    if t < T['boom']:
        c.set_source_rgb(*hx('1A1E26')); c.paint()
        calendar(c, W / 2, 900, 1.0 * pop(t, T['date'] + 0.1, 0.4) + 0.001, t)
        if t > T['half']: clock(c, W / 2, 1420, 150 * min(1, pop(t, T['half'] + 0.2, 0.3)) + 1, t)
        topshade(c, 500, 0.4)
        F.label(c, W / 2, 300, 'НІЧ НА 29 ЖОВТНЯ', pop(t, T['date'] + 1.0), 60)
    else:
        sky(c, hx('03060E'), hx('162236')); R_stars(c, t); bay(c, t, 1300)
        ship(c, W / 2 + 20, 1290, 0.88, t); splash(c, W / 2 + 20 + 400, 1290, clamp((t - T['boom'] - 0.9) / 2.2))
        topshade(c)
        F.label(c, W / 2, 300, '01:30 · ВИБУХ', pop(t, T['boom'] + 0.9), 64, WHITE, RED)

def scene3(c, t):                 # hole, capsizing
    lt = t - SCENES[3]; sky(c, hx('03060E'), hx('162236')); R_stars(c, t)
    cap = eio(clamp((t - T['held'] - 2.8) / 3.0))
    c.save(); c.rectangle(0, 0, W, 1300 + 60); c.clip()
    ship(c, W / 2, 1300 + 120 * cap, 0.85, t, rot=-2.6 * cap, lit=cap < 0.2, hole=pop(t, T['hole'] + 0.8, 0.5))
    c.restore()
    c.rectangle(0, 1300, W, H - 1300); fill(c, hx('0E2238'), 0.92)
    for k in range(20): c.rectangle((k * 83 + t * 20) % (W + 120) - 60, 1314 + (k % 5) * 20, 60, 4); fill(c, (1, 0.85, 0.5), 0.2)
    topshade(c)
    F.label(c, W / 2, 300, 'ДІРА · 150 М²', pop(t, T['hole'] + 1.4), 64, ORANGE)
    if t > T['held']: F.label(c, W / 2, 420, 'ПОТІМ ПЕРЕВЕРНУВСЯ', pop(t, T['held'] + 2.8), 56, WHITE, RED)

def scene4(c, t):                 # memorial
    lt = t - SCENES[4]; c.set_source_rgb(*hx('0E1218')); c.paint()
    anchor(c, W / 2, 1050, 1.3, 0.5)
    for k in range(5): candle(c, 260 + k * 140, 1480, t)
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ПОНАД 600 ЗАГИБЛИХ', pop(t, T['dead'] + 0.6), 60, WHITE, RED)
    if t > T['res']: F.label(c, W / 2, 420, 'І ТІ, ХТО ПРИЙШОВ НА ПОМІЧ', pop(t, T['res'] + 0.6), 50, ORANGE)

def scene5(c, t):                 # official: old mine
    lt = t - SCENES[5]; seabed(c, t); mine(c, W / 2, 950, 1.3, t)
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ОФІЦІЙНО: СТАРА МІНА', pop(t, T['off'] + 0.6), 58)
    if t > T['mil']: text_c(c, '?', W / 2 + 260, 700, 220 * min(1, pop(t, T['mil'] + 0.4, 0.3)) + 1, ORANGE)
    if t > T['mil']: F.label(c, W / 2, 420, 'АЛЕ СПОРИ НЕ ВЩУХАЮТЬ', pop(t, T['mil'] + 1.2), 52, WHITE, RED)

def scene6(c, t):                 # versions + silent newspaper
    lt = t - SCENES[6]; c.set_source_rgb(*hx('2A241C')); c.paint()
    if t < T['news']:
        card(c, W / 2 - 40, 800, 1.0 * pop(t, T['one'] + 0.3, 0.4) + 0.001, 'ДИВЕРСІЯ?', RED, -0.06)
        if t > T['oth']: card(c, W / 2 + 40, 1250, 1.0 * pop(t, T['oth'] + 0.3, 0.4) + 0.001, 'ПОМИЛКИ?', hx('1A3A8A'), 0.05)
        topshade(c, 500, 0.4)
        F.label(c, W / 2, 300, 'ВЕРСІЇ', pop(t, T['one'] + 0.1), 64)
    else:
        paper(c, W / 2, 1000, 1.0, t); topshade(c, 500, 0.4)
        F.label(c, W / 2, 300, 'ГАЗЕТИ МАЙЖЕ МОВЧАЛИ', pop(t, T['news'] + 0.4), 56, WHITE, RED)

def scene7(c, t):                 # 70 years, no answer
    lt = t - SCENES[7]; sky(c, hx('2A3050'), hx('E8A070')); circle(c, 760, 1090, 110, hx('FFC060'), 0.85)
    bay(c, t, 1300, hx('1A3050'), lights=False)
    topshade(c)
    F.label(c, W / 2, 300, '70 РОКІВ', pop(t, T['tru'] + 0.4), 66, ORANGE)
    F.label(c, W / 2, 420, 'БЕЗ ВІДПОВІДІ', pop(t, T['tru'] + 1.2), 62, WHITE, RED)

def scene8(c, t):                 # question + subscribe
    sky(c, hx('03060E'), hx('162236')); bay(c, t, 1300); ship(c, W / 2 + 20, 1290, 0.88, t)
    c.set_source_rgba(0, 0, 0, 0.6); c.paint()
    F.label(c, W / 2, 500, '«НОВОРОСІЙСЬК»', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЩО ЙОГО ПІДІРВАЛО?', W / 2, 640, 80 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.6), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['lk'], T['date'], T['hole'], T['dead'], T['off'], T['one'], T['tru'], T['ask'], DUR + 1]
HITS = [T['pos'] + 0.3, T['after'] + 0.6, T['boom'] + 0.9, T['held'] + 2.8, T['news'] + 0.4]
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
