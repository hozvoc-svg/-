"""The Quiet Money ep. 4 ("The death loophole"): motion-graphics scenes, variant look.
Variation vs. other episodes: accent = magenta, transitions = iris (circle) reveal with ring,
background motif = flowing line waves + rising particles, labels = outlined pills, layouts lean left/right splits."""
import math, random
import cairo
from scenes import W, H, clamp, ease, rgba, rrect
from short_scenes import hook  # noqa: F401
import finance_scenes as F
from mg_scenes import (outback, expo, mix, font, text3d, glass, draw_path, grave_pts, person_icon, counter, burst,
                       camera, GOLD, WHITE, DIM, GREEN, RED, BLUE, VIOLET)

ACC = (1.0, 0.30, 0.70)          # magenta accent for this episode
BG1 = (0.04, 0.02, 0.10)
_R = random.Random(44)
PARTS = [(_R.random() * W, _R.random() * H, _R.random() * 3 + 1.5, _R.random(), _R.random() * 6.28) for _ in range(70)]


def vignette(c):
    return None


def bg(c, T):
    h = 0.5 + 0.5 * math.sin(T * 0.06)
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, *mix((0.20, 0.04, 0.26), (0.10, 0.05, 0.30), h))
    g.add_color_stop_rgb(1, *mix((0.03, 0.02, 0.10), (0.02, 0.03, 0.12), h))
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    for fx, fy, r, col in ((0.15, 0.2, 560, ACC), (0.85, 0.75, 600, VIOLET), (0.6, 0.15, 420, BLUE)):
        x = fx * W + 140 * math.sin(T * 0.1 + fx * 9)
        y = fy * H + 100 * math.cos(T * 0.09 + fy * 4)
        gr = cairo.RadialGradient(x, y, 0, x, y, r)
        gr.add_color_stop_rgba(0, *col, 0.28); gr.add_color_stop_rgba(1, *col, 0)
        c.set_source(gr); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    # flowing line waves
    for k in range(7):
        col = ACC if k % 2 else GOLD
        rgba(c, col, 0.10 + 0.03 * (k % 3))
        c.set_line_width(2.2)
        base = 180 + k * 130
        c.move_to(-20, base)
        for x in range(0, W + 41, 40):
            y = base + 38 * math.sin(x * 0.004 + T * (0.5 + k * 0.07) + k) + 18 * math.sin(x * 0.011 - T * 0.3)
            c.line_to(x, y)
        c.stroke()
    # rising particles
    for x, y, r, sp, ph in PARTS:
        yy = (y - T * 40 * (0.3 + sp)) % (H + 40) - 20
        rgba(c, WHITE if sp > 0.5 else ACC, 0.25 + 0.25 * math.sin(T * 2 + ph))
        c.arc(x + 12 * math.sin(T * 0.7 + ph), yy, r, 0, 2 * math.pi); c.fill()


def iris(c, t, cx=W / 2, cy=H / 2, dur=0.6):
    """Iris-in reveal: clip to a growing circle (call before drawing content)."""
    u = expo(t / dur)
    if u < 1:
        c.arc(cx, cy, max(1, 1250 * u), 0, 2 * math.pi)
        c.clip()


def iris_ring(c, t, cx=W / 2, cy=H / 2, dur=0.6):
    u = clamp(t / dur)
    if 0 < u < 1:
        for k, col in enumerate((ACC, GOLD)):
            r = 1250 * expo(u) - k * 40
            if r > 0:
                c.set_line_width(14 * (1 - u)); rgba(c, col, 1 - u); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()


def vign(c):
    g = cairo.RadialGradient(W / 2, H / 2, 520, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.5)
    c.set_source(g); c.paint()


def pill(c, s, x, y, size=30, col=ACC, a=1.0, align="left"):
    font(c, size, "Inter")
    w = c.text_extents(s).x_advance
    x0 = x - w / 2 if align == "center" else x
    c.set_line_width(3); rgba(c, col, a); rrect(c, x0 - 18, y - size - 8, w + 36, size + 26, (size + 26) / 2); c.stroke()
    rgba(c, WHITE, a); c.move_to(x0, y); c.show_text(s)


