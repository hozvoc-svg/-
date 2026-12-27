"""Arabic comparison Shorts (1080x1920, 30 fps) - standalone renderer.

Two test styles:
  A "race"  - horizontal ranking bars (RTL: bars grow right->left), revealed from last place to #1.
  B "scale" - objects side by side, camera zooms out as each bigger one appears.
Arabic text is shaped with Pillow+raqm and composited into cairo.

Usage:  python3 ar_shorts.py <episode_id> [--preview]
"""
import math, os, sys, subprocess, random, wave
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "fonts", "ar")
OUT = os.path.join(HERE, "out")
AR = {800: os.path.join(FD, "cairo-full-800.ttf"), 900: os.path.join(FD, "cairo-full-900.ttf")}
LA = AR

# ----------------------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def outback(x, s=1.6):
    x = clamp(x) - 1; return 1 + x * x * ((s + 1) * x + s)

def expo(x):
    x = clamp(x); return 1 - 2 ** (-10 * x) if x < 1 else 1.0

def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def fmt(v, dec=0):
    s = f"{v:,.{dec}f}"
    return s

_tcache = {}

def text_surf(txt, size, color=(1, 1, 1), weight=900, latin=False, stroke=0, stroke_col=(0, 0, 0)):
    """Shaped text -> cairo ImageSurface (cached). Arabic uses raqm RTL shaping."""
    key = (txt, size, color, weight, latin, stroke, stroke_col)
    if key in _tcache:
        return _tcache[key]
    path = (LA if latin else AR)[weight]
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    kw = {} if latin else {"direction": "rtl", "language": "ar"}
    bb = ImageDraw.Draw(Image.new("L", (4, 4))).textbbox((0, 0), txt, font=f, stroke_width=stroke, **kw)
    pad = 8 + stroke
    w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    im = Image.new("RGBA", (max(1, w), max(1, h)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = tuple(int(255 * c) for c in color) + (255,)
    scol = tuple(int(255 * c) for c in stroke_col) + (255,)
    d.text((pad - bb[0], pad - bb[1]), txt, font=f, fill=col, stroke_width=stroke, stroke_fill=scol, **kw)
    a = np.asarray(im).astype(np.float32) / 255.0
    pre = a[..., :3] * a[..., 3:4]
    bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], a[..., 3]])
    buf = (bgra * 255 + 0.5).astype(np.uint8)
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    if stride != w * 4:
        buf = np.pad(buf.reshape(h, w * 4), ((0, 0), (0, stride - w * 4)))
    s = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, stride)
    _tcache[key] = s
    return s

def mixed_text(txt):
    """True if text is pure latin/digits (render with latin font)."""
    return all(ord(ch) < 0x0600 for ch in txt)

def draw_text(c, txt, x, y, size, color=(1, 1, 1), anchor="c", alpha=1.0, scale=1.0, weight=900, stroke=0, latin=None):
    if alpha <= 0.002 or not txt:
        return 0, 0
    if latin is None:
        latin = mixed_text(txt)
    s = text_surf(txt, size, color, weight, latin, stroke)
    w, h = s.get_width(), s.get_height()
    c.save()
    c.translate(x, y); c.scale(scale, scale)
    ox = {"c": -w / 2, "r": -w, "l": 0}[anchor]
    c.set_source_surface(s, ox, -h / 2)
    c.paint_with_alpha(alpha)
    c.restore()
    return w * scale, h * scale

def text_w(txt, size, weight=900):
    return text_surf(txt, size, (1, 1, 1), weight, mixed_text(txt)).get_width()

def rrect(c, x, y, w, h, r):
    r = min(r, abs(w) / 2, abs(h) / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

# ----------------------------------------------------------------------------- backgrounds
def background(c, T, th):
    a, b, acc = th["bg1"], th["bg2"], th["acc"]
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b)
    c.set_source(g); c.paint()
    m = th["motif"]
    rnd = random.Random(th["seed"])
    if m == "rays":
        cx, cy = W / 2, H * 0.42
        for k in range(16):
            a0 = T * 0.12 + k * math.pi / 8
            c.set_source_rgba(*acc, 0.06)
            c.move_to(cx, cy); c.arc(cx, cy, 2200, a0, a0 + math.pi / 16); c.close_path(); c.fill()
    elif m == "grid":
        c.set_line_width(2); c.set_source_rgba(*acc, 0.10)
        off = (T * 40) % 90
        for x in range(-90, W + 90, 90):
            c.move_to(x, 0); c.line_to(x, H)
        for y in range(-90, H + 90, 90):
            c.move_to(0, y + off); c.line_to(W, y + off)
        c.stroke()
    elif m == "dots":
        for i in range(70):
            x, y, r, ph = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 6), rnd.uniform(0, 6.3)
            c.set_source_rgba(*acc, 0.15 + 0.15 * math.sin(T * 2 + ph))
            c.arc(x, (y - T * 25 * (r / 3)) % H, r, 0, 2 * math.pi); c.fill()
    elif m == "stars":
        for i in range(160):
            x, y, r, ph = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.8, 3), rnd.uniform(0, 6.3)
            c.set_source_rgba(1, 1, 1, 0.25 + 0.35 * (0.5 + 0.5 * math.sin(T * 3 + ph)))
            c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    elif m == "waves":
        c.set_line_width(3)
        for k in range(7):
            c.set_source_rgba(*acc, 0.08)
            y0 = 260 + k * 230
            c.move_to(0, y0)
            for x in range(0, W + 20, 20):
                c.line_to(x, y0 + 30 * math.sin(x / 140 + T * 1.3 + k))
            c.stroke()
    # soft glow
    gr = cairo.RadialGradient(W / 2, H * 0.45, 0, W / 2, H * 0.45, 900)
    gr.add_color_stop_rgba(0, *acc, 0.18); gr.add_color_stop_rgba(1, *acc, 0)
    c.set_source(gr); c.paint()

