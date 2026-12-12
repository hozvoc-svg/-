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

R = 1080 / 756
def still(c, n, lt, z0=1.04, z1=1.14, dx=0, dy=0, dur=10, dark=0.0, fx=0.5, fy=0.5, rot=0.0):
    k = eio(lt / dur) if dur > 0 else 0; z = z0 + (z1 - z0) * k
    c.save(); c.translate(W * fx + dx * k, H * fy + dy * k); c.rotate(rot * (k - 0.5)); c.scale(z, z); c.translate(-W * fx, -H * fy)
    c.set_source_surface(img(n), 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    return z

def shots(c, n, t, t0, spec, dark=0.0):
    """several framings of one still, cut on beats; each shot: (start, fx, fy, z0, z1, dx, dy, rot). Returns local shot time."""
    i = max(k for k in range(len(spec)) if t - t0 >= spec[k][0]); st, fx, fy, z0, z1, dx, dy, rot = spec[i]
    end = spec[i + 1][0] if i + 1 < len(spec) else st + 6; lt = t - t0 - st
    still(c, n, lt, z0, z1, dx, dy, max(0.5, end - st), 0, fx, fy, rot); c.restore()
    if dark > 0: c.set_source_rgba(0, 0, 0, dark); c.paint()
    if i > 0 and lt < 0.12: c.set_source_rgba(1, 1, 1, 0.35 * (1 - lt / 0.12)); c.paint()
    return lt

def dust(c, t, n=70, col=(1, 0.85, 0.6), a=0.5, up=-30, seed=1):
    rnd = np.random.RandomState(seed); xs = rnd.rand(n) * W; ys = rnd.rand(n) * H; sp = 0.5 + rnd.rand(n); r = 1.5 + rnd.rand(n) * 3.5; ph = rnd.rand(n) * 6.28
    for i in range(n):
        x = (xs[i] + math.sin(t * 0.7 + ph[i]) * 40 + t * 12 * sp[i]) % W; y = (ys[i] + t * up * sp[i]) % H
        circle(c, x, y, r[i], col, a * (0.4 + 0.6 * abs(math.sin(t * 1.3 + ph[i]))))

def rain(c, t, n=160, a=0.22, seed=3):
    rnd = np.random.RandomState(seed); xs = rnd.rand(n) * W; ys = rnd.rand(n) * H; sp = 0.7 + rnd.rand(n) * 0.6
    c.set_line_width(2)
    for i in range(n):
        y = (ys[i] + t * 1500 * sp[i]) % (H + 100) - 50; x = (xs[i] - y * 0.12) % W
        c.set_source_rgba(0.8, 0.85, 0.95, a); c.move_to(x, y); c.line_to(x - 7, y + 46); c.stroke()

def smoke(c, t, x, y, a=0.10, seed=5):
    rnd = np.random.RandomState(seed)
    for i in range(14):
        ph = (t * 0.18 + i / 14) % 1; yy = y - ph * 520; xx = x + math.sin(ph * 6 + i) * 60 * ph + rnd.rand() * 20
        g = cairo.RadialGradient(xx, yy, 0, xx, yy, 40 + 160 * ph); g.add_color_stop_rgba(0, 0.85, 0.85, 0.85, a * (1 - ph)); g.add_color_stop_rgba(1, 0.85, 0.85, 0.85, 0)
        c.set_source(g); c.paint()

def props(c, t, pts, z_ctx=None):
    for (px, py, r) in pts:
        for b in range(3):
            ang = t * 38 + b * 2.094
            c.save(); c.translate(px * R, py * R); c.scale(1, 0.55)
            c.set_source_rgba(0.75, 0.75, 0.78, 0.18); c.arc(0, 0, r * R, ang, ang + 0.7); c.line_to(0, 0); c.close_path(); c.fill(); c.restore()
        circle(c, px * R, py * R, r * R, (0.8, 0.8, 0.85), 0.06)

def beam(c, t, x, y, ang, a=0.18, w=0.22):
    fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 7.3)
    g = cairo.RadialGradient(x, y, 0, x, y, 700); g.add_color_stop_rgba(0, 1, 0.95, 0.8, a * fl); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.move_to(x, y); c.arc(x, y, 700, ang - w, ang + w); c.close_path(); c.set_source(g); c.fill()

def topshade(c, h=700, a=0.55):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 0, W, h); c.fill()

PROPS1 = [(165, 650, 52), (305, 680, 50), (590, 772, 46), (688, 830, 44)]
def plane_layer(c, t, z, fx, fy):
    c.save(); c.translate(W * fx, H * fy); c.scale(z, z); c.translate(-W * fx, -H * fy); props(c, t, PROPS1); c.restore()

