"""The Quiet Money, motion-graphics style (v3, bright): vivid animated gradient, light streaks and floating shapes,
constant camera drift, diagonal panel-wipe transitions, kinetic type with 3D shadow and colour plates, glassy cards,
area charts with glow and particle bursts on key beats. Brand colours: navy/blue/violet + gold."""
import math, random
import cairo
from scenes import W, H, clamp, ease, rgba, rrect
from short_scenes import hook  # noqa: F401
import finance_scenes as F

BG1 = (0.03, 0.04, 0.12)
GOLD = (1.0, 0.80, 0.22)
WHITE = (1, 1, 1)
DIM = (0.78, 0.82, 0.95)
GREEN = (0.30, 1.0, 0.62)
RED = (1.0, 0.33, 0.42)
BLUE = (0.30, 0.62, 1.0)
VIOLET = (0.62, 0.36, 1.0)
CYAN = (0.25, 0.92, 1.0)
_R = random.Random(11)
SHAPES = [(_R.random() * W, _R.random() * H, _R.random() * 30 + 10, _R.random() * 6.28, _R.randrange(3), _R.random()) for _ in range(22)]
BLOBS = [(0.2, 0.25, 520, BLUE), (0.85, 0.3, 480, VIOLET), (0.55, 0.9, 560, (0.2, 0.4, 1.0)), (0.1, 0.85, 380, CYAN)]


def outback(x, k=1.9):
    x = clamp(x) - 1
    return 1 + x * x * ((k + 1) * x + k)


def expo(x):
    x = clamp(x)
    return 1 - 2 ** (-10 * x) if x < 1 else 1.0


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


# ---------------------------------------------------------------- background & camera
def bg(c, T):
    h = 0.5 + 0.5 * math.sin(T * 0.07)
    top = mix((0.05, 0.08, 0.30), (0.16, 0.05, 0.32), h)
    bot = mix((0.02, 0.02, 0.10), (0.03, 0.05, 0.16), h)
    g = cairo.LinearGradient(0, 0, W * 0.3, H)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    for fx, fy, r, col in BLOBS:
        x = fx * W + 120 * math.sin(T * 0.13 + fx * 7)
        y = fy * H + 90 * math.cos(T * 0.11 + fy * 5)
        gr = cairo.RadialGradient(x, y, 0, x, y, r)
        gr.add_color_stop_rgba(0, *col, 0.30); gr.add_color_stop_rgba(1, *col, 0)
        c.set_source(gr); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    # diagonal light streaks
    for k in range(3):
        u = ((T * 0.08 + k / 3) % 1)
        x = -600 + u * (W + 1200)
        gr = cairo.LinearGradient(x - 160, 0, x + 160, 0)
        gr.add_color_stop_rgba(0, 1, 1, 1, 0); gr.add_color_stop_rgba(0.5, 1, 1, 1, 0.05); gr.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.save(); c.translate(x, H / 2); c.rotate(0.35); c.translate(-x, -H / 2)
        c.set_source(gr); c.rectangle(x - 160, -H, 320, 3 * H); c.fill(); c.restore()
    # perspective-free dot grid
    rgba(c, (1, 1, 1), 0.06)
    off = (T * 10) % 60
    for i in range(0, W // 60 + 2):
        for j in range(0, H // 60 + 2):
            c.arc(i * 60 + off, j * 60, 1.6, 0, 2 * math.pi); c.fill()
    # floating outline shapes
    c.set_line_width(3)
    for x, y, s, ph, kind, sp in SHAPES:
        xx = (x + T * 18 * (0.4 + sp)) % (W + 100) - 50
        yy = y + 30 * math.sin(T * 0.5 + ph)
        rot = T * (0.3 + sp) + ph
        col = (GOLD, CYAN, VIOLET)[kind]
        rgba(c, col, 0.22)
        c.save(); c.translate(xx, yy); c.rotate(rot)
        if kind == 0:
            c.arc(0, 0, s, 0, 2 * math.pi)
        elif kind == 1:
            c.move_to(-s, 0); c.line_to(s, 0); c.move_to(0, -s); c.line_to(0, s)
        else:
            c.move_to(0, -s); c.line_to(s * 0.87, s * 0.5); c.line_to(-s * 0.87, s * 0.5); c.close_path()
        c.stroke(); c.restore()


def camera(c, t, d, zoom=0.06, drift=(30, -18)):
    """Slow push-in and drift over the whole scene (call after bg, before content)."""
    u = clamp(t / max(d, 0.1))
    z = 1 + zoom * ease(u)
    c.translate(W / 2 + drift[0] * u, H / 2 + drift[1] * u)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)


def wipe(c, t, dur=0.6):
    """Diagonal two-panel wipe that clears away at the start of a scene (draw last)."""
    u = expo(t / dur)
    if u >= 1:
        return
    for k, col in enumerate((GOLD, BLUE)):
        off = (1 - u) * 0 + u * (W + 900) * (1 if k == 0 else 1.15)
        c.save(); c.translate(W / 2, H / 2); c.rotate(-0.5)
        rgba(c, col)
        c.rectangle(-W - 900 + off - k * 180, -H * 1.5, W + 900, H * 3)
        c.fill(); c.restore()


def vign(c):
    g = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    c.set_source(g); c.paint()


def burst(c, x, y, t, t0, n=26, col=GOLD, seed=1):
    u = (t - t0) / 0.9
    if not 0 <= u <= 1:
        return
    r = random.Random(seed)
    for _ in range(n):
        a, sp, sz = r.random() * 6.28, r.uniform(200, 520), r.uniform(4, 11)
        d = sp * expo(u)
        rgba(c, r.choice((col, WHITE, CYAN)), 1 - u)
        c.arc(x + math.cos(a) * d, y + math.sin(a) * d, sz * (1 - u * 0.6), 0, 2 * math.pi); c.fill()
    c.set_line_width(6 * (1 - u)); rgba(c, col, 1 - u); c.arc(x, y, 260 * expo(u), 0, 2 * math.pi); c.stroke()


# ---------------------------------------------------------------- type & UI
def font(c, size, family="Inter Display Black"):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)


