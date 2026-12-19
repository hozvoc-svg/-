"""Reel ua/041 — "black boards" 1932: Ukrainian villages blacklisted, shops closed, all food incl. seed removed.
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
T = dict(date=t_of('Шосте'), first=t_of('Перші'), shop=t_of('Крамниці'), trade=t_of('Торгівлю'), barn=t_of('З комір'), dn=t_of('Лише'),
         leave=t_of('Виїхати'), docs=t_of('Документи'), who=t_of('Що чекало'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []
CHALK = (0.92, 0.92, 0.88)
VIL = ['с. Кам\'янка', 'с. Гаврилівка', 'с. Піски', 'с. Вербки', 'с. Кринички', 'с. Лозова']

def blackboard(c, x, y, w, h, lt, names=VIL, title='ЧОРНА ДОШКА', rate=0.45):
    """шкільна дошка: крейдою пишуться назви сіл, кожну підкреслено"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h); c.rectangle(0, 0, w, h); fill(c, (0.35, 0.24, 0.15))
    c.rectangle(24, 24, w - 48, h - 48); fill(c, (0.08, 0.09, 0.08))
    rnd = random.Random(3)
    for k in range(60):
        c.arc(rnd.uniform(40, w - 40), rnd.uniform(40, h - 40), rnd.uniform(20, 90), 0, 6.283); fill(c, CHALK, 0.015)
    D.text(c, title, w / 2, 110, 64, CHALK, 0.95)
    c.set_source_rgba(*CHALK, 0.8); c.set_line_width(4); c.move_to(80, 140); c.line_to(w - 80, 140); c.stroke()
    for k, nm in enumerate(names):
        p = clamp((lt - k * rate) / 0.35)
        if p <= 0: continue
        n = max(1, int(len(nm) * p))
        D.text(c, nm[:n], 90, 230 + k * 92, 50, CHALK, 0.9, mono=True, align='l')
        if p >= 1: c.set_source_rgba(*RED, 0.8); c.set_line_width(5); c.move_to(90, 248 + k * 92); c.line_to(90 + 30 * len(nm), 244 + k * 92); c.stroke()
    c.restore()

def shopfront(c, lt, t0b=0.5):
    """фасад крамниці; двері забивають дошками навхрест"""
    D.sheet(c, 140, 560, 800, 900, rot=0.0, seed=8, holes=False, col=(0.78, 0.74, 0.64))
    c.rectangle(60, 60, 680, 120); fill(c, (0.25, 0.32, 0.28))
    D.text(c, 'КРАМНИЦЯ', 400, 140, 74, (0.95, 0.9, 0.7), 1.0)
    c.rectangle(80, 260, 260, 300); fill(c, (0.5, 0.6, 0.65)); c.rectangle(460, 260, 260, 300); fill(c, (0.5, 0.6, 0.65))
    c.rectangle(300, 560, 200, 320); fill(c, (0.35, 0.25, 0.18))
    for k, (a0, a1) in enumerate([((280, 600), (520, 820)), ((520, 600), (280, 820))]):
        p = D.back(clamp((lt - t0b - k * 0.35) / 0.25))
        if p <= 0: continue
        c.save(); mx = (a0[0] + a1[0]) / 2; my = (a0[1] + a1[1]) / 2
        c.translate(mx, my - (1 - p) * 200); c.rotate(math.atan2(a1[1] - a0[1], a1[0] - a0[0]))
        c.rectangle(-170, -22, 340, 44); fill(c, (0.6, 0.45, 0.3)); c.restore()
    c.restore()

