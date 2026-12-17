"""Reel ua/037 — Pripyat: 36 hours of silence (26–27.04.1986). FIRST video in the new code-drawn «dossier» style.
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
D = _load('dossier', os.path.join(HERE, '..', '..', 'autopilot', 'dossier.py'))
os.chdir(HERE)
t_of, DUR = load_timing('align.json')
T = dict(cnt=t_of('Стільки'), live=t_of('жило'), apr=t_of('Двадцять шосте'), kids=t_of('Діти'), top=t_of('А нагорі'), radio=t_of('Лише'), docs=t_of('візьміть'),
         bus=t_of('Тисяча'), ppl=t_of('Майже'), emp=t_of('За три'), now=t_of('Ці три'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
D.CITIES["Прип'ять"] = (30.05, 51.40)
INK = D.INK; RED = D.RED; AMB = D.AMBER; PAPER = D.PAPER; WHITE = (1, 1, 1)
clamp = D.clamp; eo = D.eo

# ---------- drawn "photo" of Pripyat (halftoned later) ----------
def town(c, x, y, w, h, t, lit=1.0, wheel_rot=True, people=0.0):
    """полароїд: блоки-девʼятиповерхівки, оглядове колесо, вікна; lit 1..0 — вікна гаснуть"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 120)
    c.rectangle(0, 0, w, h + 120); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    g = cairo.LinearGradient(0, 30, 0, h); g.add_color_stop_rgb(0, 0.78, 0.84, 0.9); g.add_color_stop_rgb(1, 0.95, 0.92, 0.85)
    c.set_source(g); c.paint()
    cx, cy, R = w * 0.72, h * 0.46, h * 0.26                      # оглядове колесо
    c.set_line_width(6); c.set_source_rgb(0.25, 0.25, 0.28); c.arc(cx, cy, R, 0, 6.283); c.stroke()
    rot = t * 0.15 if wheel_rot else 0
    for k in range(16):
        a = rot + k * 6.283 / 16; c.move_to(cx, cy); c.line_to(cx + R * math.cos(a), cy + R * math.sin(a)); c.stroke()
        c.rectangle(cx + R * math.cos(a) - 12, cy + R * math.sin(a), 24, 22); fill(c, (0.9, 0.75, 0.2))
    c.move_to(cx - 60, h); c.line_to(cx, cy); c.line_to(cx + 60, h); c.set_line_width(8); c.stroke()
    rnd = random.Random(37)
    for bx, bw, bh in ((40, 170, h * 0.62), (230, 140, h * 0.48), (w * 0.86, 160, h * 0.55)):   # будинки
        c.rectangle(bx, h - bh, bw, bh); fill(c, (0.45, 0.43, 0.42))
        for r_ in range(int(bh / 46)):
            for k in range(int(bw / 38)):
                on = rnd.random() < lit * 0.9
                c.rectangle(bx + 12 + k * 38, h - bh + 16 + r_ * 46, 22, 26); fill(c, (1, 0.85, 0.4) if on else (0.25, 0.27, 0.32))
    c.rectangle(0, h - 40, w, 40); fill(c, (0.55, 0.6, 0.45))
    for k in range(int(people * 9)):                              # постаті-силуети (живі люди, просто гуляють)
        px = 60 + k * (w - 120) / 9 + math.sin(t * 1.5 + k) * 10
        c.arc(px, h - 92, 11, 0, 6.283); fill(c, (0.2, 0.2, 0.22)); c.rectangle(px - 9, h - 80, 18, 42); fill(c, (0.2, 0.2, 0.22))
    c.restore()
    D.text(c, "ПРИПʼЯТЬ · 1986", w / 2, h + 70, 40, INK, 0.85, mono=True)
    x0, y0 = c.user_to_device(30, 30); x1, y1 = c.user_to_device(w - 30, h)
    c.restore()
    return (max(0, x0), max(0, y0), min(W, x1), min(H, y1))

HT = []   # halftone regions for the current frame