def text3d(c, s, x, y, size, col=WHITE, a=1.0, align="left", shadow=(0.10, 0.06, 0.35), depth=8):
    font(c, size)
    w = c.text_extents(s).x_advance
    x0 = {"center": x - w / 2, "left": x, "right": x - w}[align]
    for k in range(depth, 0, -1):
        c.move_to(x0 + k * 0.8, y + k); c.text_path(s); rgba(c, shadow, a); c.fill()
    c.move_to(x0, y); c.text_path(s); rgba(c, col, a); c.fill()
    return w


def kinetic(c, words, x, y, size, t, t0=0.0, stagger=0.08, align="center"):
    """words: [(text, colour, plate colour or None)] — each word drops in with overshoot; plated words get a colour block."""
    font(c, size)
    sp = c.text_extents(" ").x_advance
    ws = [c.text_extents(w).x_advance for w, _, _ in words]
    total = sum(ws) + sp * (len(words) - 1)
    xx = {"center": x - total / 2, "left": x, "right": x - total}[align]
    for k, ((w, col, plate), wd) in enumerate(zip(words, ws)):
        u = clamp((t - t0 - k * stagger) / 0.5)
        if u > 0:
            e = outback(u)
            if plate:
                m = expo((t - t0 - k * stagger - 0.25) / 0.35)
                c.save(); c.translate(xx - 14, y + 10); c.rotate(-0.03)
                rgba(c, plate); rrect(c, 0, -size * 0.92, (wd + 28) * m, size * 1.1, 10); c.fill(); c.restore()
            c.save()
            c.translate(xx + wd / 2, y - (1 - e) * 90)
            c.rotate(0.12 * (1 - e))
            c.scale(0.7 + 0.3 * e, 0.7 + 0.3 * e)
            text3d(c, w, 0, 0, size, BG1 if plate else col, min(1, u * 2), "center",
                   shadow=(0, 0, 0) if plate else (0.10, 0.06, 0.35), depth=0 if plate else 8)
            c.restore()
        xx += wd + sp
    return total


def label(c, s, x, y, size=30, col=GOLD, a=1.0):
    font(c, size, "Inter")
    w = c.text_extents(s).x_advance
    rgba(c, col, 0.18 * a); rrect(c, x - 16, y - size - 6, w + 32, size + 22, (size + 22) / 2); c.fill()
    rgba(c, col, a); c.move_to(x, y); c.show_text(s)
    return w