def scene0(c, t):                 # 18 May 1972, approach to Kharkiv
    lt = t - SCENES[0]; bob = math.sin(t * 1.3) * 10
    c.save(); c.translate(0, bob); still(c, 1, lt, 1.0, 1.22, 0, 60, 13.6, 0, 0.55, 0.6, 0.03); props(c, t, PROPS1); c.restore(); c.restore()
    dust(c, t, 40, (1, 0.6, 0.3), 0.35, -18); topshade(c)
    F.label(c, W / 2, 300, '18 ТРАВНЯ 1972', pop(t, T['may'] + 0.2), 70, ORANGE)
    F.label(c, W / 2, 420, 'ХАРКІВ · 22 КМ', pop(t, T['km'] + 0.2), 58)
    F.stamp(c, W / 2, 600, pop(t, T['news'] + 1.2, 0.3), 'НЕ НАПИСАЛИ', RED, 62)

def scene1(c, t):                 # waiting hall with flowers
    t0 = SCENES[1]
    shots(c, 2, t, t0, [(0, 0.5, 0.5, 1.0, 1.1, 0, 0, 0), (2.4, 0.25, 0.68, 1.6, 1.75, 40, 0, 0), (4.7, 0.83, 0.48, 1.9, 2.3, 0, 0, 0)])
    dust(c, t, 50, (1, 0.95, 0.8), 0.4, -10, 2); topshade(c)
    F.label(c, W / 2, 300, 'ЗАЛ ЧЕКАННЯ', pop(t, T['hall'] + 0.3), 64)
    F.label(c, W / 2, 420, 'АН-10 · ЗА КІЛЬКА ХВИЛИН', pop(t, T['an10'] + 0.4), 54, ORANGE)

def scene2(c, t):                 # it never landed
    lt = t - SCENES[2]; sh = 6 * math.sin(t * 23) * clamp((t - T['wings']) / 0.5) * (1 - clamp((t - T['wings'] - 3) / 2))
    c.save(); c.translate(sh, sh * 0.6)
    still(c, 1, lt, 1.3, 1.7, -40, -120, 9, 0, 0.42, 0.56, -0.08); props(c, t, PROPS1); c.restore(); c.restore()
    c.set_source_rgba(0, 0, 0, 0.25 + 0.3 * clamp((t - T['died']) / 1.5)); c.paint()
    c.set_source_rgba(0.6, 0.05, 0.02, (0.2 + 0.1 * math.sin(t * 9)) * clamp((t - T['wings']) / 0.6)); c.paint()
    dust(c, t, 80, (1, 0.45, 0.15), 0.55, -120, 4); topshade(c)
    F.label(c, W / 2, 300, 'ОБИДВА КРИЛА', pop(t, T['wings'] + 0.6), 74, ORANGE)
    n = round(122 * clamp((t - T['died'] - 0.3) / 1.4))
    if t > T['died']: F.label(c, W / 2, 440, f'ЗАГИНУЛИ: {n}', pop(t, T['died'] + 0.2), 64, WHITE, RED)

CRACK = [(160, 552), (250, 590), (330, 640), (410, 685), (480, 735), (560, 780), (640, 840)]
def scene3(c, t):                 # fatigue crack
    t0 = SCENES[3]; spec = [(0, 0.5, 0.5, 1.0, 1.08, 0, 0, 0), (T['crack'] - t0, 0.45, 0.5, 1.5, 1.9, -60, 0, 0.02), (T['fat'] - t0, 0.5, 0.45, 1.15, 1.3, 0, 0, 0)]
    i = max(k for k in range(3) if t - t0 >= spec[k][0]); st, fx, fy, z0, z1, dx, dy, rot = spec[i]
    end = spec[i + 1][0] if i < 2 else st + 6; lt = t - t0 - st; k = eio(lt / (end - st)); z = z0 + (z1 - z0) * k
    c.save(); c.translate(W * fx + dx * k, H * fy); c.rotate(rot * (k - 0.5)); c.scale(z, z); c.translate(-W * fx, -H * fy)
    c.set_source_surface(img(3), 0, 0); c.paint()
    g = clamp((t - T['crack']) / 3.0)
    if g > 0:
        pts = [(x * R, y * R) for x, y in CRACK]; m = g * (len(pts) - 1)
        for w, a in ((22, 0.18), (9, 0.45), (3, 0.95)):
            c.set_line_width(w); c.set_source_rgba(1, 0.35 + 0.3 * (w < 5), 0.1, a * (0.8 + 0.2 * math.sin(t * 12)))
            c.move_to(*pts[0])
            for j in range(1, len(pts)):
                if j <= m: c.line_to(*pts[j])
                else:
                    f = m - (j - 1); c.line_to(pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * f, pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * f); break
            c.stroke()
    c.restore()
    if i > 0 and lt < 0.12: c.set_source_rgba(1, 1, 1, 0.35 * (1 - lt / 0.12)); c.paint()
    dust(c, t, 60, (0.8, 0.85, 1), 0.35, -8, 6); topshade(c)
    F.label(c, W / 2, 300, 'ПРИЧИНА — ВСЕРЕДИНІ КРИЛА', pop(t, T['kom'] + 2.0), 54)
    F.label(c, W / 2, 420, 'ВТОМА МЕТАЛУ', pop(t, T['fat'] + 0.1), 76, ORANGE)

