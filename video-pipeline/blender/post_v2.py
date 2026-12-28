"""Post for city_v2 EXRs: mist (from the Mist pass) -> soft glare -> exposure -> AgX Punchy (Blender's OCIO config)
-> Lanczos upscale to 1080x1920 + light sharpen.  Grain and 12->24 fps interpolation are done by ffmpeg (see make_video).

usage: python3 post_v2.py <in.exr|dir> <out.png|dir> [--exp 0.0] [--fog 0.8] [--small]
"""
import sys, os, glob
import numpy as np
import OpenEXR
import PyOpenColorIO as OCIO
from PIL import Image, ImageFilter

CFG = glob.glob("/tmp/claude-0/-home-user--/13bf8f26-6d41-5547-80d2-3344a1ad7992/scratchpad/bvenv/lib/python*/site-packages/bpy/*/datafiles/colormanagement/config.ocio")[0]
_cfg = OCIO.Config.CreateFromFile(CFG)
_t = OCIO.DisplayViewTransform(src="Linear Rec.709", display="sRGB", view="AgX")
_lk = OCIO.LookTransform(src="Linear Rec.709", dst="Linear Rec.709", looks="AgX - Punchy")
_proc_look = _cfg.getProcessor(_lk).getDefaultCPUProcessor()
_proc = _cfg.getProcessor(_t).getDefaultCPUProcessor()

FOG_COL = np.array([0.072, 0.082, 0.115], np.float32)   # blue-grey haze == sky colour at the horizon (0.03,0.034,0.048) x 2.4
FOG_FAR = FOG_COL
MIST_DEPTH = float(os.environ.get("MIST_DEPTH", "1000000"))
FOG_START = float(os.environ.get("FOG_START", "0"))     # metres with no haze at all
FOG_SCALE = float(os.environ.get("FOG_SCALE", "4200"))


def read(path):
    f = OpenEXR.File(path, separate_channels=True)
    ch = {}
    for p in f.parts:
        ch.update(p.channels)
    rgb = np.stack([ch["ViewLayer.Combined." + c].pixels for c in "RGB"], -1).astype(np.float32)
    mist = ch["ViewLayer.Mist.Z"].pixels.astype(np.float32)
    return rgb, mist


def read_full(path):
    """rgb (premultiplied when the film is transparent), mist, alpha, environment (sky, already weighted by 1-alpha)."""
    f = OpenEXR.File(path, separate_channels=True)
    ch = {}
    for p in f.parts:
        ch.update(p.channels)
    g = lambda n: ch[n].pixels.astype(np.float32)
    rgb = np.stack([g("ViewLayer.Combined." + c) for c in "RGB"], -1)
    out = dict(rgb=rgb, mist=g("ViewLayer.Mist.Z"))
    if "ViewLayer.Environment.R" in ch:
        out["alpha"] = g("ViewLayer.Combined.A")
        out["env"] = np.stack([g("ViewLayer.Environment." + c) for c in "RGB"], -1)
        # OIDN mis-shades partial-coverage edge pixels (dark / bright specks along thin spires).  Rebuild every edge
        # pixel as (colour of the neighbouring fully covered pixels) x (its exact coverage alpha from the render).
        a = np.clip(out["alpha"], 0, 1)
        inner = (a > 0.985).astype(np.float32)
        num = np.zeros_like(rgb); den = np.zeros_like(a)
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                wgt = 1.0 / (1 + dx * dx + dy * dy)
                num += np.roll(np.roll(rgb * inner[..., None], dy, 0), dx, 1) * wgt
                den += np.roll(np.roll(inner, dy, 0), dx, 1) * wgt
        edge = (a > 0.003) & (a <= 0.985) & (den > 1e-4)
        col = num / np.maximum(den, 1e-6)[..., None]
        out["rgb"] = np.where(edge[..., None], col * a[..., None], rgb)
    return out


def blur(a, r):
    """cheap wide blur: shrink by ~r then grow back (bicubic), per channel (float)."""
    h, w = a.shape[:2]
    sw, sh = max(2, int(w / r)), max(2, int(h / r))
    out = np.empty_like(a)
    for c in range(a.shape[2]):
        im = Image.fromarray(np.ascontiguousarray(a[..., c]), "F")
        out[..., c] = np.asarray(im.resize((sw, sh), Image.BOX).resize((w, h), Image.BICUBIC))
    return out


# sky ramp of city_v2.py (EASE interpolation, world strength 2.4) - keep in sync
SKY = [(0.0, (0.21, 0.105, 0.068)), (0.007, (0.20, 0.10, 0.065)), (0.03, (0.10, 0.075, 0.11)), (0.08, (0.045, 0.05, 0.12)),
       (0.2, (0.018, 0.032, 0.095)), (0.55, (0.007, 0.014, 0.05))]
SKY_STRENGTH = 2.4
SHARPEN = True


