"""Reel ua/066 — Poltava Dormition Cathedral destroyed 1934, bell tower survived. Dossier style.
No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from engine import *
import engine
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
F = _load('film001', os.path.join(HERE, '..', '001', 'film.py'))
D = _load('dossier', os.path.join(HERE, '..', '..', 'autopilot', 'dossier.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(date=t_of('Полтава'), age=t_of('Успенський'), wave=t_of('Але на'), gone=t_of('Собор зникає'), work=t_of('А дзвіницю'), alone=t_of('Шістдесят'), reb=t_of('Лише на'), q=t_of('Чому'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SKY = (0.66, 0.74, 0.8); GOLDD = (0.95, 0.75, 0.25); WALL = (0.95, 0.94, 0.9); BLUE = (0.55, 0.75, 0.88)

def fill(c, col, a=1.0):
    c.set_source_rgba(*col, a); c.fill()

def polaroid(c, x, y, w, h, label, draw):
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(-20, -20, w + 40, h + 140); fill(c, (0.93, 0.91, 0.85))
    c.rectangle(0, 0, w, h); fill(c, SKY)
    c.save(); c.rectangle(0, 0, w, h); c.clip(); draw(w, h); c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()



def church(c, cx, base, s=1.0, a=1.0, boom=-1.0, wall=WALL, domes=7):
    c.save(); c.translate(cx, base); c.scale(s, s)
    k = clamp(boom) if boom >= 0 else 0.0
    sink = 300 * eo(k)
    c.save(); c.rectangle(-400, -800, 800, 800); c.clip(); c.translate(0, sink)
    c.rectangle(-300, -300, 600, 300); fill(c, wall, a)
    c.rectangle(-300, -300, 600, 16); fill(c, WHITE, a)
    for i in range(5):
        c.move_to(-240 + i * 120, -60); c.line_to(-240 + i * 120, -170); c.arc(-210 + i * 120, -170, 30, math.pi, 0); c.line_to(-180 + i * 120, -60); c.close_path(); fill(c, (0.15, 0.2, 0.25), a)
    for i, (dx, dy, r) in enumerate([(0, -300, 1.3), (-170, -300, 0.8), (170, -300, 0.8), (-90, -300, 0.7), (90, -300, 0.7), (-250, -300, 0.6), (250, -300, 0.6)][:domes]):
        h = 160 * r
        c.rectangle(dx - 40 * r, dy - h, 80 * r, h); fill(c, wall, a)
        c.move_to(dx - 55 * r, dy - h); c.curve_to(dx - 60 * r, dy - h - 90 * r, dx, dy - h - 110 * r, dx, dy - h - 150 * r)
        c.curve_to(dx, dy - h - 110 * r, dx + 60 * r, dy - h - 90 * r, dx + 55 * r, dy - h); c.close_path(); fill(c, GOLDD, a)
        c.set_source_rgba(*GOLDD, a); c.set_line_width(5); c.move_to(dx, dy - h - 150 * r); c.line_to(dx, dy - h - 200 * r)
        c.move_to(dx - 18, dy - h - 180 * r); c.line_to(dx + 18, dy - h - 180 * r); c.stroke()
    c.restore()
    if boom >= 0 and k < 1.0:
        for j in range(26):
            ang = j * 2.4; rr = 60 + 520 * eo(boom * 1.4) * (0.5 + (j % 5) / 8)
            c.arc(math.cos(ang) * rr * 0.6, -200 - abs(math.sin(ang)) * rr * 0.7, 40 + j % 4 * 20, 0, 6.283)
            fill(c, (0.7, 0.66, 0.6), 0.55 * (1 - k * 0.5))
    if boom >= 0:
        for j in range(4):
            c.arc(-200 + j * 130, -40 - 40 * (j % 2), 120, 0, 6.283); fill(c, (0.5, 0.47, 0.42), 0.6 * k)
    c.restore()


def tower(c, x, base, s=1.0, a=1.0, sign=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    for k, (w, h) in enumerate([(160, 220), (130, 180), (100, 150)]):
        y0 = -sum(hh for _, hh in [(160, 220), (130, 180), (100, 150)][:k + 1])
        c.rectangle(-w / 2, y0, w, h); fill(c, WALL, a)
        c.move_to(-w / 2 + 25, y0 + h - 30); c.line_to(-w / 2 + 25, y0 + 50); c.arc(0, y0 + 50, w / 2 - 25, math.pi, 0); c.line_to(w / 2 - 25, y0 + h - 30); c.close_path(); fill(c, (0.15, 0.2, 0.25), a)
    top = -550
    c.move_to(-50, top); c.curve_to(-55, top - 80, 0, top - 100, 0, top - 150); c.curve_to(0, top - 100, 55, top - 80, 50, top); c.close_path(); fill(c, GOLDD, a)
    c.set_source_rgba(*GOLDD, a); c.set_line_width(6); c.move_to(0, top - 150); c.line_to(0, top - 220); c.move_to(-20, top - 190); c.line_to(20, top - 190); c.stroke()
    if sign > 0:
        c.rectangle(-110, -120, 220, 50); fill(c, RED, sign)
        D.text(c, 'МАЙСТЕРНІ', 0, -95, 30, WHITE, sign, mono=True)
    c.restore()

def scene(c, w, h, t, boom=-1.0, show_church=True, rise=1.0, sign=0.0):
    k = h / 760
    c.rectangle(0, h * 0.8, w, h); fill(c, (0.45, 0.42, 0.35))
    if show_church:
        c.save(); c.rectangle(0, h * 0.82 - h * 0.9 * rise, w, h); c.clip()
        church(c, w * 0.38, h * 0.82, 0.75 * k, boom=boom, wall=WALL); c.restore()
    tower(c, w * 0.83, h * 0.82, 0.95 * k, sign=sign)

def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    polaroid(c, 100, 700, 880, 760, 'ПОЛТАВА · 1934', lambda w, h: scene(c, w, h, t, boom=clamp((t - 0.6) / 2.0)))
    D.counter(c, 44, 540, 470, 150, t, -0.2, d=1.0, suffix=' МЕТРИ')
    D.slam(c, 'ДЗВІНИЦЯ ВИСТОЯЛА', 540, 570, 64, t, 2.2, bar=None, col=AMB)

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 620, 700, 680, rot=0.03, seed=11, holes=False)
    D.text(c, 'ПОЛТАВА', 350, 140, 66, INK, 0.9, mono=True)
    D.text(c, '1934', 350, 420, 220, RED, clamp(lt / 0.3), mono=True)
    c.restore()

def s_age(c, t):
    lt = t - T['age']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'УСПЕНСЬКИЙ СОБОР', lambda w, h: scene(c, w, h, t))
    D.counter(c, 200, 540, 470, 130, t, T['age'] + 0.2, d=1.0, suffix=' РОКІВ')

def s_wave(c, t):
    lt = t - T['wave']; D.desk(c, t, 540, 900)
    for i in range(6):
        x = 230 + (i % 3) * 310; y = 900 + (i // 3) * 450
        church(c, x, y, 0.3, wall=WALL if i % 2 else BLUE, domes=5)
        al = clamp((lt - 1.0 - i * 0.35) / 0.2)
        c.set_source_rgba(*RED, al); c.set_line_width(12)
        c.move_to(x - 110, y - 220); c.line_to(x + 110, y); c.move_to(x + 110, y - 220); c.line_to(x - 110, y); c.stroke()
    D.slam(c, 'ОДНА ЗА ОДНОЮ', 540, 470, 90, t, T['wave'] + 0.6)

def s_gone(c, t):
    lt = t - T['gone']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, '1934', lambda w, h: scene(c, w, h, t, boom=clamp(lt / 1.2)))
    D.slam(c, 'СОБОР ЗНИКАЄ', 540, 470, 90, t, T['gone'] + 0.4, col=RED)

def s_work(c, t):
    lt = t - T['work']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ДЗВІНИЦЯ · 1930-ті', lambda w, h: scene(c, w, h, t, show_church=False, sign=clamp((lt - 1.2) / 0.3)))
    D.slam(c, 'ЧОМУСЬ ЛИШАЮТЬ', 540, 470, 84, t, T['work'] + 0.4, col=AMB)

def s_alone(c, t):
    lt = t - T['alone']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'БЕЗ ХРАМУ', lambda w, h: scene(c, w, h, t, show_church=False))
    D.counter(c, 65, 540, 470, 150, t, T['alone'] + 0.2, d=1.2, suffix=' РОКІВ')

def s_reb(c, t):
    lt = t - T['reb']; D.desk(c, t, 540, 900)
    polaroid(c, 100, 640, 880, 760, 'ВІДБУДОВА · 2000-ні', lambda w, h: scene(c, w, h, t, rise=eo(clamp((lt - 0.4) / 2.5))))
    D.slam(c, 'ВІДБУДОВАНО', 540, 470, 100, t, T['reb'] + 0.4, col=AMB)

def s_q(c, t):
    lt = t - T['q']; D.desk(c, t)
    polaroid(c, 190, 1000, 700, 420, 'ПОЛТАВА', lambda w, h: scene(c, w, h, t))
    D.slam(c, 'ЧОМУ ПОЩАДИЛИ ДЗВІНИЦЮ?', 540, 440, 56, t, T['q'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 760, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 900, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_age, s_wave, s_gone, s_work, s_alone, s_reb, s_q]
SCENES = [0, T['date'], T['age'], T['wave'], T['gone'], T['work'], T['alone'], T['reb'], T['q']]
HITS = [2.2, T['wave'] + 0.6, T['gone'] + 0.4, T['work'] + 0.4, T['alone'] + 0.2, T['reb'] + 0.4, T['sbs'] + 0.2]
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.06, dur=6)
    SC[idx](c, t); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    a = D.post(a, t, hits=HITS, cut=idx > 0, lt=lt)
    pil = Image.fromarray(a.astype(np.uint8)); engine.captions(pil, t)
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