def glass(c, x, y, w, h, a=1.0, border=GOLD, r=24):
    g = cairo.LinearGradient(x, y, x, y + h)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.16 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0.05 * a)
    c.set_source(g); rrect(c, x, y, w, h, r); c.fill()
    gb = cairo.LinearGradient(x, y, x + w, y + h)
    gb.add_color_stop_rgba(0, *border, 0.95 * a); gb.add_color_stop_rgba(1, *border, 0.25 * a)
    c.set_source(gb); c.set_line_width(3); rrect(c, x, y, w, h, r); c.stroke()


def draw_path(c, pts, p, width, col, a=1.0):
    if p <= 0 or len(pts) < 2:
        return pts[0]
    seg = [math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])]
    target = sum(seg) * clamp(p)
    c.set_line_width(width); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(c, col, a); c.move_to(*pts[0])
    acc, end = 0, pts[0]
    for (x1, y1), (x2, y2), L in zip(pts, pts[1:], seg):
        if acc + L >= target:
            f = (target - acc) / L if L else 0
            end = (x1 + (x2 - x1) * f, y1 + (y2 - y1) * f)
            c.line_to(*end); break
        c.line_to(x2, y2); acc += L; end = (x2, y2)
    c.stroke()
    return end


def grave_pts(x, y, s):
    pts = [(x - 90 * s, y), (x - 90 * s, y - 150 * s)]
    for k in range(13):
        a = math.pi + k * math.pi / 12
        pts.append((x + 90 * s * math.cos(a), y - 150 * s + 90 * s * math.sin(a)))
    return pts + [(x + 90 * s, y), (x - 90 * s, y)]


def person_icon(c, x, y, s, col, a=1.0):
    rgba(c, col, a)
    c.arc(x, y - 70 * s, 26 * s, 0, 2 * math.pi); c.fill()
    c.move_to(x - 46 * s, y); c.curve_to(x - 46 * s, y - 60 * s, x + 46 * s, y - 60 * s, x + 46 * s, y); c.close_path(); c.fill()


def counter(v):
    if v >= 1e9:
        return f"${v / 1e9:,.2f}B"
    if v >= 1e6:
        return f"${v / 1e6:,.0f}M"
    return f"${v:,.0f}"


# ---------------------------------------------------------------- sample scenes (episode 4 opening)
def sc_mg_hook(c, t, d, T, a):
    bg(c, T)
    c.save(); camera(c, t, d, 0.08)
    label(c, "THE QUIET MONEY  ·  EP. 4", W / 2 - 190, 290, 30, GOLD, expo((t - 0.2) / 0.5))
    kinetic(c, [("WHEN", WHITE, None), ("YOU", WHITE, None), ("DIE,", WHITE, None)], W / 2, 470, 150, t, 0.35)
    kinetic(c, [("THE", WHITE, None), ("TAX", CYAN, None), ("DISAPPEARS.", WHITE, GOLD)], W / 2, 670, 130, t, 1.5)
    p = expo((t - 3.0) / 0.7)
    if p > 0:
        font(c, 44, "Inter")
        s = "THE BIGGEST TAX BREAK IN AMERICA"
        w = c.text_extents(s).x_advance
        rgba(c, DIM, p); c.move_to(W / 2 - w / 2, 820 + 20 * (1 - p)); c.show_text(s)
        F.line(c, W / 2 - 300 * p, 860, W / 2 + 300 * p, 860, 4, GOLD, p)
    burst(c, W / 2 + 330, 620, t, 2.0, col=GOLD, seed=3)
    c.restore()
    vign(c)
    wipe(c, t)