# ----------------------------------------------------------------------------- shared overlays
def header(c, t, ep, th):
    """Title band at top (after the cover)."""
    a = ease((t - 0.9) / 0.4)
    if a <= 0:
        return
    y = 230 - 40 * (1 - a)
    c.save()
    rrect(c, 60, y - 85, W - 120, 170, 40)
    c.set_source_rgba(0, 0, 0, 0.35 * a); c.fill()
    draw_text(c, ep["title"], W / 2, y - 18, 64, (1, 1, 1), alpha=a)
    if ep.get("subtitle"):
        draw_text(c, ep["subtitle"], W / 2, y + 48, 38, th["acc"], alpha=a, weight=800)
    c.restore()

def cover(c, t, ep, th, dur=1.0):
    """Cover card for the first second: big hook, then flies away."""
    if t > dur + 0.35:
        return
    k = ease((t - dur) / 0.35)
    c.save()
    c.set_source_rgba(*th["bg2"], 0.85 * (1 - k)); c.paint()
    sc = 1 + 0.04 * math.sin(t * 6)
    c.translate(0, -300 * k)
    al = 1 - k
    lines = ep["cover"]
    y = H * 0.40 - (len(lines) - 1) * 70
    for i, ln in enumerate(lines):
        big = i == 0 and ep.get("cover_big", True)
        size = 150 if big else 88
        col = th["acc"] if big else (1, 1, 1)
        fitk = min(1.0, 960 / max(1, text_w(ln, size)))
        draw_text(c, ln, W / 2, y, size, col, alpha=al, scale=(sc if big else 1) * fitk, stroke=6, latin=None)
        y += 175 if big else 120
    c.restore()

def cta(c, t, total, ep, th):
    s = t - (total - 3.2)
    if s < 0:
        return
    a = ease(s / 0.4)
    y = H - 330 + 30 * (1 - a)
    rrect(c, 80, y - 80, W - 160, 160, 50)
    c.set_source_rgba(*th["acc"], 0.95 * a); c.fill()
    k = min(1.0, (W - 220) / max(1, text_w(ep["cta"], 60)))
    draw_text(c, ep["cta"], W / 2, y, 60, th["bg2"], alpha=a, scale=k * (1 + 0.03 * math.sin(s * 5)))

def burst(c, x, y, s, col):
    if s <= 0 or s >= 1:
        return
    for k in range(14):
        a = k * math.tau / 14
        r0, r1 = 40 + 220 * expo(s), 70 + 300 * expo(s)
        c.set_source_rgba(*col, 1 - s); c.set_line_width(8 * (1 - s))
        c.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); c.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a)); c.stroke()


# ----------------------------------------------------------------------------- 3D / gloss helpers
def darker(col, k):
    return tuple(max(0, ch * (1 - k)) for ch in col)

def lighter(col, k):
    return mix(col, (1, 1, 1), k)

def soft_shadow(c, path_fn, dx=14, dy=18, alpha=0.45, layers=7, spread=5):
    """Fake blurred drop shadow: stacked, widening strokes of the same path."""
    for k in range(layers, 0, -1):
        c.save(); c.translate(dx, dy); c.new_path(); path_fn()
        c.set_source_rgba(0, 0, 0, alpha / layers * 1.6)
        c.set_line_width(k * spread); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve(); c.fill(); c.restore()

def ground_shadow(c, x, y, w, alpha=0.45):
    if w < 2:
        return
    c.save(); c.translate(x, y); c.scale(w / 2, max(3, w * 0.07))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0, 0, 0, alpha); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.arc(0, 0, 1, 0, math.tau); c.fill(); c.restore()

def gloss(c, x, y, w, h, alpha=0.55):
    """Glossy highlight on the upper part of a box (clip should be set by caller)."""
    g = cairo.LinearGradient(0, y, 0, y + h * 0.55)
    g.add_color_stop_rgba(0, 1, 1, 1, alpha); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x, y, w, h * 0.55); c.fill()

