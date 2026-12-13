"""The Quiet Money ep. 5 ("Wages vs. wealth"): motion-graphics scenes, variant look.
Variation vs. other episodes: accent = teal with orange secondary, transition = horizontal blinds,
background motif = perspective grid floor + drifting hexagons, text = words drop in with a solid
highlight box on accent words, chapter titles = lower-third bar, layouts lean on stacked bars and 2x2 grids."""
import math, random
import cairo
from scenes import W, H, clamp, ease, rgba, rrect
import finance_scenes as F
from mg_scenes import (outback, expo, mix, font, text3d, glass, draw_path, person_icon, counter, burst,
                       camera, GOLD, WHITE, DIM, GREEN, RED, BLUE, VIOLET)

ACC = (0.10, 0.92, 0.78)          # teal accent
ORA = (1.0, 0.56, 0.16)           # orange secondary
BG1 = (0.02, 0.06, 0.09)
SH = (0.0, 0.12, 0.14)            # text shadow tint
_R = random.Random(55)
HEX = [(_R.random() * W, _R.random() * H * 0.62, _R.random() * 34 + 14, _R.random() * 6.28, _R.random()) for _ in range(18)]


def vignette(c):
    return None


def _hexagon(c, x, y, r, rot):
    for k in range(6):
        a = rot + k * math.pi / 3
        (c.move_to if k == 0 else c.line_to)(x + r * math.cos(a), y + r * math.sin(a))
    c.close_path()


def bg(c, T):
    h = 0.5 + 0.5 * math.sin(T * 0.05)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *mix((0.02, 0.16, 0.22), (0.05, 0.10, 0.26), h))
    g.add_color_stop_rgb(0.62, *mix((0.03, 0.07, 0.13), (0.04, 0.05, 0.15), h))
    g.add_color_stop_rgb(1, 0.01, 0.03, 0.06)
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    for fx, fy, r, col in ((0.18, 0.25, 600, ACC), (0.82, 0.30, 560, ORA), (0.5, 0.05, 480, BLUE)):
        x = fx * W + 160 * math.sin(T * 0.09 + fx * 8)
        y = fy * H + 80 * math.cos(T * 0.08 + fy * 5)
        gr = cairo.RadialGradient(x, y, 0, x, y, r)
        gr.add_color_stop_rgba(0, *col, 0.22); gr.add_color_stop_rgba(1, *col, 0)
        c.set_source(gr); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    # perspective grid floor
    hz = H * 0.66
    c.set_line_width(2)
    for k in range(-14, 15):
        rgba(c, ACC, 0.12)
        c.move_to(W / 2 + k * 40, hz); c.line_to(W / 2 + k * 260, H + 40); c.stroke()
    for k in range(10):
        u = ((k + T * 0.6) % 10) / 10
        y = hz + (H - hz + 40) * u * u
        rgba(c, ACC, 0.04 + 0.16 * u)
        c.move_to(-W, y); c.line_to(2 * W, y); c.stroke()
    gr = cairo.LinearGradient(0, hz - 4, 0, hz + 60)
    gr.add_color_stop_rgba(0, *ACC, 0.35); gr.add_color_stop_rgba(1, *ACC, 0)
    c.set_source(gr); c.rectangle(-W, hz - 4, 3 * W, 64); c.fill()
    # drifting hexagons
    for x, y, r, ph, sp in HEX:
        xx = (x + T * 18 * (0.4 + sp)) % (W + 120) - 60
        yy = y + 24 * math.sin(T * 0.6 + ph)
        c.set_line_width(2.5)
        rgba(c, ORA if sp > 0.6 else ACC, 0.16 + 0.10 * math.sin(T + ph))
        _hexagon(c, xx, yy, r, ph + T * 0.2 * (sp - 0.5)); c.stroke()


def blinds(c, t, dur=0.7, n=8):
    """Horizontal blinds that slide away at the start of a scene (draw last)."""
    if t >= dur + n * 0.03:
        return
    bh = H / n
    for k in range(n):
        u = expo((t - k * 0.03) / dur)
        if u >= 1:
            continue
        rgba(c, ACC if k % 2 == 0 else ORA)
        if k % 2 == 0:
            c.rectangle(W * u, k * bh, W, bh + 1)
        else:
            c.rectangle(-W * u, k * bh, W, bh + 1)
        c.fill()