def sky_color(dz):
    dz = np.clip(dz, 0, 1)
    out = np.zeros(dz.shape + (3,), np.float32)
    pos = [p for p, _ in SKY]; col = [np.array(c, np.float32) for _, c in SKY]
    out[:] = col[-1]
    out[dz <= pos[0]] = col[0]
    for i in range(len(SKY) - 1):
        m = (dz > pos[i]) & (dz <= pos[i + 1])
        t = (dz[m] - pos[i]) / (pos[i + 1] - pos[i]); t = t * t * (3 - 2 * t)
        out[m] = col[i] * (1 - t[:, None]) + col[i + 1] * t[:, None]
    return out * SKY_STRENGTH


def view_dz(cam, w, h):
    """z component of the normalized view direction for every pixel (Blender camera, vertical sensor fit)."""
    M = np.array(cam["m"], np.float64)[:3, :3]
    sh, f = cam["sh"], cam["lens"]
    xs = ((np.arange(w) + 0.5) / w - 0.5) * (w / h) + cam["sx"]
    ys = (0.5 - (np.arange(h) + 0.5) / h) + cam["sy"]
    X, Y = np.meshgrid(xs * sh, ys * sh)
    d = np.stack([X, Y, -np.full_like(X, f)], -1) @ M.T
    return (d[..., 2] / np.linalg.norm(d, axis=-1)).astype(np.float32)


def cam_for(path):
    import json, re
    cj = os.path.join(os.path.dirname(path), "cams.json")
    if not os.path.exists(cj):
        cj = os.path.join(os.path.dirname(os.path.dirname(path)), "cams.json")
    if not os.path.exists(cj):
        return None
    n = int(re.findall(r"(\d+)\.exr$", path)[0])
    return json.load(open(cj))["cams"].get(str(n))


def process(rgb, mist, exp=0.0, fog=1.0, size=(1080, 1920), cam=None, alpha=None, env=None):
    h, w, _ = rgb.shape
    if alpha is not None:
        # transparent film: haze on the geometry by its own (de-mixed) mist, weighted by true pixel coverage,
        # then the sky goes back underneath -> anti-aliased edges are kept exactly as Cycles filtered them
        a = np.clip(alpha, 0, 1)
        mg = np.where(a > 1e-3, np.clip((mist - (1 - a)) / np.maximum(a, 1e-3), 0, 1), 1.0)
        dist = mg * MIST_DEPTH
        k = (fog * (1.0 - np.exp(-np.maximum(dist - FOG_START, 0.0) / FOG_SCALE)))[..., None]
        fogc = sky_color(np.abs(view_dz(cam, w, h))) if cam is not None else FOG_COL
        rgb = rgb * (1 - k) + fogc * k * a[..., None] + env
        return finish(rgb, exp, size)
    # aerial perspective: blend distant geometry towards the horizon haze (sky itself has mist == 1 and is left as is)
    m = np.clip(mist, 0, 1)
    geo = (m < 0.9995).astype(np.float32)
    dist = m * MIST_DEPTH                                # mist pass: linear 0..MIST_DEPTH
    k = (fog * (1.0 - np.exp(-np.maximum(dist - FOG_START, 0.0) / FOG_SCALE)) * geo)[..., None]
    if cam is not None:      # haze takes the sky colour of that very direction (mirrored below the horizon)
        fogc = sky_color(np.abs(view_dz(cam, w, h)))
    else:
        fogc = FOG_COL
    rgb = rgb * (1 - k) + fogc * k
    return finish(rgb, exp, size)


def finish(rgb, exp, size):
    h, w, _ = rgb.shape
    # soft glare from highlights (linear light)
    hi = np.maximum(rgb - 0.9, 0)
    small = hi[::2, ::2]
    g = blur(small, 2.5) * 0.10 + blur(small, 9) * 0.10 + blur(small, 28) * 0.08
    g = np.stack([np.asarray(Image.fromarray(np.ascontiguousarray(g[..., c]), "F").resize((w, h), Image.BILINEAR)) for c in range(3)], -1)
    rgb = rgb + g
    rgb = rgb * (2.0 ** exp)
    rgb = np.ascontiguousarray(rgb, np.float32)
    _proc_look.applyRGB(rgb)
    _proc.applyRGB(rgb)
    img = Image.fromarray((np.clip(rgb, 0, 1) * 255 + 0.5).astype(np.uint8))
    if size and img.size != size:
        img = img.resize(size, Image.LANCZOS)
        if SHARPEN: img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=35, threshold=2))
    return img


if __name__ == "__main__":
    a = sys.argv[1:]
    exp = float(a[a.index("--exp") + 1]) if "--exp" in a else 0.0
    fog = float(a[a.index("--fog") + 1]) if "--fog" in a else 1.0
    size = None if "--small" in a else (1080, 1920)
    src, dst = a[0], a[1]
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for p in sorted(glob.glob(os.path.join(src, "*.exr"))):
            o = os.path.join(dst, os.path.basename(p)[:-4] + ".png")
            if not os.path.exists(o):
                process(*read(p), exp, fog, size, cam_for(p)).save(o)
    else:
        process(*read(src), exp, fog, size, cam_for(src)).save(dst)