def shine_sweep(c, x, y, w, h, t, period=2.6):
    """Diagonal light streak travelling across a shape (clip set by caller)."""
    p = (t % period) / period
    sx = x + w + 200 - (w + 400) * p
    g = cairo.LinearGradient(sx - 60, y, sx + 60, y + h)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.45); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()

def bar3d(c, x, y, ln, bh, col, kind, t, alpha=1.0):
    """Horizontal 3D bar spanning x..x+ln (bar grows leftwards from x+ln)."""
    d = bh * 0.32
    c.save(); c.push_group()
    if kind == "box":
        soft_shadow(c, lambda: c.rectangle(x, y, ln, bh), 16, 22)
        # top face
        c.move_to(x, y); c.line_to(x + d, y - d); c.line_to(x + ln + d, y - d); c.line_to(x + ln, y); c.close_path()
        g = cairo.LinearGradient(0, y - d, 0, y); g.add_color_stop_rgb(0, *lighter(col, 0.55)); g.add_color_stop_rgb(1, *lighter(col, 0.2))
        c.set_source(g); c.fill()
        # end cap (right side, depth)
        c.move_to(x + ln, y); c.line_to(x + ln + d, y - d); c.line_to(x + ln + d, y + bh - d); c.line_to(x + ln, y + bh); c.close_path()
        c.set_source_rgb(*darker(col, 0.35)); c.fill()
        # front
        c.rectangle(x, y, ln, bh)
        g = cairo.LinearGradient(0, y, 0, y + bh); g.add_color_stop_rgb(0, *lighter(col, 0.15)); g.add_color_stop_rgb(1, *darker(col, 0.25))
        c.set_source(g); c.fill()
        c.save(); c.rectangle(x, y, ln, bh); c.clip(); gloss(c, x, y, ln, bh, 0.5); shine_sweep(c, x, y, ln, bh, t); c.restore()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2); c.move_to(x, y + 1); c.line_to(x + ln, y + 1); c.stroke()
    elif kind == "tube":
        r = bh / 2
        path = lambda: rrect(c, x, y, ln, bh, r)
        soft_shadow(c, path, 14, 22)
        path()
        g = cairo.LinearGradient(0, y, 0, y + bh)
        g.add_color_stop_rgb(0, *darker(col, 0.25)); g.add_color_stop_rgb(0.28, *lighter(col, 0.45))
        g.add_color_stop_rgb(0.55, *col); g.add_color_stop_rgb(1, *darker(col, 0.45))
        c.set_source(g); c.fill()
        c.save(); path(); c.clip(); shine_sweep(c, x, y, ln, bh, t)
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(max(2, bh * 0.07)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x + r, y + bh * 0.24); c.line_to(x + ln - r, y + bh * 0.24); c.stroke(); c.restore()
        # left end cap (open end of the cylinder)
        c.save(); c.translate(x + r * 0.55, y + r); c.scale(r * 0.45, r * 0.95)
        c.arc(0, 0, 1, 0, math.tau); c.restore()
        g = cairo.RadialGradient(x + r * 0.4, y + r * 0.7, 2, x + r * 0.55, y + r, r)
        g.add_color_stop_rgb(0, *lighter(col, 0.6)); g.add_color_stop_rgb(1, *col)
        c.set_source(g); c.fill()
    elif kind == "gem":
        cut = bh * 0.28
        def path():
            c.move_to(x + cut, y); c.line_to(x + ln - cut, y); c.line_to(x + ln, y + bh / 2); c.line_to(x + ln - cut, y + bh)
            c.line_to(x + cut, y + bh); c.line_to(x, y + bh / 2); c.close_path()
        soft_shadow(c, path, 14, 22)
        path()
        g = cairo.LinearGradient(0, y, 0, y + bh)
        g.add_color_stop_rgb(0, *lighter(col, 0.5)); g.add_color_stop_rgb(0.5, *col); g.add_color_stop_rgb(0.51, *darker(col, 0.2)); g.add_color_stop_rgb(1, *darker(col, 0.4))
        c.set_source(g); c.fill()
        c.save(); path(); c.clip(); shine_sweep(c, x, y, ln, bh, t, 2.0)
        # facet lines
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(2)
        c.move_to(x + cut, y); c.line_to(x + cut * 1.6, y + bh / 2); c.line_to(x + ln - cut * 1.6, y + bh / 2); c.line_to(x + ln - cut, y)
        c.move_to(x + cut * 1.6, y + bh / 2); c.line_to(x + cut, y + bh); c.move_to(x + ln - cut * 1.6, y + bh / 2); c.line_to(x + ln - cut, y + bh)
        c.stroke(); c.restore()
        path(); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2.5); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()