def words(c, items, x, y, size, t, t0=0.0, stagger=0.07, align="center"):
    """Kinetic words variant: slide in from the left with a magenta underline swipe on accent words."""
    font(c, size)
    sp = c.text_extents(" ").x_advance
    ws = [c.text_extents(w).x_advance for w, _, _ in items]
    total = sum(ws) + sp * (len(items) - 1)
    xx = {"center": x - total / 2, "left": x, "right": x - total}[align]
    for k, ((w, col, under), wd) in enumerate(zip(items, ws)):
        u = clamp((t - t0 - k * stagger) / 0.45)
        if u > 0:
            e = outback(u, 1.4)
            text3d(c, w, xx - 70 * (1 - e), y, size, col, min(1, u * 2), shadow=(0.18, 0.02, 0.18), depth=7)
            if under:
                m = expo((t - t0 - k * stagger - 0.3) / 0.4)
                rgba(c, ACC); rrect(c, xx, y + 14, wd * m, 14, 7); c.fill()
        xx += wd + sp
    return total


def chapter_card(c, t, chap):
    """Big chapter number + title that sweeps in for the first ~3 s of a chapter."""
    if not chap or t > 3.2:
        return
    num, title = (chap.split(" · ") + [""])[:2]
    p = expo((t - 0.1) / 0.5) * (1 - expo((t - 2.6) / 0.5))
    c.save(); c.translate(-60 * (1 - p), 0)
    rgba(c, ACC, 0.95 * p); rrect(c, 70, 60, 120, 120, 24); c.fill()
    text3d(c, num, 130, 150, 80, WHITE, p, "center", depth=0)
    text3d(c, title.upper(), 215, 140, 50, WHITE, p, shadow=(0.18, 0.02, 0.18), depth=5)
    c.restore()


def frame(fn):
    """Wrap a scene: background, camera drift, iris reveal, content, vignette."""
    def scene(c, t, d, T, a):
        bg(c, T)
        c.save()
        camera(c, t, d, 0.05, (25 * math.sin(len(fn.__name__)), -15))
        c.save(); iris(c, t)
        fn(c, t, d, T, a)
        c.restore()
        c.restore()
        iris_ring(c, t)
        vign(c)
        chapter_card(c, t, a.get("chap"))
    scene.__name__ = fn.__name__
    return scene


# ---------------------------------------------------------------- long-form scenes
@frame
def sc_d_hook(c, t, d, T, a):
    pill(c, "THE QUIET MONEY  ·  EPISODE 4", W / 2, 300, 30, GOLD, expo((t - 0.2) / 0.5), "center")
    words(c, [("THE", WHITE, False), ("ONLY", WHITE, False), ("TAX", WHITE, False), ("BREAK", WHITE, False)], W / 2, 480, 140, t, 0.4)
    words(c, [("YOU", WHITE, False), ("GET", WHITE, False), ("BY", WHITE, False), ("DYING.", ACC, True)], W / 2, 660, 140, t, 1.4)
    burst(c, W / 2 + 420, 610, t, 2.1, col=ACC, seed=11)


@frame
def sc_d_basis(c, t, d, T, a):
    pill(c, "WHAT IS 'COST BASIS'?", 160, 270, 34, GOLD, expo((t - 0.2) / 0.5))
    base = 880
    for k, (lab, val, col, x, t0) in enumerate((("WHAT YOU PAID", 100, BLUE, 520, 0.6), ("WHAT YOU SELL FOR", 600, ACC, 1000, 1.4))):
        q = ease((t - t0) / 1.0)
        h = 560 * val / 600 * q
        gr = cairo.LinearGradient(0, base - h, 0, base)
        gr.add_color_stop_rgb(0, *col); gr.add_color_stop_rgb(1, *mix(col, (0, 0, 0), 0.5))
        c.set_source(gr); rrect(c, x - 110, base - h, 220, max(h, 1), 16); c.fill()
        if q > 0.05:
            text3d(c, f"${int(val * q)}K", x, base - h - 30, 70, WHITE, q, "center")
        font(c, 30, "Inter"); rgba(c, DIM, q); w = c.text_extents(lab).x_advance; c.move_to(x - w / 2, base + 50); c.show_text(lab)
    g = ease((t - d * 0.45) / 0.8)
    if g > 0:
        x = 1240
        F.line(c, x, base - 560, x, base - 560 + 466 * g, 8, GOLD)
        F.line(c, x - 20, base - 560, x + 20, base - 560, 8, GOLD, g)
        text3d(c, "GAIN", x + 50, base - 380, 60, GOLD, g)
        text3d(c, "$500K", x + 50, base - 300, 90, GOLD, g)
        font(c, 30, "Inter"); rgba(c, WHITE, g); c.move_to(x + 50, base - 240); c.show_text("this is what gets taxed")


