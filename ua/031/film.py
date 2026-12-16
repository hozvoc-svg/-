"""Reel ua/031 — Crimean NPP (Shcholkino): built from 1975, stopped after Chornobyl, never launched, then KaZantip «Reaktor».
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
T = dict(y75=t_of('Тисяча'), town=t_of('Поруч'), build=t_of('Будівництво йде'), core=t_of('Росте'), then=t_of('А потім'), ch=t_of('Чорнобиль'),
         chk=t_of('Після аварії'), quake=t_of('І з'), stop=t_of('У тисяча'), never=t_of('А за два'), but=t_of('Але на цьому'), y90=t_of('У дев'),
         fest=t_of('Тисячі молодих'), reak=t_of('А саму'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); CONC = hx('B8B4A8'); CONC2 = hx('8E8A80')
GY = 1300

def ground(c, sea=True):
    c.rectangle(0, GY, W, H - GY); fill(c, hx('B8A870'))
    if sea:
        c.move_to(0, GY + 120); c.curve_to(300, GY + 80, 500, GY + 220, 700, GY + 380); c.line_to(0, GY + 380); c.close_path(); fill(c, hx('3A6A9A'))

def plant(c, x, y, s, k=1.0, t=0.0, lit=False):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-420, -260, 380, 260); fill(c, CONC2)                      # turbine hall
    for i in range(6): c.rectangle(-400 + i * 60, -220, 30, 40); fill(c, (1, 0.85, 0.4) if lit else hx('5A5850'), 0.8)
    hh = 520 * k                                                            # containment
    c.rectangle(-20, -hh, 300, hh); fill(c, CONC)
    if k >= 0.99: c.arc(130, -hh, 150, math.pi, 2 * math.pi); fill(c, CONC)
    for j in range(int(hh // 60)): c.rectangle(-20, -60 - j * 60, 300, 3); fill(c, CONC2, 0.5)
    c.restore()

def crane(c, x, y, s, t, a=0.0):
    c.save(); c.translate(x, y); S(c, s); col = hx('E8B020')
    c.set_line_width(10); c.set_source_rgb(*col)
    c.move_to(-20, 0); c.line_to(-20, -700); c.move_to(20, 0); c.line_to(20, -700)
    for k in range(14): c.move_to(-20, -k * 50); c.line_to(20, -k * 50 - 50)
    c.stroke()
    c.save(); c.translate(0, -700); c.rotate(a); c.rectangle(-140, -16, 520, 32); fill(c, col)
    c.set_line_width(3); c.set_source_rgb(*hx('2A2A2A')); c.move_to(320, 16); c.line_to(320, 220 + 30 * math.sin(t)); c.stroke(); c.restore()
    c.restore()

def blocks(c, t, n=6, lit=False):
    for i in range(n):
        x = 60 + i * 165; h = 300 + (i % 3) * 120
        c.rectangle(x, GY - h, 130, h); fill(c, hx('C8C0B0'))
        for r in range(int(h // 50)):
            for q in range(3):
                circle(c, 0, 0, 0, WHITE, 0)
                c.rectangle(x + 14 + q * 40, GY - h + 20 + r * 50, 24, 26); fill(c, (1, 0.85, 0.4) if lit and (r + q + i) % 3 else hx('6A7A8A'), 0.9)

def pylon(c, x, y, s):
    c.save(); c.translate(x, y); S(c, s); c.set_line_width(6); c.set_source_rgb(*hx('3A3A3A'))
    c.move_to(-60, 0); c.line_to(0, -400); c.line_to(60, 0); c.move_to(-110, -320); c.line_to(110, -320); c.move_to(-80, -230); c.line_to(80, -230); c.stroke()
    c.restore()

def scene0(c, t):                 # the plant that never worked
    sky(c, hx('E89A5A'), hx('F8D8A0')); ground(c)
    plant(c, 620, GY + 10, 1.1)
    for x in (120, 300): pylon(c, x, GY + 20, 0.8)
    c.set_line_width(2); c.set_source_rgb(*hx('3A3A3A')); c.move_to(120, GY - 300); c.curve_to(200, GY - 260, 220, GY - 260, 300, GY - 300); c.stroke()
    topshade(c)
    F.label(c, W / 2, 300, 'АЕС У КРИМУ', pop(t, 0.2), 66)
    if t > 1.6: F.label(c, W / 2, 420, '0 КІЛОВАТ ЕЛЕКТРИКИ', pop(t, 1.6), 58, WHITE, RED)

def scene1(c, t):                 # 1975 construction, the town
    lt = t - SCENES[1]; sky(c, hx('8AB0D0'), hx('F0E0C0')); ground(c)
    if t < T['town']:
        plant(c, 640, GY + 10, 1.0, k=clamp(lt / 8) * 0.4 + 0.05)
        crane(c, 860, GY, 1.0, t, 0.2 * math.sin(t * 0.4))
        F.label(c, W / 2, 300, '1975', pop(t, T['y75'] + 0.2), 72, ORANGE)
        F.label(c, W / 2, 420, 'КРИМСЬКА АЕС', pop(t, T['y75'] + 3.0), 60, WHITE, RED)
    else:
        blocks(c, t)
        F.label(c, W / 2, 300, 'МІСТО ДЛЯ АТОМНИКІВ', pop(t, T['town'] + 0.3), 56)
        F.label(c, W / 2, 420, 'ЩОЛКІНЕ', pop(t, T['town'] + 3.2), 64, WHITE, RED)

def scene2(c, t):                 # the reactor rising
    lt = t - SCENES[2]; sky(c, hx('8AB0D0'), hx('F0E0C0')); ground(c)
    plant(c, 600, GY + 10, 1.05, k=0.45 + 0.55 * eio(clamp(lt / 4.5)))
    crane(c, 900, GY, 1.0, t, 0.3 * math.sin(t * 0.5)); crane(c, 200, GY, 0.85, t + 1, -0.3)
    F.label(c, W / 2, 300, 'БУДІВНИЦТВО — РОКАМИ', pop(t, T['build'] + 0.3), 56)
    if t > T['core']: F.label(c, W / 2, 420, 'ПЕРШИЙ РЕАКТОР', pop(t, T['core'] + 0.6), 60, WHITE, RED)

def scene3(c, t):                 # 1986 Chornobyl
    lt = t - SCENES[3]; c.set_source_rgb(*hx('0B0A09')); c.paint()
    text_c(c, '1986', W / 2, 820, 220 * min(1, pop(t, T['then'] + 0.8, 0.35)) + 1, WHITE)
    if t > T['ch']:
        F.trefoil(c, W / 2, 1150, 110 * min(1, pop(t, T['ch'], 0.35)) + 0.1)
        F.label(c, W / 2, 1360, 'ЧОРНОБИЛЬ', pop(t, T['ch'] + 0.2), 66, WHITE, RED)

def scene4(c, t):                 # inspection → earthquakes
    lt = t - SCENES[4]; c.set_source_rgb(*hx('E8DFC4')); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for j in range(0, H, 60): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    k = clamp((t - T['quake']) / 0.8)
    c.set_line_width(6); c.set_source_rgb(*RED); c.move_to(0, 1000)
    for x in range(0, W, 6):
        amp = 20 + 260 * k * math.exp(-((x - 540) / 260) ** 2)
        c.line_to(x, 1000 + amp * math.sin(x * 0.18 + t * 12))
    c.stroke()
    plant(c, 540, 1500 + 10 * k * math.sin(t * 30), 0.55)
    topshade(c, 500, 0.35)
    F.label(c, W / 2, 300, 'ПЕРЕВІРКА ПІСЛЯ АВАРІЇ', pop(t, T['chk'] + 0.3), 54)
    if t > T['quake']: F.label(c, W / 2, 420, 'МОЖЛИВІ ЗЕМЛЕТРУСИ', pop(t, T['quake'] + 1.2), 58, WHITE, RED)

def scene5(c, t):                 # stopped 1987, abandoned 1989
    lt = t - SCENES[5]; sky(c, hx('5A6070'), hx('A8A090')); ground(c)
    plant(c, 600, GY + 10, 1.05); crane(c, 900, GY, 1.0, 0.0, 0.25)
    F.stamp(c, W / 2, 980, pop(t, T['stop'] + 2.2, 0.25), 'СТОП · 1987', RED, 96, -0.1)
    if t > T['never']: F.stamp(c, W / 2, 1160, pop(t, T['never'] + 1.0, 0.25), 'ВІДМОВА · 1989', RED, 84, 0.06)
    topshade(c)
    F.label(c, W / 2, 300, 'БУДІВНИЦТВО ЗУПИНИЛИ', pop(t, T['stop'] + 2.4), 56)
    if t > T['never']: F.label(c, W / 2, 420, 'НАЗАВЖДИ', pop(t, T['never'] + 1.6), 62, WHITE, RED)

def scene6(c, t):                 # but the story went on → festival
    lt = t - SCENES[6]; sky(c, hx('05060E'), hx('2A1A40')); ground(c, sea=False)
    c.rectangle(0, GY, W, H - GY); fill(c, hx('3A2050'))
    plant(c, 600, GY + 10, 1.05)
    on = t > T['fest']
    if on:
        cols = [hx('FF3AA0'), hx('3AE0FF'), hx('A0FF3A'), hx('FFD03A')]
        for i in range(8):
            a = -math.pi / 2 + 0.9 * math.sin(t * 1.3 + i); x0 = 120 + i * 120
            c.set_line_width(10); c.set_source_rgba(*cols[i % 4], 0.6); c.move_to(x0, GY + 150); c.line_to(x0 + 1600 * math.cos(a), GY + 150 + 1600 * math.sin(a)); c.stroke()
        rnd = np.random.RandomState(3)
        for i in range(40):
            x = rnd.rand() * W; y = GY + 140 + rnd.rand() * 160; j = 18 * abs(math.sin(t * 6 + i))
            circle(c, x, y - 60 - j, 22, hx('050308')); rrect(c, x - 24, y - 40 - j, 48, 90, 16); fill(c, hx('050308'))
            c.set_line_width(10); c.set_source_rgb(*hx('050308')); c.move_to(x - 18, y - 30 - j); c.line_to(x - 40, y - 100 - j); c.move_to(x + 18, y - 30 - j); c.line_to(x + 40, y - 100 - j); c.stroke()
    topshade(c, 600, 0.4)
    F.label(c, W / 2, 300, 'ІСТОРІЯ НЕ ЗАКІНЧИЛАСЬ', pop(t, T['but'] + 0.3), 56)
    if t > T['y90']: F.label(c, W / 2, 420, '1990-ТІ', pop(t, T['y90'] + 0.3), 62, ORANGE)
    if t > T['reak']: F.label(c, W / 2, 560, '«РЕАКТОР»', pop(t, T['reak'] + 1.8), 76, WHITE, RED)

def scene7(c, t):                 # question + subscribe
    sky(c, hx('E89A5A'), hx('F8D8A0')); ground(c); plant(c, 620, GY + 10, 1.1)
    c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'КРИМСЬКА АЕС', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'А ЯКБИ ЗАПУСТИЛИ?', W / 2, 640, 80 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 3.0), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7]
SCENES = [0, T['y75'], T['build'], T['then'], T['chk'], T['stop'], T['but'], T['ask'], DUR + 1]
HITS = [1.6, T['ch'], T['quake'] + 1.2, T['stop'] + 2.2, T['never'] + 1.0, T['reak'] + 1.8]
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
