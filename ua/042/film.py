"""Reel ua/042 — Sasyk 1978: lagoon cut off from the sea by a 14 km dam, filled with Danube water for irrigation; ~30 000 ha salinized.
Dossier style. No harmed people shown. Usage: python3 film.py | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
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
T = dict(date=t_of('Двадцять'), occ=t_of('Німці'), boom=t_of('І раптом'), fire=t_of('Пожежа'), prop=t_of('Радянська'), arch=t_of('Але архівні'),
         mine=t_of('Ще влітку'), who=t_of('Хто віддав'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

def street(c, x, y, w, h, t, booms=(), fire=0.0, label='КИЇВ · ХРЕЩАТИК · 1941'):
    """полароїд: ряд будинків Хрещатика; booms — часи вибухів для кожного будинку; fire — вогонь і дим"""
    c.save(); c.translate(x, y)
T = dict(date=t_of('Одещина'), dam=t_of('Морський'), canal=t_of('Каналом'), plan=t_of('План'), salt=t_of('Але дно'), well=t_of('Вода в'),
         house=t_of('Будинки'), mud=t_of('Лікувальні'), fld=t_of('Поля'), who=t_of('Хто підписав'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
SEA = (0.33, 0.47, 0.55); LAG = (0.42, 0.56, 0.6); FLD = (0.55, 0.5, 0.32)

def aerial(c, x, y, w, h, t, dam=0.0, canal=0.0, white=0.0, label='ОДЕЩИНА · 1978'):
    """полароїд: схема лиману зверху — поля, лиман, море, дамба, канал"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 110); c.rectangle(0, 0, w, h + 110); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    c.rectangle(0, 0, w, h); fill(c, FLD)
    rnd = random.Random(5)
    for k in range(40):
        fx = rnd.uniform(30, w - 200); fy = rnd.uniform(30, h * 0.6); fw = rnd.uniform(90, 200); fh = rnd.uniform(60, 120)
        c.rectangle(fx, fy, fw, fh); fill(c, (0.45 + rnd.random() * 0.15, 0.48 + rnd.random() * 0.1, 0.26))
        wa = clamp(white * 1.6 - rnd.random() * 0.6)
        if wa > 0: c.rectangle(fx, fy, fw, fh); fill(c, (0.93, 0.92, 0.88), wa * 0.85)
    c.move_to(0, h * 0.78); c.curve_to(w * 0.3, h * 0.74, w * 0.6, h * 0.82, w, h * 0.76); c.line_to(w, h); c.line_to(0, h); c.close_path(); fill(c, SEA)
    c.move_to(w * 0.25, h * 0.75); c.curve_to(w * 0.2, h * 0.5, w * 0.35, h * 0.3, w * 0.5, h * 0.35); c.curve_to(w * 0.68, h * 0.4, w * 0.75, h * 0.6, w * 0.72, h * 0.77); c.close_path(); fill(c, LAG)
    if dam > 0:
        c.set_source_rgb(0.85, 0.82, 0.7); c.set_line_width(18); c.move_to(w * 0.22, h * 0.76); c.line_to(w * 0.22 + (w * 0.53) * dam, h * 0.76 + 0.01 * h * dam); c.stroke()
    if canal > 0:
        c.set_source_rgb(0.3, 0.45, 0.62); c.set_line_width(14); c.move_to(30, h * 0.92); c.line_to(30 + (w * 0.2) * canal, h * 0.92 - (h * 0.3) * canal); c.stroke()
        D.text(c, 'ДУНАЙ', 120, h * 0.97, 30, WHITE, 0.9, mono=True)
    D.text(c, 'САСИК', w * 0.48, h * 0.57, 44, WHITE, 0.9, mono=True)
    D.text(c, 'ЧОРНЕ МОРЕ', w * 0.6, h * 0.92, 32, WHITE, 0.8, mono=True)
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    c.restore()