def scene4(c, t):                 # other An-10s checked
    t0 = SCENES[4]
    shots(c, 4, t, t0, [(0, 0.5, 0.45, 1.0, 1.12, 30, 0, 0), (T['many'] - t0, 0.75, 0.42, 1.7, 1.9, -50, 20, 0), (T['daily'] - t0, 0.3, 0.68, 1.6, 1.35, 0, 0, 0)])
    beam(c, t, 0.6 * W, 0.42 * H, -2.6, 0.12); topshade(c, 600, 0.4); dust(c, t, 70, (1, 0.95, 0.8), 0.45, -6, 7)
    F.label(c, W / 2, 1180, 'СХОЖІ ТРІЩИНИ', pop(t, T['many'] + 0.4), 70, ORANGE)
    F.label(c, W / 2, 1300, 'І ВОНИ ЛІТАЛИ ЩОДНЯ', pop(t, T['daily'] + 0.6), 54)

def scene5(c, t):                 # conclusions closed
    t0 = SCENES[5]; fl = 0.06 * (math.sin(t * 13) * math.sin(t * 5.1) > 0.6)
    shots(c, 5, t, t0, [(0, 0.5, 0.55, 1.0, 1.12, 0, 0, 0), (1.6, 0.35, 0.82, 1.9, 2.2, 0, -30, 0.02)])
    smoke(c, t, 0.36 * W if t - t0 < 1.6 else 0.36 * W, 0.78 * H if t - t0 < 1.6 else 0.6 * H, 0.12)
    c.set_source_rgba(0, 0, 0, fl); c.paint(); topshade(c)
    F.stamp(c, W / 2, 380, pop(t, T['concl'] + 1.0, 0.3), 'ЦІЛКОМ ТАЄМНО', RED, 74)

def scene6(c, t):                 # fleet grounded forever
    t0 = SCENES[6]
    shots(c, 6, t, t0, [(0, 0.85, 0.55, 1.5, 1.2, 0, 0, 0), (T['forever'] - t0, 0.5, 0.5, 1.0, 1.08, 0, 0, 0), (T['tens'] - t0 + 1.2, 0.15, 0.48, 1.4, 1.9, 120, 0, 0)])
    rain(c, t, 120, 0.15); topshade(c)
    F.label(c, W / 2, 300, 'СЕРПЕНЬ 1972', pop(t, T['aug'] + 0.2), 66)
    F.label(c, W / 2, 420, 'ВСІ АН-10 — НАЗАВЖДИ', pop(t, T['forever'] + 0.1), 60, WHITE, RED)

def scene7(c, t):                 # the plane had a name
    t0 = SCENES[7]
    shots(c, 7, t, t0, [(0, 0.5, 0.45, 1.25, 1.0, 0, 0, 0), (T['ukr'] - t0, 0.45, 0.32, 1.6, 1.9, 0, 0, 0)], dark=0.15)
    rain(c, t, 140, 0.2, 9); topshade(c)
    F.label(c, W / 2, 300, 'У ЛІТАКА БУЛО ІМ\'Я', pop(t, T['name'] + 0.3), 60)
    s = pop(t, T['ukr'] + 0.8, 0.4)
    if s > 0:
        c.save(); c.translate(W / 2, 470); S(c, s); text_c(c, '«УКРАЇНА»', 0, 0, 120, ORANGE); c.restore()

def scene8(c, t):                 # question + subscribe
    t0 = SCENES[8]; shots(c, 6, t, t0, [(0, 0.5, 0.5, 1.0, 1.12, 0, 0, 0)], dark=0.55); rain(c, t, 100, 0.12, 11)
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
    z = 1.0 + 0.02 * eio(lt / 5); shake = 0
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