def radio(c, x, y, t, on):
    c.save(); c.translate(x, y)
    D.shadow(c, -230, -150, 460, 300)
    c.rectangle(-230, -150, 460, 300); fill(c, hx('5A3A22'))
    c.rectangle(-210, -130, 250, 260); fill(c, hx('2A1C12'))
    for k in range(9):
        c.rectangle(-200, -118 + k * 28, 230, 10); fill(c, hx('6B4A2E'))
    c.rectangle(60, -120, 150, 70); fill(c, (1, 0.8, 0.45) if on else hx('8A7A5A'), 0.9)
    c.rectangle(80 + 100 * ((t * 0.1) % 1), -118, 4, 66); fill(c, RED)
    for k in range(2): c.arc(100 + k * 70, 40, 30, 0, 6.283); fill(c, hx('1A120C'))
    if on:
        for k in range(3):
            r = 60 + ((t * 120 + k * 60) % 180)
            c.set_line_width(6); c.set_source_rgba(*AMB, max(0, 1 - r / 240)); c.arc(-85, 0, r + 150, -0.6, 0.6); c.stroke()
            c.arc(-85, 0, r + 150, math.pi - 0.6, math.pi + 0.6); c.stroke()
    c.restore()

def bus(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-110, -50, 220, 90); fill(c, hx('E8C040'))
    c.rectangle(-110, 10, 220, 14); fill(c, hx('C03020'))
    for k in range(5): c.rectangle(-98 + k * 42, -38, 32, 34); fill(c, hx('2A3440'))
    for wx in (-65, 65): c.arc(wx, 42, 18, 0, 6.283); fill(c, (0.08, 0.08, 0.08))
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    D.folder(c, 150, 760, 780, 760, t, num='1986-04', rot=-0.03, open_p=clamp((t - T['cnt'] - 0.2) / 0.6))
    D.caption_bar(c, 'ПРИПʼЯТЬ · 26.04.1986 · 01:23', 300, t, 0.0)
    D.counter(c, 36, 540, 560, 200, t, -0.3, d=0.8, suffix=' ГОД')
    D.slam(c, 'МІСТО НЕ ЗНАЛО', 540, 690, 76, t, T['cnt'], bar=RED)

def s_map(c, t):
    lt = t - T['live']
    D.board(c, lt, ["Прип'ять", 'Київ'], 0.0, string_p=clamp((lt - 0.8) / 0.8))
    X, Y = D.geo(30.10, 51.39); pulse = 1 + 0.12 * math.sin(t * 8)
    F.trefoil(c, X + 70, Y - 120, 46 * pulse * clamp(lt / 0.4), 1.0, col=AMB)
    D.slam(c, 'ЗА 3 КМ ВІД РЕАКТОРА', 540, 380, 70, t, T['live'] + 0.6)

def s_day(c, t):
    lt = t - T['apr']
    D.desk(c, t, 540, 900)
    HT.append(town(c, 110, 520, 860, 760, t, lit=1.0, people=clamp((t - T['kids']) / 1.0)))
    D.caption_bar(c, 'СУБОТА · 26 КВІТНЯ', 330, t, T['apr'])
    D.slam(c, 'ЗВИЧАЙНИЙ ДЕНЬ', 540, 450, 80, t, T['kids'] + 0.4, bar=None, col=AMB)

def s_top(c, t):
    lt = t - T['top']
    D.desk(c, t, 540, 900)
    D.sheet(c, 120, 360, 840, 1080, rot=-0.025, seed=7)
    D.text(c, 'ЦІЛКОМ ТАЄМНО', 600, 100, 40, RED, 0.9, mono=True)
    D.typed(c, ['ПРОТОКОЛ', '', 'Населення не', 'інформувати.', 'Паніки не', 'допускати.', '', 'Про евакуацію —', 'окреме рішення.'], 80, 210, 50, lt, 0.0, cps=34)
    D.redact(c, 80, 830, 640, 56, (lt - 2.2) / 0.4, 3)
    c.restore()
    D.stamp(c, 560, 1350, 'НЕ РОЗГОЛОШУВАТИ', lt, 1.4, 66)