def sc_mg_growth(c, t, d, T, a):
    bg(c, T)
    c.save(); camera(c, t, d, 0.07, (-30, -10))
    x0, y0, x1, y1 = 200, 900, 1150, 240
    glass(c, 140, 170, 1080, 790, 1, CYAN)
    for k in range(5):
        F.line(c, x0, y0 - k * 160, x1 + 30, y0 - k * 160, 2, WHITE, 0.10)
    pts = []
    for k in range(90):
        u = k / 89
        v = u ** 2.6 + 0.015 * math.sin(k * 1.3) * u
        pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * v))
    p = ease((t - 0.4) / (d * 0.45))
    m = max(2, int(len(pts) * p))
    if p > 0:
        g = cairo.LinearGradient(0, y1, 0, y0)
        g.add_color_stop_rgba(0, *GREEN, 0.45); g.add_color_stop_rgba(1, *GREEN, 0.0)
        c.move_to(x0, y0)
        for q in pts[:m]:
            c.line_to(*q)
        c.line_to(pts[m - 1][0], y0); c.close_path(); c.set_source(g); c.fill()
    for wdt, al in ((22, 0.15), (9, 1.0)):
        end = draw_path(c, pts, p, wdt, GREEN, al)
    F.glow(c, end[0], end[1], 110, GREEN, 0.9 * (p > 0))
    rgba(c, WHITE); c.arc(end[0], end[1], 12, 0, 2 * math.pi); c.fill()
    label(c, "SHARES BOUGHT FOR $1M", 1300, 260, 30, CYAN, expo((t - 0.3) / 0.5))
    val = 1e6 * (1000 ** p)
    text3d(c, counter(val), 1290, 400, 130, WHITE)
    q = outback((t - d * 0.55) / 0.5)
    if q > 0:
        c.save(); c.translate(1290 + 280, 560); c.scale(q, q); c.translate(-280, -85)
        rgba(c, RED); rrect(c, 0, 0, 560, 170, 20); c.fill()
        font(c, 30, "Inter"); rgba(c, WHITE); c.move_to(30, 55); c.show_text("IF YOU SELL: TAXABLE GAIN")
        text3d(c, "$999M", 30, 142, 84, WHITE, shadow=(0.4, 0.05, 0.1), depth=5)
        c.restore()
    burst(c, 1570, 560, t, d * 0.55, col=RED, seed=5)
    c.restore()
    vign(c)
    wipe(c, t)


def sc_mg_stepup(c, t, d, T, a):
    bg(c, T)
    c.save(); camera(c, t, d, 0.03, (-10, 5))
    glass(c, 250, 420, 340, 480, 1, (0.85, 0.88, 1.0))
    p = ease((t - 0.2) / 1.2)
    draw_path(c, grave_pts(420, 820, 1.4), p, 10, WHITE)
    if p >= 1:
        text3d(c, "RIP", 420, 700, 52, WHITE, ease((t - 1.3) / 0.4), "center", depth=4)
    u = ease((t - 1.5) / 0.9)
    if u > 0:
        F.arrow(c, 640, 690, 640 + 540 * u, 690, 1, GOLD, 9, 1, head=34)
        label(c, "INHERITED", 760, 650, 32, GOLD, u)
    for k in range(3):
        v = outback((t - 2.2 - k * 0.15) / 0.5)
        if v > 0:
            person_icon(c, 1360 + k * 170, 760, 1.4 * v, (BLUE, CYAN, VIOLET)[k], min(1, v))
    q = ease((t - d * 0.35) / 0.9)
    if q > 0:
        bx, by, bw = 1000, 880, 720
        rgba(c, (1, 1, 1), 0.12); rrect(c, bx, by, bw, 50, 25); c.fill()
        basis = 1e6 + (1e9 - 1e6) * q
        g = cairo.LinearGradient(bx, 0, bx + bw, 0)
        g.add_color_stop_rgb(0, *GOLD); g.add_color_stop_rgb(1, 1.0, 0.55, 0.2)
        c.set_source(g); rrect(c, bx, by, max(50, bw * basis / 1e9), 50, 25); c.fill()
        label(c, "COST BASIS RESETS", bx, by - 24, 28, GOLD, 1)
        text3d(c, counter(basis), bx, by + 130, 70, GOLD)
    s = clamp((t - d * 0.7) / 0.35)
    if s > 0:
        c.save(); c.translate(1380, 300); c.rotate(-0.07); sc = 0.4 + 0.6 * outback(s); c.scale(sc, sc)
        rgba(c, GREEN); rrect(c, -340, -90, 680, 180, 22); c.fill()
        font(c, 76); w = c.text_extents("TAXABLE GAIN: $0").x_advance
        c.move_to(-w / 2, 28); c.text_path("TAXABLE GAIN: $0"); rgba(c, BG1); c.fill()
        c.restore()
    burst(c, 1380, 300, t, d * 0.7, col=GREEN, seed=7)
    c.restore()
    vign(c)
    wipe(c, t)





def vignette(c):
    """build.py calls this after every frame; scenes already draw their own vignette."""
    return None
SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