def column3d(c, x, base, w, h, col, t, alpha=1.0):
    """Vertical 3D column (isometric box) standing on `base`, centred at x."""
    d = w * 0.35
    x0 = x - w / 2
    c.save(); c.push_group()
    ground_shadow(c, x + d * 0.5, base + 6, w * 1.9, 0.55)
    soft_shadow(c, lambda: c.rectangle(x0, base - h, w, h), 18, 10, 0.35)
    c.move_to(x0, base - h); c.line_to(x0 + d, base - h - d * 0.6); c.line_to(x0 + w + d, base - h - d * 0.6); c.line_to(x0 + w, base - h); c.close_path()
    c.set_source_rgb(*lighter(col, 0.5)); c.fill()
    c.move_to(x0 + w, base - h); c.line_to(x0 + w + d, base - h - d * 0.6); c.line_to(x0 + w + d, base - d * 0.6); c.line_to(x0 + w, base); c.close_path()
    c.set_source_rgb(*darker(col, 0.4)); c.fill()
    c.rectangle(x0, base - h, w, h)
    g = cairo.LinearGradient(x0, 0, x0 + w, 0); g.add_color_stop_rgb(0, *lighter(col, 0.3)); g.add_color_stop_rgb(1, *darker(col, 0.15))
    c.set_source(g); c.fill()
    c.save(); c.rectangle(x0, base - h, w, h); c.clip()
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgba(0.08, 1, 1, 1, 0); g.add_color_stop_rgba(0.22, 1, 1, 1, 0.55); g.add_color_stop_rgba(0.38, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x0, base - h, w, h); c.fill()
    p = (t % 3.0) / 3.0; sy = base - h * p * 1.2 + h * 0.1
    g = cairo.LinearGradient(0, sy - 80, 0, sy + 80)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.3); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x0, base - h, w, h); c.fill(); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()

def sphere(c, x, y, r, col, alpha=1.0):
    c.save(); c.push_group()
    ground_shadow(c, x + r * 0.2, y + r * 1.02, r * 2.2, 0.5)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.05, x, y, r)
    g.add_color_stop_rgb(0, *lighter(col, 0.75)); g.add_color_stop_rgb(0.45, *col); g.add_color_stop_rgb(1, *darker(col, 0.55))
    c.set_source(g); c.arc(x, y, r, 0, math.tau); c.fill()
    g = cairo.RadialGradient(x - r * 0.38, y - r * 0.42, 0, x - r * 0.38, y - r * 0.42, r * 0.35)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.arc(x, y, r, 0, math.tau); c.fill()
    c.set_source_rgba(*lighter(col, 0.6), 0.5); c.set_line_width(max(1, r * 0.03)); c.arc(x, y, r * 0.98, math.pi * 0.15, math.pi * 0.85); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()

# ----------------------------------------------------------------------------- style A: race
def race_timeline(ep):
    n = len(ep["items"])
    t0, step = 1.6, ep.get("step", 2.0)
    reveal = [t0 + (n - 1 - i) * step for i in range(n)]   # items sorted desc; last place first
    total = t0 + n * step + 3.6
    return reveal, total

def draw_columns(c, t, ep, th):
    """Vertical 3D columns, #1 on the right (RTL)."""
    items = ep["items"]; n = len(items)
    reveal, total = race_timeline(ep)
    vmax = items[0][1]
    base, maxh = H - 600, 820
    span = (W - 110) / n
    w = span * 0.62
    c.set_source_rgba(*th["acc"], 0.4); c.rectangle(30, base, W - 60, 5); c.fill()
    for i, (name, val, *rest) in enumerate(items):
        s = t - reveal[i]
        if s < 0:
            continue
        x = W - 60 - span * (i + 0.5) - w * 0.15
        a = ease(s / 0.3); g = expo(s / 1.1)
        h = max(8, maxh * (val / vmax) ** ep.get("gamma", 1.0) * g)
        col = th["pal"][i % len(th["pal"])] if i else th["gold"]
        column3d(c, x, base, w, h, col, t + i * 0.4, a)
        txt = fmt(val * g, ep.get("dec", 0))
        kk = min(1.0, (span + 10) / max(1, text_w(txt, 40)))
        draw_text(c, txt, x + w * 0.15, base - h - w * 0.35 - 34, 40, (1, 1, 1), alpha=a, scale=kk, stroke=3)
        kn = min(1.0, (span - 4) / max(1, text_w(name, 34)))
        draw_text(c, name, x, base + 52, 34, (1, 1, 1), alpha=a, scale=kn)
        if rest:
            kr = min(1.0, (span - 4) / max(1, text_w(rest[0], 26, 800)))
            draw_text(c, rest[0], x, base + 100, 26, (0.75, 0.78, 0.9), alpha=a, weight=800, scale=kr)
        draw_text(c, str(i + 1), x, base - 40, 38, (1, 1, 1), alpha=a * 0.8 * clamp(h / 90), stroke=3)
        if i == 0:
            burst(c, x, base - h - 60, (s - 0.6) / 0.9, th["gold"])
    return total

