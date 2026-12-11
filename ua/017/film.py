"""Reel ua/017 — Odesa 1970: cholera outbreak, the city quarantined, press almost silent. No harmed people on screen.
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
T = dict(odesa=t_of('Одеса повна'), sudden=t_of('І раптом'), date=t_of('Четвертого'), chol=t_of('Небезпечну'), night=t_of('Уночі'), cord=t_of('На виїздах'),
         beach=t_of('Пляжі'), obs=t_of('Щоб виїхати'), six=t_of('Шість днів'), ship=t_of('Людей селили'), same=t_of('Того ж'), press=t_of('Але в газетах'),
         word=t_of('Слово'), rumor=t_of('Люди дізнаються'), secret=t_of('Подробиці'), ask=t_of('А ви чули'), more=t_of('Більше'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; SEA = hx('2A6A9A'); SAND = hx('E0C890'); VIB = hx('7AD86A')
S = F.S

def dark(c, col=hx('0B0A09')): c.set_source_rgb(*col); c.paint()

def seaside(c, t, night=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    if night: g.add_color_stop_rgb(0, *hx('0A1020')); g.add_color_stop_rgb(1, *hx('1A2A40'))
    else: g.add_color_stop_rgb(0, *hx('5AA0D8')); g.add_color_stop_rgb(1, *hx('F0E0B0'))
    c.set_source(g); c.paint()
    c.move_to(0, 1050)
    for x in range(0, W + 40, 40): c.line_to(x, 1050 + 12 * math.sin(x * 0.01 + t * 1.5))
    c.line_to(W, 1400); c.line_to(0, 1400); c.close_path(); fill(c, hx('15304A') if night else SEA)
    c.rectangle(0, 1400, W, H - 1400); fill(c, hx('3A3428') if night else SAND)

def umbrella(c, x, y, col):
    line(c, x, y, x, y + 200, 8, hx('5A4A3A'))
    c.move_to(x - 120, y + 40); c.curve_to(x - 100, y - 60, x + 100, y - 60, x + 120, y + 40); c.close_path(); fill(c, col)

def barrier(c, x, y, k):
    rrect(c, x - 30, y - 160, 60, 200, 6); fill(c, hx('3A3A3A'))
    c.save(); c.translate(x, y - 140); c.rotate(-1.4 * (1 - k))
    for j in range(8): c.rectangle(j * 80, -18, 80, 36); fill(c, RED if j % 2 == 0 else WHITE)
    c.restore()

def ship(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s)
    c.move_to(-320, -40); c.line_to(320, -40); c.line_to(260, 60); c.line_to(-260, 60); c.close_path(); fill(c, WHITE)
    rrect(c, -200, -130, 380, 90, 8); fill(c, hx('E8E8E8')); rrect(c, -120, -200, 220, 70, 8); fill(c, hx('D8D8D8'))
    for k in range(9): circle(c, -180 + k * 42, -85, 12, hx('3A5A7A'))
    rrect(c, 20, -280, 60, 90, 6); fill(c, RED); c.restore()

def vibrio(c, x, y, s, a):
    c.save(); c.translate(x, y); c.rotate(a); S(c, s)
    c.move_to(-30, 0); c.curve_to(-20, -30, 20, -30, 30, 0); c.set_line_width(16); c.set_source_rgb(*VIB); c.stroke()
    line(c, 30, 0, 70, 10 * math.sin(a * 5), 4, VIB); c.restore()

def scene0(c, t):                 # hook: summer Odesa, then the city closes
    seaside(c, t)
    for k, col in enumerate([RED, hx('E8B020'), hx('2A8A5A'), RED]): umbrella(c, 150 + k * 260, 1450 + (k % 2) * 60, col)
    F.label(c, W / 2, 300, 'ОДЕСА · 1970', pop(t, 0.3, 0.3), 76, F.FIRE2)
    if t > T['sudden']:
        barrier(c, 120, 1000, eo((t - T['sudden'] - 0.2) / 0.6))
        F.stamp(c, W / 2, 480, pop(t, T['sudden'] + 0.8, 0.25), 'МІСТО ЗАЧИНЕНО', RED, 70, -0.05, True)

def scene1(c, t):                 # 4 August: cholera
    dark(c)
    if t < T['chol']:
        F.typewriter(c, '4 СЕРПНЯ', W / 2, 900, 150, WHITE, t, T['date'] + 0.1, cps=12)
    else:
        circle(c, W / 2, 900, 420, hx('1A2A1A')); circle(c, W / 2, 900, 400, hx('243A24'))
        random.seed(3)
        for j in range(14):
            vibrio(c, W / 2 + random.uniform(-280, 280) + 10 * math.sin(t * 2 + j), 900 + random.uniform(-280, 280), 1.4, random.uniform(0, 6) + t * 0.5)
        F.label(c, W / 2, 330, 'ХОЛЕРА', pop(t, T['chol'] + 0.1, 0.3), 96, VIB)

def scene2(c, t):                 # night HQ, cordons on the roads
    if t < T['cord']:
        dark(c, hx('0A0E18'))
        rrect(c, 240, 700, 600, 700, 6); fill(c, hx('20242E'))
        for r in range(5):
            for q in range(4): c.rectangle(290 + q * 135, 760 + r * 120, 70, 70); fill(c, hx('F0D070'), 0.9 if (r + q) % 2 == 0 else 0.15)
        F.label(c, W / 2, 330, 'ВНОЧІ — ШТАБ', pop(t, T['night'] + 0.3, 0.3), 70, F.FIRE2)
    else:
        dark(c, hx('202830'))
        c.move_to(W / 2 - 60, 700); c.line_to(W / 2 + 60, 700); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill(c, hx('3A3A3A'))
        for k in range(8): rrect(c, W / 2 - 6, 760 + k * k * 18, 12, 30 + k * 8, 3); fill(c, hx('E8E0A0'))
        barrier(c, 160, 1300, eo((t - T['cord'] - 0.3) / 0.6))
        F.label(c, W / 2, 330, 'КОРДОНИ НА ВИЇЗДАХ', pop(t, T['cord'] + 0.2, 0.3), 62, F.FIRE2)

def scene3(c, t):                 # beaches closed
    seaside(c, t)
    for k in range(3): umbrella(c, 200 + k * 340, 1480, hx('8A8A8A'))
    c.save(); c.translate(W / 2, 800); c.rotate(-0.04); rrect(c, -330, -110, 660, 220, 12); fill(c, WHITE); c.set_line_width(10); c.set_source_rgb(*RED)
    rrect(c, -330, -110, 660, 220, 12); c.stroke(); text_c(c, 'ПЛЯЖ ЗАКРИТО', 0, 25, 78, RED); c.restore()
    line(c, W / 2, 910, W / 2, 1300, 14, hx('5A4A3A'))
    F.label(c, W / 2, 330, 'ТИСЯЧІ НЕ МОЖУТЬ ПОЇХАТИ', pop(t, T['beach'] + 2.0, 0.3), 52)

def scene4(c, t):                 # observation: 6 days, people on ships
    if t < T['ship']:
        dark(c, hx('121418'))
        d = 1 + int(5 * clamp((t - T['six'] - 0.2) / 1.5))
        circle(c, W / 2, 920, 300, hx('1E2228')); text_c(c, str(d), W / 2, 1000, 280, F.FIRE2)
        F.label(c, W / 2, 330, 'ОБСЕРВАЦІЯ', pop(t, T['obs'] + 1.0, 0.3), 76)
        F.label(c, W / 2, 1360, 'ДНІВ ІЗОЛЯЦІЇ', pop(t, T['six'] + 0.5, 0.3), 60, F.FIRE2)
    else:
        seaside(c, t); ship(c, W / 2 + 30 * math.sin(t * 0.7), 1060, 1.2)
        F.label(c, W / 2, 330, 'ЛЮДЕЙ СЕЛИЛИ НА ТЕПЛОХОДИ', pop(t, T['ship'] + 0.3, 0.3), 50)

def scene5(c, t):                 # Kerch, Astrakhan, Batumi
    dark(c, hx('0E1620'))
    c.save(); c.translate(560, 980); c.scale(380, 190); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, hx('1E4A6E'))
    c.save(); c.translate(900, 620); c.scale(120, 260); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill(c, hx('1E4A6E'))
    pts = [('ОДЕСА', 260, 830, 0), ('КЕРЧ', 720, 830, 1), ('БАТУМІ', 900, 1130, 2), ('АСТРАХАНЬ', 860, 380, 3)]
    for name, x, y, k in pts:
        a = pop(t, T['same'] + 0.6 + k * 0.7, 0.3)
        if a <= 0: continue
        r = 30 + 30 * ((t * 1.2 + k * 0.3) % 1)
        circle(c, x, y, r, VIB, 0.4 * min(1, a)); circle(c, x, y, 18, VIB)
        F.label(c, x, y - 70, name, a, 40)
    F.label(c, W / 2, 1500, 'ТОГО Ж ЛІТА', pop(t, T['same'] + 0.2, 0.3), 64, F.FIRE2)

def scene6(c, t):                 # press almost silent
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -420, -520, 840, 1040, 6); fill(c, hx('E8E0CC')); c.restore()
    text_c(c, 'ГАЗЕТА', W / 2, 490, 100, hx('8A1A1A')); line(c, 140, 540, W - 140, 540, 6, INK)
    for k in range(9): rrect(c, 160, 600 + k * 70, 760 - (k % 3) * 120, 26, 3); fill(c, hx('8A8270'))
    if t > T['word']:
        text_c(c, 'ХОЛЕРА', W / 2, 1300, 110, INK)
        k = eo((t - T['word'] - 0.6) / 0.5); line(c, W / 2 - 230, 1290, W / 2 - 230 + 460 * k, 1290, 18, RED)
    F.label(c, W / 2, 320, 'ДУЖЕ ОБЕРЕЖНО', pop(t, T['press'] + 1.2, 0.3), 56)

def scene7(c, t):                 # rumours
    dark(c, hx('16141A'))
    for k, (x, y) in enumerate([(300, 700), (760, 900), (330, 1150), (740, 1350)]):
        a = pop(t, T['rumor'] + 0.2 + k * 0.4, 0.3)
        if a <= 0: continue
        c.save(); c.translate(x, y); S(c, min(1, a)); rrect(c, -190, -80, 380, 160, 50); fill(c, WHITE)
        c.move_to(-60, 70); c.line_to(-100, 130); c.line_to(0, 70); fill(c, WHITE)
        text_c(c, ['ЧУЛИ?', '...', 'КАЖУТЬ...', '?'][k], 0, 25, 64, INK); c.restore()
    F.label(c, W / 2, 330, 'НОВИНИ — З ЧУТОК', pop(t, T['rumor'] + 0.1, 0.3), 64, F.FIRE2)

def scene8(c, t):                 # details only after the USSR collapsed
    dark(c, hx('15110D'))
    yr = int(lerp(1970, 1991, eo((t - T['secret'] - 0.3) / 2.5)))
    c.save(); c.translate(W / 2, 950); c.rotate(0.03)
    rrect(c, -380, -300, 760, 600, 10); fill(c, hx('B9925A')); rrect(c, -380, -360, 260, 80, 10); fill(c, hx('B9925A'))
    text_c(c, 'ОДЕСА · 1970', 0, -120, 56, INK); c.restore()
    F.stamp(c, W / 2, 1100, 1.0, 'ЗАСЕКРЕЧЕНО', RED, 76, -0.08)
    rrect(c, W / 2 - 220, 300, 440, 150, 20); fill(c, (0, 0, 0), 0.8); text_c(c, str(yr), W / 2, 378, 110, F.FIRE2)

def scene9(c, t):
    scene0(c, T['sudden'] - 0.1)
    c.set_source_rgba(0, 0, 0, 0.65 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЧУЛИ?', W / 2, 700, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 860, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 58)
    if t > T['more']: F.label(c, W / 2, 1020, 'БІЛЬШЕ ІСТОРІЙ — У ПРОФІЛІ', pop(t, T['more'] + 0.2), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]
SCENES = [0, T['date'], T['night'], T['beach'], T['obs'], T['same'], T['press'], T['rumor'], T['secret'], T['ask'], DUR + 1]
HITS = [T['sudden'] + 0.8, T['chol'] + 0.1, T['word'] + 0.6]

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