def barn(c, t, t0):
    """мішки в коморі зникають один за одним"""
    D.sheet(c, 120, 600, 840, 760, rot=0.02, seed=6, holes=False, col=(0.86, 0.82, 0.7))
    D.text(c, 'КОМОРА · ОПИС МАЙНА', 420, 90, 44, INK, 0.9, mono=True)
    for k in range(12):
        bx = 80 + (k % 4) * 175; by = 170 + (k // 4) * 170
        gone = t > t0 + 0.3 + k * 0.14
        if gone:
            c.set_source_rgba(*RED, 0.7); c.set_line_width(3); c.set_dash([8, 6]); c.rectangle(bx, by, 140, 130); c.stroke(); c.set_dash([])
        else:
            c.move_to(bx + 20, by + 130); c.curve_to(bx - 5, by + 40, bx + 30, by + 10, bx + 70, by + 10); c.curve_to(bx + 110, by + 10, bx + 145, by + 40, bx + 120, by + 130); c.close_path(); fill(c, (0.75, 0.66, 0.48))
            D.text(c, 'ЗЕРНО' if k < 9 else 'НАСІННЯ', bx + 70, by + 90, 22, INK, 0.8, mono=True)
    c.restore()

def roadsign(c, lt):
    D.desk(c, 0)
    c.save(); c.translate(540, 1000)
    c.rectangle(-16, 0, 32, 520); fill(c, (0.4, 0.4, 0.42))
    c.rectangle(-340, -200, 680, 220); fill(c, (0.95, 0.95, 0.92)); c.set_source_rgba(*INK, 1); c.set_line_width(10); c.rectangle(-340, -200, 680, 220); c.stroke()
    D.text(c, 'ВИЇЗД ІЗ СЕЛА', 0, -60, 70, INK, 1.0)
    p = clamp((lt - 0.5) / 0.3); c.set_source_rgba(*RED, 0.95); c.set_line_width(22)
    c.move_to(-320, 0); c.line_to(-320 + 640 * p, -180 * p); c.stroke()
    c.restore()
    for k in range(9):
        a = clamp((lt - 0.8 - k * 0.05) / 0.2)
        c.rectangle(60 + k * 110, 1300, 70, 40); fill(c, RED if k % 2 else WHITE, a)
    c.rectangle(60, 1340, 960, 10); fill(c, INK, clamp((lt - 0.8) / 0.2))

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    blackboard(c, 90, 620, 900, 800, t - 0.2, rate=0.32)
    D.caption_bar(c, 'УКРАЇНА · 1932', 300, t, 0.0)
    D.counter(c, 6, 540, 520, 180, t, -0.2, d=0.5, suffix=' СІЛ')

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'ГРУДЕНЬ 1932', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '6', 350, 480, 340, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ПЕРШИЙ СПИСОК', 540, 420, 96, t, T['date'] + 0.9)

def s_first(c, t):
    lt = t - T['first']; D.desk(c, t)
    blackboard(c, 90, 620, 900, 800, lt + 3.0)
    D.slam(c, 'У ЧОРНИЙ СПИСОК', 540, 430, 90, t, T['first'] + 0.5)

def s_shop(c, t):
    lt = t - T['shop']; D.desk(c, t, 540, 900)
    shopfront(c, lt)
    D.slam(c, 'ЗАЧИНЕНО', 540, 420, 120, t, T['shop'] + 0.9)

def s_trade(c, t):
    lt = t - T['trade']; D.desk(c, t, 540, 900)
    D.sheet(c, 160, 560, 760, 860, rot=-0.025, seed=2, holes=False, col=(0.92, 0.9, 0.82))
    D.text(c, 'ЦІНИ', 380, 110, 70, INK, 0.9)
    for k, s in enumerate(['Сіль', 'Сірники', 'Гас', 'Мило', 'Цукор', 'Мануфактура']):
        D.text(c, s, 80, 230 + k * 95, 44, INK, 0.85, mono=True, align='l')
        c.set_source_rgba(*INK, 0.4); c.set_line_width(2); c.set_dash([4, 8]); c.move_to(400, 230 + k * 95); c.line_to(680, 230 + k * 95); c.stroke(); c.set_dash([])
    c.restore()
    D.stamp(c, 540, 1050, 'ЗАБОРОНЕНО', lt, 0.4, 110)

def s_barn(c, t):
    D.desk(c, t, 540, 900)
    barn(c, t, T['barn'])
    D.slam(c, 'НАВІТЬ НАСІННЯ', 540, 440, 96, t, T['barn'] + 1.6, col=AMB)

def s_dn(c, t):
    lt = t - T['dn']
    D.board(c, lt, ['Дніпро'], 0.0)
    x, y = D.geo(*D.CITIES['Дніпро']); a = clamp((lt - 0.3) / 0.3)
    c.arc(x, y, 150 * D.back(a), 0, 6.283); fill(c, RED, 0.3)
    D.counter(c, 228, 540, 520, 200, t, T['dn'] + 0.8, d=1.0, suffix='')
    D.slam(c, 'КОЛГОСПІВ', 540, 620, 80, t, T['dn'] + 1.6, bar=None)

def s_leave(c, t):
    lt = t - T['leave']
    roadsign(c, lt); D.dust(c, t)
    D.slam(c, 'НЕ ВИПУСКАЛИ', 540, 430, 100, t, T['leave'] + 0.5)

def s_docs(c, t):
    lt = t - T['docs']; D.desk(c, t)
    D.folder(c, 150, 700, 780, 760, t, title='СПРАВА', num='1932', open_p=clamp(1 - lt / 0.8), mark='ЦІЛКОМ ТАЄМНО')
    D.caption_bar(c, 'ПІД ГРИФОМ', 420, t, T['docs'] + 0.5)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    blackboard(c, 90, 620, 900, 800, lt + 3.0)
    D.slam(c, 'ЩО БУЛО ДАЛІ?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_first, s_shop, s_trade, s_barn, s_dn, s_leave, s_docs, s_who]
SCENES = [0, T['date'], T['first'], T['shop'], T['trade'], T['barn'], T['dn'], T['leave'], T['docs'], T['who']]
HITS = [T['date'] + 0.9, T['shop'] + 0.9, T['trade'] + 0.4, T['barn'] + 1.6, T['dn'] + 0.8, T['leave'] + 0.5, T['sbs'] + 0.2]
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