def section(c, t, t0):
    """розріз лиману: вода зверху, шар солі на дні піднімається частками"""
    D.sheet(c, 120, 640, 840, 720, rot=-0.015, seed=12, holes=False, col=(0.88, 0.86, 0.78))
    D.text(c, 'РОЗРІЗ ЛИМАНУ', 420, 80, 46, INK, 0.9, mono=True)
    c.rectangle(60, 140, 720, 360); fill(c, LAG)
    c.rectangle(60, 500, 720, 120); fill(c, (0.4, 0.34, 0.26))
    c.rectangle(60, 470, 720, 30); fill(c, (0.95, 0.95, 0.92))
    D.text(c, 'СІЛЬ', 420, 560, 40, WHITE, 0.9, mono=True)
    rnd = random.Random(2)
    for k in range(70):
        st = rnd.random() * 2.0; px = rnd.uniform(70, 770)
        p = clamp((t - t0 - 0.6 - st) / 1.6)
        if p <= 0: continue
        c.arc(px + math.sin(t * 3 + k) * 6, 470 - p * 320, 5, 0, 6.283); fill(c, WHITE, 0.85)
    c.restore()

def house(c, lt):
    D.sheet(c, 140, 600, 800, 800, rot=0.02, seed=3, holes=False, col=(0.86, 0.84, 0.76))
    c.rectangle(200, 280, 400, 300); fill(c, (0.78, 0.74, 0.64)); c.move_to(170, 290); c.line_to(400, 120); c.line_to(630, 290); c.close_path(); fill(c, (0.5, 0.35, 0.25))
    c.rectangle(260, 340, 100, 90); fill(c, (0.45, 0.55, 0.6)); c.rectangle(440, 340, 100, 90); fill(c, (0.45, 0.55, 0.6))
    lv = 120 * eo(clamp((lt - 0.2) / 1.2)); c.rectangle(40, 640 - lv, 720, lv + 10); fill(c, LAG, 0.85)
    for k in range(6):
        c.set_source_rgba(*WHITE, 0.6); c.set_line_width(3); c.move_to(60 + k * 120, 640 - lv + 12); c.curve_to(90 + k * 120, 630 - lv, 120 + k * 120, 650 - lv, 150 + k * 120, 640 - lv + 12); c.stroke()
    c.restore()

def well(c, lt):
    D.sheet(c, 190, 620, 700, 760, rot=-0.02, seed=7, holes=False, col=(0.88, 0.86, 0.78))
    c.rectangle(200, 380, 300, 220); fill(c, (0.55, 0.5, 0.44))
    for k in range(4): c.rectangle(200, 400 + k * 50, 300, 6); fill(c, INK, 0.3)
    c.rectangle(210, 140, 20, 260); fill(c, (0.4, 0.3, 0.22)); c.rectangle(470, 140, 20, 260); fill(c, (0.4, 0.3, 0.22)); c.rectangle(190, 130, 320, 20); fill(c, (0.4, 0.3, 0.22))
    by = 170 + 120 * abs(math.sin(lt * 1.5)); c.set_source_rgba(*INK, 0.7); c.set_line_width(3); c.move_to(350, 150); c.line_to(350, by); c.stroke()
    c.rectangle(320, by, 60, 50); fill(c, (0.45, 0.45, 0.48))
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    aerial(c, 100, 640, 880, 760, t, dam=1.0, canal=1.0, white=clamp(t / 3.5))
    D.caption_bar(c, 'ОДЕЩИНА · ЛИМАН САСИК', 300, t, 0.0)
    D.counter(c, 30000, 540, 520, 170, t, -0.2, d=0.8, suffix=' ГА')

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ОДЕЩИНА', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '1978', 350, 470, 230, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, '«ПРОЕКТ СТОЛІТТЯ»', 540, 420, 86, t, T['date'] + 0.8)

