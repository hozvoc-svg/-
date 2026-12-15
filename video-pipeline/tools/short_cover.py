"""Add a cover card to the first second of a rendered Short (the frame YouTube and the channel page show).

Usage: python3 tools/short_cover.py <episode_module>
Reads COVER from the episode (list of (text, "white"|"acc"|"gold")); accent colour comes from mg_shorts.THEME.
Writes out/<episode>_cover.png and replaces out/<episode>_short.mp4 with a version whose first ~1 s shows the cover
(voice keeps playing underneath; the cover fades out at 0.8–1.05 s).
"""
import importlib, math, os, subprocess, sys
import cairo

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [HERE, os.path.join(HERE, "episodes")]
OUT = os.path.join(HERE, "out")
W, H = 1080, 1920
GOLD, WHITE = (1.0, 0.80, 0.22), (1, 1, 1)


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def render(ep, path):
    m = importlib.import_module(ep)
    import mg_shorts
    acc = mg_shorts.THEME.get("acc", (0.25, 0.92, 1.0))
    lines = getattr(m, "COVER", None) or [(s, "white" if k == 0 else "acc") for k, (s, _, _) in enumerate(getattr(m, "SHORT_HOOK", []))]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, W * 0.4, H)
    g.add_color_stop_rgb(0, *mix((0.03, 0.04, 0.14), acc, 0.45))
    g.add_color_stop_rgb(1, *mix((0.01, 0.01, 0.05), acc, 0.08))
    c.set_source(g); c.paint()
    r = cairo.RadialGradient(W / 2, H * 0.45, 0, W / 2, H * 0.45, 900)
    r.add_color_stop_rgba(0, *acc, 0.40); r.add_color_stop_rgba(1, *acc, 0)
    c.set_source(r); c.paint()
    for k in range(16):                                   # sunburst
        a0 = k * math.pi / 8
        c.set_source_rgba(*acc, 0.06)
        c.move_to(W / 2, H * 0.45); c.arc(W / 2, H * 0.45, 2000, a0, a0 + math.pi / 16); c.close_path(); c.fill()
    cols = {"white": WHITE, "acc": acc, "gold": GOLD}
    c.select_font_face("Inter Display Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    sizes = []
    for k, (txt, _) in enumerate(lines):
        size = 230 if k == 0 or len(lines) <= 2 else 150
        c.set_font_size(size)
        while c.text_extents(txt).x_advance > 960 and size > 40:
            size -= 4; c.set_font_size(size)
        sizes.append(size)
    total = sum(sz * 1.08 for sz in sizes)
    y = H * 0.45 - total / 2
    for (txt, col), size in zip(lines, sizes):
        y += size
        c.set_font_size(size)
        w = c.text_extents(txt).x_advance
        x = (W - w) / 2
        for d in range(14, 0, -1):                        # extruded shadow
            c.move_to(x + d * 0.7, y + d); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
        c.move_to(x, y); c.text_path(txt); c.set_source_rgb(*cols.get(col, WHITE)); c.fill_preserve()
        c.set_line_width(3); c.set_source_rgba(0, 0, 0, 0.35); c.stroke()
        y += size * 0.08
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(44)
    t = "THE QUIET MONEY"
    w = c.text_extents(t).x_advance
    c.set_source_rgba(*acc, 1); c.rectangle((W - w) / 2 - 30, 250, w + 60, 76); c.fill()
    c.set_source_rgb(0.02, 0.02, 0.06); c.move_to((W - w) / 2, 304); c.show_text(t)
    s.write_to_png(path)


def main(ep):
    png = os.path.join(OUT, f"{ep}_cover.png")
    vid = os.path.join(OUT, f"{ep}_short.mp4")
    raw = os.path.join(OUT, f"{ep}_short.raw.mp4")
    tmp = os.path.join(OUT, f"{ep}_short.cv.mp4")
    if not os.path.exists(raw) or os.path.getmtime(vid) > os.path.getmtime(raw) + 5:
        os.replace(vid, raw)             # fresh render: keep it as the clean source
    render(ep, png)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-loop", "1", "-t", "1.1", "-i", png,
                    "-filter_complex", "[1:v]format=rgba,fade=t=out:st=0.8:d=0.25:alpha=1[cv];[0:v][cv]overlay=0:0:eof_action=pass[v]",
                    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, vid)
    st = os.stat(raw); os.utime(vid, (st.st_atime, st.st_mtime))   # same mtime = "already covered"
    print("cover added:", vid)


if __name__ == "__main__":
    main(sys.argv[1])