@frame
def sc_d_growth(c, t, d, T, a):
    x0, y0, x1, y1 = 180, 900, 1100, 240
    glass(c, 130, 170, 1030, 790, 1, ACC)
    pts = [(x0 + (x1 - x0) * k / 89, y0 - (y0 - y1) * ((k / 89) ** 2.5 + 0.012 * math.sin(k * 1.4) * k / 89)) for k in range(90)]
    p = ease((t - 0.4) / (d * 0.45))
    m = max(2, int(90 * p))
    if p > 0:
        gr = cairo.LinearGradient(0, y1, 0, y0)
        gr.add_color_stop_rgba(0, *ACC, 0.45); gr.add_color_stop_rgba(1, *ACC, 0)
        c.move_to(x0, y0)
        for q in pts[:m]:
            c.line_to(*q)
        c.line_to(pts[m - 1][0], y0); c.close_path(); c.set_source(gr); c.fill()
    end = draw_path(c, pts, p, 9, WHITE)
    F.glow(c, end[0], end[1], 110, ACC, 0.9 * (p > 0))
    pill(c, "BOUGHT FOR $1M", 1260, 260, 30, GOLD, expo((t - 0.3) / 0.5))
    text3d(c, counter(1e6 * (1000 ** p)), 1250, 400, 130, WHITE, shadow=(0.18, 0.02, 0.18))
    q = outback((t - d * 0.6) / 0.5)
    if q > 0:
        c.save(); c.translate(1250 + 290, 560); c.scale(q, q); c.translate(-290, -85)
        rgba(c, RED); rrect(c, 0, 0, 580, 170, 20); c.fill()
        font(c, 30, "Inter"); rgba(c, WHITE); c.move_to(30, 55); c.show_text("SELL IT ALIVE: TAXABLE GAIN")
        text3d(c, "$999M", 30, 142, 84, WHITE, shadow=(0.4, 0.05, 0.1), depth=5)
        c.restore()
    burst(c, 1540, 560, t, d * 0.6, col=RED, seed=13)


@frame
def sc_d_reset(c, t, d, T, a):
    glass(c, 210, 400, 360, 500, 1, WHITE)
    p = ease((t - 0.2) / 1.2)
    draw_path(c, grave_pts(390, 820, 1.4), p, 10, WHITE)
    if p >= 1:
        text3d(c, "RIP", 390, 700, 52, WHITE, ease((t - 1.3) / 0.4), "center", depth=4)
    u = ease((t - 1.5) / 0.9)
    if u > 0:
        F.arrow(c, 620, 690, 620 + 520 * u, 690, 1, ACC, 9, 1, head=34)
        pill(c, "INHERITED", 730, 650, 30, ACC, u)
    for k in range(3):
        v = outback((t - 2.1 - k * 0.15) / 0.5)
        if v > 0:
            person_icon(c, 1320 + k * 170, 760, 1.4 * v, (ACC, GOLD, VIOLET)[k], min(1, v))
    q = ease((t - d * 0.35) / 0.9)
    if q > 0:
        bx, by, bw = 1000, 880, 720
        rgba(c, (1, 1, 1), 0.12); rrect(c, bx, by, bw, 50, 25); c.fill()
        b = 1e6 + (1e9 - 1e6) * q
        gr = cairo.LinearGradient(bx, 0, bx + bw, 0)
        gr.add_color_stop_rgb(0, *ACC); gr.add_color_stop_rgb(1, *GOLD)
        c.set_source(gr); rrect(c, bx, by, max(50, bw * b / 1e9), 50, 25); c.fill()
        pill(c, "NEW COST BASIS", bx, by - 24, 26, GOLD, 1)
        text3d(c, counter(b), bx, by + 130, 70, GOLD, shadow=(0.18, 0.02, 0.18))
    s = clamp((t - d * 0.7) / 0.35)
    if s > 0:
        c.save(); c.translate(1360, 300); c.rotate(0.05); sc = 0.4 + 0.6 * outback(s); c.scale(sc, sc)
        rgba(c, GREEN); rrect(c, -380, -90, 760, 180, 90); c.fill()
        font(c, 64); w = c.text_extents("TAXABLE GAIN: $0").x_advance
        c.move_to(-w / 2, 24); c.text_path("TAXABLE GAIN: $0"); rgba(c, BG1); c.fill()
        c.restore()
    burst(c, 1360, 300, t, d * 0.7, col=GREEN, seed=17)


