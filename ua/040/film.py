"""Reel ua/040 — 1937 Soviet census: 162M instead of expected 180M, declared defective, organizers shot, results hidden for half a century.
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
T = dict(date=t_of('Шосте'), all=t_of('Уся'), st=t_of('Сталін'), real=t_of('А цифри'), gone=t_of('Мільйонів людей'), ua=t_of('Найбільша'),
         bad=t_of('Перепис оголошують'), arr=t_of('Його'), hide=t_of('Бланки'), who=t_of('Куди'), sbs=t_of('Підпишись'))
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1); clamp = D.clamp; eo = D.eo
HT = []

def form(c, x, y, lt, rot=-0.03, filled=1.0):
    """бланк перепису 1937: графи, рядки, що заповнюються"""
    D.sheet(c, x, y, 800, 1000, rot=rot, seed=13, holes=False, col=(0.93, 0.9, 0.8))
    D.text(c, 'ВСЕСОЮЗНИЙ ПЕРЕПИС', 400, 90, 50, INK, 0.95, mono=True)
    D.text(c, 'НАСЕЛЕННЯ · 1937', 400, 150, 42, INK, 0.8, mono=True)
    c.rectangle(40, 190, 720, 6); fill(c, INK)
    labels = ['1. Прізвище', '2. Стать', '3. Вік', '4. Національність', '5. Мова', '6. Віросповідання', '7. Грамотність', '8. Заняття']
    for k, s in enumerate(labels):
        yy = 260 + k * 88
        D.text(c, s, 60, yy, 30, INK, 0.85, mono=True, align='l')
        c.set_source_rgba(*INK, 0.4); c.set_line_width(2); c.move_to(400, yy + 8); c.line_to(740, yy + 8); c.stroke()
        p = clamp(filled * 8 - k)
        if p > 0: c.rectangle(410, yy - 18, 300 * p * (0.6 + 0.4 * ((k * 7) % 3) / 2), 14); fill(c, (0.15, 0.2, 0.45), 0.7)
    c.restore()

def people(c, t, t0, gone_t=None, frac=0.0, x0=90, y0=640, cols=12, rows=11, red=False):
    """сітка безликих фігурок; після gone_t частина зникає, лишаючи пунктир"""
    rnd = random.Random(7); sz = 900 / cols
    for r_ in range(rows):
        for q in range(cols):
            i = r_ * cols + q; px = x0 + q * sz + sz / 2; py = y0 + r_ * sz * 1.15
            a = clamp((t - t0 - i * 0.006) / 0.2)
            if a <= 0: continue
            gone = gone_t is not None and rnd.random() < frac and t > gone_t + rnd.random() * 1.2
            if gone:
                c.set_source_rgba(*(RED if red else INK), 0.55); c.set_line_width(2); c.set_dash([5, 5])
                c.arc(px, py - 14, 11, 0, 6.283); c.stroke(); c.move_to(px - 16, py + 26); c.line_to(px - 16, py + 4); c.curve_to(px - 16, py - 4, px + 16, py - 4, px + 16, py + 4); c.line_to(px + 16, py + 26); c.stroke(); c.set_dash([])
                continue
            c.arc(px, py - 14, 11, 0, 6.283); fill(c, (0.88, 0.85, 0.76), a)
            c.move_to(px - 16, py + 26); c.line_to(px - 16, py + 4); c.curve_to(px - 16, py - 6, px + 16, py - 6, px + 16, py + 4); c.line_to(px + 16, py + 26); c.close_path(); fill(c, (0.88, 0.85, 0.76), a)

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    form(c, 140, 600, t, filled=clamp(t / 2.0))
    D.stamp(c, 560, 1250, 'ЦІЛКОМ ТАЄМНО', t, 0.9, 84)
    D.caption_bar(c, 'СРСР · 1937', 300, t, 0.0)
    D.counter(c, 50, 540, 500, 170, t, -0.2, d=0.6, suffix=' РОКІВ')

def s_date(c, t):
    lt = t - T['date']; D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'СІЧЕНЬ 1937', 350, 130, 56, INK, 0.9, mono=True)
    D.text(c, '6', 350, 480, 340, RED, clamp(lt / 0.3))
    c.restore()
    D.slam(c, 'ДЕНЬ ПЕРЕПИСУ', 540, 420, 96, t, T['date'] + 0.9)

def s_all(c, t):
    lt = t - T['all']
    D.board(c, lt, ['Київ', 'Харків', 'Одеса', 'Львів', 'Дніпро', 'Вінниця', 'Миколаїв'], 0.0)
    D.slam(c, 'КОЖНОГО ПЕРЕПИСАЛИ', 540, 380, 78, t, T['all'] + 0.5)

def s_st(c, t):
    lt = t - T['st']; D.desk(c, t, 540, 900)
    D.sheet(c, 160, 640, 760, 640, rot=-0.02, seed=4, holes=False)
    D.text(c, 'ОЧІКУВАННЯ КРЕМЛЯ', 380, 110, 46, INK, 0.9, mono=True)
    c.restore()
    D.counter(c, 180, 540, 1060, 230, t, T['st'] + 0.4, d=1.0, suffix='', col=INK)
    D.text(c, 'МІЛЬЙОНІВ', 540, 1200, 60, INK, clamp((lt - 0.8) / 0.3), mono=True)
    D.slam(c, 'ПЛАН', 540, 450, 120, t, T['st'] + 0.3)

def s_real(c, t):
    lt = t - T['real']; D.desk(c, t, 540, 900)
    D.sheet(c, 160, 640, 760, 640, rot=-0.02, seed=4, holes=False)
    D.text(c, 'ОЧІКУВАННЯ КРЕМЛЯ', 380, 110, 46, INK, 0.9, mono=True)
    c.restore()
    D.text(c, '180', 540, 960, 150, INK, 0.5, mono=True)
    p = clamp((lt - 0.3) / 0.3); c.set_source_rgba(*RED, 0.95); c.set_line_width(16); c.move_to(380, 920); c.line_to(380 + 320 * p, 920 - 60 * p); c.stroke()
    D.counter(c, 162, 540, 1180, 230, t, T['real'] + 0.8, d=1.0, suffix='', col=RED)
    D.slam(c, 'ФАКТ', 540, 450, 120, t, T['real'] + 0.6)

def s_gone(c, t):
    D.desk(c, t)
    people(c, t, T['gone'] - 0.3, T['gone'] + 0.4, 0.3)
    D.slam(c, 'ДЕ ВОНИ?', 540, 420, 130, t, T['gone'] + 1.2, col=AMB)

def s_ua(c, t):
    lt = t - T['ua']
    D.board(c, lt, ['Київ', 'Харків', 'Вінниця', 'Дніпро', 'Одеса', 'Миколаїв'], 0.0)
    for k, nm in enumerate(['Київ', 'Харків', 'Вінниця', 'Дніпро']):
        a = clamp((lt - 0.5 - k * 0.2) / 0.2)
        if a <= 0: continue
        x, y = D.geo(*D.CITIES[nm]); c.arc(x, y, 90 * D.back(a), 0, 6.283); fill(c, RED, 0.35)
    D.slam(c, 'НАЙБІЛЬША ДІРА', 540, 380, 90, t, T['ua'] + 0.4)

def s_bad(c, t):
    lt = t - T['bad']; D.desk(c, t, 540, 900)
    D.sheet(c, 140, 520, 800, 900, rot=0.025, seed=5, col=(0.9, 0.88, 0.8), holes=False)
    D.text(c, 'ПОСТАНОВА', 400, 120, 80, INK, 0.95)
    c.rectangle(40, 160, 720, 8); fill(c, INK)
    D.typed(c, ['перепис 1937 року', 'визнати', 'дефектним'], 70, 280, 58, lt, 0.4, cps=18, cursor=False)
    for k in range(6): c.rectangle(70, 560 + k * 50, 660 - (k % 3) * 80, 16); fill(c, INK, 0.3)
    c.restore()
    D.stamp(c, 560, 1330, 'ШКІДНИЦТВО', lt, 1.8, 84)

def s_arr(c, t):
    lt = t - T['arr']; D.desk(c, t)
    D.sheet(c, 150, 560, 780, 820, rot=-0.02, seed=9)
    D.text(c, 'СПИСОК', 390, 110, 66, INK, 0.9, mono=True)
    for k in range(6):
        D.text(c, f'{k + 1}.', 80, 230 + k * 90, 40, INK, 0.9, mono=True, align='l')
        D.redact(c, 140, 196 + k * 90, 500 - (k % 3) * 60, 48, (lt - 0.3 - k * 0.12) / 0.25, k)
    c.restore()
    D.slam(c, 'ВОРОГИ НАРОДУ', 540, 420, 90, t, T['arr'] + 0.3)
    D.stamp(c, 560, 1290, 'ЗААРЕШТОВАНІ', lt, 1.4, 80)

def s_hide(c, t):
    lt = t - T['hide']; D.desk(c, t)
    D.folder(c, 150, 700, 780, 760, t, title='ПЕРЕПИС', num='1937', open_p=clamp(1 - lt / 0.8), mark='ЦІЛКОМ ТАЄМНО')
    D.caption_bar(c, 'ПІД ЗАМОК', 420, t, T['hide'] + 0.5)

def s_who(c, t):
    lt = t - T['who']; D.desk(c, t)
    people(c, t, T['who'] - 1.0, T['who'] - 1.0, 0.3, red=True)
    D.slam(c, 'КУДИ ЗНИКЛИ?', 540, 430, 110, t, T['who'] + 0.3, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1180, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1420, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_date, s_all, s_st, s_real, s_gone, s_ua, s_bad, s_arr, s_hide, s_who]
SCENES = [0, T['date'], T['all'], T['st'], T['real'], T['gone'], T['ua'], T['bad'], T['arr'], T['hide'], T['who']]
HITS = [0.9, T['date'] + 0.9, T['st'] + 0.3, T['real'] + 0.6, T['gone'] + 1.2, T['ua'] + 0.4, T['bad'] + 1.8, T['arr'] + 1.4, T['sbs'] + 0.2]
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
