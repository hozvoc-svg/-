"""Channel branding for the Arabic comparisons channel: avatar (800x800) + banner (2560x1440).
usage: python3 branding_ar.py <outdir>
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
F900 = os.path.join(HERE, "fonts", "ar", "cairo-full-900.ttf")
F800 = os.path.join(HERE, "fonts", "ar", "cairo-full-800.ttf")
NAVY0, NAVY1 = np.array([5, 8, 20]), np.array([18, 32, 72])
GOLD = (244, 199, 110); GOLD2 = (255, 228, 160); WHITE = (245, 247, 252)
OUT = sys.argv[1] if len(sys.argv) > 1 else "out/brand"
os.makedirs(OUT, exist_ok=True)


def radial_bg(w, h, cx, cy, r):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.clip(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1)[..., None]
    img = NAVY1 * (1 - d) ** 1.4 + NAVY0 * (1 - (1 - d) ** 1.4)
    rng = np.random.default_rng(1)
    img = img + rng.normal(0, 1.6, img.shape)              # fine grain against banding
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def glow(base, layer, radius, strength=1.0):
    g = layer.filter(ImageFilter.GaussianBlur(radius))
    if strength != 1.0:
        a = g.getchannel("A").point(lambda v: min(255, int(v * strength))); g.putalpha(a)
    base.alpha_composite(g); base.alpha_composite(layer)


def vgrad_bar(w, h, top, bottom, radius):
    """rounded bar with vertical gradient + glossy highlight strip."""
    t = np.linspace(0, 1, h)[:, None, None]
    col = np.array(top) * (1 - t) + np.array(bottom) * t
    arr = np.concatenate([np.repeat(col, w, 1), np.full((h, w, 1), 255)], 2).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=255)
    hl = Image.new("L", (w, h), 0); ImageDraw.Draw(hl).rounded_rectangle((int(w * 0.14), int(radius * 0.5), int(w * 0.32), h - radius), int(w * 0.09), fill=70)
    im.alpha_composite(Image.new("RGBA", (w, h), (255, 255, 255, 0)))
    white = Image.new("RGBA", (w, h), (255, 255, 255, 255)); white.putalpha(hl.filter(ImageFilter.GaussianBlur(4)))
    im.alpha_composite(white)
    im.putalpha(m)
    return im


def text(draw_on, txt, size, color, cx, cy, path=F900, shadow=True):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    b = f.getbbox(txt, direction="rtl", language="ar")
    w, h = b[2] - b[0], b[3] - b[1]
    x, y = cx - w / 2 - b[0], cy - h / 2 - b[1]
    if shadow:
        sh = Image.new("RGBA", draw_on.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x, y + size * 0.05), txt, font=f, fill=(0, 0, 0, 170), direction="rtl", language="ar")
        draw_on.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.08)))
    ImageDraw.Draw(draw_on).text((x, y), txt, font=f, fill=color + (255,), direction="rtl", language="ar")


# ============================================================================ avatar
def avatar():
    S = 800
    im = radial_bg(S, S, S * 0.5, S * 0.42, S * 0.75)
    bars = [(0, 0.22, WHITE, (170, 180, 200)), (0, 0.35, WHITE, (170, 180, 200)), (0, 0.50, GOLD2, (200, 140, 50))]
    bw = 120; gap = 40; x0 = S / 2 - (3 * bw + 2 * gap) / 2; base = S * 0.70
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for k, (_, hfrac, top, bot) in enumerate(bars):
        h = int(S * hfrac); x = int(x0 + k * (bw + gap))
        layer.alpha_composite(vgrad_bar(bw, h, top, bot, 26), (x, int(base - h)))
    glow(im, layer, 22, 0.9)
    # floor reflection
    refl = layer.transpose(Image.FLIP_TOP_BOTTOM).crop((0, int(S - base), S, int(S - base) + int(S * 0.16)))
    fade = np.linspace(90, 0, refl.height).astype(np.uint8)[:, None].repeat(S, 1)
    ra = np.minimum(np.asarray(refl.getchannel("A")), fade); refl.putalpha(Image.fromarray(ra))
    im.alpha_composite(refl.filter(ImageFilter.GaussianBlur(3)), (0, int(base) + 6))
    # thin gold ring (inside the circular crop YouTube applies)
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((26, 26, S - 26, S - 26), outline=GOLD + (200,), width=7)
    im.alpha_composite(ring)
    im.convert("RGB").save(os.path.join(OUT, "avatar_800.png"))
    prev = Image.new("RGB", (300, 300), (255, 255, 255))
    small = im.resize((96, 96), Image.LANCZOS); m = Image.new("L", (96, 96), 0); ImageDraw.Draw(m).ellipse((0, 0, 95, 95), fill=255)
    prev.paste(small, (20, 20), m)
    tiny = im.resize((40, 40), Image.LANCZOS); m2 = Image.new("L", (40, 40), 0); ImageDraw.Draw(m2).ellipse((0, 0, 39, 39), fill=255)
    prev.paste(tiny, (150, 48), m2)
    prev.save(os.path.join(OUT, "avatar_preview_small.png"))


# ============================================================================ banner
def silhouette_person(h):
    w = int(h * 0.36); im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    r = h * 0.085; d.ellipse((w / 2 - r, 0, w / 2 + r, 2 * r), fill=255)
    d.rounded_rectangle((w * 0.18, 2.25 * r, w * 0.82, h * 0.56), int(w * 0.18), fill=255)
    d.rounded_rectangle((w * 0.24, h * 0.5, w * 0.48, h), int(w * 0.1), fill=255)
    d.rounded_rectangle((w * 0.52, h * 0.5, w * 0.76, h), int(w * 0.1), fill=255)
    return im


def silhouette_tower(h):
    w = int(h * 0.2); im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    tiers = [(1.0, 0.0), (0.78, 0.28), (0.58, 0.48), (0.40, 0.64), (0.26, 0.76)]
    for k, (s, z) in enumerate(tiers):
        z1 = tiers[k + 1][1] if k + 1 < len(tiers) else 0.84
        d.rectangle((w / 2 - w * s / 2, h - z1 * h, w / 2 + w * s / 2, h - z * h), fill=255)
    d.polygon([(w / 2 - w * 0.05, h * 0.16), (w / 2 + w * 0.05, h * 0.16), (w / 2, 0)], fill=255)
    return im


def silhouette_mountain(h):
    w = int(h * 1.1); im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    d.polygon([(0, h), (w * 0.33, h * 0.25), (w * 0.45, h * 0.38), (w * 0.62, 0), (w, h)], fill=255)
    return im


def sphere(r, c0, c1, light=(0.35, 0.3)):
    s = 2 * r; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    nx, ny = (xx - r) / r, (yy - r) / r; d2 = nx ** 2 + ny ** 2
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    lx, ly = -light[0], -light[1]; lz = math.sqrt(max(0, 1 - lx * lx - ly * ly))
    sh = np.clip(nx * lx + ny * ly + nz * lz, 0, 1)[..., None]
    col = np.array(c1) * (1 - sh) + np.array(c0) * sh
    col = col + (sh ** 30) * 60
    a = np.clip((1 - np.sqrt(d2)) * r, 0, 1) * 255
    return Image.fromarray(np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8), "RGBA")


def tint(mask, color, alpha=255):
    im = Image.new("RGBA", mask.size, color + (0,)); im.putalpha(mask.point(lambda v: v * alpha // 255)); return im


def banner():
    Wb, Hb = 2560, 1440
    im = radial_bg(Wb, Hb, Wb / 2, Hb * 0.48, Wb * 0.62)
    # star dust
    rng = np.random.default_rng(5); st = Image.new("RGBA", (Wb, Hb), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    for _ in range(420):
        x, y = rng.uniform(0, Wb), rng.uniform(0, Hb); r = rng.uniform(0.6, 1.8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.uniform(40, 150))))
    im.alpha_composite(st)
    base = Hb * 0.70
    # baseline
    ln = Image.new("RGBA", (Wb, Hb), (0, 0, 0, 0))
    ImageDraw.Draw(ln).line((120, base, Wb - 120, base), fill=GOLD + (90,), width=3)
    im.alpha_composite(ln)
    # left: person < tower < mountain (gold outline glow)  |  right: moon < earth < sun (spheres)
    objs = Image.new("RGBA", (Wb, Hb), (0, 0, 0, 0))
    p = silhouette_person(48); objs.alpha_composite(tint(p, WHITE, 235), (120, int(base - 48)))
    t = silhouette_tower(230); objs.alpha_composite(tint(t, GOLD2, 245), (160, int(base - 230)))
    mt = silhouette_mountain(290); objs.alpha_composite(tint(mt, (150, 165, 200), 200), (215, int(base - 290)))
    moon = sphere(34, (235, 235, 240), (60, 62, 75)); objs.alpha_composite(moon, (Wb - 840, int(base - 68)))
    earth = sphere(80, (110, 170, 255), (10, 30, 80)); objs.alpha_composite(earth, (Wb - 760, int(base - 160)))
    sun = sphere(260, (255, 236, 170), (230, 120, 30), (0.2, 0.2))
    objs.alpha_composite(sun.crop((0, 0, 520, 520)), (Wb - 560, int(base - 520)))
    glow(im, objs, 26, 0.55)
    # VS chips between groups on the baseline? keep the centre clean: title in the safe area (1546x423 centred)
    text(im, "عالم المقارنات", 168, WHITE, Wb / 2, Hb / 2 - 50)
    text(im, "أرقام مذهلة  •  أحجام حقيقية  •  مقارنات كل يوم", 56, GOLD, Wb / 2, Hb / 2 + 95, F800)
    im.convert("RGB").save(os.path.join(OUT, "banner_2560x1440.png"))
    # preview with the safe area marked (mobile shows only this)
    pv = im.convert("RGB").resize((1280, 720)); d = ImageDraw.Draw(pv)
    d.rectangle(((2560 - 1546) / 4, (1440 - 423) / 4, (2560 + 1546) / 4, (1440 + 423) / 4), outline=(255, 80, 80), width=2)
    pv.save(os.path.join(OUT, "banner_preview_safe_area.png"))


avatar(); banner(); print(OUT)