def draw_race(c, t, ep, th):
    if ep.get("layout") == "columns":
        return draw_columns(c, t, ep, th)
    items = ep["items"]
    n = len(items)
    reveal, total = race_timeline(ep)
    vmax = items[0][1]
    top, bottom = 400, H - 470
    rowh = min(185, (bottom - top) / n)
    top = top + ((bottom - top) - rowh * n) / 2
    bh = rowh * 0.66
    xr, xl = W - 70, 50                      # bars grow from right edge leftwards
    name_w = 330
    unit = ep.get("unit", "")
    for i, (name, val, *rest) in enumerate(items):
        s = t - reveal[i]
        if s < 0:
            continue
        y = top + i * rowh + rowh / 2
        a = ease(s / 0.3)
        g = expo(s / 1.1)
        maxlen = xr - name_w - xl - 20
        ln = max(bh, maxlen * (val / vmax) ** ep.get("gamma", 1.0) * g)
        x0 = xr - name_w - 20
        col = th["pal"][i % len(th["pal"])] if i else th["gold"]
        # rank badge + name on the right
        nk = min(1.0, (name_w - 60) / max(1, text_w(name, 46)))
        draw_text(c, name, xr, y - (14 if rest else 0), 46, (1, 1, 1), anchor="r", alpha=a, scale=nk)
        if rest:
            draw_text(c, rest[0], xr, y + 30, 28, (0.75, 0.78, 0.9), anchor="r", alpha=a, weight=800)
        # bar (3D)
        bar3d(c, x0 - ln, y - bh / 2, ln, bh, col, ep.get("bar", "box"), t, a)
        if ep.get("ball"):
            sphere(c, x0 - ln - bh * 0.15, y, bh * 0.62 * (0.6 + 0.4 * (val / vmax) ** 0.3), col, a)
        # value counter inside/at the left end of bar
        v = val * g
        dec = ep.get("dec", 0)
        txt = fmt(v, dec)
        vx = x0 - ln + 24 + (bh * 0.6 if ep.get("ball") else 0)
        tw = text_w(txt, 44)
        inside = ln > tw + 60 and not ep.get("ball")
        draw_text(c, txt, vx if inside else x0 - ln - 14 - (bh * 0.75 if ep.get("ball") else 0), y, 44, th["bg2"] if inside else (1, 1, 1),
                  anchor="l" if inside else "r", alpha=a)
        # rank number
        draw_text(c, str(i + 1), xr - name_w + 10 - 0, y, 40, col, anchor="l", alpha=a * 0.9)
        if i == 0:
            burst(c, x0 - ln / 2, y, (s - 0.6) / 0.9, th["gold"])
    if unit:
        a = ease((t - 1.5) / 0.4)
        draw_text(c, unit, W / 2, bottom + 70, 40, (0.8, 0.82, 0.95), alpha=a, weight=800)
    return total

# ----------------------------------------------------------------------------- style B: scale
def scale_timeline(ep):
    n = len(ep["items"])
    t0, step = 1.5, ep.get("step", 3.4)
    reveal = [t0 + i * step for i in range(n)]       # items sorted asc
    total = t0 + n * step + 3.4
    return reveal, total

def shape(c, kind, x, ybase, size, col, th, name=None, t=0.0):
    """3D-shaded object of real `size` (px) standing on ybase, centred at x."""
    if kind == "circle":
        sphere(c, x, ybase - size / 2, size / 2, col); return
    if kind == "square":
        d = size * 0.18
        x0 = x - size / 2
        ground_shadow(c, x + d, ybase + 4, size * 1.5, 0.55)
        c.move_to(x0, ybase - size); c.line_to(x0 + d, ybase - size - d * 0.7); c.line_to(x0 + size + d, ybase - size - d * 0.7); c.line_to(x0 + size, ybase - size); c.close_path()
        c.set_source_rgb(*lighter(col, 0.5)); c.fill()
        c.move_to(x0 + size, ybase - size); c.line_to(x0 + size + d, ybase - size - d * 0.7); c.line_to(x0 + size + d, ybase - d * 0.7); c.line_to(x0 + size, ybase); c.close_path()
        c.set_source_rgb(*darker(col, 0.4)); c.fill()
        c.rectangle(x0, ybase - size, size, size)
        g = cairo.LinearGradient(x0, ybase - size, x0 + size, ybase); g.add_color_stop_rgb(0, *lighter(col, 0.3)); g.add_color_stop_rgb(1, *darker(col, 0.2))
        c.set_source(g); c.fill()
        c.save(); c.rectangle(x0, ybase - size, size, size); c.clip(); gloss(c, x0, ybase - size, size, size, 0.45); shine_sweep(c, x0, ybase - size, size, size, t, 3.0); c.restore()
        return
    # generic: ground shadow + extruded back copy + shaded front with gloss
    wid = {"tower": 0.24, "person": 0.34, "rect": 0.38, "wide": 1.0, "fish": 1.0}.get(kind, 0.4) * size
    ground_shadow(c, x + wid * 0.2, ybase + 4, wid * 1.8, 0.55)
    d = max(2, min(wid * (0.08 if kind == "person" else 0.22), 60))
    c.save(); c.translate(d, -d * 0.6); _shape_path(c, kind, x, ybase, size)
    c.set_source_rgb(*darker(col, 0.45)); c.fill(); c.restore()
    for k in range(1, 4):
        c.save(); c.translate(d * k / 4, -d * 0.6 * k / 4); _shape_path(c, kind, x, ybase, size)
        c.set_source_rgb(*darker(col, 0.45 - 0.08 * k)); c.fill(); c.restore()
    _shape_path(c, kind, x, ybase, size)
    gr = cairo.LinearGradient(x - wid / 2, 0, x + wid / 2, 0)
    gr.add_color_stop_rgb(0, *lighter(col, 0.35)); gr.add_color_stop_rgb(0.35, *lighter(col, 0.1)); gr.add_color_stop_rgb(1, *darker(col, 0.3))
    c.set_source(gr); c.fill()
    c.save(); _shape_path(c, kind, x, ybase, size); c.clip()
    g = cairo.LinearGradient(x - wid / 2, 0, x + wid / 2, 0)
    g.add_color_stop_rgba(0.1, 1, 1, 1, 0); g.add_color_stop_rgba(0.28, 1, 1, 1, 0.6); g.add_color_stop_rgba(0.45, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x - size, ybase - size * 1.1, size * 2, size * 1.2); c.fill()
    shine_sweep(c, x - wid / 2 - 10, ybase - size * 1.05, wid + 20, size * 1.1, t, 3.2)
    c.restore()
    return

