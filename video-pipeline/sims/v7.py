"""Seven Bounce Lab Shorts that differ in everything: mechanic, art style, typography, text layout, HUD,
instrument and length — so the channel never looks like a template factory.

    python3 sims/v7.py N [N ...]      -> out/v7_0N_<name>.mp4 + cover
    python3 sims/v7.py --dry N        -> only simulate and print the length
"""
import colorsys, math, os, sys
import numpy as np
import cairo
import lab as L
import vsynth as V

W, H, FPS = 1080, 1920, 60
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")


def txt(c, s, x, y, size, font, fill, stroke=None, sw=0.12, align="center", bold=False, a=1.0):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(s).x_advance
    x0 = {"center": x - w / 2, "left": x, "right": x - w}[align]
    c.new_path()
    c.move_to(x0, y)
    c.text_path(s)
    if stroke:
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*stroke, a)
        c.set_line_width(size * sw)
        c.stroke_preserve()
    c.set_source_rgba(*fill, a)
    c.fill()
    return w


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def grain(seed, n, colr, alpha, w=W, h=H, size=(1, 3)):
    """A speckle texture drawn once and reused (paper, chalkboard, felt)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    r = np.random.default_rng(seed)
    for x, y, z, a in zip(r.uniform(0, w, n), r.uniform(0, h, n), r.uniform(*size, n), r.uniform(0.3, 1, n)):
        c.set_source_rgba(*colr, alpha * a)
        c.rectangle(x, y, z, z)
        c.fill()
    return s


_TEX = {}


def tex(key, fn):
    if key not in _TEX:
        _TEX[key] = fn()
    return _TEX[key]


# ================================================================ 1. marble race (paper + wood, Bebas Neue, marimba)
MCOL = [((0.90, 0.20, 0.22), "RED"), ((0.20, 0.45, 0.90), "BLUE"), ((0.18, 0.70, 0.35), "GREEN"), ((0.98, 0.75, 0.10), "YELLOW")]


def race_track(seed):
    r = np.random.default_rng(seed)
    segs = []
    for k in range(7):
        yh = 560 + k * 165
        if k % 2 == 0:
            segs.append(((70, yh), (895, yh + 105)))
        else:
            segs.append(((1010, yh), (185, yh + 105)))
    segs += [((70, 470), (70, 1790)), ((1010, 470), (1010, 1790)), ((70, 1790), (1010, 1790))]
    bumps = []
    for k in range(7):
        (x0, y0), (x1, y1) = segs[k]
        u = r.uniform(0.3, 0.75)
        u = u  # (bumps removed: they stalled the marbles)
    return segs, bumps


def sim_race(seed=1, g=1500.0, r=22.0):
    rng = np.random.default_rng(seed)
    segs, bumps = race_track(seed)
    P = np.array([[110.0 + i * 52 + rng.uniform(-6, 6), 500.0 - (i % 2) * 30] for i in range(4)])
    Vv = np.array([[rng.uniform(40, 120), 0.0] for _ in range(4)])
    ang = np.zeros(4)
    level = np.zeros(4, int)
    fin = [None] * 4
    order = []
    frames, events = [], []
    SUB = 8
    dt = 1 / FPS / SUB
    t, last_clack, done = 0.0, -1, None
    A = np.array([s[0] for s in segs], float)
    B = np.array([s[1] for s in segs], float)
    while True:
        for _ in range(SUB):
            t += dt
            Vv[:, 1] += g * dt
            P += Vv * dt
            for i in range(4):
                p = P[i]
                AB = B - A
                u = np.clip(((p - A) * AB).sum(1) / (AB * AB).sum(1), 0, 1)
                Q = A + AB * u[:, None]
                d = np.hypot(*(p - Q).T)
                for j in np.where(d < r)[0]:
                    n = (p - Q[j]) / max(d[j], 1e-6)
                    P[i] = Q[j] + n * r
                    vn = Vv[i] @ n
                    if vn < 0:
                        Vv[i] -= 1.3 * vn * n
                    Vv[i] *= 0.99997
                for bx, by, br in bumps:
                    dd = math.hypot(P[i][0] - bx, P[i][1] - by)
                    if dd < r + br:
                        n = (P[i] - (bx, by)) / dd
                        P[i] = np.array([bx, by]) + n * (r + br)
                        vn = Vv[i] @ n
                        if vn < 0:
                            Vv[i] -= 1.5 * vn * n
                lv = int(np.clip((P[i][1] - 560 + 60) // 165, 0, 7))
                if lv > level[i]:
                    level[i] = lv
                    events.append((t, "drop", int(lv)))
                if fin[i] is None and P[i][1] > 1700:
                    fin[i] = t
                    order.append(i)
                    events.append((t, "finish", len(order)))
                ang[i] += Vv[i][0] / r * dt
            for i in range(4):
                for j in range(i + 1, 4):
                    dvec = P[i] - P[j]
                    dd = math.hypot(*dvec)
                    if dd < 2 * r:
                        n = dvec / dd
                        ov = 2 * r - dd
                        P[i] += n * ov / 2
                        P[j] -= n * ov / 2
                        rel = (Vv[i] - Vv[j]) @ n
                        if rel < 0:
                            Vv[i] -= rel * n
                            Vv[j] += rel * n
                            if t - last_clack > 0.12 and abs(rel) > 60:
                                events.append((t, "clack", min(1, abs(rel) / 400))); last_clack = t
        if len(order) == 4 and done is None:
            done = t
        frames.append(dict(t=t, P=P.copy(), ang=ang.copy(), order=list(order)))
        if (done and t > done + 2.5) or t > 55:
            break
    return dict(frames=frames, events=events, segs=segs, bumps=bumps, r=r, fin=fin, done_at=done, seed=seed, loop=False)


def draw_race(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.96, 0.92, 0.84)
    c.paint()
    c.set_source_surface(tex("paper", lambda: grain(3, 26000, (0.45, 0.35, 0.2), 0.10)), 0, 0)
    c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, y0), (x1, y1) in S["segs"]:
        for lw, colr in ((26, (0.33, 0.20, 0.10)), (18, (0.72, 0.50, 0.28))):
            c.set_line_width(lw)
            c.set_source_rgb(*colr)
            c.move_to(x0, y0); c.line_to(x1, y1)
            c.stroke()
    for bx, by, br in S["bumps"]:
        c.arc(bx, by, br, math.pi, 2 * math.pi)
        c.set_source_rgb(0.33, 0.20, 0.10)
        c.fill()
    # checkered finish strip
    for k in range(24):
        c.set_source_rgb(*((0.1, 0.1, 0.1) if k % 2 else (1, 1, 1)))
        c.rectangle(80 + k * 38.5, 1700, 38.5, 14)
        c.fill()
    r = S["r"]
    for i in range(4):
        x, y = f["P"][i]
        colr = MCOL[i][0]
        c.arc(x + 4, y + 5, r, 0, 2 * math.pi)
        c.set_source_rgba(0, 0, 0, 0.18)
        c.fill()
        gr = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, 2, x, y, r)
        gr.add_color_stop_rgb(0, *(min(1, v + 0.45) for v in colr))
        gr.add_color_stop_rgb(1, *(v * 0.75 for v in colr))
        c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source(gr)
        c.fill()
        a = f["ang"][i]
        c.set_source_rgba(1, 1, 1, 0.7)
        c.set_line_width(4)
        c.move_to(x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75)
        c.line_to(x - math.cos(a) * r * 0.75, y - math.sin(a) * r * 0.75)
        c.stroke()
    if S.get("nohud"):
        return
    txt(c, "4 MARBLES.", 70, 200, 120, "Bebas Neue", (0.12, 0.1, 0.1), align="left")
    txt(c, "ONLY 1 WINS.", 70, 320, 120, "Bebas Neue", (0.85, 0.18, 0.2), align="left")
    # live ranking (finished first, then lowest on screen)
    rank = f["order"] + sorted([i for i in range(4) if i not in f["order"]], key=lambda i: -f["P"][i][1])
    for k, i in enumerate(rank):
        y = 130 + k * 72
        c.arc(820, y - 18, 22, 0, 2 * math.pi)
        c.set_source_rgb(*MCOL[i][0])
        c.fill()
        txt(c, f"{k + 1}", 770, y, 54, "Bebas Neue", (0.12, 0.1, 0.1), align="center")
        txt(c, MCOL[i][1], 856, y, 50, "Bebas Neue", (0.12, 0.1, 0.1), align="left")
    if f["order"]:
        w = f["order"][0]
        tw = S["fin"][w]
        k = ease((t - tw) / 0.3)
        c.save(); c.translate(540, 1880); c.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k)
        txt(c, f"{MCOL[w][1]} WINS!", 0, 0, 110, "Bebas Neue", MCOL[w][0], stroke=(0.1, 0.08, 0.05), sw=0.06, a=k)
        c.restore()


def audio_race(S, path):
    tr = V.Track(S["frames"][-1]["t"])
    scale = [60, 62, 64, 67, 69, 72, 74, 76, 79]
    tr.put(V.marimba(V.hz(48), 1.0), 0, 0.8)
    for t, k, v in S["events"]:
        if k == "drop":
            for j, m in enumerate((scale[v], scale[v] + 7)):
                tr.put(V.marimba(V.hz(m)), t + j * 0.07, 0.5)
        elif k == "clack":
            tr.put(V.marimba(V.hz(84 + int(v * 7))), t, 0.25 * v)
        elif k == "finish":
            for j, m in enumerate((72, 76, 79, 84)[:5 - v]):
                tr.put(V.bell(V.hz(m), 1.8), t + j * 0.05, 0.3)
    # light woodblock pulse so the race has a tempo
    beat = 60 / 120
    tt = 0.0
    while tt < S["frames"][-1]["t"]:
        tr.put(V.xylo(V.hz(96), 0.08), tt, 0.08)
        tt += beat
    tr.save(path)


# ================================================================ 2. pendulum wave (chalkboard, Caveat, music box)
PCOL = [(1.0, 0.75, 0.75), (1.0, 0.88, 0.6), (0.85, 1.0, 0.7), (0.65, 0.92, 1.0), (0.85, 0.75, 1.0)]


def sim_pendulum(n=15, period=40.0, base=24, dur=43.0, amp=0.42):
    freqs = [(base + i) / period for i in range(n)]
    frames = [dict(t=k / FPS) for k in range(int(dur * FPS))]
    events = []
    for i, f in enumerate(freqs):
        k = 0
        while True:
            t = (k + 0.5) / (2 * f)
            if t > dur:
                break
            events.append((t, "cross", i))
            k += 1
    events.sort()
    return dict(frames=frames, events=events, freqs=freqs, amp=amp, n=n, period=period, done_at=period, loop=False)


def draw_pendulum(c, S, fi):
    t = S["frames"][fi]["t"]
    c.set_source_rgb(0.13, 0.22, 0.18)
    c.paint()
    c.set_source_surface(tex("chalk", lambda: grain(5, 40000, (1, 1, 1), 0.06)), 0, 0)
    c.paint()
    n = S["n"]
    fmax = max(S["freqs"])
    Lmax, top = 1120.0, 470.0
    xs = np.linspace(110, 970, n)
    c.set_source_rgba(1, 1, 1, 0.8)
    c.set_line_width(7)
    c.move_to(80, top); c.line_to(1000, top)
    c.stroke()
    bobs = []
    for i, f in enumerate(S["freqs"]):
        Lp = Lmax * (S["freqs"][0] / f) ** 2
        th = S["amp"] * math.cos(2 * math.pi * f * t)
        x, y = 540 + (xs[i] - 540) * 0.25 + Lp * math.sin(th) * 1.6, top + Lp * math.cos(th)
        x = xs[i] + Lp * math.sin(th) * 0.3
        bobs.append((x, y))
        c.set_source_rgba(1, 1, 1, 0.55)
        c.set_line_width(2.2)
        c.move_to(xs[i], top); c.line_to(x, y)
        c.stroke()
    # the "snake" through all bobs
    c.set_source_rgba(1, 1, 1, 0.25)
    c.set_line_width(3)
    c.set_dash([10, 12])
    c.move_to(*bobs[0])
    for b in bobs[1:]:
        c.line_to(*b)
    c.stroke()
    c.set_dash([])
    rng = np.random.default_rng(fi)
    for i, (x, y) in enumerate(bobs):
        colr = PCOL[i % len(PCOL)]
        c.arc(x, y, 26, 0, 2 * math.pi)
        c.set_source_rgba(*colr, 0.85)
        c.fill()
        for k in range(2):  # rough chalk edge
            c.arc(x + rng.normal(0, 1), y + rng.normal(0, 1), 26 + rng.normal(0, 1.2), 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.35)
            c.set_line_width(2)
            c.stroke()
    if S.get("nohud"):
        return
    txt(c, "15 pendulums.", 540, 190, 118, "Caveat", (1, 1, 1), bold=True, a=0.92)
    txt(c, "Keep watching until 0:40...", 540, 300, 68, "Caveat", (1.0, 0.88, 0.6), bold=True, a=0.92)
    txt(c, f"t = {t:4.1f} s", 540, 1790, 76, "Caveat", (1, 1, 1), bold=True, a=0.85)
    if t >= S["period"] - 0.3:
        k = ease((t - S["period"] + 0.3) / 0.6)
        txt(c, "...and they line up again.", 540, 1690, 74, "Caveat", (0.85, 1.0, 0.7), bold=True, a=k)


def audio_pendulum(S, path):
    tr = V.Track(S["frames"][-1]["t"])
    notes = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86, 88, 90, 93, 95]
    cache = {}
    for t, k, i in S["events"]:
        if i not in cache:
            cache[i] = V.musicbox(V.hz(notes[i]))
        tr.put(cache[i], t, 0.16)
    for m in (50, 57, 62, 66):
        tr.put(V.pad([V.hz(m)], S["frames"][-1]["t"], 4.0), 0, 0.25)
    tr.put(V.bell(V.hz(86), 3.0), S["period"], 0.6)
    tr.save(path, drive=1.0)


# ================================================================ 3. trail trap (neon, Orbitron, chiptune)
def sim_trail(seed=3, size=900.0, r=6.0, speed=430.0, gx=150):
    rng = np.random.default_rng(seed)
    ox, oy = (W - size) / 2, 560.0
    p = np.array([size / 2 + rng.uniform(-60, 60), size / 2 + rng.uniform(-60, 60)])
    a = rng.uniform(0, 2 * np.pi)
    v = np.array([math.cos(a), math.sin(a)]) * speed
    pts = [p.copy()]
    frames, events = [], []
    SUB = 6
    dt = 1 / FPS / SUB
    t, last, done, free = 0.0, -1, None, 1.0
    cell = size / gx
    while True:
        for _ in range(SUB):
            t += dt
            if done is not None:
                continue
            p = p + v * dt
            for ax in (0, 1):
                if p[ax] < r and v[ax] < 0 or p[ax] > size - r and v[ax] > 0:
                    v[ax] *= -1
                    if t - last > 0.05:
                        events.append((t, "bounce", 0)); last = t
            if len(pts) > 24:
                A = np.array(pts[:-23])
                Bp = np.array(pts[1:-22])
                AB = Bp - A
                L2 = np.maximum((AB * AB).sum(1), 1e-6)
                u = np.clip(((p - A) * AB).sum(1) / L2, 0, 1)
                Q = A + AB * u[:, None]
                d = np.hypot(*(p - Q).T)
                j = int(np.argmin(d))
                if d[j] < r + 3:
                    n = (p - Q[j]) / max(d[j], 1e-6)
                    if v @ n < 0:
                        v = v - 2 * (v @ n) * n
                        if t - last > 0.05:
                            events.append((t, "bounce", 1)); last = t
                    p = Q[j] + n * (r + 3.2)
        if done is None:
            pts.append(p.copy())
        if fi_check := (len(frames) % 15 == 0 and done is None and len(pts) > 30):
            grid = np.zeros((gx, gx), bool)
            arr = np.array(pts[:-25])
            mids = (arr[1:] + arr[:-1]) / 2
            allp = np.vstack([arr, mids, (arr[1:] * 3 + arr[:-1]) / 4, (arr[1:] + arr[:-1] * 3) / 4])
            ij = np.clip((allp // cell).astype(int), 0, gx - 1)
            grid[ij[:, 1], ij[:, 0]] = True
            start = tuple(np.clip((p // cell).astype(int), 0, gx - 1))[::-1]
            seen = np.zeros_like(grid)
            stack = [start]
            seen[start] = True
            cnt = 0
            while stack:
                y, x = stack.pop()
                cnt += 1
                for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= yy < gx and 0 <= xx < gx and not seen[yy, xx] and not grid[yy, xx]:
                        seen[yy, xx] = True
                        stack.append((yy, xx))
            free = cnt / (gx * gx)
            if free < 0.004 and t > 3:
                done = t
                events.append((t, "trapped", 0))
        frames.append(dict(t=t, n=len(pts), p=p.copy(), free=free))
        if (done and t > done + 2.5) or t > 62:
            break
    return dict(frames=frames, events=events, pts=np.array(pts), ox=ox, oy=oy, size=size, r=r, done_at=done, loop=False)


def draw_trail(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.015, 0.01, 0.03)
    c.paint()
    ox, oy, size = S["ox"], S["oy"], S["size"]
    for lw, a in ((24, 0.08), (12, 0.2), (5, 1.0)):
        c.set_source_rgba(0.2, 1.0, 0.95, a)
        c.set_line_width(lw)
        c.rectangle(ox, oy, size, size)
        c.stroke()
    pts = S["pts"][:f["n"]]
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    chunk = 12
    for lw, al in ((14, 0.12), (5, 1.0)):
        c.set_line_width(lw)
        for k in range(0, max(0, len(pts) - 1), chunk):
            seg = pts[k:k + chunk + 1]
            colr = colorsys.hsv_to_rgb((k / 900.0) % 1.0, 0.85, 1.0)
            c.set_source_rgba(*colr, al)
            c.move_to(ox + seg[0][0], oy + seg[0][1])
            for q in seg[1:]:
                c.line_to(ox + q[0], oy + q[1])
            c.stroke()
    x, y = ox + f["p"][0], oy + f["p"][1]
    g = cairo.RadialGradient(x, y, 2, x, y, 60)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.6)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g)
    c.arc(x, y, 60, 0, 2 * math.pi)
    c.fill()
    c.arc(x, y, S["r"], 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1)
    c.fill()
    if S.get("nohud"):
        return
    # title: big in the middle for 2 s, then slides to the top
    k = ease((t - 1.8) / 0.5)
    yy = 960 * (1 - k) + 250 * k
    sz = 86 * (1 - k) + 62 * k
    if k < 1:
        c.set_source_rgba(0, 0, 0, 0.6 * (1 - k))
        c.paint()
    txt(c, "IT CAN'T CROSS", 540, yy - sz * 0.7, sz, "Orbitron Black", (1, 1, 1))
    txt(c, "ITS OWN PATH", 540, yy + sz * 0.55, sz, "Orbitron Black", (1.0, 0.3, 0.85))
    txt(c, "ROOM LEFT", 540, 1610, 44, "Orbitron", (0.6, 0.9, 1.0))
    pct = f["free"] * 100
    txt(c, f"{pct:4.1f}%", 540, 1740, 120, "Orbitron Black", (0.2, 1.0, 0.95))
    if S["done_at"] and t >= S["done_at"]:
        a = ease((t - S["done_at"]) / 0.3)
        c.set_source_rgba(0, 0, 0, 0.45 * a)
        c.paint()
        txt(c, "TRAPPED!", 540, 1010, 150, "Orbitron Black", (1.0, 0.25, 0.4), a=a)
        txt(c, f"after {S['done_at']:.1f} s", 540, 1110, 60, "Orbitron", (1, 1, 1), a=a)


def audio_trail(S, path):
    T = S["frames"][-1]["t"]
    tr = V.Track(T)
    sc = [48, 51, 53, 55, 58, 60, 63, 65, 67, 70, 72]
    rng = np.random.default_rng(4)
    for t, k, v in S["events"]:
        if k == "bounce":
            m = sc[int(rng.integers(len(sc)))] + 12
            tr.put(V.square(V.hz(m), 0.12, 0.25 if v else 0.5), t, 0.35)
        elif k == "trapped":
            tr.put(V.zap(0.8), t, 0.9)
            for j, m in enumerate((60, 63, 67, 72)):
                tr.put(V.square(V.hz(m), 0.7, 0.5), t + 0.25 + j * 0.06, 0.25)
    end = S["done_at"] or T
    tt, k = 0.0, 0
    while tt < end:
        tr.put(V.thud(55, 0.2), tt, 0.5 if k % 2 == 0 else 0.25)
        tr.put(V.square(V.hz(36 + (0, 0, 3, 5)[(k // 4) % 4]), 0.18, 0.5), tt, 0.18)
        tt += 0.25
        k += 1
    tr.save(path)


# ================================================================ 4. pool break (felt, Poppins Black, real clacks)
POOLC = {1: (0.98, 0.78, 0.1), 2: (0.1, 0.3, 0.85), 3: (0.9, 0.15, 0.15), 4: (0.45, 0.2, 0.6), 5: (1.0, 0.5, 0.1),
         6: (0.1, 0.55, 0.25), 7: (0.55, 0.15, 0.15), 8: (0.05, 0.05, 0.05)}
TX0, TX1, TY0, TY1 = 150.0, 930.0, 470.0, 1690.0
POCKETS = [(TX0, TY0), (TX1, TY0), (TX0, TY1), (TX1, TY1), (TX0 - 6, (TY0 + TY1) / 2), (TX1 + 6, (TY0 + TY1) / 2)]


def sim_pool(seed=4, r=21.0, shots=6):
    rng = np.random.default_rng(seed)
    pos, ids = [[540.0, 1450.0]], [0]
    order = [1, 9, 2, 10, 8, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15]
    k = 0
    for row in range(5):
        for j in range(row + 1):
            pos.append([540 + (j - row / 2) * (2 * r + 0.6), 820 - row * (2 * r + 0.6) * 0.866])
            ids.append(order[k]); k += 1
    P = np.array(pos)
    Vv = np.zeros_like(P)
    alive = np.ones(len(P), bool)
    Vv[0] = [rng.uniform(-60, 60), -3200]
    shot_t, nshot = 0.0, 1
    frames, events = [], [(0.0, "cue", 1.0)]
    potted = []
    SUB = 10
    dt = 1 / FPS / SUB
    t, done = 0.0, None
    lastc = -1
    while True:
        for _ in range(SUB):
            t += dt
            Vv *= math.exp(-0.75 * dt)
            sp = np.hypot(Vv[:, 0], Vv[:, 1])
            Vv[sp < 6] = 0
            P += Vv * dt
            idx = np.where(alive)[0]
            # pockets
            for i in idx:
                for (px, py) in POCKETS:
                    if math.hypot(P[i, 0] - px, P[i, 1] - py) < 36:
                        alive[i] = False
                        Vv[i] = 0
                        events.append((t, "pot", ids[i]))
                        if ids[i] != 0:
                            potted.append((ids[i], t))
                        break
            idx = np.where(alive)[0]
            # cushions (open near pockets)
            for i in idx:
                near = min(math.hypot(P[i, 0] - px, P[i, 1] - py) for px, py in POCKETS) < 52
                if near:
                    continue
                for ax, lo, hi in ((0, TX0, TX1), (1, TY0, TY1)):
                    if P[i, ax] < lo + r and Vv[i, ax] < 0 or P[i, ax] > hi - r and Vv[i, ax] > 0:
                        Vv[i, ax] *= -0.85
                        P[i, ax] = min(max(P[i, ax], lo + r), hi - r)
                        if abs(Vv[i, ax]) > 120:
                            events.append((t, "cushion", min(1, abs(Vv[i, ax]) / 1500)))
            # ball-ball
            Q = P[idx]
            D = Q[:, None, :] - Q[None, :, :]
            dist = np.hypot(D[..., 0], D[..., 1])
            ii, jj = np.where(np.triu(dist < 2 * r, 1))
            for a, b in zip(ii, jj):
                i, j = idx[a], idx[b]
                d = max(dist[a, b], 1e-6)
                n = (P[i] - P[j]) / d
                ov = 2 * r - d
                P[i] += n * ov / 2
                P[j] -= n * ov / 2
                rel = (Vv[i] - Vv[j]) @ n
                if rel < 0:
                    Vv[i] -= rel * n * 0.96
                    Vv[j] += rel * n * 0.96
                    if abs(rel) > 40 and t - lastc > 0.012:
                        events.append((t, "clack", min(1, abs(rel) / 1800))); lastc = t
        moving = np.hypot(Vv[:, 0], Vv[:, 1]).max() > 0
        if not moving and done is None and t - shot_t > 0.8:
            objs = [i for i in range(1, len(P)) if alive[i]]
            if nshot >= shots or not objs:
                done = t
            else:
                if not alive[0]:
                    alive[0] = True
                    P[0] = [540, 1450]
                best = None
                for i in objs:
                    for (px, py) in POCKETS:
                        to_p = np.array([px, py]) - P[i]
                        to_p /= np.linalg.norm(to_p)
                        ghost = P[i] - to_p * 2 * r
                        aim = ghost - P[0]
                        dl = np.linalg.norm(aim)
                        if dl < 60:
                            continue
                        cut = aim / dl @ to_p
                        if cut < 0.35:
                            continue
                        others = [P[o] for o in range(len(P)) if alive[o] and o not in (0, i)]

                        def clear(a0, b0, skip=2 * r + 1):
                            ab = b0 - a0
                            L2 = ab @ ab
                            for q in others:
                                u = np.clip((q - a0) @ ab / L2, 0, 1)
                                if np.linalg.norm(a0 + ab * u - q) < skip:
                                    return False
                            return True
                        score = cut - (0 if clear(P[0], ghost) and clear(P[i], np.array([px, py])) else 2)
                        if best is None or score > best[0]:
                            best = (score, aim / dl)
                if best is None:
                    best = (0, (P[objs[0]] - P[0]) / np.linalg.norm(P[objs[0]] - P[0]))
                Vv[0] = best[1] * rng.uniform(1500, 1900)
                shot_t = t
                nshot += 1
                events.append((t, "cue", 0.8))
        frames.append(dict(t=t, P=P.copy(), alive=alive.copy(), potted=list(potted), nshot=nshot))
        if (done and t > done + 2.5) or t > 50:
            break
    return dict(frames=frames, events=events, ids=ids, r=r, done_at=done, potted=potted, shots=shots, loop=False)


def pool_ball(c, x, y, r, num):
    c.arc(x + 3, y + 4, r, 0, 2 * math.pi)
    c.set_source_rgba(0, 0, 0, 0.3)
    c.fill()
    if num == 0:
        base = (0.97, 0.96, 0.92)
    else:
        base = POOLC[num if num <= 8 else num - 8]
    stripe = num > 8
    c.arc(x, y, r, 0, 2 * math.pi)
    c.set_source_rgb(*((0.97, 0.96, 0.92) if stripe else base))
    c.fill()
    if stripe:
        c.save()
        c.arc(x, y, r, 0, 2 * math.pi)
        c.clip()
        c.rectangle(x - r, y - r * 0.55, 2 * r, r * 1.1)
        c.set_source_rgb(*base)
        c.fill()
        c.restore()
    if num:
        c.arc(x, y, r * 0.48, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1)
        c.fill()
        txt(c, str(num), x, y + r * 0.22, r * 0.62, "Poppins Black", (0.05, 0.05, 0.05))
    g = cairo.RadialGradient(x - r * 0.4, y - r * 0.45, 1, x - r * 0.3, y - r * 0.3, r * 0.7)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.7)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.arc(x, y, r, 0, 2 * math.pi)
    c.set_source(g)
    c.fill()


def draw_pool(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.12, 0.08, 0.06)
    c.paint()
    L_.rr(c, TX0 - 70, TY0 - 70, TX1 - TX0 + 140, TY1 - TY0 + 140, 40)
    c.set_source_rgb(0.42, 0.22, 0.10)
    c.fill()
    c.rectangle(TX0 - 22, TY0 - 22, TX1 - TX0 + 44, TY1 - TY0 + 44)
    c.set_source_rgb(0.03, 0.40, 0.22)
    c.fill()
    c.rectangle(TX0, TY0, TX1 - TX0, TY1 - TY0)
    g = cairo.RadialGradient(540, 1080, 100, 540, 1080, 800)
    g.add_color_stop_rgb(0, 0.06, 0.55, 0.30)
    g.add_color_stop_rgb(1, 0.03, 0.38, 0.20)
    c.set_source(g)
    c.fill()
    c.set_source_surface(tex("felt", lambda: grain(9, 30000, (0, 0, 0), 0.07)), 0, 0)
    c.paint()
    for px, py in POCKETS:
        c.arc(px, py, 38, 0, 2 * math.pi)
        c.set_source_rgb(0.02, 0.02, 0.02)
        c.fill()
    for k in range(1, 4):
        for x in (TX0 - 46, TX1 + 46):
            c.arc(x, TY0 + (TY1 - TY0) * k / 4 + (0 if k != 2 else 60), 6, 0, 2 * math.pi)
            c.set_source_rgb(0.95, 0.9, 0.75)
            c.fill()
    c.set_source_rgba(1, 1, 1, 0.25)
    c.set_line_width(3)
    c.move_to(TX0, 1450); c.line_to(TX1, 1450)
    c.stroke()
    for i, (x, y) in enumerate(f["P"]):
        if f["alive"][i]:
            pool_ball(c, x, y, S["r"], S["ids"][i])
    if S.get("nohud"):
        return
    txt(c, f"SHOT {min(f['nshot'], S['shots'])}/{S['shots']}", 540, 140, 54, "Poppins Black", (1.0, 0.85, 0.4))
    txt(c, "HOW MANY GO IN?", 540, 250, 92, "Poppins Black", (1, 1, 1), stroke=(0, 0, 0), sw=0.1)
    n = len(f["potted"])
    txt(c, f"POTTED: {n}", 540, 1830, 78, "Poppins Black", (1, 1, 1))
    for k, (num, tp) in enumerate(f["potted"]):
        s = ease((t - tp) / 0.25)
        pool_ball(c, 540 - (len(f["potted"]) - 1) * 26 + k * 52, 1870 - 1000 if False else 1760 + 20 * (1 - s), 20, num)


class L_:
    @staticmethod
    def rr(c, x, y, w, h, r):
        c.new_sub_path()
        c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        c.close_path()


def audio_pool(S, path):
    tr = V.Track(S["frames"][-1]["t"])
    up = [64, 67, 69, 71, 74, 76, 79, 81, 83, 86, 88, 91, 93, 95, 98]
    k = 0
    for t, kind, v in S["events"]:
        if kind == "clack":
            tr.put(V.clack(v), t, 0.9 * v + 0.1)
        elif kind == "cushion":
            tr.put(V.thud(90, 0.15), t, 0.35 * v)
        elif kind == "cue":
            tr.put(V.clack(1.0), t, 0.9)
            tr.put(V.thud(140, 0.1), t, 0.4)
        elif kind == "pot":
            tr.put(V.thud(60, 0.4), t, 0.8)
            tr.put(V.clack(0.5), t + 0.05, 0.3)
            if v:
                tr.put(V.xylo(V.hz(up[min(k, 14)]), 0.6), t + 0.08, 0.5)
                k += 1
    tr.save(path, drive=1.0)


# ================================================================ 5. hourglass (pixel art, JetBrains Mono, sand hiss)
GW, GH, CELL, GY0 = 120, 180, 9, 250
SANDC = np.array([(0, 0, 0), (255, 99, 132), (255, 159, 64), (255, 214, 92), (110, 220, 140), (90, 170, 255), (180, 120, 255)],
                 np.uint8)


def hour_mask(neck=1):
    m = np.zeros((GH, GW), bool)
    for r in range(4, GH - 4):
        w = neck + (abs(r - GH / 2) / (GH / 2 - 4)) ** 1.15 * 56
        lo, hi = int(round(60 - w)), int(round(60 + w))
        m[r, max(2, lo):min(GW - 2, hi)] = True
    return m


def sim_sand(seed=5, neck=1):
    rng = np.random.default_rng(seed)
    mask = hour_mask(neck)
    g = np.zeros((GH, GW), np.int8)
    for r in range(10, 80):
        g[r][mask[r]] = 1 + (r - 10) // 12
    total = int((g > 0).sum())
    frames, events = [], []
    t, done = 0.0, None
    left_prev = None
    stripe_alive = {k: True for k in range(1, 7)}
    fr = 0
    while True:
        moved_neck = 0
        for _ in range(1):
            for r in range(GH - 2, -1, -1):
                row, below = g[r], g[r + 1]
                can = (row > 0) & (below == 0) & mask[r + 1]
                if can.any():
                    if r == GH // 2 - 1:
                        moved_neck += int(can.sum())
                    below[can] = row[can]
                    row[can] = 0
                for d in ((-1, 1) if (fr + r) % 2 else (1, -1)):
                    sh_below = np.roll(below, -d)
                    sh_mask = np.roll(mask[r + 1], -d)
                    can = (row > 0) & (sh_below == 0) & sh_mask & (rng.random(GW) < 0.85)
                    if d == 1:
                        can[-1] = False
                    else:
                        can[0] = False
                    if can.any():
                        tgt = np.where(can)[0] + d
                        below[tgt] = row[can]
                        row[can] = 0
        fr += 1
        t = fr / FPS
        top = g[:GH // 2]
        left = int((top > 0).sum())
        for k in range(1, 7):
            if stripe_alive[k] and not (top == k).any():
                stripe_alive[k] = False
                events.append((t, "stripe", k))
        if left == 0 and done is None:
            done = t
            events.append((t, "done", 0))
        events.append((t, "flow", moved_neck))
        frames.append(dict(t=t, g=g.copy(), left=left / total))
        if (done and t > done + 2.5) or t > 70:
            break
    return dict(frames=frames, events=events, mask=mask, done_at=done, loop=False)


def draw_sand(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.10, 0.07, 0.18)
    c.paint()
    rng = np.random.default_rng(1)
    for x, y in zip(rng.integers(0, W // 9, 70), rng.integers(0, H // 9, 70)):
        c.set_source_rgba(1, 1, 1, 0.25 + 0.25 * math.sin(t * 2 + x))
        c.rectangle(x * 9, y * 9, 9, 9)
        c.fill()
    mask = S["mask"]
    img = np.zeros((GH, GW, 4), np.uint8)
    img[..., 3] = 0
    glass = mask & (f["g"] == 0)
    img[glass] = (90, 60, 50, 255)     # BGRA: dark inside of the glass
    sand = f["g"] > 0
    col = SANDC[f["g"].clip(0)]
    img[sand, 0], img[sand, 1], img[sand, 2], img[sand, 3] = col[sand][:, 2], col[sand][:, 1], col[sand][:, 0], 255
    edge = (~mask) & (np.roll(mask, 1, 0) | np.roll(mask, -1, 0) | np.roll(mask, 1, 1) | np.roll(mask, -1, 1))
    img[edge] = (255, 230, 170, 255)
    big = np.ascontiguousarray(np.repeat(np.repeat(img, CELL, 0), CELL, 1))
    surf = cairo.ImageSurface.create_for_data(big, cairo.FORMAT_ARGB32, GW * CELL, GH * CELL)
    c.set_source_surface(surf, 0, GY0)
    c.paint()
    if S.get("nohud"):
        return
    txt(c, "HOW LONG IS", 540, 110, 70, "JetBrains Mono ExtraBold", (1.0, 0.85, 0.35))
    txt(c, "THIS HOURGLASS?", 540, 195, 70, "JetBrains Mono ExtraBold", (1, 1, 1))
    txt(c, f"{min(t, S['done_at'] or t):05.2f}", 540, 1890, 64, "JetBrains Mono ExtraBold", (0.6, 1.0, 0.7))
    txt(c, f"SAND LEFT {int(round(f['left'] * 100)):3d}%", 540, 1810, 40, "JetBrains Mono ExtraBold", (1, 1, 1))
    if S["done_at"] and t >= S["done_at"]:
        a = ease((t - S["done_at"]) / 0.3)
        txt(c, f"{S['done_at']:.1f} SECONDS!", 540, 1020, 84, "JetBrains Mono ExtraBold", (1.0, 0.85, 0.35),
            stroke=(0.1, 0.05, 0.2), sw=0.2, a=a)


def audio_sand(S, path):
    T = S["frames"][-1]["t"]
    tr = V.Track(T)
    flow = np.zeros(len(tr.x), np.float32)
    for t, k, v in S["events"]:
        if k == "flow":
            i = int(t * V.SR)
            flow[i:i + V.SR // FPS] = min(1.0, v / 4)
        elif k == "stripe":
            tr.put(V.bell(V.hz((72, 74, 76, 79, 81, 84)[v - 1]), 2.5), t, 0.5)
        elif k == "done":
            for j, m in enumerate((60, 67, 72, 76, 79)):
                tr.put(V.bell(V.hz(m), 3.0), t + j * 0.08, 0.35)
    hiss = V.lowpass(V.noise(len(flow) / V.SR, 7), 9)
    sm = np.convolve(flow, np.ones(2000) / 2000, "same")
    tr.x += hiss[:len(tr.x)] * sm * 0.25
    for s in range(int(T)):
        tr.put(V.xylo(V.hz(91 if s % 2 else 86), 0.07), float(s), 0.12)
    tr.save(path, drive=1.0)


# ================================================================ 6. three stars (space, Audiowide, pad + bells)
ZS = 1.5
SCOL = [((1.0, 0.62, 0.25), "ORANGE"), ((0.35, 0.85, 1.0), "BLUE"), ((1.0, 0.35, 0.75), "PINK")]


def sim_three(seed=6, GM=2.2e6, eps=14.0, dur=60.0):
    rng = np.random.default_rng(seed)
    P = rng.uniform(-170, 170, (3, 2))
    P -= P.mean(0)
    Vv = rng.uniform(-70, 70, (3, 2))
    Vv -= Vv.mean(0)
    sub = 20
    dt = 1 / FPS / sub
    frames, events, trail = [], [], []
    t, done, out = 0.0, None, None
    lastb = {}

    def acc(P):
        A = np.zeros_like(P)
        for i in range(3):
            for j in range(3):
                if i != j:
                    d = P[j] - P[i]
                    A[i] += GM * d / (d @ d + eps * eps) ** 1.5
        return A

    a = acc(P)
    while True:
        for _ in range(sub):
            Vv += a * dt / 2
            P += Vv * dt
            a = acc(P)
            Vv += a * dt / 2
            t += dt
        for i in range(3):
            for j in range(i + 1, 3):
                if np.linalg.norm(P[i] - P[j]) < 70 and t - lastb.get((i, j), -9) > 0.5:
                    events.append((t, "close", i + j)); lastb[(i, j)] = t
        if done is None:
            for i in range(3):
                o = [k for k in range(3) if k != i]
                com = P[o].mean(0)
                if np.linalg.norm(P[i] - com) > 720 and (P[i] - com) @ (Vv[i] - Vv[o].mean(0)) > 0:
                    done, out = t, i
                    events.append((t, "eject", i))
        frames.append(dict(t=t, P=P.copy()))
        if (done and t > done + 3) or t > dur:
            break
    return dict(frames=frames, events=events, done_at=done, out=out, loop=False)


def draw_three(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.01, 0.01, 0.04)
    c.paint()
    c.set_source_surface(tex("stars", lambda: grain(11, 900, (1, 1, 1), 0.8, size=(1, 3.5))), 0, 0)
    c.paint()
    cx, cy = 540, 1040
    for i in range(3):
        colr = SCOL[i][0]
        k0 = max(0, fi - 240)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(k0, fi, 6):
            a = (k - k0) / max(1, fi - k0)
            p0 = S["frames"][k]["P"][i]
            p1 = S["frames"][min(fi, k + 6)]["P"][i]
            c.set_source_rgba(*colr, 0.6 * a)
            c.set_line_width(2 + 5 * a)
            c.move_to(cx + p0[0] * ZS, cy + p0[1] * ZS); c.line_to(cx + p1[0] * ZS, cy + p1[1] * ZS)
            c.stroke()
    for i in range(3):
        x, y = cx + f["P"][i][0] * ZS, cy + f["P"][i][1] * ZS
        colr = SCOL[i][0]
        g = cairo.RadialGradient(x, y, 4, x, y, 110)
        g.add_color_stop_rgba(0, *colr, 0.7)
        g.add_color_stop_rgba(1, *colr, 0)
        c.set_source(g)
        c.arc(x, y, 110, 0, 2 * math.pi)
        c.fill()
        c.arc(x, y, 20, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1)
        c.fill_preserve()
        c.set_source_rgba(*colr, 0.8)
        c.set_line_width(5)
        c.stroke()
    if S.get("nohud"):
        return
    txt(c, "3 STARS.", 70, 200, 96, "Audiowide", (1, 1, 1), align="left")
    txt(c, "ONE WILL BE", 70, 290, 64, "Audiowide", (0.75, 0.8, 1.0), align="left")
    txt(c, "THROWN OUT.", 70, 365, 64, "Audiowide", (0.75, 0.8, 1.0), align="left")
    txt(c, "WHICH ONE?", 1010, 1800, 54, "Audiowide", (1, 1, 1), align="right", a=0.85 if not S["done_at"] or t < S["done_at"] else 0)
    for i in range(3):
        txt(c, SCOL[i][1], 70 + i * 250, 1720, 40, "Audiowide", SCOL[i][0], align="left")
    if S["done_at"] and t >= S["done_at"]:
        a = ease((t - S["done_at"]) / 0.4)
        o = S["out"]
        txt(c, f"{SCOL[o][1]} IS OUT!", 540, 1600, 100, "Audiowide", SCOL[o][0], stroke=(0, 0, 0), sw=0.1, a=a)


def audio_three(S, path):
    T = S["frames"][-1]["t"]
    tr = V.Track(T)
    chords = [(45, 52, 57, 60, 64), (41, 48, 53, 57, 64), (43, 50, 55, 59, 62), (40, 47, 52, 55, 59)]
    k, tt = 0, 0.0
    while tt < T:
        tr.put(V.pad([V.hz(m) for m in chords[k % 4]], 8.0, 2.5), tt, 0.5)
        tt += 6.0
        k += 1
    for t, kind, v in S["events"]:
        if kind == "close":
            tr.put(V.bell(V.hz((76, 79, 83, 84)[v % 4])), t, 0.35)
        elif kind == "eject":
            tr.put(V.thud(45, 1.2), t, 0.9)
            for j, m in enumerate((57, 64, 69, 72, 76)):
                tr.put(V.bell(V.hz(m), 3.0), t + 0.1 + j * 0.07, 0.3)
    tr.save(path, drive=1.0)


# ================================================================ 7. merge 64 -> 1 (pastel, Comfortaa, xylophone)
PASTEL = [(1.0, 0.45, 0.45), (1.0, 0.72, 0.30), (0.45, 0.82, 0.45), (0.35, 0.65, 1.0), (0.65, 0.45, 1.0), (1.0, 0.45, 0.78)]


def sim_merge(seed=7, n=64, R=450.0, r0=15.0, v0=330.0):
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < n:
        a, rr = rng.uniform(0, 2 * np.pi), math.sqrt(rng.uniform(0, 1)) * (R - 40)
        q = np.array([math.cos(a) * rr, math.sin(a) * rr])
        if all(np.linalg.norm(q - p) > 2 * r0 + 6 for p in pts):
            pts.append(q)
    P = np.array(pts)
    ang = rng.uniform(0, 2 * np.pi, n)
    Vv = np.stack([np.cos(ang), np.sin(ang)], 1) * v0
    Rr = np.full(n, r0)
    C = np.array([PASTEL[i % 6] for i in range(n)])
    frames, events = [], []
    sub = 6
    dt = 1 / FPS / sub
    t, done = 0.0, None
    while True:
        for _ in range(sub):
            t += dt
            P += Vv * dt
            d = np.hypot(P[:, 0], P[:, 1])
            out = d + Rr > R
            for i in np.where(out)[0]:
                nn = P[i] / d[i]
                if Vv[i] @ nn > 0:
                    Vv[i] -= 2 * (Vv[i] @ nn) * nn
                P[i] = nn * (R - Rr[i])
            m = len(P)
            if m > 1:
                D = P[:, None, :] - P[None, :, :]
                dist = np.hypot(D[..., 0], D[..., 1])
                hit = np.triu(dist < (Rr[:, None] + Rr[None, :]), 1)
                if hit.any():
                    i, j = [int(x) for x in np.argwhere(hit)[0]]
                    a1, a2 = Rr[i] ** 2, Rr[j] ** 2
                    P[i] = (P[i] * a1 + P[j] * a2) / (a1 + a2)
                    Vv[i] = (Vv[i] * a1 + Vv[j] * a2) / (a1 + a2)
                    C[i] = (C[i] * a1 + C[j] * a2) / (a1 + a2)
                    Rr[i] = math.sqrt(a1 + a2)
                    P, Vv, Rr, C = [np.delete(x, j, 0) for x in (P, Vv, Rr, C)]
                    events.append((t, "merge", len(P)))
                    if len(P) == 1:
                        done = t
            # keep things moving as they get fewer and bigger
            target = v0 + (n - len(P)) * 14
            sp = np.hypot(Vv[:, 0], Vv[:, 1])
            Vv *= (1 + 0.6 * dt * (target / np.maximum(sp, 1) - 1))[:, None]
        frames.append(dict(t=t, P=P.copy(), R=Rr.copy(), C=C.copy()))
        if (done and t > done + 2.5) or t > 60:
            break
    return dict(frames=frames, events=events, R=R, n=n, done_at=done, loop=False)


def draw_merge(c, S, fi):
    f = S["frames"][fi]
    t = f["t"]
    c.set_source_rgb(0.97, 0.95, 0.92)
    c.paint()
    for x in range(0, W, 54):
        for y in range(0, H, 54):
            c.arc(x + 27, y + 27, 2.2, 0, 2 * math.pi)
            c.set_source_rgba(0.6, 0.55, 0.5, 0.18)
            c.fill()
    cx, cy, R = 540, 1060, S["R"]
    c.arc(cx, cy + 10, R + 12, 0, 2 * math.pi)
    c.set_source_rgba(0, 0, 0, 0.06)
    c.fill()
    c.arc(cx, cy, R + 8, 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1)
    c.fill_preserve()
    c.set_source_rgba(0.35, 0.32, 0.3, 0.35)
    c.set_line_width(4)
    c.stroke()
    for (x, y), r, colr in zip(f["P"], f["R"], f["C"]):
        c.arc(cx + x + 3, cy + y + 6, r, 0, 2 * math.pi)
        c.set_source_rgba(0, 0, 0, 0.08)
        c.fill()
        c.arc(cx + x, cy + y, r, 0, 2 * math.pi)
        c.set_source_rgb(*colr)
        c.fill()
        c.arc(cx + x - r * 0.35, cy + y - r * 0.35, r * 0.22, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.6)
        c.fill()
    if S.get("nohud"):
        return
    txt(c, "64 balls.", 540, 200, 100, "Comfortaa", (0.25, 0.22, 0.22), bold=True)
    txt(c, "every touch = they merge", 540, 290, 54, "Comfortaa", (0.55, 0.45, 0.5), bold=True)
    n = len(f["P"])
    txt(c, str(n), 540, 1760, 170, "Comfortaa", (0.25, 0.22, 0.22), bold=True)
    txt(c, "left" if n > 1 else "the last one!", 540, 1840, 52, "Comfortaa", (0.55, 0.45, 0.5), bold=True)


def audio_merge(S, path):
    tr = V.Track(S["frames"][-1]["t"])
    sc = [48, 50, 52, 55, 57, 60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86, 88, 91]
    for t, k, n in S["events"]:
        idx = int((S["n"] - n) / (S["n"] - 1) * (len(sc) - 1))
        tr.put(V.xylo(V.hz(sc[idx])), t, 0.45)
        if n == 1:
            for j, m in enumerate((60, 64, 67, 72, 76)):
                tr.put(V.bell(V.hz(m), 3.0), t + j * 0.06, 0.35)
    tr.save(path)


# ================================================================ registry
VIDEOS = {
    1: ("marble_race", sim_race, draw_race, audio_race, dict(seed=1), ("4 MARBLES", "WHO WINS?", "LIVE RACE")),
    2: ("pendulum_wave", sim_pendulum, draw_pendulum, audio_pendulum, dict(), ("15 pendulums", "wait for 0:40", "MAGIC?")),
    3: ("trail_trap", sim_trail, draw_trail, audio_trail, dict(seed=5), ("IT CAN'T CROSS", "ITS OWN PATH", "TRAPPED?")),
    4: ("pool_break", sim_pool, draw_pool, audio_pool, dict(seed=2), ("POOL BREAK", "HOW MANY IN?", "6 SHOTS")),
    5: ("hourglass", sim_sand, draw_sand, audio_sand, dict(seed=5), ("PIXEL", "HOURGLASS", "GUESS TIME")),
    6: ("three_stars", sim_three, draw_three, audio_three, dict(seed=7), ("3 STARS", "1 GETS OUT", "WHICH ONE?")),
    7: ("merge_64", sim_merge, draw_merge, audio_merge, dict(seed=2, v0=40, r0=12), ("64 BALLS", "MERGE TO 1", "WATCH")),
}


def make(n, render=True, **over):
    name, sim, draw, aud, kw, cov = VIDEOS[n]
    S = sim(**dict(kw, **over))
    print(f"{n} {name}: {len(S['frames']) / FPS:.1f}s done_at={S['done_at']}", flush=True)
    if render:
        out = os.path.join(OUT, f"v7_{n:02d}_{name}.mp4")
        L.render(draw, S, out, aud)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(surf)
        fi = min(len(S["frames"]) - 1, int((S["done_at"] or 5) * 0.55 * FPS))
        draw(c, S, fi)
        surf.write_to_png(out.replace(".mp4", "_cover.png"))
    return S


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    for a in sys.argv[1:]:
        if a != "--dry":
            make(int(a), not dry)
