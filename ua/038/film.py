"""Reel ua/038 — Rassokha: graveyard of Chornobyl liquidation vehicles; metal disappeared over the years. Dossier style.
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
T = dict(ros=t_of('Це Розсоха'), rad=t_of('Після'), cant=t_of('Їх не'), guard=t_of('Тож'), van=t_of('Але з'), cut=t_of('Метал'),
         heli=t_of('А якось'), cafe=t_of('щоб зробити'), ask=t_of('Як думаєте'), sbs=t_of('Підпишись'))
D.CITIES['Розсоха'] = (29.95, 51.30)
INK = D.INK; RED = D.RED; AMB = D.AMBER; WHITE = (1, 1, 1)
clamp = D.clamp; eo = D.eo
HT = []

# ---------- vehicles (top view, for the "aerial photo") ----------
def v_truck(c, x, y, s):
    c.rectangle(x - 16 * s, y - 34 * s, 32 * s, 50 * s); fill(c, (0.35, 0.4, 0.3)); c.rectangle(x - 14 * s, y + 18 * s, 28 * s, 18 * s); fill(c, (0.22, 0.25, 0.2))
def v_bus(c, x, y, s):
    c.rectangle(x - 15 * s, y - 42 * s, 30 * s, 84 * s); fill(c, (0.85, 0.7, 0.25)); c.rectangle(x - 15 * s, y - 42 * s, 30 * s, 10 * s); fill(c, (0.3, 0.3, 0.3))
def v_heli(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 1.8); c.arc(0, 0, 16, 0, 6.283); c.restore(); fill(c, (0.3, 0.38, 0.3))
    c.rectangle(-3, 20, 6, 46); fill(c, (0.3, 0.38, 0.3))
    c.set_line_width(4); c.set_source_rgb(0.12, 0.12, 0.12)
    for k in range(5):
        a = k * 1.2566 + 0.3; c.move_to(0, 0); c.line_to(math.cos(a) * 52, math.sin(a) * 52); c.stroke()
    c.restore()

def field(c, x, y, w, h, t, n_show=1.0, n_gone=0.0, fence=0.0, label='РОЗСОХА · ВИД ЗГОРИ'):
    """полароїд «аерофото»: ряди техніки; n_show 0..1 — скільки зʼявилось, n_gone 0..1 — скільки зникло"""
    c.save(); c.translate(x, y)
    D.shadow(c, 0, 0, w, h + 110); c.rectangle(0, 0, w, h + 110); fill(c, (0.95, 0.93, 0.88))
    c.rectangle(30, 30, w - 60, h - 30); c.save(); c.clip()
    c.rectangle(30, 30, w - 60, h - 30); fill(c, (0.62, 0.62, 0.5))
    rnd = random.Random(38)
    for _ in range(25): c.arc(rnd.uniform(30, w), rnd.uniform(30, h), rnd.uniform(8, 30), 0, 6.283); fill(c, (0.56, 0.58, 0.46), 0.4)
    slots = [(70 + k * 62, 90 + r * 120, r) for r in range(int((h - 60) / 120)) for k in range(int((w - 100) / 62))]
    order = list(range(len(slots))); random.Random(5).shuffle(order)
    gone = set(order[:int(len(slots) * n_gone)])
    for i, (sx, sy, r) in enumerate(slots):
        if i / len(slots) > n_show or i in gone: continue
        kind = (i * 7 + r) % 5
        if kind == 0: v_heli(c, sx, sy + 10, 0.55)
        elif kind in (1, 2): v_truck(c, sx, sy, 1.0)
        else: v_bus(c, sx, sy, 0.9)
    if fence > 0:
        c.set_line_width(6); c.set_source_rgba(0.15, 0.15, 0.15, fence); c.set_dash([18, 10])
        c.rectangle(45, 45, (w - 90), (h - 60)); c.stroke(); c.set_dash([])
    c.restore()
    D.text(c, label, w / 2, h + 66, 38, INK, 0.85, mono=True)
    x0, y0 = c.user_to_device(30, 30); x1, y1 = c.user_to_device(w - 30, h)
    c.restore()
    return (max(0, x0), max(0, y0), min(W, x1), min(H, y1))

def heli_side(c, x, y, s, t):
    """Мі-8 збоку — простий вектор на аркуші"""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = hx('4E5A44')
    c.move_to(-200, -40); c.curve_to(-200, -110, -120, -120, 40, -110); c.line_to(120, -90); c.line_to(360, -70); c.line_to(380, -110)
    c.line_to(410, -110); c.line_to(400, -40); c.line_to(120, -30); c.curve_to(60, 20, -160, 30, -200, -40); c.close_path(); fill(c, col)
    for k in range(4): c.rectangle(-170 + k * 50, -90, 34, 30); fill(c, hx('A8C0D0'))
    c.rectangle(-40, -150, 80, 40); fill(c, col)
    r = math.sin(t * 2) * 30
    c.set_line_width(10); c.set_source_rgb(0.15, 0.15, 0.15); c.move_to(-330 + r, -158); c.line_to(330 - r, -152); c.stroke()
    c.set_line_width(6); c.move_to(-120, 20); c.line_to(-140, 50); c.move_to(80, 15); c.line_to(100, 50); c.stroke()
    c.move_to(-180, 50); c.line_to(140, 50); c.stroke()
    D.text(c, 'Мі-8', 230, -40, 40, WHITE, 0.9)
    c.restore()

def dosimeter(c, x, y, t, p):
    c.save(); c.translate(x, y); c.scale(1.7, 1.7)
    D.shadow(c, -240, -170, 480, 340); c.rectangle(-240, -170, 480, 340); fill(c, hx('3C4A3A'))
    c.rectangle(-200, -140, 400, 200); fill(c, hx('E8E0C8'))
    for k in range(11):
        a = math.pi + k * math.pi / 10; c.set_line_width(4); c.set_source_rgba(*(RED if k > 7 else INK), 0.9)
        c.move_to(170 * math.cos(a), 40 + 170 * math.sin(a)); c.line_to(150 * math.cos(a), 40 + 150 * math.sin(a)); c.stroke()
    a = math.pi + math.pi * clamp(0.1 + 0.85 * eo(p) + 0.03 * math.sin(t * 25) * (p > 0.3))
    c.set_line_width(7); c.set_source_rgb(*RED); c.move_to(0, 40); c.line_to(150 * math.cos(a), 40 + 150 * math.sin(a)); c.stroke()
    D.text(c, 'ДП-5', -150, 130, 40, (0.9, 0.9, 0.85), 0.9, mono=True)
    c.restore()

# ---------- scenes ----------
def s_hook(c, t):
    D.desk(c, t); D.dust(c, t)
    field(c, 100, 640, 880, 780, t, n_show=clamp(t / 3.0))
    D.caption_bar(c, 'ЗОНА ВІДЧУЖЕННЯ · 1986', 300, t, 0.0)
    D.slam(c, 'СОТНІ МАШИН', 540, 470, 110, t, 0.0)

def s_map(c, t):
    lt = t - T['ros']
    D.board(c, lt, ['Розсоха', 'Київ'], 0.0, string_p=clamp((lt - 0.8) / 0.8))
    X, Y = D.geo(30.10, 51.39); pulse = 1 + 0.12 * math.sin(t * 8)
    F.trefoil(c, X + 120, Y - 130, 46 * pulse * clamp(lt / 0.4), 1.0, col=AMB)
    D.slam(c, 'КЛАДОВИЩЕ ТЕХНІКИ', 540, 380, 82, t, T['ros'] + 0.5)

def s_rad(c, t):
    lt = t - T['rad']
    D.desk(c, t, 540, 900)
    dosimeter(c, 540, 860, t, clamp((lt - 0.4) / 1.6))
    D.slam(c, 'РАДІОАКТИВНІ', 540, 470, 104, t, T['rad'] + 1.2, col=AMB, bar=RED)

def s_cant(c, t):
    lt = t - T['cant']
    D.desk(c, t, 540, 900)
    D.sheet(c, 120, 400, 840, 1040, rot=0.02, seed=8)
    D.text(c, 'АКТ', 420, 120, 56, INK, 0.9, mono=True)
    D.typed(c, ['Техніка забруднена.', '', 'Дезактивації —', '  не підлягає.', 'Реалізації —', '  не підлягає.'], 70, 260, 50, lt, 0.0, cps=36)
    c.restore()
    D.stamp(c, 560, 1330, 'ЗАБРУДНЕНО', lt, 1.8, 90)

def s_guard(c, t):
    lt = t - T['guard']
    D.desk(c, t, 540, 900)
    field(c, 100, 640, 880, 780, t, fence=clamp((lt - 1.0) / 0.5))
    D.slam(c, 'ПІД ОХОРОНОЮ', 540, 470, 104, t, T['guard'] + 1.3)

def s_van(c, t):
    lt = t - T['van']
    D.desk(c, t, 540, 900, warm=0.7)
    field(c, 100, 640, 880, 780, t, fence=1.0, n_gone=0.85 * clamp((lt - 0.5) / 4.5))
    D.slam(c, 'ТЕХНІКА ЗНИКАЄ', 540, 470, 96, t, T['van'] + 0.8, col=AMB)

def s_cut(c, t):
    lt = t - T['cut']
    D.board(c, lt, ['Розсоха', 'Київ', 'Вінниця', 'Одеса', 'Харків'], 0.0, string_p=clamp(lt / 1.6))
    D.slam(c, 'КУДИ?', 540, 400, 130, t, T['cut'] + 1.0)

def s_heli(c, t):
    lt = t - T['heli']
    D.desk(c, t, 540, 900)
    D.sheet(c, 80, 560, 920, 700, rot=-0.02, seed=12, holes=False)
    c.restore()
    heli_side(c, 500, 960, 1.0, t)
    D.caption_bar(c, 'ВИВЕЗТИ З ЗОНИ', 360, t, T['heli'] + 0.3)
    if t > T['cafe']: D.slam(c, '«КАВʼЯРНЯ»', 540, 520, 110, t, T['cafe'] + 0.2, col=AMB)

def s_ask(c, t):
    lt = t - T['ask']
    D.board(c, lt + 5, ['Розсоха', 'Київ', 'Вінниця', 'Одеса', 'Харків'], 0.0, string_p=1.0)
    c.rectangle(0, 0, W, H); fill(c, (0, 0, 0), 0.45)
    D.slam(c, 'ДЕ ЗАРАЗ', 540, 520, 110, t, T['ask'] + 0.3)
    D.slam(c, 'ЦЕЙ МЕТАЛ?', 540, 665, 110, t, T['ask'] + 0.9, bar=None, col=AMB)
    if t > T['sbs']:
        D.stamp(c, 540, 1060, 'ПІДПИШИСЬ', t, T['sbs'] + 0.2, 110, rot=-0.08)
        D.caption_bar(c, 'НАСТУПНА ІСТОРІЯ ЗАВТРА', 1300, t, T['sbs'] + 0.7, 50)

SC = [s_hook, s_map, s_rad, s_cant, s_guard, s_van, s_cut, s_heli, s_ask]
SCENES = [0, T['ros'], T['rad'], T['cant'], T['guard'], T['van'], T['cut'], T['heli'], T['ask']]
HITS = [0.15, T['ros'] + 0.5, T['rad'] + 1.2, T['cant'] + 1.8, T['guard'] + 1.3, T['cut'] + 1.0, T['cafe'] + 0.2, T['sbs'] + 0.2]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    idx = max(k for k in range(len(SC)) if SCENES[k] <= t); lt = t - SCENES[idx]
    HT.clear()
    D.camera(c, t, lt, HITS, push=0.06, dur=6)
    SC[idx](c, t); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
    for (x0, y0, x1, y1) in HT:
        D.halftone(a, int(x0) + 6, int(y0) + 6, int(x1) - 6, int(y1) - 6, 7, tint=(30, 24, 20), paper=(236, 226, 200), contrast=1.6)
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
