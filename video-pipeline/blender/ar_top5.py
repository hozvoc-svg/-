"""Arabic text layer + score for the top-5 tallest buildings Short (15 s, 1080x1920, 24 fps).

usage: python3 ar_top5.py <in.mp4> <cams.json> <out.mp4> [--preview t1,t2,...]
"""
import os, sys, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ar_title import font, put, window, ease, top_shade, F900, F800, WHITE, GOLD

W, H, FPS, SECS = 1080, 1920, 24, 15.0
T_SPLIT = 11.5
ROW_Y = 575.0
XS = [-195.0, -65.0, 65.0, 195.0, 325.0]
TOWERS = [  # rank, name, place, height
    (5, "بينغ آن", "شنتشن، الصين", 599),
    (4, "أبراج البيت", "مكة المكرمة، السعودية", 601),
    (3, "برج شنغهاي", "شنغهاي، الصين", 632),
    (2, "ميرديكا 118", "كوالالمبور، ماليزيا", 679),
    (1, "برج خليفة", "دبي، الإمارات", 828),
]
CACHE = {}


def text_layer(txt, size, color, path=F900, shadow=True, ss=3):
    """Shaped RTL line rendered at ss x size into ONE coverage mask (no per-glyph overwrite -> no seams at the
    joins), downsampled with Lanczos; soft drop shadow composited underneath."""
    from PIL import ImageFilter
    f = font(path, size * ss)
    box = f.getbbox(txt, direction="rtl", language="ar")
    pad = 40 * ss
    w, h = box[2] - box[0] + 2 * pad, box[3] - box[1] + 2 * pad
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((pad - box[0], pad - box[1]), txt, font=f, fill=255, direction="rtl", language="ar")
    m = m.resize((w // ss, h // ss), Image.LANCZOS)
    W_, H_ = m.size
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (W_, H_), 0); sh.paste(m.point(lambda v: v * 200 // 255), (0, 6))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        layer = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); layer.putalpha(sh); im.alpha_composite(layer)
    fill = Image.new("RGBA", (W_, H_), color + (0,)); fill.putalpha(m); im.alpha_composite(fill)
    return im
def L(txt, size, color, path=F900):
    k = (txt, size, color, path)
    if k not in CACHE: CACHE[k] = text_layer(txt, size, color, path)
    return CACHE[k]


def badge(n, size=150):
    k = ("badge", n, size)
    if k not in CACHE:
        im = Image.new("RGBA", (size + 40, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((20, 20, 20 + size, 20 + size), fill=(10, 14, 30, 215), outline=GOLD + (255,), width=7)
        t = text_layer(str(n), int(size * 0.62), GOLD, F900)
        im.alpha_composite(t, (int(20 + size / 2 - t.width / 2), int(20 + size / 2 - t.height / 2 + 4)))
        CACHE[k] = im
    return CACHE[k]


CAMS = None
def project(t, P):
    c = CAMS["cams"][str(min(179, max(0, int(round(t * 12)))))]
    M = np.array(c["m"]); p = np.linalg.inv(M) @ np.array([*P, 1.0])
    x, y, z = p[:3]; k = c["lens"] / c["sh"]
    u = W / 2 + (x / -z * k + c["sx"]) * H
    v = H / 2 - (y / -z * k - c["sy"]) * H
    return u, v


def bottom_shade(fr, strength, y0=0.52, y1=0.84):
    """soft dark gradient behind the lower text block (60-76 % of the height)."""
    if strength <= 0: return
    y = np.arange(H) / H
    up = np.clip((y - y0) / 0.1, 0, 1); dn = np.clip((y1 - y) / 0.08, 0, 1)
    al = (np.minimum(up, dn) ** 1.5 * 150 * strength).astype(np.uint8)
    g = np.zeros((H, W, 4), np.uint8); g[..., 3] = al[:, None]
    fr.alpha_composite(Image.fromarray(g, "RGBA"))


def overlay(fr, t):
    # hook (top, over open sky) - fully gone before the first rank appears at 1.35 s
    a, dy = window(t, 0.1, 1.25, fin=0.3, fout=0.3)
    if a > 0:
        top_shade(fr, a)
        put(fr, L("أطول 5 أبراج مكتملة", 88, WHITE), W / 2, 215, a, dy)
        put(fr, L("في العالم", 88, WHITE), W / 2, 320, a, dy)
    if t < T_SPLIT:
        for k, (rank, name, place, h) in enumerate(TOWERS):
            tk = 2.0 + 2.0 * k
            t0, t1 = tk - 0.65, (tk + 1.15 if rank != 1 else T_SPLIT)
            a, dy = window(t, t0, t1, fin=0.35, fout=0.25 if rank != 1 else 0.01)
            if a <= 0: continue
            bottom_shade(fr, a)
            put(fr, badge(rank, 120), W / 2, 1170, a, dy)                    # 61 %
            put(fr, L(name, 86, WHITE), W / 2, 1268, a, dy)
            put(fr, L(place, 44, WHITE, F800), W / 2, 1356, a * 0.9, dy)
            n = int(round(h * ease((t - t0 - 0.05) / 0.6)))
            put(fr, L(f"{n} م", 96, GOLD), W / 2, 1432, a, dy)                # ends ~76 %
    else:
        u_ = (t - T_SPLIT)
        for k, (rank, name, place, h) in enumerate(TOWERS):
            u, v = project(t, (XS[k], ROW_Y, h + 30))
            a = ease((u_ - 0.15 * k) / 0.4)
            put(fr, L(f"{h} م", 44, GOLD), u, v - 22, a)
            put(fr, badge(rank, 60), u, v - 150, a)
        a, dy = window(t, T_SPLIT + 1.0, SECS + 1, fout=0.01)
        if a > 0:
            top_shade(fr, a * 0.8)
            put(fr, L("برج خليفة أطول بـ149 م", 74, WHITE), W / 2, 200, a, dy)
            put(fr, L("من المركز الثاني!", 74, WHITE), W / 2, 310, a, dy)
        a2, _ = window(t, T_SPLIT + 2.1, SECS + 1, fout=0.01)
        if a2 > 0:
            bottom_shade(fr, a2 * 0.8, 0.62, 0.8)
            put(fr, L("أيّها تريد أن تزوره؟ اكتب في التعليقات", 46, GOLD, F800), W / 2, 1335, a2)   # < 78 %
            put(fr, L("تابعنا لمقارنات أكثر", 44, WHITE, F800), W / 2, 1410, a2 * 0.9)
    return fr


SR = 48000
def score(path):
    n = int(SECS * SR); t = np.arange(n) / SR; rng = np.random.default_rng(11)
    Lc = np.zeros(n); Rc = np.zeros(n); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62], [40, 47, 52, 55, 59], [36, 43, 48, 55, 62, 64]]
    starts = [0.0, 3.0, 6.0, 9.0, T_SPLIT]
    for k, ch in enumerate(chords):
        s0 = starts[k] - 0.4; s1 = (starts[k + 1] + 0.8) if k + 1 < len(starts) else SECS
        m = (t >= max(0, s0)) & (t < s1); tt = t[m] - s0
        env = np.clip(tt / 1.0, 0, 1) * np.clip((s1 - s0 - tt) / 0.9, 0, 1)
        for note in ch:
            for det, pan in ((-0.07, -0.6), (0.07, 0.6)):
                ph = 2 * np.pi * hz(note) * 2 ** (det / 12) * tt + rng.uniform(0, 6.28)
                sig = (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * env * (0.045 if note > 50 else 0.075)
                Lc[m] += sig * (1 - pan) * 0.5; Rc[m] += sig * (1 + pan) * 0.5
    for k in range(5):                                         # soft pulse on each tower + bigger hit on #1 and reveal
        tb = 2.0 + 2.0 * k - 0.75; g = 0.35 if k < 4 else 0.7
        mm = t >= tb; tt = t[mm] - tb
        b = np.sin(2 * np.pi * (55 * np.exp(-tt * 1.5) + 32) * tt) * np.exp(-tt * 2.6) * g
        Lc[mm] += b; Rc[mm] += b
        for tk in np.arange(tb + 0.1, tb + 1.0, 1 / 15):       # counter ticks
            i = int(tk * SR); kk = int(0.012 * SR)
            if i + kk < n:
                cl = np.sin(2 * np.pi * 2400 * np.arange(kk) / SR) * np.exp(-np.arange(kk) / (0.002 * SR)) * 0.05
                Lc[i:i + kk] += cl; Rc[i:i + kk] += cl
    noise = rng.standard_normal(n)
    mm = (t > T_SPLIT - 0.9) & (t < T_SPLIT + 0.35); tt = t[mm] - (T_SPLIT - 0.9)
    env = np.where(tt < 0.9, (tt / 0.9) ** 3, np.exp(-(tt - 0.9) * 9))
    nz = np.convolve(noise[mm], np.ones(18) / 18, "same") * env * 0.35; Lc[mm] += nz * 0.8; Rc[mm] += nz
    mm = t >= T_SPLIT; tt = t[mm] - T_SPLIT
    b = np.sin(2 * np.pi * (50 * np.exp(-tt * 1.4) + 30) * tt) * np.exp(-tt * 2.0) * 0.8; Lc[mm] += b; Rc[mm] += b
    fade = np.clip((SECS - t) / 1.2, 0, 1) * np.clip(t / 0.3, 0, 1)
    st = np.stack([Lc * fade, Rc * fade], 1); st = np.tanh(st / max(1e-6, np.abs(st).max()) * 1.4) * 0.8
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def main():
    global CAMS
    a = sys.argv[1:]; src, cams, dst = a[0], a[1], a[2]
    T0 = float(a[a.index("--t0") + 1]) if "--t0" in a else 0.0
    NOTEXT = "--notext" in a
    CAMS = json.load(open(cams))
    sw, sh = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                      "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(","))
    scale = [] if (sw, sh) == (W, H) else ["-vf", f"scale={W}:{H}:flags=lanczos"]
    if "--preview" in a:
        ts = [float(x) for x in a[a.index("--preview") + 1].split(",")]; ims = []
        for t in ts:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, *scale, "-frames:v", "1", "-f", "rawvideo",
                                  "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
            ims.append(overlay(Image.frombytes("RGBA", (W, H), raw), t).convert("RGB").resize((360, 640)))
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for k, im in enumerate(ims): sheet.paste(im, (360 * k, 0))
        sheet.save(dst); print(dst); return
    wav = dst[:-4] + ".wav"; score(wav)
    if T0: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(T0), "-i", wav, wav[:-4] + "_t.wav"], check=True); wav = wav[:-4] + "_t.wav"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, *scale, "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-i", wav, "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4: break
        fr = Image.frombytes("RGBA", (W, H), raw)
        enc.stdin.write((fr if NOTEXT else overlay(fr, T0 + i / FPS)).tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.wait(); print(dst, i, "frames")


if __name__ == "__main__":
    main()