def vign(c):
    g = cairo.RadialGradient(W / 2, H / 2, 560, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.5)
    c.set_source(g); c.paint()


def tag(c, s, x, y, size=30, col=ACC, a=1.0, align="left"):
    """Solid tag with a notched corner."""
    font(c, size, "Inter")
    w = c.text_extents(s).x_advance
    x0 = x - w / 2 if align == "center" else x
    bx, by, bw, bh = x0 - 20, y - size - 10, w + 40, size + 28
    rgba(c, col, a)
    c.move_to(bx, by); c.line_to(bx + bw - 18, by); c.line_to(bx + bw, by + 18); c.line_to(bx + bw, by + bh)
    c.line_to(bx, by + bh); c.close_path(); c.fill()
    rgba(c, BG1, a); c.move_to(x0, y); c.show_text(s)


def words(c, items, x, y, size, t, t0=0.0, stagger=0.08, align="center"):
    """Kinetic words variant: drop in from above with a squash; accent words get a solid box behind."""
    font(c, size)
    sp = c.text_extents(" ").x_advance
    ws = [c.text_extents(w).x_advance for w, _, _ in items]
    total = sum(ws) + sp * (len(items) - 1)
    xx = {"center": x - total / 2, "left": x, "right": x - total}[align]
    for k, ((w, col, box), wd) in enumerate(zip(items, ws)):
        u = clamp((t - t0 - k * stagger) / 0.4)
        if u > 0:
            e = outback(u, 2.2)
            if box:
                m = expo((t - t0 - k * stagger - 0.15) / 0.35)
                rgba(c, col); c.rectangle(xx - 14, y - size * 0.82, (wd + 28) * m, size * 1.0); c.fill()
                text3d(c, w, xx, y - 60 * (1 - e), size, BG1, min(1, u * 2), shadow=SH, depth=0)
            else:
                text3d(c, w, xx, y - 60 * (1 - e), size, col, min(1, u * 2), shadow=SH, depth=7)
        xx += wd + sp
    return total


def lower_third(c, t, chap):
    if not chap or t > 3.6:
        return
    num, title = (chap.split(" · ") + [""])[:2]
    p = expo((t - 0.2) / 0.5) * (1 - expo((t - 3.0) / 0.5))
    y = H - 210
    font(c, 50)
    w = c.text_extents(title.upper()).x_advance
    rgba(c, BG1, 0.85 * p); c.rectangle(0, y, (260 + w + 60) * p, 110); c.fill()
    rgba(c, ACC, p); c.rectangle(0, y, 200 * p, 110); c.fill()
    rgba(c, ORA, p); c.rectangle(0, y + 106, (260 + w + 60) * p, 6); c.fill()
    text3d(c, f"0{num}", 100, y + 78, 62, BG1, p, "center", depth=0)
    text3d(c, title.upper(), 240, y + 74, 50, WHITE, p, shadow=SH, depth=4)


def frame(fn):
    def scene(c, t, d, T, a):
        bg(c, T)
        c.save()
        camera(c, t, d, 0.045, (-20 * math.cos(len(fn.__name__)), -12))
        fn(c, t, d, T, a)
        c.restore()
        vign(c)
        lower_third(c, t, a.get("chap"))
        blinds(c, t)
    scene.__name__ = fn.__name__
    return scene


def ctext(c, s, x, y, size, col=WHITE, a=1.0, fam="Inter"):
    font(c, size, fam); rgba(c, col, a)
    c.move_to(x - c.text_extents(s).x_advance / 2, y); c.show_text(s)


def ltext(c, s, x, y, size, col=WHITE, a=1.0, fam="Inter"):
    font(c, size, fam); rgba(c, col, a); c.move_to(x, y); c.show_text(s)


def bar(c, x, y, w, h, col, a=1.0, r=14):
    gr = cairo.LinearGradient(x, 0, x + max(w, 1), 0)
    gr.add_color_stop_rgba(0, *col, a); gr.add_color_stop_rgba(1, *mix(col, WHITE, 0.25), a)
    c.set_source(gr); rrect(c, x, y, max(w, 2), h, min(r, h / 2, max(w, 2) / 2)); c.fill()


