"""Reel ua/033 — Nedelin catastrophe 24.10.1960: R-16 from Dnipro (Yangel OKB) exploded at Baikonur; hidden till 1989.
Classic vector style. No harmed person shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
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
T = dict(tell=t_of('а країні'), y60=t_of('Тисяча'), okb=t_of('Дніпропетровське'), oct=t_of('Двадцять четвертого'), dl=t_of('Терміни'), hol=t_of('запустити до'),
         ppl=t_of('Тому біля'), mar=t_of('Сам маршал'), eng=t_of('І раптом'), hell=t_of('Майданчик'), yan=t_of('Конструктор'), smk=t_of('що відійшов'),
         gaz=t_of('А газети'), avia=t_of('загинув в'), tru=t_of('Правду'), cnt=t_of('Скільки людей'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255); sky = M.sky; topshade = M.topshade
INKC = hx('0E1A24'); PAPER = hx('E8DFC4'); STEEL = hx('D8DCD8'); STEEL2 = hx('9AA09A'); GROUND = hx('8A7A5A')
GY = 1450

def ground(c, col=GROUND):
    c.rectangle(0, GY, W, H - GY); fill(c, col)
    c.rectangle(250, GY - 20, 580, 40); fill(c, hx('6A6A66'))

def rocket(c, x, y, s, t, a=1.0, stage2=False):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-60, -900, 120, 520); fill(c, STEEL, a)                    # stage 2
    c.rectangle(-70, -380, 140, 380); fill(c, STEEL, a)                    # stage 1
    c.rectangle(-70, -380, 140, 14); fill(c, STEEL2, a); c.rectangle(-60, -640, 120, 10); fill(c, STEEL2, a)
    c.move_to(-60, -900); c.curve_to(-60, -1000, -10, -1060, 0, -1080); c.curve_to(10, -1060, 60, -1000, 60, -900); c.close_path(); fill(c, STEEL, a)
    c.rectangle(-70, -260, 140, 40); fill(c, RED, a)
    text_c(c, 'Р-16', 0, -520, 34, INKC)
    for sx in (-1, 1):
        c.move_to(sx * 70, -120); c.line_to(sx * 130, 0); c.line_to(sx * 70, 0); c.close_path(); fill(c, STEEL2, a)
    if stage2:
        k = 0.8 + 0.2 * math.sin(t * 30)
        F.flame(c, 0, -330, -260 * k, 200, t, 3, 1.0)
    c.restore()

def gantry(c, x, h=1100, col=hx('3A3A40')):
    c.set_line_width(10); c.set_source_rgb(*col)
    for xx in (x - 60, x + 60): c.move_to(xx, GY); c.line_to(xx, GY - h); c.stroke()
    c.set_line_width(5)
    for k in range(12):
        y1 = GY - k * h / 12; y2 = GY - (k + 1) * h / 12
        c.move_to(x - 60, y1); c.line_to(x + 60, y2); c.move_to(x - 60, y1); c.line_to(x + 60, y1); c.stroke()
    for k in range(3):
        c.rectangle(x - 60 if x > W / 2 else x, GY - 400 - k * 250, 150 if x > W / 2 else 140, 12); fill(c, col)

def pad(c, t, dusk=True, stage2=False, glow=0.0):
    if dusk: sky(c, hx('2A3450'), hx('E8A070'))
    else: sky(c, hx('7AA0C8'), hx('E8DCC0'))
    ground(c); gantry(c, 720); rocket(c, 540, GY - 20, 1.0, t, stage2=stage2)

def truck(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s)
    c.rectangle(-120, -90, 170, 80); fill(c, hx('5A6A4A')); c.arc(-30, -50, 40, math.pi / 2, 3 * math.pi / 2); fill(c, hx('6A7A5A'))
    c.rectangle(55, -100, 70, 90); fill(c, hx('4A5A3A')); c.rectangle(70, -90, 40, 30); fill(c, hx('A8C0D0'))
    for wx in (-80, 0, 90): circle(c, wx, -8, 22, hx('1A1A1A'))
    c.restore()

def worker(c, x, y, s=1.0, ph=0.0, t=0.0):
    c.save(); c.translate(x, y); S(c, s)
    circle(c, 0, -150, 18, hx('2A2A30')); c.rectangle(-16, -130, 32, 70); fill(c, hx('2A2A30'))
    c.set_line_width(10); c.set_source_rgb(*hx('2A2A30'))
    c.move_to(-8, -60); c.line_to(-14, 0); c.move_to(8, -60); c.line_to(14, 0); c.stroke()
    aa = math.sin(t * 3 + ph) * 0.5
    c.move_to(-14, -120); c.line_to(-40, -80 + 20 * aa); c.move_to(14, -120); c.line_to(40, -80 - 20 * aa); c.stroke()
    c.restore()

def calendar(c, x, y, s, mon, day, col=RED, ds=240):
    c.save(); c.translate(x, y); S(c, s)
    rrect(c, -260, -300, 520, 600, 18); fill(c, WHITE); c.rectangle(-260, -300, 520, 140); fill(c, col)
    text_c(c, mon, 0, -230, 48, WHITE); text_c(c, day, 0, 40, ds, INKC)
    for k in range(2): circle(c, -150 + k * 300, -300, 24, hx('3A3A3A'))
    c.restore()

def scene0(c, t):                 # rocket from Dnipro
    pad(c, t); topshade(c)
    F.label(c, W / 2, 300, 'ЗРОБЛЕНО В ДНІПРІ', pop(t, 0.2), 62)
    if t > T['tell']: F.label(c, W / 2, 420, 'А КРАЇНІ ЗБРЕХАЛИ', pop(t, T['tell'] + 0.3), 60, WHITE, RED)

def scene1(c, t):                 # 1960, Yangel's bureau, blueprint
    lt = t - SCENES[1]; c.set_source_rgb(*hx('1A3A6A')); c.paint()
    c.set_line_width(2); c.set_source_rgba(1, 1, 1, 0.18)
    for i in range(0, W, 60): c.move_to(i, 0); c.line_to(i, H)
    for j in range(0, H, 60): c.move_to(0, j); c.line_to(W, j)
    c.stroke()
    k = eio(clamp(lt / 2.5))
    c.save(); c.translate(540, 1500); c.set_line_width(5); c.set_source_rgba(1, 1, 1, 0.9)
    c.rectangle(-70, -380 * k, 140, 380 * k); c.stroke()
    if k > 0.5:
        kk = (k - 0.5) * 2; c.rectangle(-60, -380 - 520 * kk, 120, 520 * kk); c.stroke()
    if k > 0.95:
        c.move_to(-60, -900); c.curve_to(-60, -1000, -10, -1060, 0, -1080); c.curve_to(10, -1060, 60, -1000, 60, -900); c.stroke()
        c.set_dash([12, 10]); c.move_to(160, 0); c.line_to(160, -1080); c.stroke(); c.set_dash([])
        text_c(c, '30 м', 250, -540, 40, WHITE)
    c.restore()
    F.label(c, W / 2, 300, '1960 · ДНІПРОПЕТРОВСЬК', pop(t, T['y60'] + 0.3), 56, ORANGE)
    if t > T['okb']: F.label(c, W / 2, 420, 'КБ ЯНГЕЛЯ · Р-16', pop(t, T['okb'] + 1.2), 58, WHITE, RED)

def scene2(c, t):                 # 24 October, Baikonur
    lt = t - SCENES[2]; pad(c, t, dusk=False)
    calendar(c, 250, 1000, 0.55 * pop(t, T['oct'] + 0.3, 0.3) + 0.001, 'ЖОВТЕНЬ 1960', '24')
    topshade(c)
    F.label(c, W / 2, 300, 'БАЙКОНУР', pop(t, T['oct'] + 1.6), 64, ORANGE)
    F.label(c, W / 2, 420, 'ПЕРШИЙ ПУСК', pop(t, T['oct'] + 2.4), 58, WHITE, RED)

def scene3(c, t):                 # deadline: before the holiday
    lt = t - SCENES[3]; c.set_source_rgb(*hx('2A2420')); c.paint()
    N.clock(c, 320, 1050, 200, t)
    calendar(c, 760, 1050, 0.62, 'ЛИСТОПАД', '7')
    if t > T['hol']: F.stamp(c, W / 2, 1400, pop(t, T['hol'] + 0.4, 0.25), 'ДО СВЯТА!', RED, 90, -0.08)
    F.label(c, W / 2, 300, 'ТЕРМІНИ ГОРЯТЬ', pop(t, T['dl'] + 0.2), 62)
    if t > T['hol'] - 0.8: F.label(c, W / 2, 420, 'НАКАЗ МОСКВИ', pop(t, T['hol'] - 0.6), 58, WHITE, RED)

def scene4(c, t):                 # dozens of people near the fuelled rocket
    lt = t - SCENES[4]; pad(c, t, dusk=False)
    truck(c, 240, GY + 10, 1.0); truck(c, 870, GY + 10, 0.9)
    for i, x in enumerate([360, 420, 650, 700, 780, 470, 610]): worker(c, x, GY + 20 + (i % 3) * 14, 0.9, i, t)
    c.set_line_width(12); c.set_source_rgb(*hx('2A2A2A')); c.move_to(300, GY - 20); c.curve_to(380, GY - 60, 440, GY - 120, 490, GY - 200); c.stroke()
    topshade(c)
    F.label(c, W / 2, 300, 'РАКЕТА ЗАПРАВЛЕНА', pop(t, T['ppl'] + 0.6), 58)
    F.label(c, W / 2, 420, 'ПОРУЧ — ДЕСЯТКИ ЛЮДЕЙ', pop(t, T['ppl'] + 1.8), 54, WHITE, RED)

def chair(c, x, y, s=1.0):
    c.save(); c.translate(x, y); S(c, s); col = hx('6A4A2A')
    c.rectangle(-70, -120, 140, 18); fill(c, col); c.rectangle(-70, -300, 16, 300); fill(c, col); c.rectangle(54, -120, 16, 120); fill(c, col)
    c.rectangle(-70, -300, 16, 180); fill(c, col); c.rectangle(-70, -300, 120, 18); fill(c, col)
    c.rectangle(-60, -120, 16, 120); fill(c, col)
    # marshal's cap on the seat
    c.save(); c.translate(10, -132)
    c.scale(1, 0.45); circle(c, 0, -60, 90, hx('3A4A30')); c.restore()
    c.rectangle(-60, -150, 140, 24); fill(c, RED)
    c.move_to(-70, -126); c.curve_to(-30, -100, 50, -100, 90, -126); fill(c, hx('1A1A1A'))
    circle(c, 10, -150, 12, hx('E8C040'))
    c.restore()

def scene5(c, t):                 # the marshal's chair
    lt = t - SCENES[5]; pad(c, t, dusk=False)
    chair(c, 300, GY + 40, 1.3)
    topshade(c)
    F.label(c, W / 2, 300, 'МАРШАЛ НЄДЄЛІН', pop(t, T['mar'] + 0.4), 62, ORANGE)
    F.label(c, W / 2, 420, 'СИДИТЬ ПОРУЧ', pop(t, T['mar'] + 1.6), 58, WHITE, RED)

def scene6(c, t):                 # stage 2 ignites on the pad
    lt = t - SCENES[6]; sky(c, hx('3A3040'), hx('E8905A'))
    ground(c); gantry(c, 720)
    rocket(c, 540, GY - 20, 1.0, t, stage2=lt > T['eng'] + 0.9 - SCENES[6])
    if lt > T['eng'] + 0.9 - SCENES[6]:
        rg = cairo.RadialGradient(540, 1100, 0, 540, 1100, 900); rg.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.5); rg.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
        c.set_source(rg); c.paint()
    topshade(c)
    F.label(c, W / 2, 300, 'І РАПТОМ', pop(t, T['eng'] + 0.1), 64)
    if lt > 1.0: F.label(c, W / 2, 420, 'ЗАПУСТИВСЯ ДВИГУН', pop(t, T['eng'] + 1.0), 58, WHITE, RED)

def scene7(c, t):                 # inferno (no people)
    lt = t - SCENES[7]; sky(c, hx('2A1A14'), hx('C8602A'))
    ground(c, hx('5A4A3A'))
    F.smoke(c, 540, 1100, t, 12, 1.6, 0.6)
    for i, x in enumerate([260, 420, 540, 660, 820]):
        F.flame(c, x, GY + 10, 700 + 200 * math.sin(i * 1.3), 340, t, i, 1.0)
    F.derrick(c, 760, GY, 900, hx('1A1010'))
    topshade(c)
    F.label(c, W / 2, 300, 'ВОГНЯНЕ ПЕКЛО', pop(t, T['hell'] + 0.4), 66, WHITE, RED)
    F.label(c, W / 2, 420, 'ЗА КІЛЬКА СЕКУНД', pop(t, T['hell'] + 1.6), 56)

def scene8(c, t):                 # Yangel went to smoke
    lt = t - SCENES[8]; c.set_source_rgb(*hx('1E2226')); c.paint()
    rrect(c, 300, 700, 480, 800, 10); fill(c, hx('4A5058')); rrect(c, 330, 730, 420, 740, 8); fill(c, hx('5A6068'))
    circle(c, 700, 1100, 18, hx('C8C0A0')); text_c(c, 'БУНКЕР', 540, 800, 46, hx('C8C0A0'))
    c.save(); c.translate(780, 1380); c.rotate(-0.2); c.rectangle(0, -10, 140, 20); fill(c, WHITE); c.rectangle(110, -10, 30, 20); fill(c, hx('C8803A'))
    circle(c, 0, 0, 12, (1, 0.5, 0.2)); c.restore()
    for k in range(6):
        ph = (t * 0.3 + k / 6) % 1; circle(c, 780 + math.sin(t + k) * 40 * ph, 1360 - ph * 500, 30 + 60 * ph, hx('C8C8C8'), 0.35 * (1 - ph))
    F.label(c, W / 2, 300, 'ЯНГЕЛЬ ВИЖИВ', pop(t, T['yan'] + 0.6), 62, ORANGE)
    if t > T['smk']: F.label(c, W / 2, 420, 'ВІДІЙШОВ ПОКУРИТИ', pop(t, T['smk'] + 0.3), 58, WHITE, RED)

def scene9(c, t):                 # newspapers: air crash
    lt = t - SCENES[9]; c.set_source_rgb(*hx('15110D')); c.paint()
    N.paper(c, W / 2, 1050, 1.15, t)
    if t > T['avia']: F.stamp(c, W / 2, 1250, pop(t, T['avia'] + 0.5, 0.25), '«АВІАКАТАСТРОФА»', RED, 76, -0.08)
    F.label(c, W / 2, 300, 'ОФІЦІЙНА ВЕРСІЯ', pop(t, T['gaz'] + 0.3), 58)

def scene10(c, t):                # truth after 29 years; toll unknown
    lt = t - SCENES[10]; c.set_source_rgb(*hx('0B0A09')); c.paint()
    if t < T['cnt']:
        calendar(c, W / 2, 1050, 0.8 * pop(t, T['tru'] + 0.3, 0.3) + 0.001, '«ОГОНЬОК»', '1989', hx('3A5A8A'), 170)
        F.label(c, W / 2, 300, 'ПРАВДУ ВИЗНАЛИ', pop(t, T['tru'] + 0.2), 58)
        F.label(c, W / 2, 420, 'ЧЕРЕЗ 29 РОКІВ', pop(t, T['tru'] + 1.6), 60, WHITE, RED)
    else:
        N.candle(c, 380, 1350, t, 1.4); N.candle(c, 540, 1370, t + 1, 1.6); N.candle(c, 700, 1350, t + 2, 1.4)
        text_c(c, '???', W / 2, 900, 200 * min(1, pop(t, T['cnt'] + 0.4, 0.35)) + 1, ORANGE)
        F.label(c, W / 2, 300, 'СКІЛЬКИ ЗАГИНУЛО?', pop(t, T['cnt'] + 0.2), 60)
        F.label(c, W / 2, 420, 'ДОСІ СПЕРЕЧАЮТЬСЯ', pop(t, T['cnt'] + 2.2), 56, WHITE, RED)

def scene11(c, t):                # question + subscribe
    pad(c, t); c.set_source_rgba(0, 0, 0, 0.62); c.paint()
    F.label(c, W / 2, 500, 'БАЙКОНУР · 1960', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'СКІЛЬКИ ЩЕ', W / 2, 640, 86 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    text_c(c, 'ПРИХОВУЮТЬ?', W / 2, 740, 86 * min(1, pop(t, T['ask'] + 0.2, 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 880, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.4), 58)
    if t > T['sbs']:
        F.label(c, W / 2, 1020, 'ПІДПИШИСЬ', pop(t, T['sbs'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1150, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sbs'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = [0, T['y60'], T['oct'], T['dl'], T['ppl'], T['mar'], T['eng'], T['hell'], T['yan'], T['gaz'], T['tru'], T['ask'], DUR + 1]
HITS = [T['tell'] + 0.3, T['hol'] + 0.4, T['eng'] + 0.9, T['hell'] + 0.2, T['avia'] + 0.5, T['tru'] + 1.6]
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