@frame
def sc_d_law(c, t, d, T, a):
    p = ease((t - 0.2) / 0.8)
    c.save(); c.translate(560, 560); c.rotate(-0.05)
    rgba(c, (0.97, 0.96, 0.92), p); rrect(c, -300, -380, 600, 760, 16); c.fill()
    font(c, 40); rgba(c, (0.1, 0.1, 0.2), p); c.move_to(-250, -290); c.show_text("INTERNAL REVENUE CODE")
    font(c, 76); rgba(c, ACC, p); c.move_to(-250, -180); c.show_text("§ 1014")
    for k in range(9):
        q = ease((t - 0.8 - k * 0.12) / 0.4)
        F.line(c, -250, -90 + k * 52, -250 + (480 - (k % 3) * 70) * q, -90 + k * 52, 7, (0.7, 0.7, 0.75), p)
    hl = expo((t - d * 0.4) / 0.6)
    rgba(c, GOLD, 0.45 * p); c.rectangle(-262, -10, 520 * hl, 70); c.fill()
    c.restore()
    words(c, [("BASIS", WHITE, False), ("=", GOLD, False), ("VALUE", WHITE, False)], 1350, 470, 100, t, d * 0.3)
    words(c, [("AT", WHITE, False), ("DEATH", ACC, True)], 1350, 600, 100, t, d * 0.45)
    font(c, 34, "Inter"); rgba(c, DIM, expo((t - d * 0.6) / 0.5)); s = "written into US tax law for over 100 years"
    c.move_to(1350 - c.text_extents(s).x_advance / 2, 720); c.show_text(s)