def _shape_path(c, kind, x, ybase, size):
    c.new_path()
    if kind == "tower":
        w = max(6, size * 0.24)
        c.move_to(x - w / 2, ybase); c.line_to(x - w * 0.30, ybase - size * 0.45); c.line_to(x - w * 0.16, ybase - size * 0.78)
        c.line_to(x - w * 0.04, ybase - size * 0.88); c.line_to(x, ybase - size); c.line_to(x + w * 0.04, ybase - size * 0.88)
        c.line_to(x + w * 0.16, ybase - size * 0.78); c.line_to(x + w * 0.30, ybase - size * 0.45); c.line_to(x + w / 2, ybase)
        c.close_path()
    elif kind == "person":
        r = size * 0.095
        c.arc(x, ybase - size + r, r, 0, math.tau); c.close_path()
        top = ybase - size + 2.25 * r
        rrect(c, x - size * 0.16, top, size * 0.32, size * 0.40, size * 0.07)
        rrect(c, x - size * 0.15, top + size * 0.30, size * 0.13, ybase - top - size * 0.30, size * 0.05)
        rrect(c, x + size * 0.02, top + size * 0.30, size * 0.13, ybase - top - size * 0.30, size * 0.05)
    elif kind == "rect":
        w = max(6, size * 0.38)
        rrect(c, x - w / 2, ybase - size, w, size, min(w, size) * 0.12)
    elif kind == "wide":                   # lying object: size = length
        h = max(6, size * 0.09)
        rrect(c, x - size / 2, ybase - h, size, h, h * 0.3)
    elif kind == "fish":                   # whale / shark: body ellipse + tail, size = length
        h = max(4, size * 0.24)
        c.save(); c.translate(x + size * 0.06, ybase - h * 0.55); c.scale(size * 0.44, h * 0.5)
        c.arc(0, 0, 1, 0, math.tau); c.restore()
        c.move_to(x - size * 0.34, ybase - h * 0.55); c.line_to(x - size / 2, ybase - h * 1.05)
        c.line_to(x - size * 0.45, ybase - h * 0.55); c.line_to(x - size / 2, ybase - h * 0.05); c.close_path()
    elif kind == "circle":
        c.arc(x, ybase - size / 2, size / 2, 0, math.tau); c.close_path()
    elif kind == "square":
        c.rectangle(x - size / 2, ybase - size, size, size)

