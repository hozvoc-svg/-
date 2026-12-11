"""The Quiet Money, motion-graphics style (v2): kinetic typography, marker highlights, circle-wipe reveals,
line-drawn icons, morphing numbers and a deep bokeh background. Same navy + gold brand colours."""
import math, random
import cairo
from scenes import W, H, clamp, ease, rgba, rrect, vignette
from short_scenes import hook  # noqa: F401
import finance_scenes as F

BG1 = (0.015, 0.025, 0.06)
GOLD, WHITE, DIM, GREEN, RED, BLUE = F.GOLD, F.WHITE, F.DIM, F.GREEN, F.RED, F.BLUE
_R = random.Random(11)
BOKEH = [(_R.random() * W, _R.random() * H, _R.random() * 120 + 40, _R.random() * 6.28, _R.random()) for _ in range(26)]


def outback(x):
    x = clamp(x)
    k = 1.70158
    x -= 1
    return 1 + x * x * ((k + 1) * x + k)


def expo(x):
    x = clamp(x)
    return 1 - 2 ** (-10 * x) if x < 1 else 1.0


def bg(c, T, accent=GOLD):
    g = cairo.RadialGradient(W * 0.5, H * 0.45, 100, W * 0.5, H * 0.5, 1300)
    g.add_color_stop_rgb(0, 0.07, 0.10, 0.21)
    g.add_color_stop_rgb(1, 0.006, 0.01, 0.03)
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    for x, y, r, ph, k in BOKEH:
        xx = x + 40 * math.sin(T * 0.15 + ph)
        yy = y + 30 * math.cos(T * 0.12 + ph)
        col = accent if k > 0.6 else (0.3, 0.45, 1.0)
        a = 0.035 + 0.03 * (0.5 + 0.5 * math.sin(T * 0.6 + ph))
        gr = cairo.RadialGradient(xx, yy, 0, xx, yy, r)
        gr.add_color_stop_rgba(0, *col, a); gr.add_color_stop_rgba(1, *col, 0)
        c.set_source(gr); c.arc(xx, yy, r, 0, 2 * math.pi); c.fill()


def reveal(c, t, cx=W / 2, cy=H / 2, dur=0.55):
    """Circle-wipe in: everything drawn after this call is clipped to a growing circle."""
    u = expo(t / dur)
    if u >= 1:
        return
    r = 1200 * u
    c.arc(cx, cy, max(r, 1), 0, 2 * math.pi)
    c.clip()


def ring_flash(c, t, cx=W / 2, cy=H / 2, dur=0.55):
    u = clamp(t / dur)
    if 0 < u < 1:
        c.set_line_width(10 * (1 - u)); rgba(c, GOLD, 0.8 * (1 - u))
        c.arc(cx, cy, 1200 * expo(u), 0, 2 * math.pi); c.stroke()


def font(c, size, family="Inter Display Black"):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)


def kinetic(c, words, x, y, size, t, t0=0.0, stagger=0.09, align="center", family="Inter Display Black"):
    """words: [(text, colour, marker?)] — each word rises, scales and un-blurs in; marker words get a gold block wipe."""
    font(c, size, family)
    sp = c.text_extents(" ").x_advance
    ws = [c.text_extents(w).x_advance for w, _, _ in words]
    total = sum(ws) + sp * (len(words) - 1)
    xx = {"center": x - total / 2, "left": x, "right": x - total}[align]
    for k, ((w, col, mark), wd) in enumerate(zip(words, ws)):
        u = clamp((t - t0 - k * stagger) / 0.45)
        if u <= 0:
            xx += wd + sp
            continue
        e = outback(u)
        if mark:
            m = expo((t - t0 - k * stagger - 0.35) / 0.4)
            rgba(c, GOLD, 0.95); rrect(c, xx - 10, y - size * 0.82, (wd + 20) * m, size * 1.02, 8); c.fill()
        for g, al in ((6, 0.12), (3, 0.25), (0, 1.0)):     # fake motion blur trail while it rises
            if u >= 1 and g:
                continue
            c.save()
            c.translate(xx + wd / 2, y + (1 - e) * 60 + g * 6 * (1 - u))
            s = 0.85 + 0.15 * e
            c.scale(s, s)
            c.move_to(-wd / 2, 0); c.text_path(w)
            rgba(c, BG1 if mark and u > 0.7 else col, al * min(1, u * 1.6))
            c.fill()
            c.restore()
        xx += wd + sp
    return total


def draw_path(c, pts, p, width, col, a=1.0):
    """Line-draw animation along a polyline (p = 0..1 of its length)."""
    if p <= 0 or len(pts) < 2:
        return pts[0]
    seg = [math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])]
    target = sum(seg) * clamp(p)
    c.set_line_width(width); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(c, col, a)
    c.move_to(*pts[0])
    acc, end = 0, pts[0]
    for (x1, y1), (x2, y2), L in zip(pts, pts[1:], seg):
        if acc + L >= target:
            f = (target - acc) / L if L else 0
            end = (x1 + (x2 - x1) * f, y1 + (y2 - y1) * f)
            c.line_to(*end)
            break
        c.line_to(x2, y2)
        acc += L
        end = (x2, y2)
    c.stroke()
    return end