@frame
def sc_d_estate(c, t, d, T, a):
    pill(c, "BUT ISN'T THERE AN ESTATE TAX?", 160, 270, 34, GOLD, expo((t - 0.2) / 0.5))
    text3d(c, "40%", 200, 430, 200, ACC, ease((t - 0.5) / 0.6), shadow=(0.18, 0.02, 0.18))
    font(c, 40, "Inter"); rgba(c, WHITE, ease((t - 0.8) / 0.5)); c.move_to(210, 500); c.show_text("top estate tax rate")
    q = ease((t - d * 0.3) / 0.8)
    text3d(c, f"${15 * q:.0f}M", 200, 720, 150, GOLD, q, shadow=(0.18, 0.02, 0.18))
    font(c, 40, "Inter"); rgba(c, WHITE, q); c.move_to(210, 790); c.show_text("tax-free per person (2026)")
    rgba(c, DIM, q); c.move_to(210, 845); c.show_text("about $30M for a married couple")
    # 400 dots = estates; only one or two pay
    n = int(400 * ease((t - d * 0.5) / 1.2))
    for k in range(n):
        x, y = 1080 + (k % 20) * 36, 260 + (k // 20) * 34
        hit = k in (137, 333)
        rgba(c, ACC if hit else (1, 1, 1), 1 if hit else 0.35)
        c.arc(x, y, 12 if hit else 9, 0, 2 * math.pi); c.fill()
    if n >= 400:
        font(c, 34, "Inter"); rgba(c, WHITE); c.move_to(1080, 980); c.show_text("Only a tiny fraction of estates ever pay it")


@frame
def sc_d_timeline(c, t, d, T, a):
    pill(c, "WHY HASN'T ANYONE CLOSED IT?", 160, 270, 34, GOLD, expo((t - 0.2) / 0.5))
    y = 560
    p = ease((t - 0.4) / (d * 0.5))
    F.line(c, 160, y, 160 + 1600 * p, y, 6, (1, 1, 1), 0.5)
    evs = [(1976, "Congress passes 'carryover basis'", "repealed before it ever took effect", RED),
           (2010, "Estate tax disappears for one year", "heirs could pick a carryover basis instead", GOLD),
           (2021, "Plan to end the step-up above $1M", "never became law", ACC)]
    for k, (yr, l1, l2, col) in enumerate(evs):
        x = 360 + k * 600
        q = outback((t - 0.8 - k * d * 0.22) / 0.5)
        if q <= 0:
            continue
        c.save(); c.translate(x, y); c.scale(q, q)
        rgba(c, col); c.arc(0, 0, 26, 0, 2 * math.pi); c.fill()
        rgba(c, WHITE); c.arc(0, 0, 10, 0, 2 * math.pi); c.fill()
        c.restore()
        text3d(c, str(yr), x, y - 70, 90, col, min(1, q), "center", shadow=(0.18, 0.02, 0.18))
        font(c, 25, "Inter"); rgba(c, WHITE, min(1, q))
        for j, s in enumerate((l1, l2)):
            rgba(c, WHITE if j == 0 else DIM, min(1, q))
            c.move_to(x - c.text_extents(s).x_advance / 2, y + 90 + j * 46); c.show_text(s)


@frame
def sc_d_house(c, t, d, T, a):
    pill(c, "IT WORKS FOR NORMAL FAMILIES TOO", 160, 270, 34, GOLD, expo((t - 0.2) / 0.5))
    hx, hy, s = 420, 760, 2.2
    pts = [(hx - 120 * s, hy), (hx - 120 * s, hy - 110 * s), (hx, hy - 200 * s), (hx + 120 * s, hy - 110 * s), (hx + 120 * s, hy), (hx - 120 * s, hy)]
    draw_path(c, pts, ease((t - 0.3) / 1.2), 10, WHITE)
    q = ease((t - 1.0) / 1.2)
    text3d(c, f"${100 + int(500 * q)}K", hx, hy - 120, 80, GOLD, q, "center", shadow=(0.18, 0.02, 0.18))
    font(c, 30, "Inter"); rgba(c, DIM, q); s1 = "bought in 1985 for $100K"; c.move_to(hx - c.text_extents(s1).x_advance / 2, hy + 60); c.show_text(s1)
    for k, (head, sub, val, col, t0) in enumerate((("GIFTED WHILE ALIVE", "kids keep the old $100K basis", "$500K gain", RED, d * 0.35),
                                                    ("INHERITED", "basis steps up to $600K", "$0 gain", GREEN, d * 0.55))):
        v = outback((t - t0) / 0.5)
        if v <= 0:
            continue
        x, y = 900 + k * 470, 360
        c.save(); c.translate(x + 210, y + 230); c.scale(v, v); c.translate(-210, -230)
        glass(c, 0, 0, 420, 460, 1, col)
        font(c, 34); rgba(c, col); c.move_to(30, 70); c.show_text(head)
        font(c, 28, "Inter"); rgba(c, WHITE); c.move_to(30, 130); c.show_text(sub)
        text3d(c, val, 210, 330, 60, col, 1, "center", shadow=(0.1, 0.02, 0.1))
        c.restore()


@frame
def sc_d_playbook(c, t, d, T, a):
    nodes = [("BUY", (W / 2, 260), GOLD), ("BORROW", (W / 2 + 460, 760), VIOLET), ("DIE", (W / 2 - 460, 760), ACC)]
    for k in range(3):
        (_, (x1, y1), _), (_, (x2, y2), _) = nodes[k], nodes[(k + 1) % 3]
        u = ease((t - 0.5 - k * 0.5) / 0.6)
        F.arrow(c, x1 + (x2 - x1) * 0.25, y1 + (y2 - y1) * 0.25, x1 + (x2 - x1) * (0.25 + 0.5 * u), y1 + (y2 - y1) * (0.25 + 0.5 * u), 1, WHITE, 6, 0.8 * (u > 0))
    for k, (lab, (x, y), col) in enumerate(nodes):
        v = outback((t - k * 0.5) / 0.5)
        if v > 0:
            c.save(); c.translate(x, y); c.scale(v, v)
            rgba(c, col); rrect(c, -170, -75, 340, 150, 75); c.fill()
            font(c, 62); w = c.text_extents(lab).x_advance; c.move_to(-w / 2, 22); c.text_path(lab); rgba(c, BG1); c.fill()
            c.restore()
    q = expo((t - d * 0.5) / 0.6)
    text3d(c, "≈ $0", W / 2, 640, 130, GREEN, q, "center", shadow=(0.02, 0.15, 0.06))
    font(c, 34, "Inter"); rgba(c, WHITE, q); s = "income tax on a lifetime of growth"; c.move_to(W / 2 - c.text_extents(s).x_advance / 2, 700); c.show_text(s)


@frame
def sc_d_debate(c, t, d, T, a):
    text3d(c, "FAIR OR NOT?", W / 2, 230, 90, WHITE, expo((t - 0.2) / 0.5), "center", shadow=(0.18, 0.02, 0.18))
    cols = (("KEEP IT", GREEN, ["Avoids taxing families twice", "Old purchase records get lost", "Protects farms & small firms"], 0.4),
            ("END IT", ACC, ["Gains are never taxed at all", "Mostly helps the very rich", "Costs tens of billions a year"], d * 0.45))
    for k, (head, col, items, t0) in enumerate(cols):
        v = outback((t - t0) / 0.5)
        if v <= 0:
            continue
        x = 260 + k * 720
        c.save(); c.translate(x + 330, 620); c.scale(v, v); c.translate(-330, -320)
        glass(c, 0, 0, 660, 640, 1, col)
        font(c, 56); rgba(c, col); c.move_to(40, 90); c.show_text(head)
        for j, it in enumerate(items):
            q = expo((t - t0 - 0.4 - j * 0.35) / 0.4)
            rgba(c, col, q); c.arc(60, 190 + j * 130, 12, 0, 2 * math.pi); c.fill()
            font(c, 34, "Inter"); rgba(c, WHITE, q); c.move_to(90, 202 + j * 130); c.show_text(it)
        c.restore()


LESSONS = ["Holding beats selling for long-term gains",
           "Gifting appreciated assets can cost your heirs",
           "Keep records of what you paid (your basis)",
           "Big estates? Talk to an estate lawyer early"]


@frame
def sc_d_lessons(c, t, d, T, a):
    n = a.get("n", 3)
    text3d(c, "WHAT YOU CAN USE", W / 2, 200, 76, WHITE, 1, "center", shadow=(0.18, 0.02, 0.18))
    for k, s in enumerate(LESSONS[:n + 1]):
        p = expo((t - 0.3) / 0.5) if k == n else 1.0
        y = 300 + k * 150
        hi = k == n
        c.save(); c.translate(80 * (1 - p), 0)
        if hi:
            glass(c, 300, y - 10, 1320, 115, p, ACC)
        rgba(c, ACC if hi else (1, 1, 1), p if hi else 0.3); c.arc(380, y + 47, 34, 0, 2 * math.pi); c.fill()
        font(c, 44); rgba(c, BG1 if hi else WHITE, p); c.move_to(366, y + 63); c.show_text(str(k + 1))
        font(c, 48 if hi else 40, "Inter Display Black" if hi else "Inter")
        rgba(c, WHITE, p if hi else 0.55); c.move_to(450, y + 66); c.show_text(s)
        c.restore()


@frame
def sc_d_outro(c, t, d, T, a):
    F.logo(c, W / 2, 330, 140, T, 1, 0.5)
    text3d(c, "THE QUIET MONEY", W / 2, 590, 96, WHITE, expo((t - 0.3) / 0.5), "center", shadow=(0.18, 0.02, 0.18))
    v = outback((t - d * 0.3) / 0.5)
    if v > 0:
        c.save(); c.translate(W / 2, 760); c.scale(v, v)
        rgba(c, (0.9, 0.12, 0.2)); rrect(c, -240, -60, 480, 120, 60); c.fill()
        font(c, 58); w = c.text_extents("SUBSCRIBE").x_advance; rgba(c, WHITE); c.move_to(-w / 2, 20); c.show_text("SUBSCRIBE")
        c.restore()
    font(c, 30, "Inter"); rgba(c, DIM, expo((t - d * 0.6) / 0.5)); s = "Education only. Not financial advice."
    c.move_to(W / 2 - c.text_extents(s).x_advance / 2, 1000); c.show_text(s)


def thumbnail4(c):
    bg(c, 2.0)
    vign(c)
    glass(c, 1180, 260, 520, 640, 1, ACC)
    draw_path(c, grave_pts(1440, 800, 2.0), 1, 14, WHITE)
    text3d(c, "$0", 1440, 640, 150, GREEN, 1, "center", shadow=(0.02, 0.15, 0.06))
    text3d(c, "THE DEATH", 90, 360, 170, WHITE, shadow=(0.18, 0.02, 0.18), depth=10)
    text3d(c, "LOOPHOLE", 90, 540, 170, ACC, shadow=(0.18, 0.02, 0.18), depth=10)
    rgba(c, GOLD); rrect(c, 90, 600, 900, 130, 24); c.fill()
    font(c, 96); c.move_to(120, 700); c.text_path("WORTH BILLIONS"); rgba(c, BG1); c.fill()


# ---------------------------------------------------------------- Shorts (central 9:16 column, x 656..1264)
CX = W / 2


@frame
def sc_dv_hook(c, t, d, T, a):
    words(c, [("THE", WHITE, False), ("BIGGEST", WHITE, False)], CX, 400, 66, t, 0.2)
    words(c, [("TAX", WHITE, False), ("BREAK", WHITE, False)], CX, 485, 66, t, 0.5)
    words(c, [("ONLY", WHITE, False), ("WORKS", WHITE, False)], CX, 570, 66, t, 0.9)
    words(c, [("WHEN", WHITE, False), ("YOU", WHITE, False), ("DIE.", ACC, True)], CX, 655, 66, t, 1.3)
    burst(c, CX, 630, t, 1.8, col=ACC, seed=21)


@frame
def sc_dv_growth(c, t, d, T, a):
    x0, y0, x1, y1 = 690, 820, 1230, 480
    pts = [(x0 + (x1 - x0) * k / 59, y0 - (y0 - y1) * (k / 59) ** 2.5) for k in range(60)]
    p = ease((t - 0.3) / (d * 0.5))
    end = draw_path(c, pts, p, 8, WHITE)
    F.glow(c, end[0], end[1], 80, ACC, 0.9 * (p > 0))
    text3d(c, counter(1e6 * (1000 ** p)), CX, 420, 90, WHITE, 1, "center", shadow=(0.18, 0.02, 0.18))
    q = outback((t - d * 0.6) / 0.5)
    if q > 0:
        c.save(); c.translate(CX, 760); c.scale(q, q)
        rgba(c, RED); rrect(c, -260, -55, 520, 110, 55); c.fill()
        font(c, 46); s = "TAX ON $999M"; w = c.text_extents(s).x_advance; rgba(c, WHITE); c.move_to(-w / 2, 16); c.show_text(s)
        c.restore()


@frame
def sc_dv_reset(c, t, d, T, a):
    draw_path(c, grave_pts(CX, 640, 1.2), ease((t - 0.2) / 1.0), 9, WHITE)
    v = outback((t - 1.2) / 0.5)
    for k in range(3):
        if v > 0:
            person_icon(c, CX - 150 + k * 150, 770, 1.0 * v, (ACC, GOLD, VIOLET)[k], min(1, v))
    s = clamp((t - d * 0.55) / 0.35)
    if s > 0:
        c.save(); c.translate(CX, 420); c.rotate(-0.05); sc = 0.4 + 0.6 * outback(s); c.scale(sc, sc)
        rgba(c, GREEN); rrect(c, -270, -60, 540, 120, 60); c.fill()
        font(c, 54); w = c.text_extents("TAX: $0").x_advance; c.move_to(-w / 2, 20); c.text_path("TAX: $0"); rgba(c, BG1); c.fill()
        c.restore()
    burst(c, CX, 420, t, d * 0.55, col=GREEN, seed=23)


@frame
def sc_dv_house(c, t, d, T, a):
    hx, hy, s = CX, 640, 1.3
    pts = [(hx - 120 * s, hy), (hx - 120 * s, hy - 110 * s), (hx, hy - 200 * s), (hx + 120 * s, hy - 110 * s), (hx + 120 * s, hy), (hx - 120 * s, hy)]
    draw_path(c, pts, ease((t - 0.2) / 1.0), 9, WHITE)
    q = ease((t - 0.8) / 1.0)
    text3d(c, f"${100 + int(500 * q)}K", hx, hy - 90, 64, GOLD, q, "center")
    v = outback((t - d * 0.5) / 0.5)
    if v > 0:
        c.save(); c.translate(CX, 750); c.scale(v, v)
        rgba(c, ACC); rrect(c, -270, -50, 540, 100, 50); c.fill()
        font(c, 40); s2 = "HEIRS: $0 GAIN"; w = c.text_extents(s2).x_advance; rgba(c, WHITE); c.move_to(-w / 2, 14); c.show_text(s2)
        c.restore()


@frame
def sc_dv_logo(c, t, d, T, a):
    F.logo(c, CX, 560, 120, T, 1, 0.5)
    text3d(c, "THE QUIET", CX, 780, 70, WHITE, expo((t - 0.2) / 0.5), "center")
    text3d(c, "MONEY", CX, 860, 70, GOLD, expo((t - 0.3) / 0.5), "center")


SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
