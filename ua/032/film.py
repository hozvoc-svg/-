"""Reel ua/032 — DniproHES dam blown up by Soviet command, 18.08.1941, no warning; blamed on Germans; echo of Kakhovka 2023.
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
N = _load('film028', os.path.join(HERE, '..', '028', 'film.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(then=t_of('А потім свої'), y32=t_of('Тисяча'), aug=t_of('Серпень'), ger=t_of('До міста'), ord=t_of('Вісімнадцятого'), boom=t_of('Вибух'),
         wat=t_of('Вода Дніпра'), flood=t_of('і затоплює'), warn=t_of('Тих, хто'), prop=t_of('А потім радянська'), cnt=t_of('Скільки'),
         hist=t_of('Історики'), y23=t_of('А в дві'), kah=t_of('Цього разу'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); CONC = hx('C8C2B4'); CONC2 = hx('8E887C'); WATER = hx('3A6A9A'); PAPER = hx('E8DFC4')
DY = 1050

def dam(c, t, breach=0.0, lit=False, flag=False, label=None):
    c.rectangle(0, DY - 260, W, 120); fill(c, WATER)                                   # reservoir line
    c.rectangle(0, DY - 140, W, 220); fill(c, CONC)
    for i in range(17):
        x = 10 + i * 64; c.rectangle(x, DY - 140, 18, 220); fill(c, CONC2)
        c.arc(x + 41, DY - 20, 23, math.pi, 2 * math.pi); fill(c, hx('5A5650'))
    c.rectangle(0, DY + 80, W, H - DY - 80); fill(c, hx('2E5A86'))
    for k in range(18):
        xx = (k * 71 + t * 40) % (W + 80) - 40; c.rectangle(xx, DY + 120 + (k % 6) * 60, 50, 4); fill(c, WHITE, 0.25)
    if lit:
        for i in range(17): circle(c, 51 + i * 64, DY - 160, 6, (1, 0.85, 0.4), 0.8)
    if flag:
        c.rectangle(860, DY - 420, 8, 280); fill(c, hx('3A3A3A')); c.rectangle(868, DY - 420, 140, 80); fill(c, RED)
    if breach > 0:
        bw = 320 * breach; x0 = W / 2 - bw / 2
        c.rectangle(x0, DY - 160, bw, 260); fill(c, WATER)
        for k in range(10):
            ph = (t * 1.6 + k / 10) % 1
            c.rectangle(x0 + k * bw / 10, DY - 160 + ph * 40, bw / 10 - 4, 300 + 120 * ph); fill(c, hx('D8E8F0'), 0.55 * (1 - ph * 0.5))
        for k in range(14):
            ph = (t * 0.9 + k / 14) % 1; circle(c, W / 2 + (k - 7) * 40 * (1 + ph), DY + 120 + ph * 300, 30 + 40 * ph, WHITE, 0.35 * (1 - ph))

def river_map(c, t, flood=0.0, kah=False):
    c.set_source_rgb(*PAPER); c.paint()
    c.set_line_width(2); c.set_source_rgba(0.4, 0.35, 0.25, 0.25)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 90): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    wdt = 90 + 200 * flood
    c.set_line_width(wdt); c.set_source_rgba(*WATER, 0.9); c.move_to(560, 500); c.curve_to(520, 900, 640, 1200, 520, 1650); c.stroke()
    c.save(); c.translate(560, 1180); c.rotate(-0.15)
    c.scale(1, 2.6); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); fill(c, hx('6A8A4A'), 1 - 0.85 * flood)
    text_c(c, 'ХОРТИЦЯ', 800, 1180, 40, INKC)
    c.rectangle(440, 640, 240, 30); fill(c, hx('5A5650')); text_c(c, 'ДНІПРОГЕС', 300, 600, 38, INKC)
    circle(c, 780, 800, 18, INKC); text_c(c, 'ЗАПОРІЖЖЯ', 860, 760, 38, INKC)

def houses(c, t, water):
    sky(c, hx('5A6070'), hx('A8A090')); c.rectangle(0, 1250, W, H); fill(c, hx('6A7A3A'))
    for i in range(5):
        x = 60 + i * 210; c.rectangle(x, 1060, 160, 190); fill(c, hx('E0D8C0'))
        c.move_to(x - 20, 1060); c.line_to(x + 80, 960); c.line_to(x + 180, 1060); c.close_path(); fill(c, hx('8A5A3A'))
        c.rectangle(x + 55, 1110, 50, 50); fill(c, hx('3A4A5A'))
    wl = 1300 - 260 * water
    c.rectangle(0, wl, W, H - wl); fill(c, hx('3A5A7A'), 0.85)
    for k in range(16):
        xx = (k * 79 + t * 60) % (W + 80) - 40; c.rectangle(xx, wl + 10 + (k % 5) * 30, 60, 4); fill(c, WHITE, 0.3)

def scene0(c, t):                 # pride, then blown up by its own
    sky(c, hx('8AB0D0'), hx('F0E0C0')); dam(c, t, breach=clamp((t - T['then'] - 1.0) / 0.6), flag=True)
    if t > T['then'] + 1.0: N.splash(c, W / 2, DY - 40, clamp((t - T['then'] - 1.0) / 2.0))
    topshade(c)
    F.label(c, W / 2, 300, 'ГОРДІСТЬ КРАЇНИ', pop(t, 0.2), 64)
    if t > T['then']: F.label(c, W / 2, 420, 'ПІДІРВАЛИ СВОЇ', pop(t, T['then'] + 1.0), 62, WHITE, RED)

def scene1(c, t):                 # 1932
    lt = t - SCENES[1]; sky(c, hx('E89A5A'), hx('F8D8A0')); dam(c, t, lit=True, flag=True)
    topshade(c)
    F.label(c, W / 2, 300, '1932 · ДНІПРОГЕС', pop(t, T['y32'] + 0.3), 62, ORANGE)
    F.label(c, W / 2, 420, 'НАЙБІЛЬША ГЕС ЄВРОПИ', pop(t, T['y32'] + 4.5), 56, WHITE, RED)

def scene2(c, t):                 # August 1941, Germans approach
    lt = t - SCENES[2]; river_map(c, t)
    k = eio(clamp((t - T['ger']) / 2.5))
    for j in range(3):
        y = 700 + j * 200; x1 = -40 + 560 * k
        c.set_line_width(26); c.set_source_rgb(*hx('1A1A1A')); c.move_to(-40, y); c.line_to(x1 - 40, y); c.stroke()
        c.move_to(x1, y); c.line_to(x1 - 60, y - 40); c.line_to(x1 - 60, y + 40); c.close_path(); fill(c, hx('1A1A1A'))
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'СЕРПЕНЬ 1941', pop(t, T['aug'] + 0.2), 64, ORANGE)
    if t > T['ger']: F.label(c, W / 2, 420, 'НАСТУПАЮТЬ НІМЦІ', pop(t, T['ger'] + 0.4), 58, WHITE, RED)

def scene3(c, t):                 # order
    lt = t - SCENES[3]; c.set_source_rgb(*hx('2A2420')); c.paint()
    c.save(); c.translate(W / 2, 1000); c.rotate(-0.03); rrect(c, -380, -460, 760, 920, 8); fill(c, PAPER)
    text_c(c, 'НАКАЗ', 0, -360, 70, INKC); text_c(c, '18.08.1941', 0, -280, 44, INKC)
    text_c(c, 'ПІДІРВАТИ', 0, -150, 64, RED); text_c(c, 'ГРЕБЛЮ', 0, -70, 64, RED)
    for k in range(6): c.rectangle(-300, 40 + k * 60, 600 - (k % 3) * 120, 14); fill(c, hx('5A5A5A'), 0.5)
    c.restore()
    if lt > 1.6: F.stamp(c, W / 2, 1330, pop(t, t - lt + 1.6, 0.25), 'ЦІЛКОМ ТАЄМНО', RED, 80, -0.1)
    F.label(c, W / 2, 300, 'РАДЯНСЬКЕ КОМАНДУВАННЯ', pop(t, T['ord'] + 1.0), 52)

def scene4(c, t):                 # breach, water rushes
    lt = t - SCENES[4]; sky(c, hx('3A4050'), hx('8A8070'))
    dam(c, t, breach=eio(clamp(lt / 0.8)))
    N.splash(c, W / 2, DY - 40, clamp(lt / 2.2))
    topshade(c)
    F.label(c, W / 2, 300, 'ВИБУХ', pop(t, T['boom'] + 0.2), 72, WHITE, RED)
    if t > T['wat']: F.label(c, W / 2, 420, 'ДНІПРО РИНУВ ВНИЗ', pop(t, T['wat'] + 0.3), 56)

def scene5(c, t):                 # Khortytsia flooded
    lt = t - SCENES[5]; river_map(c, t, flood=eio(clamp(lt / 3.0)))
    topshade(c, 500, 0.4)
    F.label(c, W / 2, 300, 'ХОРТИЦЯ ПІД ВОДОЮ', pop(t, T['flood'] + 0.6), 58, WHITE, RED)

def scene6(c, t):                 # nobody warned
    lt = t - SCENES[6]; houses(c, t, eio(clamp(lt / 3.5)))
    topshade(c)
    F.label(c, W / 2, 300, 'НИЖЧЕ ЗА ТЕЧІЄЮ', pop(t, T['warn'] + 0.3), 56)
    F.label(c, W / 2, 420, 'НІХТО НЕ ПОПЕРЕДИВ', pop(t, T['warn'] + 2.0), 58, WHITE, RED)

def scene7(c, t):                 # propaganda
    lt = t - SCENES[7]; c.set_source_rgb(*hx('15110D')); c.paint()
    N.paper(c, W / 2, 1050, 1.15, t)
    if lt > 2.0: F.stamp(c, W / 2, 1250, pop(t, t - lt + 2.0, 0.25), '«ЦЕ НІМЦІ»', RED, 90, -0.08)
    F.label(c, W / 2, 300, 'ВЕРСІЯ ПРОПАГАНДИ', pop(t, T['prop'] + 0.6), 58)

def scene8(c, t):                 # unknown toll
    lt = t - SCENES[8]; c.set_source_rgb(*hx('0B0A09')); c.paint()
    N.candle(c, 380, 1300, t, 1.4); N.candle(c, 540, 1320, t + 1, 1.6); N.candle(c, 700, 1300, t + 2, 1.4)
    text_c(c, '???', W / 2, 860, 200 * min(1, pop(t, T['cnt'] + 0.4, 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 300, 'СКІЛЬКИ ЗАГИНУЛО?', pop(t, T['cnt'] + 0.2), 60)
    if t > T['hist']: F.label(c, W / 2, 420, 'ДОСІ НЕВІДОМО', pop(t, T['hist'] + 0.3), 58, WHITE, RED)

def scene9(c, t):                 # Kakhovka 2023
    lt = t - SCENES[9]; sky(c, hx('5A6070'), hx('A8A090')); dam(c, t, breach=1.0)
    topshade(c)
    F.label(c, W / 2, 300, '2023', pop(t, T['y23'] + 0.6), 72, ORANGE)
    if t > T['kah']: F.label(c, W / 2, 420, 'КАХОВСЬКА ГЕС', pop(t, T['kah'] + 0.4), 62, WHITE, RED)

def scene10(c, t):                # question + subscribe
    sky(c, hx('8AB0D0'), hx('F0E0C0')); dam(c, t, flag=True)
    c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'ДНІПРОГЕС · 1941', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧОМУ МОВЧАЛИ?', W / 2, 640, 90 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]
SCENES = [0, T['y32'], T['aug'], T['ord'], T['boom'], T['flood'], T['warn'], T['prop'], T['cnt'], T['y23'], T['ask'], DUR + 1]
HITS = [T['then'] + 1.0, T['ord'] + 1.6, T['boom'] + 0.2, T['warn'] + 2.0, T['prop'] + 2.0, T['kah'] + 0.4]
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
        NF = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'cartoon_video.mp4'], stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('dur', DUR)
