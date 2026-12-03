"""Long video yt/002 — six classified disasters of Ukraine. HORIZONTAL 1920x1080. Reuses yt/001 helpers.
Usage: python3 film.py render I N | python3 film.py chapters | PREVIEW_DIR=d python3 film.py 1.0 ..."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
import engine
engine.W, engine.H = 1920, 1080
from engine import *
import importlib.util as _iu
def _load(name, path):
    sp = _iu.spec_from_file_location(name, path); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
Y = _load('yt001', os.path.join(HERE, '..', '001', 'film.py'))
F = Y.F
os.chdir(HERE)
t_raw, DUR = load_timing('align.json')
_text = ''.join(json.load(open('align.json'))['characters'])
def t_of(p):
    assert p in _text, p
    return t_raw(p)
WHITE = (1, 1, 1); RED = F.SOV_RED; INK = F.INK; PAPER = F.PAPER; FIRE2 = F.FIRE2
GY = Y.GY; GREEN = hx('7CFF6B'); CYAN = hx('5EC8FF'); MUD = hx('5A4632'); BRINE = hx('C9D6C2'); RIVER = hx('2E6A86')
title = Y.title

# ---------------- new landscape scenes ----------------
def mudwave(c, t, lt, k=None, label=None):
    Y.day_sky(c, 0.1); Y.ground(c, GY, hx('4F5B32'))
    Y.house_row(c, t, n=7, lit=False)
    k = eo((lt - 0.5) / 3.0) if k is None else k
    front = lerp(-300, W + 300, k)
    c.move_to(-50, H); c.line_to(-50, GY - 380)
    for x in range(-50, int(front) + 1, 40): c.line_to(x, GY - 380 + 40 * math.sin(x * 0.01 + t * 3) + (x / max(1, front)) * 60)
    c.curve_to(front + 60, GY - 300, front + 120, GY + 40, front + 40, H); c.close_path(); fill(c, MUD)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def ravine(c, t, lt, crack=0.0):
    Y.day_sky(c, 0.0); Y.ground(c, 560, hx('6A6A48'), 6)
    c.move_to(200, 560); c.curve_to(400, 1000, 900, 1000, 1100, 560); c.close_path(); fill(c, hx('3A3022'))
    c.move_to(260, 640); c.curve_to(430, 960, 880, 960, 1040, 640); c.close_path(); fill(c, hx('8A7A5A'))
    c.move_to(1050, 560); c.line_to(1120, 420); c.line_to(1220, 420); c.line_to(1320, 560); c.close_path(); fill(c, MUD)
    if crack > 0:
        for k in range(6): line(c, 1150 + k * 20, 440 + k * 20, 1180 + k * 25, 470 + k * 22 + 40 * crack, 4, hx('1A120A'))
    for k in range(4): F.house(c, 1450 + k * 130, 600, 100, False, t)
    F.label(c, 650, 520, 'ПУЛЬПА', 1, 46, WHITE)
    F.label(c, 1185, 360, 'ДАМБА', 1, 40, FIRE2)

def wall_l(c, t, lt, rays=0.0, crib=True):
    Y.dark(c, hx('2E3A3A'))
    rrect(c, 0, 0, 760, H, 0); fill(c, hx('8C8A84'))
    random.seed(4)
    for k in range(160): circle(c, random.uniform(0, 760), random.uniform(0, H), random.uniform(3, 10), random.choice([hx('6E6C66'), hx('A09D96')]))
    rg = cairo.RadialGradient(560, 560, 0, 560, 560, 220); rg.add_color_stop_rgba(0, *GREEN, 0.6); rg.add_color_stop_rgba(1, *GREEN, 0); c.set_source(rg); c.paint()
    rrect(c, 530, 545, 60, 30, 14); fill(c, hx('C9CDD2'))
    if rays > 0:
        for k in range(6):
            y = 440 + k * 50; c.set_dash([20, 14]); line(c, 600, 560, lerp(600, 1500, rays), y + 200, 5, GREEN, 0.5); c.set_dash([])
    if crib:
        rrect(c, 1100, 620, 620, 34, 8); fill(c, hx('C9A26A')); rrect(c, 1100, 900, 620, 34, 8); fill(c, hx('C9A26A'))
        for k in range(12): line(c, 1130 + k * 50, 654, 1130 + k * 50, 900, 10, hx('C9A26A'))
        rrect(c, 1120, 840, 580, 60, 18); fill(c, hx('E8E2D6'))
    rrect(c, 760, 960, W - 760, 120, 0); fill(c, hx('4A3626'))

def reactor_l(c, t, lt, bad=0.0, rods=0.0):
    Y.dark(c, hx('101418'))
    circle(c, W / 2, 560, 440, hx('2A3036')); circle(c, W / 2, 560, 410, hx('1A1E22'))
    for gy in range(-7, 8):
        for gx in range(-7, 8):
            x = W / 2 + gx * 54 + (gy % 2) * 27; y = 560 + gy * 48
            if (x - W / 2) ** 2 + (y - 560) ** 2 > 380 ** 2: continue
            isb = (gx, gy) == (2, -1)
            a = (0.25 * (0.6 + 0.4 * math.sin(t * 3 + gx + gy))) * (1 - rods) + 0.05
            if isb and bad > 0: a = 0.4 + 0.6 * abs(math.sin(t * 10))
            circle(c, x, y, 16, RED if (isb and bad > 0) else CYAN, a)
    if bad > 0: c.set_source_rgba(*RED, 0.12 * bad * (0.5 + 0.5 * math.sin(t * 12))); c.paint()
    if rods > 0:
        for k in range(9):
            x = W / 2 - 400 + k * 100; rrect(c, x - 10, 0, 20, lerp(0, 520, eo(rods)), 4); fill(c, hx('8C9096'))

def plant_l(c, t, lt, smoke=0.0, label=None):
    Y.sky_l(c, t, stars=True, glow=0.2 + 0.5 * smoke, gx=1200); Y.ground(c, GY + 80, hx('15180F'))
    rrect(c, 500, 460, 1000, 400, 4); fill(c, hx('20242A'))
    for k in range(30): rrect(c, 540 + (k % 15) * 62, 520 + (k // 15) * 120, 30, 40, 2); fill(c, hx('FFD27A'), 0.7 if (k * 7) % 5 else 0.1)
    for k in range(10):
        rrect(c, 900, 120 + k * 34, 70, 34, 0); fill(c, RED if k % 2 == 0 else WHITE, 0.9)
    if smoke > 0:
        F.smoke(c, 1350, 460, t, n=9, spread=1.5, a=0.7 * smoke); F.flame(c, 1350, 470, 200 * smoke, 160, t, a=0.8)
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def reservoir_l(c, t, lt, breach=0.0, level=1.0):
    Y.day_sky(c, 0.2); Y.ground(c, 780, hx('6A6A48'), 6)
    by = 780 - 300 * level * (1 - 0.7 * breach)
    rrect(c, 0, by, 900, 780 - by + 2, 0); fill(c, BRINE)
    c.move_to(880, 780); c.line_to(940, 420); c.line_to(1060, 420); c.line_to(1160, 780); c.close_path(); fill(c, hx('6A5638'))
    if breach > 0:
        c.move_to(940, 780); c.line_to(980, 480); c.line_to(1040, 480); c.line_to(1100, 780); c.close_path(); fill(c, BRINE)
        c.move_to(1000, 780)
        for k in range(14): c.line_to(1100 + k * 50 * (1 + breach * 2), 780 + 30 * math.sin(k + t * 6))
        c.line_to(W, 900); c.line_to(1000, 900); c.close_path(); fill(c, BRINE, 0.9)
    F.label(c, 450, 640, 'РОПА', 1, 56, INK, WHITE)

def river_l(c, t, lt, white=0.0, fish=False, label=None):
    Y.sky_l(c, t, stars=True); Y.ground(c, 600, hx('1A2016'))
    col = [lerp(a, b, white) for a, b in zip(RIVER, BRINE)]
    c.move_to(0, 720); c.curve_to(600, 660, 1300, 800, W, 700); c.line_to(W, 980); c.curve_to(1300, 1080, 600, 940, 0, 1010); c.close_path(); fill(c, col)
    if fish:
        random.seed(8)
        for k in range(18):
            x = (random.uniform(0, W) + t * 40) % W; y = random.uniform(760, 960)
            c.save(); c.translate(x, y); c.scale(1, 0.5); c.move_to(-50, 0); c.curve_to(-20, -40, 30, -40, 50, 0); c.curve_to(30, 40, -20, 40, -50, 0); fill(c, hx('B8C2C8')); c.restore()
    if label: title(c, label, pop(t, t - lt + 0.3, 0.3))

def capsule_big(c, t, lt):
    Y.dark(c, hx('0E0E10'))
    rg = cairo.RadialGradient(W / 2, 500, 0, W / 2, 500, 400); rg.add_color_stop_rgba(0, *GREEN, 0.5); rg.add_color_stop_rgba(1, *GREEN, 0); c.set_source(rg); c.paint()
    rrect(c, W / 2 - 160, 440, 320, 120, 60); fill(c, hx('C9CDD2'))
    line(c, W / 2 - 120, 680, W / 2 + 120, 680, 8, WHITE); text_c(c, '< 1 СМ', W / 2, 760, 70, WHITE)
    title(c, 'МЕНША ЗА НІГОТЬ', pop(t, t - lt + 0.8, 0.3), 120, GREEN, 60)

def thumbs(c, t, lt):
    Y.dark(c, hx('0E0D0C'))
    names = ['КИЇВ 1961', 'ХАРКІВЩИНА 1972', 'ЄНАКІЄВЕ 1979', 'КРАМАТОРСЬК 1980', 'ЧОРНОБИЛЬ 1982', 'ДНІСТЕР 1983']
    for k, n in enumerate(names):
        s = pop(t, t - lt + 0.3 + k * 0.35, 0.3)
        if s <= 0: continue
        x = 340 + (k % 3) * 620; y = 330 + (k // 3) * 420
        c.save(); c.translate(x, y); S = F.S; S(c, min(1, s))
        rrect(c, -260, -150, 520, 300, 14); fill(c, hx('2A2622')); text_c(c, str(k + 1), 0, -30, 120, FIRE2); text_c(c, n, 0, 90, 40, WHITE)
        c.restore()

# ---------------- shot list ----------------
SHOTS = [
 ('Хвиля бруду накриває', mudwave, dict(label='КИЇВ, 1961')),
 ('Ядерний вибух під', Y.explosion, dict(label='ХАРКІВЩИНА, 1972')),
 ('Стіна, яка', wall_l, dict(rays=1.0)),
 ('Усе це сталося', Y.paper, dict(lines=['УКРАЇНСЬКА РСР', 'НАСЛІДКИ: ███████', 'ПОВІДОМИТИ: НІ'], stamp_txt='ЗАСЕКРЕЧЕНО')),
 ('Сьогодні шість', thumbs, {}),
 ('Ми почнемо', Y.map_ua, dict(pins=[(30.52, 50.45, 'КИЇВ'), (35.45, 49.37, 'ХАРКІВЩИНА'), (38.2, 48.23, 'ЄНАКІЄВЕ'), (37.56, 48.72, 'КРАМАТОРСЬК'), (30.1, 51.39, 'ЧОРНОБИЛЬ'), (23.55, 49.3, 'СТЕБНИК')], oy=190)),
 ('Кожна з цих', Y.dots, dict(n=60, label='СИСТЕМА, ЩО ВМІЛА МОВЧАТИ')),
 ('Розділ перший', Y.chapter, dict(n=1, name='КИЇВ · КУРЕНІВКА · 1961')),
 ('Багато років у', ravine, {}),
 ('Рішення засипати', Y.paper, dict(lines=['1950 · РІШЕННЯ:', 'ЗАСИПАТИ БАБИН ЯР', 'ВІДХОДАМИ ЗАВОДІВ'], stamp_txt='ЗАТВЕРДЖЕНО', stamp_t=2.4, col=hx('1F8A4C'))),
 ('Для міста це', Y.village, dict(label='НІХТО НЕ ЗНАВ')),
 ('Тринадцятого березня', ravine, dict(crack=1.0)),
 ('Хвиля бруду заввишки', mudwave, dict(label='13 БЕРЕЗНЯ 1961')),
 ('Хвиля рухалася', mudwave, dict(k=1.0)),
 ('Офіційно оголосили', Y.big_number, dict(val='145', sub='ОФІЦІЙНО ЗАГИБЛИХ')),
 ('Історики ж', Y.big_number, dict(val='ТИСЯЧІ?', sub='ЗА ОЦІНКАМИ ІСТОРИКІВ', col=RED)),
 ('Того дня в', Y.paper, dict(lines=['МІЖМІСЬКИЙ ЗВ\'ЯЗОК: ВИМКНЕНО', 'ДАТИ СМЕРТІ: РІЗНІ', 'КЛАДОВИЩА: РІЗНІ'], stamp_txt='НЕ РОЗГОЛОШУВАТИ', stamp_t=2.8)),
 ('І найстрашніше', Y.calm, dict(night=True)),
 ('Розділ другий', Y.chapter, dict(n=2, name='ХАРКІВЩИНА · «ФАКЕЛ» · 1972')),
 ('Біля села', Y.night_fire, dict(label='ГАЗОВИЙ ФОНТАН')),
 ('У Москві вирішили', Y.telegram, {}),
 ('На родовищі', Y.desert, dict(counter=(0, 1064, 'ДНІВ У ВОГНІ'))),
 ('Тож на Харківщині', Y.village, dict(evac=True, ring=True)),
 ("Дев'ятого липня на", Y.cutaway, dict(drill='anim', charge='late')),
 ('А через двадцять', Y.explosion, dict(label='ЧЕРЕЗ 20 СЕКУНД')),
 ('Операція «Факел»', Y.fail, {}),
 ('Чому вибух', Y.paper, dict(lines=['ПРИЧИНИ ПРОВАЛУ:', '???', 'НАСЛІДКИ: НЕВІДОМО'], stamp_txt='ЗАСЕКРЕЧЕНО')),
 ('Повну версію', Y.main_title, {}),
 ('Розділ третій', Y.chapter, dict(n=3, name='ЄНАКІЄВЕ · «КЛИВАЖ» · 1979')),
 ('Сім років після', Y.map_ua, dict(pins=[(38.2, 48.23, 'ЄНАКІЄВЕ · ШАХТА «ЮНКОМ»')])),
 ('Операція «Кливаж»', Y.mine, dict(charge=1.0, label='«КЛИВАЖ»')),
 ('Шахта працювала', Y.mine, {}),
 ('Через кілька десятиліть', Y.flood, {}),
 ('Екологи попереджали', Y.flood_tre, {}),
 ('Розділ четвертий', Y.chapter, dict(n=4, name='КРАМАТОРСЬК · 1980–1989')),
 ('Тисяча дев\'ятсот вісімдесятий', Y.derricks_scene, dict(label='БУДІВНИЦТВО · ЩЕБІНЬ З КАР\'ЄРУ')),
 ('Але в цьому', capsule_big, {}),
 ('Ця капсула була', Y.paper, dict(lines=['ПРИЛАД-РІВНЕМІР', 'ДЖЕРЕЛО: ЦЕЗІЙ-137', 'СТАТУС: ЗАГУБЛЕНО'], stamp_txt='НЕ ЗНАЙДЕНО', stamp_t=2.4)),
 ('Прямо біля стіни', wall_l, dict(rays=1.0)),
 ("Дев'ять років у", Y.big_number, dict(val='9 РОКІВ', sub='ЛЕЙКЕМІЯ · СЕРЕД ХВОРИХ — ДІТИ', col=RED)),
 ('Лише коли батько', Y.geiger_scene, {}),
 ('Частину стіни', capsule_big, {}),
 ('Її відправили', Y.paper, dict(lines=['ІНСТИТУТ ЯДЕРНИХ ДОСЛІДЖЕНЬ', 'КАПСУЛА: ІДЕНТИФІКОВАНО', 'ЗА СЕРІЙНИМ НОМЕРОМ'], stamp_txt='ЗНАЙДЕНО', stamp_t=2.6, col=hx('1F8A4C'))),
 ("Розділ п'ятий", Y.chapter, dict(n=5, name='ЧОРНОБИЛЬ · 1982')),
 ("Дев'яте вересня", plant_l, dict(label='9 ВЕРЕСНЯ 1982 · ЕНЕРГОБЛОК №1')),
 ('Реактор запускають', reactor_l, {}),
 ('Реактор глушать', reactor_l, dict(bad=1.0, rods=1.0)),
 ('Блок ремонтують', plant_l, dict(label='СТАНЦІЯ ПРАЦЮЄ ДАЛІ')),
 ('Ця аварія могла', Y.paper, dict(lines=['ВИСНОВКИ: —', 'УРОКИ: —'], stamp_txt='ПРИХОВАТИ', stamp_t=1.4)),
 ('А через чотири роки', plant_l, dict(smoke=1.0, label='26 КВІТНЯ 1986')),
 ('Наступного дня', Y.paper, dict(lines=['СПРАВА · 1982', 'ДОСТУП: ВІДКРИТО'], stamp_txt='РОЗСЕКРЕЧЕНО', stamp_t=1.6, col=hx('1F8A4C'))),
 ('Розділ шостий', Y.chapter, dict(n=6, name='ДНІСТЕР · СТЕБНИК · 1983')),
 ('У Стебнику', reservoir_l, {}),
 ('У вересні дамба', reservoir_l, dict(breach=1.0)),
 ('Вчені пізніше', Y.paper, dict(lines=['ДАМБУ БУДУВАЛИ ВЗИМКУ', 'У ТІЛІ: ГЛИНА, ТОРФ', 'МЕРЗЛИЙ ҐРУНТ'], stamp_txt='ПОМИЛКИ', stamp_t=2.6)),
 ('Вода стала', river_l, dict(white=1.0, fish=True, label='СОТНІ КІЛОМЕТРІВ')),
 ('Радянські газети', Y.paper, dict(lines=['ГАЗЕТИ: —', 'ПОВІДОМЛЕНЬ: —', '«TIME», США: СТАТТЯ'], stamp_txt='МОВЧАННЯ', stamp_t=2.6)),
 ('І ризик нікуди', reservoir_l, dict(level=0.9)),
 ('Шість історій', thumbs, {}),
 ('Багато з цих', Y.paper, dict(lines=['АРХІВИ СРСР', 'ДОСТУП: ВІДКРИТО'], stamp_txt='РОЗСЕКРЕЧЕНО', stamp_t=1.6, col=hx('1F8A4C'))),
 ('А яка з цих', Y.outro, {}),
 ('Підписуйтеся', Y.outro, dict(sub=True)),
]
STARTS = [0.0] + [t_of(a) - 0.1 for a, _, _ in SHOTS[1:]]
assert all(b > a for a, b in zip(STARTS, STARTS[1:])), [(SHOTS[i][0], round(STARTS[i], 1)) for i in range(len(STARTS))]
STARTS.append(DUR + 1)
HITS = [t_of('Тринадцятого березня') + 1.0, t_of('А через двадцять') + 0.4, t_of('Реактор глушать') + 0.2, t_of('У вересні дамба') + 0.6]

def draw_shot(c, t, i):
    a, fn, kw = SHOTS[i]; lt = t - STARTS[i]; ln = STARTS[i + 1] - STARTS[i]; kw = dict(kw)
    if kw.get('drill') == 'anim': kw['drill'] = eo((lt - 0.3) / max(1.0, ln * 0.6))
    if kw.get('charge') == 'late': kw['charge'] = clamp((lt - ln * 0.6) / 0.5)
    fn(c, t, lt, **kw)

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    i = max(k for k in range(len(SHOTS)) if STARTS[k] <= t); lt = t - STARTS[i]
    z = 1.0 + 0.05 * eio(lt / 8); px = (1 if i % 2 else -1) * 20 * eio(lt / 8); shake = 0
    for h in HITS:
        if 0 <= t - h < 0.6: shake = 16 * (1 - (t - h) / 0.6)
    c.save(); c.translate(W / 2 + px + math.sin(t * 61) * shake, H / 2 + math.cos(t * 53) * shake); c.scale(z, z); c.translate(-W / 2, -H / 2)
    draw_shot(c, t, i); c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    img = buf[:, :, [2, 1, 0]].astype(np.float32) * F.VIG + F.GRAIN[int(t * 24) % 6]
    if SHOTS[i][1] is Y.chapter and lt < 0.5: img *= lt / 0.5
    elif i > 0 and lt < 0.12: img = img * (1 - 0.35 * (1 - lt / 0.12)) + 255 * 0.35 * (1 - lt / 0.12)
    if t > DUR - 1.2: img *= max(0, (DUR - t) / 1.2)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    Y.captions_l(pil, t)
    return pil

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render':
        I, N = int(sys.argv[2]), int(sys.argv[3]); NF = int(DUR * FPS); a, b = NF * I // N, NF * (I + 1) // N
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', f'part_{I}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done', I, a, b)
    elif len(sys.argv) > 1 and sys.argv[1] == 'chapters':
        for st, (a, fn, kw) in zip(STARTS, SHOTS):
            if fn is Y.chapter: print(f'{int(st // 60):02d}:{int(st % 60):02d}', kw['name'])
    else:
        for s in sys.argv[1:]:
            frame(float(s)).resize((960, 540)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'y2_{s}.png'))