def _big(v):
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if v >= div:
            return f"${v / div:.0f}{suf}"
    return f"${v:.0f}"


# ---------------------------------------------------------------- long-form scenes
@frame
def sc_w_hook(c, t, d, T, a):
    tag(c, "THE QUIET MONEY  ·  EPISODE 5", W / 2, 250, 30, ORA, expo((t - 0.2) / 0.5), "center")
    words(c, [("YOUR", WHITE, False), ("SALARY", ACC, True)], W / 2 - 450, 470, 92, t, 0.4)
    words(c, [("THEIR", WHITE, False), ("FORTUNE", ORA, True)], W / 2 + 450, 470, 92, t, 1.2)
    for k, (val, col, x, t0) in enumerate(((30, ACC, W / 2 - 450, 1.8), (3, ORA, W / 2 + 450, 2.6))):
        q = ease((t - t0) / 1.0)
        if q > 0:
            text3d(c, f"~{int(round(val * q))}%", x, 700, 190, col, min(1, q * 2), "center", shadow=SH, depth=10)
            ctext(c, "tax on the next dollar" if k == 0 else "tax on a year of growth", x, 780, 36, DIM, min(1, q * 2))
    v = outback((t - 3.4) / 0.4)
    if v > 0:
        c.save(); c.translate(W / 2, 640); c.scale(v, v)
        rgba(c, WHITE); c.arc(0, 0, 70, 0, 2 * math.pi); c.fill()
        font(c, 54); w = c.text_extents("VS").x_advance; c.move_to(-w / 2, 20); c.text_path("VS"); rgba(c, BG1); c.fill()
        c.restore()
    burst(c, W / 2, 640, t, 3.4, col=ORA, seed=51)


