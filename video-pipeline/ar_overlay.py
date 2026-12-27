"""Finish a Blender-rendered Short: colour grade + bloom + vignette + grain, Arabic labels tracked to 3D points,
cover card, CTA, music/SFX.  Usage: python3 ar_overlay.py <episode_id> <render_dir> [--preview f1,f2,...]
"""
import os, sys, json, math, subprocess
import numpy as np
import cairo
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes"))
import ar_shorts as A
import ar_episodes

W, H = 1080, 1920


# ----------------------------------------------------------------------------- colour grade
def grade(img, fidx):
    """img: PIL RGB at 1080x1920 -> graded float array (H,W,3) in 0..1."""
    a = np.asarray(img).astype(np.float32) / 255.0
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # bloom: bright parts blurred at two radii
    bright = np.clip((lum - 0.62) / 0.38, 0, 1)[..., None] * a
    small = Image.fromarray((bright * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)
    b1 = np.asarray(small.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    b2 = np.asarray(small.filter(ImageFilter.GaussianBlur(16)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    a = a + 0.45 * b1 + 0.55 * b2
    # split toning: teal shadows, warm highlights
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    sh = np.clip(1 - lum / 0.45, 0, 1)[..., None]
    hi = np.clip((lum - 0.5) / 0.5, 0, 1)[..., None]
    a = a + sh * np.array([-0.012, 0.018, 0.035], np.float32) + hi * np.array([0.05, 0.015, -0.04], np.float32)
    # contrast S-curve + saturation
    a = np.clip(a, 0, 1)
    a = a + 0.22 * (a * a * (3 - 2 * a) - a)
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
    a = lum + (a - lum) * 1.15
    # vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    a = a * (1 - 0.38 * np.clip(r - 0.45, 0, 1) ** 1.5)[..., None]
    # film grain
    rng = np.random.default_rng(fidx)
    a = a + rng.normal(0, 0.012, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.float32)
    return np.clip(a, 0, 1)


_VIG = None


def to_surface(a):
    h, w, _ = a.shape
    bgra = np.empty((h, w, 4), np.uint8)
    u8 = (a * 255 + 0.5).astype(np.uint8)
    bgra[..., 0] = u8[..., 2]; bgra[..., 1] = u8[..., 1]; bgra[..., 2] = u8[..., 0]; bgra[..., 3] = 255
    return cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, w, h, w * 4)


# ----------------------------------------------------------------------------- overlays
def glass_pill(c, x, y, w, h, col, alpha):
    A.rrect(c, x - w / 2, y - h / 2, w, h, h / 2)
    g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.22 * alpha); g.add_color_stop_rgba(1, 1, 1, 1, 0.06 * alpha)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*col, 0.85 * alpha); c.set_line_width(2.5); c.stroke()


def tower_labels(c, t, ep, th, tr, reveal):
    items = ep["items"]
    latest = max([i for i in range(len(items)) if t >= reveal[i]] or [-1], key=lambda i: -reveal[i] if i >= 0 else 0)
    vis = [i for i in range(len(items)) if t >= reveal[i]]
    if not vis:
        return
    latest = min(vis, key=lambda i: t - reveal[i])
    for i in vis:
        x, y, z, sc_, bx, by = tr[i]
        if z <= 0 or not (-0.1 < x < 1.1) or sc_ < 0.05:
            continue
        px, py = x * W, y * H
        s = t - reveal[i]
        big = i == latest and s < 6
        k = 1.0 if big else 0.62
        a = A.ease((s - 0.25) / 0.35) * (1.0 if big else 0.85)
        name, val, *rest = items[i]
        v = val * min(1.0, sc_ / 1.0)
        col = th["gold"] if i == 0 else th["acc"]
        ly = max(150 + 120 * k, py - 95 * k)
        pw = max(A.text_w(name, int(46 * k)), A.text_w(f"{A.fmt(v)} م", int(60 * k))) + 70 * k
        c.save()
        glass_pill(c, px, ly, pw, 150 * k, col, a)
        A.draw_text(c, name, px, ly - 34 * k, int(42 * k), (1, 1, 1), alpha=a)
        A.draw_text(c, f"{A.fmt(v)} م", px, ly + 28 * k, int(60 * k), col, alpha=a, stroke=3)
        # rank badge
        bxp = px + pw / 2 - 8 * k
        c.arc(bxp, ly - 62 * k, 30 * k, 0, math.tau); c.set_source_rgba(*col, a); c.fill()
        A.draw_text(c, str(i + 1), bxp, ly - 62 * k, int(36 * k), th["bg2"], alpha=a)
        # leader line to the spire
        if py - ly > 90 * k:
            c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(2)
            c.move_to(px, ly + 75 * k); c.line_to(px, py - 10); c.stroke()
        c.restore()
        if i == 0:
            A.burst(c, px, ly, (s - 0.7) / 0.9, th["gold"])


def render(ep_id, rdir, preview=None):
    ep = ar_episodes.EPISODES[ep_id]
    th = ar_episodes.theme(ep)
    track = json.load(open(os.path.join(rdir, "track.json")))
    fps, total = track["fps"], track["total"]
    n = len(ep["items"])
    t0, step = 1.6, 2.0
    reveal = [t0 + (n - 1 - i) * step for i in range(n)]
    frames = sorted(f for f in os.listdir(os.path.join(rdir, "frames")) if f.endswith(".png"))
    canvas = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)

    def compose(fi):
        t = fi / fps
        img = Image.open(os.path.join(rdir, "frames", frames[fi])).convert("RGB").resize((W, H), Image.LANCZOS)
        surf = to_surface(grade(img, fi))
        c = cairo.Context(canvas)
        c.set_source_surface(surf, 0, 0); c.paint()
        A.header(c, t, ep, th)
        tower_labels(c, t, ep, th, track["frames"][min(fi, len(track["frames"]) - 1)], reveal)
        A.cta(c, t, total, ep, th)
        A.cover(c, t, ep, th, dur=1.1)
        canvas.flush()
        return canvas

    if preview:
        ims = []
        for fi in preview:
            compose(fi)
            arr = np.ndarray((H, W, 4), np.uint8, canvas.get_data())
            ims.append(Image.fromarray(arr[..., [2, 1, 0]].copy()).resize((360, 640)))
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for k, im in enumerate(ims): sheet.paste(im, (360 * k, 0))
        p = os.path.join(rdir, "overlay_preview.png"); sheet.save(p); print(p); return

    hits = [(r, "pop") for r in reveal[1:]] + [(reveal[0], "boom"), (1.1, "whoosh")]
    mus = os.path.join(rdir, "music.wav")
    A.music(mus, total, ep.get("seed", 1), ep.get("bpm", 100), hits)
    dst = os.path.join(A.OUT, f"{ep_id}_3d.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(fps),
                           "-i", "-", "-i", mus, "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    for fi in range(len(frames)):
        compose(fi)
        ff.stdin.write(bytes(canvas.get_data()))
    ff.stdin.close(); ff.wait()
    print(dst)


if __name__ == "__main__":
    pv = None
    if "--preview" in sys.argv:
        pv = [int(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
    render(sys.argv[1], sys.argv[2], pv)
