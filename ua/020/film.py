"""Reel ua/020 — An-10 "Ukraina" crash near Kharkiv, 18 May 1972; whole fleet grounded. Owner-generated AI stills + Ken Burns. No harmed people on screen.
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
T = dict(may=t_of('Вісімнадцятого'), km=t_of('До аеропорту'), news=t_of('І саме'), hall=t_of('У залі'), an10=t_of('Літак Ан'),
         nosat=t_of('Але він'), wings=t_of('У повітрі'), died=t_of('Загинули'), kom=t_of('Комісія'), crack=t_of('Тонка'), fat=t_of('Втома'),
         worse=t_of('Найстрашніше'), many=t_of('І на багатьох'), daily=t_of('Тобто'), concl=t_of('Висновок'), aug=t_of('А в серпні'),
         forever=t_of('Назавжди'), tens=t_of('Десятки'), one=t_of('І ще одна'), name=t_of('У цього'), ukr=t_of('Ан-десять називався'),
         ask=t_of('Як думаєте'), sub=t_of('Підпишись'))
WHITE = (1, 1, 1); RED = F.SOV_RED; S = F.S; ORANGE = (1, 178 / 255, 56 / 255)

_IMG = {}
def img(n):
    if n not in _IMG:
        p = Image.open(os.path.join(HERE, 'img', f'{n}.jpg')).convert('RGB').resize((W, H), Image.LANCZOS)
        a = np.dstack([np.asarray(p)[:, :, ::-1], np.full((H, W), 255, np.uint8)]).copy()
        _IMG[n] = (cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, W, H), a)
    return _IMG[n][0]

def still(c, n, lt, z0=1.04, z1=1.14, dx=0, dy=0, dur=10, dark=0.0, fx=0.5, fy=0.5):
    k = eio(lt / dur); z = z0 + (z1 - z0) * k
    c.save(); c.translate(W * fx + dx * k, H * fy + dy * k); c.scale(z, z); c.translate(-W * fx, -H * fy)
    c.set_source_surface(img(n), 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    if dark > 0: c.set_source_rgba(0, 0, 0, dark); c.paint()

def topshade(c, h=700, a=0.55):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, h); c.fill()

def scene0(c, t):                 # 18 May 1972, approach to Kharkiv
    lt = t - SCENES[0]; still(c, 1, lt, 1.05, 1.16, 0, 40, 9, fx=0.5, fy=0.55); topshade(c)
    F.label(c, W / 2, 300, '18 ТРАВНЯ 1972', pop(t, T['may'] + 0.2), 70, ORANGE)
    F.label(c, W / 2, 420, 'ХАРКІВ · 22 КМ', pop(t, T['km'] + 0.2), 58)
    F.stamp(c, W / 2, 600, pop(t, T['news'] + 1.2, 0.3), 'НЕ НАПИСАЛИ', RED, 62)

def scene1(c, t):                 # waiting hall with flowers
    lt = t - SCENES[1]; still(c, 2, lt, 1.12, 1.02, -30, 0, 12, fx=0.75, fy=0.45); topshade(c)
    F.label(c, W / 2, 300, 'ЗАЛ ЧЕКАННЯ', pop(t, T['hall'] + 0.3), 64)
    F.label(c, W / 2, 420, 'АН-10 · ЗА КІЛЬКА ХВИЛИН', pop(t, T['an10'] + 0.4), 54, ORANGE)

def scene2(c, t):                 # it never landed
    lt = t - SCENES[2]; still(c, 1, lt, 1.25, 1.45, 0, -60, 12, dark=0.25 + 0.25 * clamp((t - T['died']) / 1.5), fx=0.42, fy=0.58)
    c.set_source_rgba(0.6, 0.05, 0.02, 0.25 * clamp((t - T['wings']) / 0.6)); c.paint(); topshade(c)
    F.label(c, W / 2, 300, 'ОБИДВА КРИЛА', pop(t, T['wings'] + 0.6), 74, ORANGE)
    n = round(122 * clamp((t - T['died'] - 0.3) / 1.4))
    if t > T['died']: F.label(c, W / 2, 440, f'ЗАГИНУЛИ: {n}', pop(t, T['died'] + 0.2), 64, WHITE, RED)

def scene3(c, t):                 # fatigue crack
    lt = t - SCENES[3]; still(c, 3, lt, 1.02, 1.30, 0, 0, 14, fx=0.5, fy=0.47); topshade(c)
    F.label(c, W / 2, 300, 'ПРИЧИНА — ВСЕРЕДИНІ КРИЛА', pop(t, T['kom'] + 2.0), 54)
    F.label(c, W / 2, 420, 'ВТОМА МЕТАЛУ', pop(t, T['fat'] + 0.1), 76, ORANGE)

def scene4(c, t):                 # other An-10s checked
    lt = t - SCENES[4]; still(c, 4, lt, 1.04, 1.14, 20, 0, 12, fx=0.5, fy=0.4); topshade(c, 600, 0.4)
    F.label(c, W / 2, 1180, 'СХОЖІ ТРІЩИНИ', pop(t, T['many'] + 0.4), 70, ORANGE)
    F.label(c, W / 2, 1300, 'І ВОНИ ЛІТАЛИ ЩОДНЯ', pop(t, T['daily'] + 0.6), 54)

def scene5(c, t):                 # conclusions closed
    lt = t - SCENES[5]; still(c, 5, lt, 1.02, 1.16, 0, 30, 10, fx=0.38, fy=0.8); topshade(c)
    F.stamp(c, W / 2, 380, pop(t, T['concl'] + 1.0, 0.3), 'ЦІЛКОМ ТАЄМНО', RED, 74)

def scene6(c, t):                 # fleet grounded forever
    lt = t - SCENES[6]; still(c, 6, lt, 1.14, 1.03, 0, 0, 14, fx=0.7, fy=0.55); topshade(c)
    F.label(c, W / 2, 300, 'СЕРПЕНЬ 1972', pop(t, T['aug'] + 0.2), 66)
    F.label(c, W / 2, 420, 'ВСІ АН-10 — НАЗАВЖДИ', pop(t, T['forever'] + 0.1), 60, WHITE, RED)

def scene7(c, t):                 # the plane had a name
    lt = t - SCENES[7]; still(c, 7, lt, 1.03, 1.15, 0, -30, 12, fx=0.5, fy=0.4, dark=0.15); topshade(c)
    F.label(c, W / 2, 300, 'У ЛІТАКА БУЛО ІМ\'Я', pop(t, T['name'] + 0.3), 60)
    s = pop(t, T['ukr'] + 0.8, 0.4)
    if s > 0:
        c.save(); c.translate(W / 2, 470); S(c, s); text_c(c, '«УКРАЇНА»', 0, 0, 120, ORANGE); c.restore()

def scene8(c, t):                 # question + subscribe
    lt = t - SCENES[8]; still(c, 6, lt + 14, 1.03, 1.0, 0, 0, 30, fx=0.7, fy=0.55, dark=0.55)
    F.label(c, W / 2, 500, 'АН-10 «УКРАЇНА»', pop(t, T['ask'] + 0.1), 58, ORANGE)
    text_c(c, 'ЧОМУ МОВЧАЛИ?', W / 2, 640, 96 * min(1, pop(t, T['ask'], 0.35)) + 1, ORANGE)
    F.label(c, W / 2, 800, 'ПИШІТЬ У КОМЕНТАРЯХ', pop(t, T['ask'] + 2.5), 58)
    if t > T['sub']:
        F.label(c, W / 2, 960, 'ПІДПИШИСЬ', pop(t, T['sub'] + 0.2), 70, WHITE, RED)
        F.label(c, W / 2, 1090, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', pop(t, T['sub'] + 0.6), 52, WHITE, RED)

SC = [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
SCENES = [0, T['hall'], T['nosat'], T['kom'], T['worse'], T['concl'], T['aug'], T['one'], T['ask'], DUR + 1]
HITS = [T['news'] + 1.2, T['wings'] + 0.6, T['concl'] + 1.0, T['forever'] + 0.1]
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