@frame
def sc_w_two(c, t, d, T, a):
    tag(c, "SAME $80,000. DIFFERENT TAX.", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    people = (("THE NURSE", "earns $80K in wages", ACC, 15200, "≈ 19%", 0.6),
              ("THE INVESTOR", "earns $80K in long-term gains", ORA, 2400, "≈ 3%", d * 0.4))
    for k, (who, sub, col, tax, pct, t0) in enumerate(people):
        v = outback((t - t0) / 0.5)
        if v <= 0:
            continue
        x, y = 160 + k * 820, 320
        c.save(); c.translate(x + 370, y + 300); c.scale(v, v); c.translate(-370, -300)
        glass(c, 0, 0, 740, 600, 1, col)
        person_icon(c, 110, 210, 1.5, col, 1)
        ltext(c, who, 210, 120, 52, col, 1, "Inter Display Black")
        ltext(c, sub, 210, 175, 30, WHITE)
        q = ease((t - t0 - 0.6) / 1.2)
        bar(c, 50, 300, 640 * 15200 / 16000 * q * tax / 15200, 70, col)
        ltext(c, "federal tax bill", 50, 290, 28, DIM)
        text3d(c, f"${int(tax * q):,}", 50, 480, 110, WHITE, min(1, q * 3), shadow=SH)
        text3d(c, pct, 690, 480, 70, col, min(1, q * 3), "right", shadow=SH, depth=5)
        ltext(c, "of income", 690 - 150, 530, 26, DIM, min(1, q * 3))
        c.restore()
    ctext(c, "2025, single filer, standard deduction, income + payroll tax (rounded)", W / 2, 990, 26, DIM, expo((t - d * 0.6) / 0.5))


@frame
def sc_w_layers(c, t, d, T, a):
    tag(c, "WHAT COMES OUT OF A PAYCHECK", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    layers = (("FEDERAL INCOME TAX", "10% → 37% brackets", ACC, 300),
              ("SOCIAL SECURITY", "6.2% of every dollar (up to the cap)", BLUE, 150),
              ("MEDICARE", "1.45%, no cap at all", VIOLET, 70),
              ("STATE INCOME TAX", "0% to over 13%, by state", GOLD, 130),
              ("EMPLOYER'S HIDDEN SHARE", "another 7.65% you never see", ORA, 190))
    y = 975
    for k, (lab, sub, col, hgt) in enumerate(layers):
        q = outback((t - 0.6 - k * d * 0.11) / 0.5, 1.4)
        if q <= 0:
            break
        h = max(hgt * 0.62, 88)
        y -= h + 10
        c.save(); c.translate(520, y + h / 2); c.scale(1, q); c.translate(-520, -(y + h / 2))
        bar(c, 220, y, 600, h, col, 0.95, 10)
        c.restore()
        ltext(c, lab, 880, y + h / 2 + 4, 40, col, min(1, q), "Inter Display Black")
        ltext(c, sub, 880, y + h / 2 + 46, 28, WHITE, min(1, q))
    ltext(c, "A WAGE", 220, 1030, 44, WHITE, expo((t - 0.4) / 0.5), "Inter Display Black")


@frame
def sc_w_rates(c, t, d, T, a):
    tag(c, "TWO TAX RATE SCHEDULES", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    cols = (("WORK", "ordinary income", ACC, [10, 12, 22, 24, 32, 35, 37], 220),
            ("OWN", "long-term capital gains", ORA, [0, 15, 20], 1060))
    base, top = 900, 380
    for k, (head, sub, col, rates, x0, ) in enumerate(cols):
        t0 = 0.5 + k * d * 0.35
        text3d(c, head, x0, 360, 90, col, expo((t - t0) / 0.4), shadow=SH)
        ltext(c, sub, x0, 410, 30, DIM, expo((t - t0) / 0.4))
        bw = 560 / len(rates) - 14
        for j, r in enumerate(rates):
            q = ease((t - t0 - 0.2 - j * 0.12) / 0.6)
            h = (base - top - 80) * r / 37 * q
            x = x0 + j * (bw + 14)
            bar(c, x, base - max(h, 4), bw, max(h, 4), col, 0.95, 8)
            if q > 0.1:
                ctext(c, f"{r}%", x + bw / 2, base - h - 16, 30 if len(rates) > 4 else 44, WHITE, min(1, q * 2), "Inter Display Black")
    q = expo((t - d * 0.7) / 0.5)
    ctext(c, "+ 3.8% investment tax for high earners   ·   no Social Security or Medicare on gains", W / 2, 980, 28, WHITE, q)


@frame
def sc_w_cap(c, t, d, T, a):
    tag(c, "THE SOCIAL SECURITY CAP", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    x0, x1 = 300, 1700
    months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    for k, m in enumerate(months):
        x = x0 + (x1 - x0) * (k + 0.5) / 12
        ctext(c, m, x, 420, 26, DIM, expo((t - 0.3) / 0.5))
    rows = (("CEO · $10M a year", ORA, 0.0055 * 1.0), ("NURSE · $80K a year", ACC, 1.0))
    for k, (lab, col, stop) in enumerate(rows):
        y = 520 + k * 230
        ltext(c, lab, x0, y - 20, 36, col, expo((t - 0.6 - k * 0.3) / 0.5), "Inter Display Black")
        rgba(c, (1, 1, 1), 0.08); rrect(c, x0, y, x1 - x0, 70, 35); c.fill()
        p = ease((t - 1.0 - k * 0.2) / (d * 0.45))
        if k == 0:
            w = (x1 - x0) * min(p * 12, 1) * (7 / 365)
            bar(c, x0, y, w, 70, col)
            rgba(c, (1, 1, 1), 0.18); rrect(c, x0 + w, y, (x1 - x0 - w) * p, 70, 35); c.fill()
            if p > 0.25:
                q = outback((p - 0.25) / 0.15)
                c.save(); c.translate(x0 + w + 260, y + 35); c.scale(q, q)
                rgba(c, ORA); rrect(c, -220, -34, 440, 68, 34); c.fill()
                font(c, 30, "Inter"); s = "DONE BY ~JANUARY 7"; ww = c.text_extents(s).x_advance; rgba(c, BG1); c.move_to(-ww / 2, 11); c.show_text(s)
                c.restore()
        else:
            bar(c, x0, y, (x1 - x0) * p, 70, col)
    ctext(c, "6.2% stops after about $176,100 of wages (2025). Every dollar above that: 0%.", W / 2, 1000, 30, WHITE, expo((t - d * 0.6) / 0.5))


@frame
def sc_w_buffett(c, t, d, T, a):
    p = expo((t - 0.2) / 0.6)
    c.save(); c.translate(-80 * (1 - p), 0)
    glass(c, 160, 230, 940, 560, p, ORA)
    text3d(c, "“", 200, 420, 240, ORA, p, shadow=SH, depth=0)
    for k, s in enumerate(("My secretary pays a", "higher tax rate", "than I do.")):
        ltext(c, s, 300, 390 + k * 90, 68, WHITE, expo((t - 0.6 - k * 0.25) / 0.4), "Inter Display Black")
    ltext(c, "Warren Buffett, New York Times, 2011", 300, 720, 30, DIM, p)
    c.restore()
    for k, (lab, val, col, t0) in enumerate((("BUFFETT", 17.4, ORA, d * 0.35), ("HIS OFFICE (AVG)", 36.0, ACC, d * 0.5))):
        q = ease((t - t0) / 0.9)
        x = 1260 + k * 300
        h = 520 * val / 40 * q
        bar(c, x, 860 - h, 200, max(h, 2), col, 1, 16)
        if q > 0:
            text3d(c, f"{val * q:.1f}%", x + 100, 840 - h, 58, WHITE, min(1, q * 2), "center", shadow=SH, depth=5)
        ctext(c, lab, x + 100, 910, 28, col, min(1, q * 3), "Inter Display Black")


@frame
def sc_w_dollar(c, t, d, T, a):
    tag(c, "THE $1 SALARY", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    names = ("Mark Zuckerberg", "Steve Jobs", "Larry Page")
    for k, n in enumerate(names):
        q = expo((t - 0.5 - k * 0.25) / 0.4)
        c.save(); c.translate(-60 * (1 - q), 0)
        ltext(c, n, 180, 400 + k * 80, 44, WHITE, q, "Inter Display Black")
        ltext(c, "$1", 640, 400 + k * 80, 44, ACC, q, "Inter Display Black")
        c.restore()
    q = ease((t - d * 0.3) / 0.8)
    x0, base = 1000, 880
    bar(c, x0, base - 6, 150, 6, ACC, max(q, 0.01) if q else 0)
    ctext(c, "SALARY", x0 + 75, base + 50, 30, ACC, q, "Inter Display Black")
    ctext(c, "$1", x0 + 75, base - 30, 44, WHITE, q, "Inter Display Black")
    s = ease((t - d * 0.45) / 1.2)
    h = 560 * s
    bar(c, x0 + 300, base - max(h, 2), 300, max(h, 2), ORA, 1 if s else 0, 16)
    ctext(c, "SHARES THEY OWN", x0 + 450, base + 50, 30, ORA, min(1, s * 3), "Inter Display Black")
    if s > 0:
        text3d(c, _big(1e5 * (1e6 ** s)), x0 + 450, base - h - 30, 72, WHITE, min(1, s * 3), "center", shadow=SH, depth=6)
    ctext(c, "salary: taxed every payday  ·  growth in shares: not taxed until sold", W / 2, 1000, 30, DIM, expo((t - d * 0.65) / 0.5))


@frame
def sc_w_unreal(c, t, d, T, a):
    tag(c, "THE 25 RICHEST AMERICANS, 2014–2018", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    x0, y0, x1, y1 = 200, 880, 1100, 380
    rgba(c, (1, 1, 1), 0.25); c.set_line_width(3); c.move_to(x0, y1 - 40); c.line_to(x0, y0); c.line_to(x1 + 40, y0); c.stroke()
    p = ease((t - 0.6) / (d * 0.4))
    pts = [(x0 + (x1 - x0) * k / 59, y0 - (y0 - y1) * (k / 59) ** 1.4) for k in range(60)]
    draw_path(c, pts, p, 9, ORA)
    low = [(x0 + (x1 - x0) * k / 59, y0 - 17 * k / 59) for k in range(60)]
    draw_path(c, low, p, 9, ACC)
    if p > 0.95:
        ltext(c, "WEALTH GROWTH", x1 - 260, y1 - 30, 30, ORA, 1, "Inter Display Black")
        ltext(c, "TAXES PAID", x1 - 220, y0 - 40, 30, ACC, 1, "Inter Display Black")
    for k, (lab, val, col, t0) in enumerate((("their wealth grew", "+$401B", ORA, d * 0.35),
                                             ("federal income tax paid", "$13.6B", ACC, d * 0.5),
                                             ("\"true tax rate\"", "3.4%", WHITE, d * 0.65))):
        q = outback((t - t0) / 0.5)
        if q > 0:
            c.save(); c.translate(1260, 400 + k * 200); c.scale(q, q)
            text3d(c, val, 0, 0, 100, col, 1, shadow=SH)
            ltext(c, lab, 6, 50, 30, DIM)
            c.restore()
    ctext(c, "Source: ProPublica, \"The Secret IRS Files\" (2021)", W / 2, 1010, 26, DIM, expo((t - d * 0.7) / 0.5))


@frame
def sc_w_carried(c, t, d, T, a):
    tag(c, "CARRIED INTEREST", 160, 250, 34, ORA, expo((t - 0.2) / 0.5))
    cx, cy, r = 520, 620, 230
    p = ease((t - 0.5) / 1.0)
    rgba(c, (1, 1, 1), 0.12); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
    c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.2 * p); c.close_path(); rgba(c, ORA); c.fill()
    text3d(c, f"{int(20 * p)}%", cx, cy + 30, 100, WHITE, p, "center", shadow=SH)
    ctext(c, "of the fund's profits", cx, cy + r + 60, 32, WHITE, p)
    ctext(c, "goes to the managers", cx, cy + r + 105, 32, DIM, p)
    for k, (lab, val, col, t0) in enumerate((("IF TAXED LIKE A SALARY", "up to 37%", ACC, d * 0.35),
                                             ("HOW IT'S OFTEN TAXED", "20% + 3.8%", ORA, d * 0.5))):
        v = outback((t - t0) / 0.5)
        if v > 0:
            c.save(); c.translate(1000, 340 + k * 280); c.scale(v, v)
            glass(c, 0, 0, 760, 220, 1, col)
            ltext(c, lab, 40, 70, 32, col, 1, "Inter Display Black")
            text3d(c, val, 40, 180, 96, WHITE, 1, shadow=SH)
            c.restore()
    ctext(c, "Held over 3 years, it counts as a long-term gain under the 2017 law", W / 2, 1000, 28, DIM, expo((t - d * 0.65) / 0.5))


@frame
def sc_w_why(c, t, d, T, a):
    text3d(c, "WHY IS IT BUILT THIS WAY?", W / 2, 220, 76, WHITE, expo((t - 0.2) / 0.5), "center", shadow=SH)
    tilt = 0.12 * ease((t - d * 0.4) / 1.2) * math.sin(min(1, t / d) * 3.14) - 0.04
    c.save(); c.translate(W / 2, 360); c.rotate(tilt)
    rgba(c, WHITE, 0.8); c.rectangle(-620, -6, 1240, 12); c.fill()
    for sx, col in ((-560, ACC), (560, ORA)):
        c.set_line_width(4); rgba(c, col); c.move_to(sx, 0); c.line_to(sx - 120, 140); c.move_to(sx, 0); c.line_to(sx + 120, 140); c.stroke()
        rrect(c, sx - 160, 140, 320, 20, 10); c.fill()
    c.restore()
    rgba(c, WHITE, 0.8); c.move_to(W / 2 - 50, 520); c.line_to(W / 2 + 50, 520); c.line_to(W / 2, 360); c.close_path(); c.fill()
    sides = (("THE CASE FOR IT", ACC, ["Rewards saving and investing", "Company profits were taxed already", "Part of a 'gain' is just inflation"], 0.6, 200),
             ("THE CASE AGAINST", ORA, ["Work is taxed more than wealth", "Gains can go untaxed for life", "Mostly benefits the very top"], d * 0.45, 1000))
    for k, (head, col, items, t0, x) in enumerate(sides):
        q = expo((t - t0) / 0.5)
        ltext(c, head, x, 620, 44, col, q, "Inter Display Black")
        for j, s in enumerate(items):
            u = expo((t - t0 - 0.3 - j * 0.3) / 0.4)
            rgba(c, col, u); c.rectangle(x, 668 + j * 90, 14, 44); c.fill()
            ltext(c, s, x + 34, 702 + j * 90, 34, WHITE, u)


LESSONS = [("OWN ASSETS", "Wages pay the bills. Assets build wealth."),
           ("HOLD OVER A YEAR", "Short-term gains are taxed like wages."),
           ("USE TAX SHELTERS", "401(k), IRA, Roth IRA, HSA."),
           ("KNOW THE 0% BRACKET", "Low incomes can pay 0% on gains.")]


@frame
def sc_w_lessons(c, t, d, T, a):
    n = a.get("n", 3)
    text3d(c, "WHAT YOU CAN DO", W / 2, 210, 76, WHITE, 1, "center", shadow=SH)
    for k, (head, sub) in enumerate(LESSONS[:n + 1]):
        x, y = 200 + (k % 2) * 780, 290 + (k // 2) * 340
        hi = k == n
        v = outback((t - 0.3) / 0.5) if hi else 1.0
        if v <= 0:
            continue
        c.save(); c.translate(x + 350, y + 140); c.scale(v, v); c.translate(-350, -140)
        if hi:
            rgba(c, ACC); rrect(c, 0, 0, 700, 280, 26); c.fill()
            fg, sc = BG1, BG1
        else:
            glass(c, 0, 0, 700, 280, 0.6, (1, 1, 1))
            fg, sc = WHITE, DIM
        text3d(c, f"0{k + 1}", 40, 100, 70, ORA if not hi else BG1, 1, shadow=SH, depth=0)
        ltext(c, head, 40, 180, 50, fg, 1, "Inter Display Black")
        ltext(c, sub, 40, 235, 32, sc, 1)
        c.restore()


@frame
def sc_w_outro(c, t, d, T, a):
    F.logo(c, W / 2, 320, 140, T, 1, 0.5)
    text3d(c, "THE QUIET MONEY", W / 2, 580, 96, WHITE, expo((t - 0.3) / 0.5), "center", shadow=SH)
    v = outback((t - d * 0.3) / 0.5)
    if v > 0:
        c.save(); c.translate(W / 2, 750); c.scale(v, v)
        rgba(c, (0.9, 0.12, 0.2)); rrect(c, -240, -60, 480, 120, 60); c.fill()
        font(c, 58); w = c.text_extents("SUBSCRIBE").x_advance; rgba(c, WHITE); c.move_to(-w / 2, 20); c.show_text("SUBSCRIBE")
        c.restore()
    ctext(c, "Education only. Not financial advice.", W / 2, 960, 30, DIM, expo((t - d * 0.6) / 0.5))


def thumbnail5(c):
    bg(c, 3.0)
    vign(c)
    # left: wage, right: wealth
    glass(c, 90, 330, 820, 560, 1, ACC)
    glass(c, 1010, 330, 820, 560, 1, ORA)
    ltext(c, "YOUR SALARY", 140, 440, 72, ACC, 1, "Inter Display Black")
    text3d(c, "30%", 130, 760, 250, WHITE, shadow=SH, depth=12)
    ltext(c, "THEIR FORTUNE", 1060, 440, 72, ORA, 1, "Inter Display Black")
    text3d(c, "3%", 1110, 760, 250, WHITE, shadow=SH, depth=12)
    rgba(c, WHITE); c.arc(W / 2, 610, 90, 0, 2 * math.pi); c.fill()
    font(c, 72); w = c.text_extents("VS").x_advance; c.move_to(W / 2 - w / 2, 636); c.text_path("VS"); rgba(c, BG1); c.fill()
    rgba(c, ORA); c.rectangle(0, 80, W, 170); c.fill()
    font(c, 110); s = "WHO PAYS MORE TAX?"; w = c.text_extents(s).x_advance
    c.move_to(W / 2 - w / 2, 205); c.text_path(s); rgba(c, BG1); c.fill()


SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