def draw_scale(c, t, ep, th):
    items = ep["items"]                    # (name, value, kind, label)
    n = len(items)
    reveal, total = scale_timeline(ep)
    ybase = H - 560
    area_h, area_w = 900, W - 160
    # which items are visible + camera zoom: fit the newest item
    cur = max([i for i in range(n) if t >= reveal[i]] or [0])
    def fit(i):
        v = items[i][1]
        k = items[i][2]
        if k in ("wide", "fish"):
            return area_w * 0.85 / v
        if k in ("circle", "square"):
            return min(area_h * 0.85, area_w * 0.68) / v
        return area_h / v
    z_prev = fit(max(cur - 1, 0)); z_cur = fit(cur)
    s = t - reveal[cur]
    zk = ease(s / 1.2) if cur > 0 else 1
    zoom = math.exp(math.log(z_prev) + (math.log(z_cur) - math.log(z_prev)) * zk)
    # ground
    c.set_source_rgba(*th["acc"], 0.35); c.rectangle(0, ybase, W, 6); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(0, ybase + 6, W, H - ybase); c.fill()
    # layout: newest item at centre-left, older ones queue to the right (RTL reading)
    visible = [i for i in range(n) if t >= reveal[i]]
    if not visible:
        return total
    xs = {}
    xcur = W * 0.40
    for i in reversed(visible):
        sz = items[i][1] * zoom
        k = items[i][2]
        wpx = sz * {"tower": 0.24, "person": 0.34, "rect": 0.38, "wide": 1.0, "fish": 1.0, "circle": 1.0, "square": 1.0}[k]
        if i == visible[-1]:
            xs[i] = xcur
            edge = xcur + wpx / 2 + 40
        else:
            wv = max(wpx, 14)
            xs[i] = edge + wv / 2
            edge = xs[i] + wv / 2 + 40
    for i in visible:
        name, val, kind, label = items[i]
        si = t - reveal[i]
        a = ease(si / 0.35)
        sz = val * zoom * (outback(si / 0.7) if i == visible[-1] else 1)
        col = th["pal"][i % len(th["pal"])] if i < n - 1 else th["gold"]
        if sz < 1.2:
            # too small to see: little marker dot
            c.set_source_rgba(*col, a); c.arc(xs[i], ybase - 8, 6, 0, math.tau); c.fill()
        else:
            c.save(); c.push_group()
            shape(c, kind, xs[i], ybase, sz, col, th, t=t + i)
            c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    for j in visible[:-1]:
        szj = items[j][1] * zoom
        if szj > 60:
            k = items[j][2]
            top = ybase - (szj * 0.09 if k == "wide" else szj * 0.28 if k == "fish" else szj)
            draw_text(c, items[j][3], xs[j], top - 30, 34, (1, 1, 1), alpha=0.85, weight=800)
    j = visible[-1]
    if items[j][2] not in ("wide", "fish"):
        szj = items[j][1] * zoom * outback((t - reveal[j]) / 0.7)
        c.save(); c.set_dash([14, 10]); c.set_line_width(3)
        c.set_source_rgba(1, 1, 1, 0.45 * ease((t - reveal[j] - 0.5) / 0.4))
        c.move_to(40, ybase - szj); c.line_to(W - 40, ybase - szj); c.stroke(); c.restore()
    # label of the newest item
    i = visible[-1]
    name, val, kind, label = items[i]
    si = t - reveal[i]
    a = ease((si - 0.3) / 0.4)
    draw_text(c, name, W / 2, ybase + 120, 72, (1, 1, 1), alpha=a)
    draw_text(c, label, W / 2, ybase + 215, 56, th["gold"], alpha=a, weight=800)
    # comparison ratio vs previous
    if i > 0 and ep.get("ratio"):
        r = val / items[i - 1][1]
        rt = ep["ratio"].format(r=fmt(r, 1) if r < 9.95 else fmt(r, 0), prev=items[i - 1][0])
        draw_text(c, rt, W / 2, 470, 50, th["acc"], alpha=ease((si - 1.0) / 0.4), weight=800)
    # final reveal line
    if ep.get("answer") and t > total - 3.4:
        aa = ease((t - (total - 3.4)) / 0.4)
        draw_text(c, ep["answer"], W / 2, 600, 70, (1, 1, 1), alpha=aa, scale=0.9 + 0.1 * outback((t - (total - 3.4)) / 0.6), stroke=5)
    return total

# ----------------------------------------------------------------------------- audio
SR = 44100