def s_dam(c, t):
    lt = t - T['dam']; D.desk(c, t, 540, 900)
    aerial(c, 100, 640, 880, 760, t, dam=eo(clamp((lt - 0.4) / 2.0)))
    D.counter(c, 14, 540, 470, 170, t, T['dam'] + 1.6, d=0.8, suffix=' КМ')
    D.slam(c, 'ДАМБА', 540, 580, 70, t, T['dam'] + 2.2, bar=None)

def s_canal(c, t):
    lt = t - T['canal']; D.desk(c, t, 540, 900)
    aerial(c, 100, 640, 880, 760, t, dam=1.0, canal=eo(clamp((lt - 0.2) / 1.2)))
    D.slam(c, 'ВОДА З ДУНАЮ', 540, 440, 96, t, T['canal'] + 0.6)

def s_plan(c, t):
    lt = t - T['plan']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 520, 800, 900, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ПРОЕКТ', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['прісне озеро', 'зрошення полів', 'врожай x2'], 70, 280, 58, lt, 0.3, cps=18, cursor=False)
    c.restore()
    D.stamp(c, 560, 1300, 'ЗАТВЕРДЖЕНО', lt, 1.6, 84)

def s_salt(c, t):
    D.desk(c, t, 540, 900)
    section(c, t, T['salt'])
    D.slam(c, 'СТОЛІТТЯ СОЛІ', 540, 440, 96, t, T['salt'] + 0.7, col=AMB)

def s_well(c, t):
    lt = t - T['well']; D.desk(c, t)
    well(c, lt)
    D.stamp(c, 540, 1300, 'СОЛОНА', lt, 0.6, 110)

def s_house(c, t):
    lt = t - T['house']; D.desk(c, t)
    house(c, lt)
    D.slam(c, 'ПІДТОПЛЕННЯ', 540, 440, 100, t, T['house'] + 0.3)

def s_mud(c, t):
    lt = t - T['mud']; D.desk(c, t)
    D.sheet(c, 160, 600, 760, 760, rot=-0.02, seed=9, holes=False)
    D.text(c, 'ГРЯЗЕЛІКАРНЯ', 380, 120, 60, INK, 0.9, mono=True)
    for k in range(6): c.rectangle(80, 220 + k * 60, 600 - (k % 2) * 120, 16); fill(c, INK, 0.3)
    c.restore()
    D.stamp(c, 540, 1100, 'ВТРАЧЕНО', lt, 0.5, 110)

def s_fld(c, t):
    lt = t - T['fld']; D.desk(c, t, 540, 900)
    aerial(c, 100, 640, 880, 760, t, dam=1.0, canal=1.0, white=clamp(lt / 1.8))
    D.slam(c, 'БІЛІ ВІД СОЛІ', 540, 440, 100, t, T['fld'] + 0.6)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    D.sheet(c, 150, 600, 780, 720, rot=-0.02, seed=9)
    D.text(c, 'ПРОЕКТ «САСИК»', 390, 120, 60, INK, 0.9, mono=True)
    for k in range(5): c.rectangle(80, 220 + k * 60, 600 - (k % 2) * 120, 16); fill(c, INK, 0.3)
    D.text(c, 'Підпис:', 80, 600, 44, INK, 0.9, mono=True, align='l')
    D.redact(c, 290, 560, 380, 60, (lt - 0.5) / 0.4, 7)
    c.restore()
    D.slam(c, 'ХТО ПІДПИСАВ?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_dam, s_canal, s_plan, s_salt, s_well, s_house, s_mud, s_fld, s_who]
SCENES = [0, T['date'], T['dam'], T['canal'], T['plan'], T['salt'], T['well'], T['house'], T['mud'], T['fld'], T['who']]
HITS = [T['date'] + 0.8, T['dam'] + 1.6, T['canal'] + 0.6, T['plan'] + 1.6, T['well'] + 0.6, T['mud'] + 0.5, T['fld'] + 0.6, T['sbs'] + 0.2]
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