def s_radio(c, t):
    lt = t - T['radio']
    D.desk(c, t, 540, 820)
    D.caption_bar(c, '27.04.1986 · 13:10', 330, t, T['radio'])
    radio(c, 540, 700, t, t > T['radio'] + 0.5)
    D.sheet(c, 90, 960, 900, 430, rot=0.02, seed=5, holes=False)
    D.typed(c, ['«Візьміть документи', ' і речі на 3 дні»'], 60, 150, 60, t, T['docs'], cps=22)
    c.restore()

def s_bus(c, t):
    lt = t - T['bus']
    D.desk(c, t, 540, 1000, warm=0.6)
    for r_ in range(6):
        for k in range(4):
            x = ((k * 300 + lt * 260 + r_ * 90) % 1400) - 160
            if clamp((lt - r_ * 0.12) / 0.3) > 0: bus(c, x, 820 + r_ * 125, 0.9)
    D.counter(c, 1200, 540, 470, 180, t, T['bus'], d=1.0)
    D.slam(c, 'АВТОБУСІВ', 540, 600, 80, t, T['bus'] + 0.5, bar=None, col=WHITE)
    if t > T['ppl']:
        c.rectangle(0, 1340, W, 230); fill(c, (0, 0, 0), 0.7)
        D.counter(c, 50000, 540, 1470, 120, t, T['ppl'], d=1.2, suffix=' ЛЮДЕЙ', col=AMB)

def s_empty(c, t):
    lt = t - T['emp']
    D.desk(c, t, 540, 900, warm=0.7)
    HT.append(town(c, 110, 520, 860, 760, t, lit=1 - clamp(lt / 2.2), wheel_rot=False))
    D.counter(c, 3, 540, 420, 170, t, T['emp'], d=0.5, suffix=' ГОДИНИ')

def s_now(c, t):
    lt = t - T['now']
    D.desk(c, t)
    D.sheet(c, 190, 560, 700, 760, rot=0.03, seed=11, holes=False)
    D.text(c, 'КВІТЕНЬ 1986', 350, 130, 52, INK, 0.9, mono=True)
    for k in range(3):
        D.text(c, str(27 + k), 130 + k * 220, 420, 120, INK, 0.9)
        if lt > 0.3 + k * 0.25:
            p = clamp((lt - 0.3 - k * 0.25) / 0.2); c.set_line_width(14); c.set_source_rgba(*RED, 0.9)
            c.move_to(60 + k * 220, 300); c.line_to(60 + k * 220 + 140 * p, 300 + 150 * p); c.stroke()
    c.restore()
    D.slam(c, '«НА 3 ДНІ»', 540, 400, 96, t, T['now'], col=WHITE)
    D.counter(c, 40, 540, 1520, 150, t, T['now'] + 1.0, d=0.8, suffix=' РОКІВ', col=AMB)

def s_ask(c, t):
    lt = t - T['ask']
    D.board(c, lt + 5, ["Прип'ять", 'Київ'], 0.0, string_p=1.0)
    c.rectangle(0, 0, W, H); fill(c, (0, 0, 0), 0.45)
    D.slam(c, 'ЯКБИ СКАЗАЛИ', 540, 520, 100, t, T['ask'] + 0.3)
    D.slam(c, 'ПРАВДУ ОДРАЗУ?', 540, 660, 100, t, T['ask'] + 0.8, bar=None, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1060, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1300, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_map, s_day, s_top, s_radio, s_bus, s_empty, s_now, s_ask]
SCENES = [0, T['live'], T['apr'], T['top'], T['radio'], T['bus'], T['emp'], T['now'], T['ask']]
HITS = [0.15, T['cnt'], T['live'] + 0.6, T['top'] + 1.4, T['bus'], T['ppl'], T['now'], T['sbs'] + 0.2]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.06, dur=6)
    SC[idx](c, t); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    for (x0, y0, x1, y1) in HT:                           # друкарський растр на «фото» (з урахуванням легкого наїзду — беремо з запасом)
        D.halftone(a, int(x0) + 6, int(y0) + 6, int(x1) - 6, int(y1) - 6, 7, tint=(30, 24, 20), paper=(236, 226, 200), contrast=1.8)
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