def music(path, seconds, seed, bpm, hits):
    rng = np.random.default_rng(seed)
    n = int((seconds + 1) * SR)
    L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    def put(sig, t, g=1.0, pan=0.0):
        i = int(t * SR)
        if i >= n: return
        k = min(len(sig), n - i)
        L[i:i + k] += sig[:k] * g * (1 - pan); R[i:i + k] += sig[:k] * g * (1 + pan)
    def hz(m): return 440 * 2 ** ((m - 69) / 12)
    progs = [[[57, 60, 64, 67], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]],
             [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]],
             [[52, 55, 59, 64], [48, 52, 55, 60], [55, 59, 62, 67], [50, 54, 57, 62]]]
    prog = progs[seed % len(progs)]
    beat = 60 / bpm; bar = 4 * beat
    tk = np.arange(int(0.3 * SR)) / SR
    kick = (np.sin(2 * np.pi * (50 * tk + 110 * (1 - np.exp(-tk * 35)) / 35)) * np.exp(-tk * 10)).astype(np.float32)
    th_ = np.arange(int(0.05 * SR)) / SR
    hat = (np.diff(np.concatenate([[0], rng.standard_normal(len(th_))])) * np.exp(-th_ * 80) * 0.25).astype(np.float32)
    ts = np.arange(int(0.2 * SR)) / SR
    clap = (np.convolve(rng.standard_normal(len(ts)), np.ones(4) / 4, "same") * np.exp(-ts * 25) * 0.5).astype(np.float32)
    for b in range(int(seconds / bar) + 2):
        t0 = b * bar
        ch = prog[b % 4]
        for j in range(8):                          # pluck arp
            m = ch[(j * 3 + b) % 4] + 12
            tt = np.arange(int(beat * 0.6 * SR)) / SR
            sig = (np.sin(2 * np.pi * hz(m) * tt) + 0.3 * np.sin(4 * np.pi * hz(m) * tt)) * np.exp(-tt * 9)
            put(sig.astype(np.float32), t0 + j * beat / 2, 0.06, pan=0.3 * (1 if j % 2 else -1))
        tt = np.arange(int(bar * SR)) / SR           # pad
        pad = sum(np.sin(2 * np.pi * hz(m) * tt + k) for k, m in enumerate(ch)) * np.minimum(1, tt / 0.3) * np.exp(-tt * 0.6)
        put(pad.astype(np.float32), t0, 0.025)
        tb = np.arange(int(beat * 0.9 * SR)) / SR    # bass
        for q in range(4):
            bs = np.sin(2 * np.pi * hz(ch[0] - 24) * tb) * np.exp(-tb * 4)
            put(bs.astype(np.float32), t0 + q * beat, 0.22)
        for q in range(4):
            put(kick, t0 + q * beat, 0.42)
            if q % 2: put(clap, t0 + q * beat, 0.25)
            put(hat, t0 + q * beat + beat / 2, 0.6, 0.4)
    # sfx: whoosh + pop on each reveal, riser into the big reveal
    for (t, kind) in hits:
        if kind == "pop":
            tt = np.arange(int(0.18 * SR)) / SR
            f = 500 + 900 * np.exp(-tt * 30)
            put((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 18)).astype(np.float32), t, 0.25)
        elif kind == "whoosh":
            tt = np.arange(int(0.45 * SR)) / SR
            nz = np.convolve(rng.standard_normal(len(tt)), np.ones(30) / 30, "same")
            put((nz * np.sin(np.pi * tt / tt[-1]) ** 2 * 2.5).astype(np.float32), t - 0.2, 0.35)
        elif kind == "boom":
            tt = np.arange(int(1.2 * SR)) / SR
            put((np.sin(2 * np.pi * (40 * tt + 60 * (1 - np.exp(-tt * 8)) / 8)) * np.exp(-tt * 3)).astype(np.float32), t, 0.6)
            tt2 = np.arange(int(0.6 * SR)) / SR
            put((np.sin(2 * np.pi * 1318 * tt2) * np.exp(-tt2 * 5)).astype(np.float32), t, 0.08)
    st = np.stack([L, R], 1)
    st = st / max(1e-6, np.abs(st).max()) * 0.85
    fade = int(0.8 * SR); st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())

# ----------------------------------------------------------------------------- main
def render(ep_id, preview=False):
    sys.path.insert(0, os.path.join(HERE, "episodes"))
    import ar_episodes
    ep = ar_episodes.EPISODES[ep_id]
    th = ar_episodes.theme(ep)
    style = ep["style"]
    if style == "race":
        reveal, total = race_timeline(ep)
        hits = [(r, "pop") for r in reveal[1:]] + [(reveal[0], "boom")]
        draw = draw_race
    else:
        reveal, total = scale_timeline(ep)
        hits = [(r, "whoosh") for r in reveal[:-1]] + [(reveal[-1], "boom")]
        draw = draw_scale
    hits.append((1.0, "whoosh"))
    os.makedirs(OUT, exist_ok=True)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    def frame(t):
        background(c, t, th)
        header(c, t, ep, th)
        draw(c, t, ep, th)
        cta(c, t, total, ep, th)
        cover(c, t, ep, th)
    if preview:
        times = ep.get("preview_t") or [0.4, 2.5, total * 0.45, total * 0.7, total - 3.5, total - 1.0]
        ims = []
        for t in times:
            frame(t); surf.flush()
            a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
            ims.append(Image.fromarray(a[..., [2, 1, 0]].copy()).resize((270, 480)))
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for k, im in enumerate(ims): sheet.paste(im, (270 * k, 0))
        p = os.path.join(OUT, f"{ep_id}_preview.png"); sheet.save(p); print(p); return
    mus = os.path.join(OUT, f"{ep_id}_music.wav")
    music(mus, total, ep.get("seed", 1), ep.get("bpm", 112), hits)
    dst = os.path.join(OUT, f"{ep_id}.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", mus, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    nfr = int(total * FPS)
    for f in range(nfr):
        frame(f / FPS); surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    os.remove(mus)
    print(dst, round(total, 1))

if __name__ == "__main__":
    render(sys.argv[1], "--preview" in sys.argv)
