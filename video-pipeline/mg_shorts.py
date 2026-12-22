"""The Quiet Money — motion-graphics Shorts kit. Every Short picks its own THEME (accent colour, background motif,
transition) so no two look alike. Scenes draw in the central 9:16 column (x 656..1264) of the 1920x1080 canvas;
build.py (VERTICAL_FILL) scales that column to 1080x1920. Content stays in y 300..790 (hook above, captions below).

Episodes configure:  import mg_shorts; mg_shorts.THEME.update(acc=..., motif="shapes"|"waves"|"grid"|"rays", trans="wipe"|"iris"|"blinds"|"zoom")
"""
import math, random
import cairo
from scenes import W, H, clamp, ease, rgba, rrect
from short_scenes import hook  # noqa: F401
import finance_scenes as F
import mg_scenes as M
import mg_ep4 as E4
from mg_scenes import outback, expo, mix, font, text3d, glass, draw_path, person_icon, counter, burst, GOLD, WHITE, DIM, GREEN, RED, BLUE, VIOLET, CYAN

THEME = dict(acc=CYAN, motif="shapes", trans="wipe", seed=1)
CX = W / 2
L, R = 690, 1230          # usable column edges
BG1 = (0.03, 0.03, 0.10)


def vignette(c):
    return None


def _grid_bg(c, T):
    acc = THEME["acc"]
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *mix((0.03, 0.06, 0.20), acc, 0.18)); g.add_color_stop_rgb(1, 0.01, 0.02, 0.07)
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    c.set_line_width(1.5); rgba(c, acc, 0.16)
    hz = 520
    for k in range(-14, 15):                       # perspective floor grid scrolling towards the viewer
        c.move_to(CX + k * 30, hz); c.line_to(CX + k * 260, H + 50)
    off = (T * 0.6) % 1
    for j in range(12):
        y = hz + (H - hz) * ((j + off) / 12) ** 2
        c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    gr = cairo.RadialGradient(CX, hz, 0, CX, hz, 500)
    gr.add_color_stop_rgba(0, *acc, 0.35); gr.add_color_stop_rgba(1, *acc, 0)
    c.set_source(gr); c.arc(CX, hz, 500, 0, 2 * math.pi); c.fill()


def _rays_bg(c, T):
    acc = THEME["acc"]
    g = cairo.RadialGradient(CX, 560, 50, CX, 560, 1100)
    g.add_color_stop_rgb(0, *mix((0.10, 0.06, 0.25), acc, 0.25)); g.add_color_stop_rgb(1, 0.02, 0.02, 0.08)
    c.set_source(g); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill()
    for k in range(18):                             # slowly rotating sunburst
        a0 = T * 0.15 + k * math.pi / 9
        rgba(c, acc if k % 2 else GOLD, 0.07)
        c.move_to(CX, 560); c.arc(CX, 560, 1400, a0, a0 + math.pi / 18); c.close_path(); c.fill()
    rnd = random.Random(THEME["seed"])
    for _ in range(40):
        x, y, s, ph = rnd.uniform(L - 80, R + 80), rnd.uniform(0, H), rnd.uniform(1.5, 4), rnd.uniform(0, 6.28)
        rgba(c, WHITE, 0.3 + 0.3 * math.sin(T * 2 + ph)); c.arc(x, (y - T * 30) % H, s, 0, 2 * math.pi); c.fill()


def bg(c, T):
    m = THEME["motif"]
    if m == "waves":
        E4.bg(c, T)
    elif m == "grid":
        _grid_bg(c, T)
    elif m == "rays":
        _rays_bg(c, T)
    else:
        M.bg(c, T)


def transition(c, t):
    tr, acc, u = THEME["trans"], THEME["acc"], expo(t / 0.55)
    if u >= 1:
        return
    if tr == "iris":
        E4.iris_ring(c, t, CX, 540)
        return
    if tr == "blinds":
        for k in range(8):
            h = 1080 / 8 * (1 - expo((t - k * 0.03) / 0.45))
            rgba(c, acc if k % 2 else GOLD); c.rectangle(L - 60, k * 135, R - L + 120, max(0, h)); c.fill()
        return
    if tr == "zoom":
        rgba(c, WHITE, (1 - u) * 0.8); c.paint()
        return
    c.save(); c.translate(CX, 540); c.rotate(-0.6)
    for k, col in enumerate((GOLD, acc)):
        rgba(c, col); c.rectangle(-1400 + u * (2600 + k * 300) - k * 140, -1500, 1400, 3000); c.fill()
    c.restore()


