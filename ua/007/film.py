"""Reel ua/007 — Valentin Bondarenko (Kharkiv-born cosmonaut), died 23.03.1961 in a pressure-chamber fire, 20 days before Gagarin.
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
R = _load('film003', os.path.join(HERE, '..', '003', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(burn=t_of('Але згорів'), date=t_of('Двадцять третє'), moscow=t_of('Москва'), val=t_of('Валентин'), one=t_of('Один із'),
         closed=t_of('Його закрили'), o2=t_of('Кисню'), wiped=t_of('Він протер'), fell=t_of('Ватка впала'), fire=t_of('Вогонь'),
         door=t_of('Двері'), press=t_of('Заважала'), died=t_of('Він помер'), gag=t_of('А через'), silent=t_of('Про Бондаренка'), ask=t_of('Ви знали'))
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; STEEL = hx('6B7480'); STEEL2 = hx('3A4049'); O2 = hx('5EC8FF')
S = F.S

def dark(c, col=hx('0B0A0C')): c.set_source_rgb(*col); c.paint()

def chamber(c, t, o2=0.0, fire=0.0, man=True):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('15181D')); g.add_color_stop_rgb(1, *hx('262A31')); c.set_source(g); c.paint()
    rrect(c, 90, 520, W - 180, 1000, 260); fill(c, STEEL2)
    rrect(c, 130, 560, W - 260, 920, 230); fill(c, hx('1A1D22'))
    for k in range(9): circle(c, 160 + k * 95, 540, 12, STEEL)            # rivets
    if o2 > 0:
        random.seed(2)
        for k in range(40):
            x = 180 + (random.uniform(0, 720) + t * 30 * random.uniform(0.3, 1)) % 720; y = 600 + (random.uniform(0, 840) - t * 40) % 840
            circle(c, x, y, 6, O2, 0.35 * o2)
    if man:
        c.save(); c.translate(W / 2, 1380); S(c, 1.3)
        rrect(c, -70, -300, 140, 210, 50); fill(c, hx('6E5B3A')); circle(c, 0, -345, 48, hx('C9A98A'))
        rrect(c, -70, -100, 60, 110, 20); fill(c, hx('6E5B3A')); rrect(c, 10, -100, 60, 110, 20); fill(c, hx('6E5B3A')); c.restore()
        rrect(c, 230, 1330, 220, 30, 6); fill(c, hx('8A8A8A'))            # stool / table
    if fire > 0:
        for k in range(7):
            F.flame(c, 220 + k * 105, 1460, (500 + 300 * math.sin(k * 1.7)) * fire, 200 * fire, t, seed=k)
        c.set_source_rgba(*F.EMBER, 0.25 * fire); c.paint()

def scene0(c, t):                   # hook: rocket at night, he was supposed to fly
    R.steppe_night(c, t, glow=0.2)
    R.rocket(c, W / 2, 1480, 820, t)
    F.typewriter(c, 'ЗА 20 ДНІВ', W / 2, 260, 120, WHITE, t, 0.2, cps=12)
    F.typewriter(c, 'ДО ГАГАРІНА', W / 2, 390, 100, F.FIRE2, t, 1.0, cps=14)
    if t > T['burn']: F.stamp(c, W / 2, 540, pop(t, T['burn'] + 0.5, 0.25), 'ЗГОРІВ', RED, 100, -0.06, True)

def scene1(c, t):                   # date + Moscow
    dark(c)
    F.typewriter(c, '23 БЕРЕЗНЯ', W / 2, 780, 120, WHITE, t, T['date'] + 0.05, cps=14)
    F.typewriter(c, '1961', W / 2, 980, 200, F.FIRE2, t, T['date'] + 1.2, cps=8)
    F.label(c, W / 2, 1200, 'МОСКВА', pop(t, T['moscow'] + 0.05, 0.3), 64)

def scene2(c, t):                   # who he was
    dark(c, hx('14110E'))
    s = pop(t, T['val'] + 0.1, 0.35)
    c.save(); c.translate(W / 2, 820); c.rotate(-0.03); S(c, s)
    rrect(c, -380, -320, 760, 640, 14); fill(c, PAPER)
    rrect(c, -330, -260, 260, 330, 6); fill(c, hx('B9AE96'))
    circle(c, -200, -150, 70, hx('3A3228')); rrect(c, -300, -80, 200, 150, 60); fill(c, hx('3A3228'))
    for k in range(4): line(c, -30, -210 + k * 80, 320, -210 + k * 80, 4, hx('B9AE96'))
    c.restore()
    F.label(c, W / 2, 1230, 'ВАЛЕНТИН БОНДАРЕНКО · 24', pop(t, T['val'] + 0.5, 0.3), 54, F.FIRE2)
    F.pin(c, W / 2, 1500, pop(t, T['val'] + 2.4, 0.3), 'НАРОДИВСЯ В ХАРКОВІ')

def scene3(c, t):                   # one of the first cosmonauts
    R.steppe_night(c, t, glow=0.1)
    for k in range(6):
        x = 150 + k * 156
        c.save(); c.translate(x, 1450); S(c, 0.9)
        rrect(c, -55, -250, 110, 190, 40); fill(c, hx('C9CED6') if k == 2 else hx('5A606A'))
        circle(c, 0, -300, 58, hx('E8E8E8') if k == 2 else hx('8A9099')); circle(c, 0, -300, 40, hx('20242C'))
        rrect(c, -55, -70, 45, 90, 14); fill(c, hx('5A606A')); rrect(c, 10, -70, 45, 90, 14); fill(c, hx('5A606A'))
        c.restore()
    F.label(c, W / 2, 400, 'ПЕРШИЙ ЗАГІН КОСМОНАВТІВ', pop(t, T['one'] + 0.3, 0.3), 56)

def scene4(c, t):                   # sealed in a chamber, oxygen-rich air
    chamber(c, t, o2=clamp((t - T['o2']) / 1.0))
    F.label(c, W / 2, 330, 'БАРОКАМЕРА', pop(t, T['closed'] + 0.4, 0.3), 70)
    if t > T['o2']:
        v = int(lerp(21, 50, eo((t - T['o2']) / 2.0)))
        rrect(c, W / 2 - 230, 400, 460, 120, 20); fill(c, (0, 0, 0), 0.7)
        text_c(c, f'O₂ {v}%+', W / 2, 462, 74, O2)

def scene5(c, t):                   # cotton with alcohol lands on the hot plate
    dark(c, hx('121315'))
    rrect(c, 200, 1250, 680, 70, 12); fill(c, hx('3A3A3E'))
    for k in range(4): c.arc(W / 2, 1230, 70 + k * 40, math.pi, 2 * math.pi); c.set_line_width(12); c.set_source_rgb(*hx('FF4A1A')); c.stroke()
    rg = cairo.RadialGradient(W / 2, 1220, 0, W / 2, 1220, 300); rg.add_color_stop_rgba(0, 1, 0.3, 0.1, 0.35); rg.add_color_stop_rgba(1, 1, 0.3, 0.1, 0)
    c.set_source(rg); c.paint()
    k = clamp((t - T['wiped'] - 1.6) / (T['fell'] - T['wiped'] - 1.4))
    x = lerp(220, W / 2, k); y = lerp(700, 1180, k) - math.sin(k * math.pi) * 260
    circle(c, x, y, 46, WHITE); circle(c, x - 14, y - 10, 30, hx('E8E8E8'))
    F.label(c, W / 2, 380, 'ВАТКА + СПИРТ', pop(t, T['wiped'] + 0.6, 0.3), 64)
    if t > T['fell'] + 0.3:
        F.flame(c, W / 2, 1200, 200 * eo((t - T['fell'] - 0.3) / 0.6), 120, t)
        F.label(c, W / 2, 500, 'ГАРЯЧА ПЛИТА', pop(t, T['fell'] + 0.3, 0.3), 58, F.FIRE2)

def scene6(c, t):                   # fire
    chamber(c, t, o2=0.6, fire=eo((t - T['fire']) / 0.6))
    F.stamp(c, W / 2, 380, pop(t, T['fire'] + 0.3, 0.22), 'ВОГОНЬ', RED, 110, -0.06, True)

def scene7(c, t):                   # the door would not open for almost half an hour
    dark(c, hx('1A1D22'))
    circle(c, W / 2, 960, 420, STEEL2); circle(c, W / 2, 960, 360, STEEL)
    c.save(); c.translate(W / 2, 960); c.rotate(math.sin(t * 6) * 0.08)
    c.set_line_width(26); c.set_source_rgb(*hx('2A2E35')); c.arc(0, 0, 200, 0, 2 * math.pi); c.stroke()
    for k in range(6): a = k * math.pi / 3; line(c, 0, 0, math.cos(a) * 200, math.sin(a) * 200, 20, hx('2A2E35'))
    circle(c, 0, 0, 40, hx('2A2E35')); c.restore()
    mins = min(29, int((t - T['door']) * 6.5)); secs = int((t * 37) % 60)
    rrect(c, W / 2 - 230, 300, 460, 150, 20); fill(c, (0, 0, 0), 0.85)
    text_c(c, f'{mins:02d}:{secs:02d}', W / 2, 378, 110, RED)
    if t > T['press']: F.label(c, W / 2, 1530, 'РІЗНИЦЯ ТИСКУ', pop(t, T['press'] + 0.2, 0.3), 60, F.FIRE2)

def scene8(c, t):                   # died 8 hours later
    dark(c)
    rrect(c, W / 2 - 14, 1100, 28, 120, 4); fill(c, PAPER); F.flame(c, W / 2, 1100, 110, 40, t)
    text_c(c, '8 ГОДИН', W / 2, 760, 150 * min(1, pop(t, T['died'] + 0.6, 0.35)) + 1, WHITE)

def scene9(c, t):                   # 20 days later Gagarin flies
    R.steppe_night(c, t, glow=0.6)
    k = clamp((t - T['gag'] - 1.0) / 2.0)
    c.save(); c.translate(0, -900 * k * k); R.rocket(c, W / 2, 1440, 1050, t, ignite=min(1, (t - T['gag']) / 0.8)); c.restore()
    F.label(c, W / 2, 330, '12 КВІТНЯ 1961', pop(t, T['gag'] + 0.4, 0.3), 70, F.FIRE2)
    F.label(c, W / 2, 450, 'ГАГАРІН', pop(t, T['gag'] + 1.6, 0.3), 60)

def scene10(c, t):                  # 25 years of silence
    dark(c, hx('15110D'))
    c.save(); c.translate(W / 2, 900); c.rotate(-0.03); rrect(c, -400, -420, 800, 840, 8); fill(c, PAPER); c.restore()
    for k in range(5):
        y = 640 + k * 80; rrect(c, 200, y, 680 - (k % 2) * 160, 46, 4); fill(c, INK if k != 0 else hx('B9AE96'))
    F.typewriter(c, 'В. БОНДАРЕНКО', 210, 610, 50, INK, t, T['silent'] + 0.2, cps=20, align='left')
    F.stamp(c, W / 2, 1180, pop(t, T['silent'] + 1.0, 0.22), 'ЦІЛКОМ ТАЄМНО', RED, 70, -0.08)
    F.label(c, W / 2, 380, '25 РОКІВ МОВЧАННЯ', pop(t, T['silent'] + 1.8, 0.3), 64, F.FIRE2)

def scene11(c, t):
    scene0(c, t)
    c.set_source_rgba(0, 0, 0, 0.62 * clamp((t - T['ask']) / 0.4)); c.paint()
    text_c(c, 'А ВИ ЗНАЛИ?', W / 2, 760, 112 * min(1, pop(t, T['ask'], 0.35)) + 1, F.FIRE2)
    F.label(c, W / 2, 920, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 1.0), 60)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['date'], T['val'], T['one'], T['closed'], T['wiped'], T['fire'], T['door'], T['died'], T['gag'], T['silent'], T['ask'], DUR + 1]
HITS = [T['burn'] + 0.5, T['fell'] + 0.3, T['fire'] + 0.3, T['silent'] + 1.0]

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