def grave_pts(x, y, s):
    pts = [(x - 90 * s, y), (x - 90 * s, y - 150 * s)]
    for k in range(13):
        a = math.pi + k * math.pi / 12
        pts.append((x + 90 * s * math.cos(a), y - 150 * s + 90 * s * math.sin(a)))
    pts += [(x + 90 * s, y), (x - 90 * s, y)]
    return pts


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
    c.save(); reveal(c, t)
    kinetic(c, [("WHEN", WHITE, False), ("YOU", WHITE, False), ("DIE,", WHITE, False)], W / 2, 430, 150, t, 0.3)
    kinetic(c, [("THE", WHITE, False), ("TAX", WHITE, False), ("DISAPPEARS.", WHITE, True)], W / 2, 620, 150, t, 1.6)
    p = expo((t - 3.2) / 0.8)
    if p > 0:
        font(c, 40, "Inter")
        rgba(c, DIM, p)
        s = "THE BIGGEST TAX BREAK IN AMERICA"
        w = c.text_extents(s).x_advance
        c.move_to(W / 2 - w / 2, 760 + 20 * (1 - p)); c.show_text(s)
        F.line(c, W / 2 - 220 * p, 800, W / 2 + 220 * p, 800, 3, GOLD, p)
    c.restore()
    ring_flash(c, t)
    vignette(c)


def sc_mg_growth(c, t, d, T, a):
    bg(c, T)
    c.save(); reveal(c, t, 300, 900)
    x0, y0, x1, y1 = 220, 900, 1180, 230
    F.line(c, x0, y0, x1 + 60, y0, 2, DIM, 0.4)
    pts = []
    for k in range(80):
        u = k / 79
        v = u ** 2.6 + 0.015 * math.sin(k * 1.3) * u
        pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * v))
    p = ease((t - 0.4) / (d * 0.45))
    end = draw_path(c, pts, p, 9, GREEN)
    F.glow(c, end[0], end[1], 90, GREEN, 0.7 * (p > 0))
    rgba(c, WHITE); c.arc(end[0], end[1], 10, 0, 2 * math.pi); c.fill()
    val = 1e6 * (1000 ** p)
    font(c, 120)
    s = counter(val)
    rgba(c, WHITE); c.move_to(1290, 360); c.show_text(s)
    font(c, 34, "Inter"); rgba(c, DIM); c.move_to(1290, 250); c.show_text("SHARES BOUGHT FOR $1M")
    q = expo((t - d * 0.55) / 0.6)
    if q > 0:
        c.save(); c.translate(1290, 470 + 40 * (1 - q))
        rgba(c, RED, 0.15 * q); rrect(c, 0, 0, 560, 170, 18); c.fill()
        rgba(c, RED, q); c.set_line_width(3); rrect(c, 0, 0, 560, 170, 18); c.stroke()
        font(c, 30, "Inter"); rgba(c, DIM, q); c.move_to(30, 55); c.show_text("If you sell: taxable gain")
        font(c, 80); rgba(c, RED, q); c.move_to(30, 140); c.show_text("$999M")
        c.restore()
    c.restore()
    ring_flash(c, t, 300, 900)
    vignette(c)


def sc_mg_stepup(c, t, d, T, a):
    bg(c, T)
    c.save(); reveal(c, t, 420, 700)
    p = ease((t - 0.2) / 1.2)
    draw_path(c, grave_pts(420, 820, 1.4), p, 9, (0.8, 0.84, 0.92))
    if p >= 1:
        font(c, 46); rgba(c, (0.8, 0.84, 0.92), ease((t - 1.3) / 0.4)); c.move_to(380, 700); c.show_text("RIP")
    u = ease((t - 1.5) / 0.9)
    if u > 0:
        F.arrow(c, 600, 690, 600 + 560 * u, 690, 1, GOLD, 7, 1, head=28)
        font(c, 34, "Inter"); rgba(c, GOLD, u); c.move_to(720, 660); c.show_text("INHERITED")
    for k in range(3):
        v = outback((t - 2.2 - k * 0.15) / 0.5)
        if v > 0:
            person_icon(c, 1350 + k * 170, 760, 1.3 * v, (0.55, 0.75, 1.0), min(1, v))
    q = ease((t - d * 0.35) / 0.9)
    if q > 0:
        bx, by, bw = 1080, 860, 760
        rgba(c, (1, 1, 1), 0.08); rrect(c, bx, by, bw, 46, 23); c.fill()
        basis = 1e6 + (1e9 - 1e6) * q
        rgba(c, GOLD); rrect(c, bx, by, max(46, bw * basis / 1e9), 46, 23); c.fill()
        font(c, 32, "Inter"); rgba(c, DIM); c.move_to(bx, by - 18); c.show_text("COST BASIS (what the tax is measured from)")
        font(c, 60); rgba(c, GOLD); c.move_to(bx, by + 120); c.show_text(counter(basis))
    s = clamp((t - d * 0.7) / 0.35)
    if s > 0:
        c.save(); c.translate(1460, 300); c.rotate(-0.08); sc = 0.6 + 0.4 * outback(s); c.scale(sc, sc)
        rgba(c, GREEN, 0.95 * s); c.set_line_width(8); rrect(c, -320, -80, 640, 160, 18); c.stroke()
        font(c, 70); w = c.text_extents("TAXABLE GAIN: $0").x_advance
        rgba(c, GREEN, s); c.move_to(-w / 2, 25); c.show_text("TAXABLE GAIN: $0")
        c.restore()
    c.restore()
    ring_flash(c, t, 420, 700)
    vignette(c)


SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