def clip_in(c, t):
    if THEME["trans"] == "iris":
        E4.iris(c, t, CX, 540)


def frame(fn):
    def scene(c, t, d, T, a):
        bg(c, T)
        c.save()
        z = 1 + 0.06 * ease(t / max(d, 0.1)) if THEME["trans"] != "zoom" else 1.25 - 0.25 * expo(t / 0.6) + 0.04 * ease(t / max(d, 0.1))
        c.translate(CX, 540); c.scale(z, z); c.translate(-CX, -540)
        c.save(); clip_in(c, t)
        fn(c, t, d, T, a)
        c.restore(); c.restore()
        transition(c, t)
    scene.__name__ = fn.__name__
    return scene


def ctext(c, s, y, size, col=WHITE, a=1.0, depth=6):
    return text3d(c, s, CX, y, size, col, a, "center", shadow=mix(BG1, THEME["acc"], 0.25), depth=depth)


def chip(c, s, y, size=30, col=None, a=1.0):
    col = col or THEME["acc"]
    font(c, size, "Inter")
    w = c.text_extents(s).x_advance
    rgba(c, col, a); rrect(c, CX - w / 2 - 22, y - size - 10, w + 44, size + 28, (size + 28) / 2); c.fill()
    rgba(c, BG1, a); c.move_to(CX - w / 2, y); c.show_text(s)


def fmt(v, kind):
    if kind == "money":
        if v >= 1e9:
            return f"${v / 1e9:,.1f}B".replace(".0B", "B")
        return counter(v)
    if kind == "pct":
        return f"{v:.0f}%" if v >= 10 or v == 0 else f"{v:.1f}%"
    if kind == "int":
        return f"{int(v):,}"
    if kind == "k":  # compact money for side-by-side bars: $661K
        return f"${v / 1e3:,.0f}K"
    if kind == "m1":  # $1.14M style
        return f"${v / 1e6:,.2f}M" if v >= 1e6 else counter(v)
    return str(v)


# ---------------------------------------------------------------- scenes
@frame
def sc_s_number(c, t, d, T, a):
    """A big number that counts up/down; label chip above, sub line below, optional burst."""
    chip(c, a.get("label", ""), 330, 28, a=expo((t - 0.1) / 0.4))
    q = ease((t - 0.3) / a.get("count", 1.4))
    v = a["start"] + (a["end"] - a["start"]) * q
    s = outback((t - 0.2) / 0.5)
    c.save(); c.translate(CX, 520); c.scale(max(s, 0.01), max(s, 0.01))
    text3d(c, a.get("text") or fmt(v, a.get("kind", "money")), 0, 40, a.get("size", 130), a.get("col", WHITE), 1, "center",
           shadow=mix(BG1, THEME["acc"], 0.3), depth=9)
    c.restore()
    p = expo((t - 1.0) / 0.5)
    for k, line in enumerate(a.get("sub", [])):
        ctext(c, line, 680 + k * 56, 42, DIM if k else WHITE, p, depth=3)
    if a.get("burst"):
        burst(c, CX, 520, t, 0.3 + a.get("count", 1.4), col=a.get("col", THEME["acc"]), seed=THEME["seed"])


@frame
def sc_s_versus(c, t, d, T, a):
    """Two bars side by side (left vs right)."""
    base = 760
    top = max(a["lv"], a["rv"])
    for k, (lab, v, col, x) in enumerate(((a["ll"], a["lv"], a.get("lc", BLUE), CX - 140), (a["rl"], a["rv"], a.get("rc", THEME["acc"]), CX + 140))):
        q = ease((t - 0.3 - k * 0.5) / 1.0)
        h = 380 * v / top * q
        gr = cairo.LinearGradient(0, base - h, 0, base)
        gr.add_color_stop_rgb(0, *col); gr.add_color_stop_rgb(1, *mix(col, BG1, 0.6))
        c.set_source(gr); rrect(c, x - 95, base - h, 190, max(h, 1), 18); c.fill()
        if q > 0.05:
            text3d(c, fmt(v * q, a.get("kind", "pct")), x, base - h - 25, 64, WHITE, q, "center", depth=5)
        font(c, 30, "Inter"); rgba(c, WHITE, q); w = c.text_extents(lab).x_advance; c.move_to(x - w / 2, base + 46); c.show_text(lab)


