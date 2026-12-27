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


def read(path):
    f = OpenEXR.File(path, separate_channels=True)
    ch = {}
    for p in f.parts:
        ch.update(p.channels)
    rgb = np.stack([ch["ViewLayer.Combined." + c].pixels for c in "RGB"], -1).astype(np.float32)
    mist = ch["ViewLayer.Mist.Z"].pixels.astype(np.float32)
    return rgb, mist


def blur(a, r):
    """cheap wide blur: shrink by ~r then grow back (bicubic), per channel (float)."""
    h, w = a.shape[:2]
    sw, sh = max(2, int(w / r)), max(2, int(h / r))
    out = np.empty_like(a)
    for c in range(a.shape[2]):
        im = Image.fromarray(np.ascontiguousarray(a[..., c]), "F")
        out[..., c] = np.asarray(im.resize((sw, sh), Image.BOX).resize((w, h), Image.BICUBIC))
    return out


def process(rgb, mist, exp=0.0, fog=1.0, size=(1080, 1920)):
    h, w, _ = rgb.shape
    # aerial perspective: blend distant geometry towards the horizon haze (sky itself has mist == 1 and is left as is)
    m = np.clip(mist, 0, 1)
    geo = (m < 0.9995).astype(np.float32)
    dist = m * MIST_DEPTH                                # mist pass: linear 0..MIST_DEPTH
    k = (fog * (1.0 - np.exp(-dist / 2600.0)) * geo)[..., None]
    kf = (1.0 - np.exp(-dist / 18000.0))[..., None]         # far haze picks up the warm horizon glow
    fogc = FOG_COL * (1 - kf) + FOG_FAR * kf
    rgb = rgb * (1 - k) + fogc * k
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
        img = img.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=35, threshold=2))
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
                process(*read(p), exp, fog, size).save(o)
    else:
        process(*read(src), exp, fog, size).save(dst)