@frame
def sc_s_arrow(c, t, d, T, a):
    """Transformation: FROM -> TO with a label on the arrow (e.g. $2,000 -> $5B, TAX-FREE)."""
    s1 = outback((t - 0.2) / 0.5)
    c.save(); c.translate(CX, 380); c.scale(max(s1, .01), max(s1, .01))
    glass(c, -230, -80, 460, 140, 1, BLUE); text3d(c, a["from"], 0, 22, 74, WHITE, 1, "center", depth=4)
    c.restore()
    u = ease((t - 0.8) / 0.7)
    if u > 0:
        F.arrow(c, CX, 470, CX, 470 + 140 * u, 1, THEME["acc"], 10, 1, head=34)
        chip(c, a.get("mid", ""), 560, 28, a=u)
    s2 = outback((t - 1.5) / 0.5)
    if s2 > 0:
        c.save(); c.translate(CX, 700); c.scale(s2, s2)
        glass(c, -260, -90, 520, 160, 1, THEME["acc"]); text3d(c, a["to"], 0, 26, 92, a.get("col", GREEN), 1, "center", depth=6)
        c.restore()
    burst(c, CX, 700, t, 1.5, col=a.get("col", GREEN), seed=THEME["seed"] + 3)


@frame
def sc_s_quote(c, t, d, T, a):
    p = expo((t - 0.1) / 0.5)
    glass(c, L - 10, 310, R - L + 20, 360, p, GOLD)
    font(c, 140); rgba(c, GOLD, p); c.move_to(L + 20, 430); c.show_text("“")
    for k, line in enumerate(a["lines"]):
        q = expo((t - 0.4 - k * 0.25) / 0.4)
        ctext(c, line, 470 + k * 66, 50, WHITE, q, depth=3)
    font(c, 30, "Inter"); rgba(c, DIM, expo((t - 1.4) / 0.5)); s = a.get("who", "")
    c.move_to(CX - c.text_extents(s).x_advance / 2, 640); c.show_text(s)
    if a.get("stat"):
        v = outback((t - d * 0.45) / 0.5)
        if v > 0:
            c.save(); c.translate(CX, 740); c.scale(v, v); chip(c, a["stat"], 14, 34, a=1); c.restore()


@frame
def sc_s_calendar(c, t, d, T, a):
    p = outback((t - 0.1) / 0.5)
    c.save(); c.translate(CX, 540); c.scale(max(p, .01), max(p, .01))
    glass(c, -240, -220, 480, 440, 1, THEME["acc"])
    rgba(c, THEME["acc"]); rrect(c, -240, -220, 480, 90, 24); c.fill(); c.rectangle(-240, -160, 480, 30); c.fill()
    font(c, 44); s = a.get("month", "JANUARY"); w = c.text_extents(s).x_advance; rgba(c, BG1); c.move_to(-w / 2, -158); c.show_text(s)
    day = int(1 + (a.get("day", 7) - 1) * ease((t - 0.6) / 1.4))
    text3d(c, str(day), 0, 110, 230, WHITE, 1, "center", depth=8)
    c.restore()
    if t > 2.1:
        chip(c, a.get("tag", ""), 830 - 60, 30, a=expo((t - 2.1) / 0.4))


@frame
def sc_s_list(c, t, d, T, a):
    """Rows like 'ZUCKERBERG — $1' popping in one by one."""
    rows = a["rows"]
    for k, (name, val) in enumerate(rows):
        q = outback((t - 0.3 - k * 0.45) / 0.45)
        if q <= 0:
            continue
        y = 360 + k * 130
        c.save(); c.translate(CX, y); c.scale(q, q)
        glass(c, -270, -50, 540, 100, 1, THEME["acc"])
        person_icon(c, -210, 35, 0.75, THEME["acc"], 1)
        font(c, 36); rgba(c, WHITE); c.move_to(-160, 12); c.show_text(name)
        text3d(c, val, 250, 16, 48, GOLD, 1, "right", depth=3)
        c.restore()


@frame
def sc_s_logo(c, t, d, T, a):
    F.logo(c, CX, 470, 110, T, 1, 0.5)
    ctext(c, "THE QUIET", 680, 62, WHITE, expo((t - 0.2) / 0.4))
    ctext(c, "MONEY", 750, 62, GOLD, expo((t - 0.3) / 0.4))


SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
