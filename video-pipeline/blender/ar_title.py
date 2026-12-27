"""Arabic text layer + cinematic sound for the 12 s city clip ("tallest tower" fact Short).

usage: python3 ar_title.py <in.mp4> <out.mp4> [--preview t1,t2,...]
Timeline: 0-4 s hook  |  4-8 s floors counter  |  8-12 s height counter + human comparison + follow line.
"""
import os, sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
F900 = os.path.join(HERE, "..", "fonts", "ar", "cairo-full-900.ttf")
F800 = os.path.join(HERE, "..", "fonts", "ar", "cairo-full-800.ttf")
W, H, FPS = 1080, 1920, 24
WHITE = (255, 255, 255); GOLD = (244, 199, 110)


def font(path, size):
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)


def text_layer(txt, size, color, path=F900, shadow=True):
    """RGBA image of one shaped RTL line with a soft drop shadow."""
    f = font(path, size)
    box = f.getbbox(txt, direction="rtl", language="ar")
    w, h = box[2] - box[0] + 80, box[3] - box[1] + 80
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (w, h), 0)
        ImageDraw.Draw(sh).text((40 - box[0], 46 - box[1]), txt, font=f, fill=200, direction="rtl", language="ar")
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        im.paste((0, 0, 0, 255), (0, 0), sh)
    ImageDraw.Draw(im).text((40 - box[0], 40 - box[1]), txt, font=f, fill=color + (255,), direction="rtl", language="ar")
    return im


def ease(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3


def put(frame, layer, cx, cy, alpha, dy=0.0, scale=1.0):
    if alpha <= 0.002: return
    L = layer
    if abs(scale - 1) > 1e-3:
        L = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.BICUBIC)
    if alpha < 0.999:
        a = L.getchannel("A").point(lambda v: int(v * alpha)); L = L.copy(); L.putalpha(a)
    frame.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2 + dy)))


def window(t, t0, t1, fin=0.45, fout=0.3):
    """alpha for an element visible t0..t1 with fades; plus slide offset."""
    a = ease((t - t0) / fin) * (1 - ease((t - (t1 - fout)) / fout))
    return a, (1 - ease((t - t0) / fin)) * 40


CACHE = {}
def L(txt, size, color, path=F900):
    k = (txt, size, color, path)
    if k not in CACHE: CACHE[k] = text_layer(txt, size, color, path)
    return CACHE[k]


def top_shade(frame, strength):
    if strength <= 0: return
    g = np.zeros((H, W, 4), np.uint8)
    ramp = (np.clip(1 - np.arange(H) / (H * 0.36), 0, 1) ** 1.6 * 150 * strength).astype(np.uint8)
    g[..., 3] = ramp[:, None]
    frame.alpha_composite(Image.fromarray(g, "RGBA"))


def overlay(frame, t):
    top_shade(frame, 1.0)
    # ---- 0-4 s: hook
    a, dy = window(t, 0.25, 3.9)
    put(frame, L("أطول برج في العالم", 92, WHITE), W / 2, 250, a, dy)
    a2, dy2 = window(t, 0.9, 3.9)
    put(frame, L("كم طوله؟", 120, GOLD), W / 2, 385, a2, dy2)
    # ---- 4-8 s: floors counter
    a, dy = window(t, 4.15, 7.9)
    put(frame, L("عدد الطوابق", 62, WHITE, F800), W / 2, 215, a, dy)
    n = int(round(163 * ease((t - 4.3) / 2.6)))
    if a > 0:
        put(frame, L(f"{max(n, 0)}", 170, GOLD), W / 2, 360, a, dy)
        put(frame, L("طابقاً", 62, WHITE, F800), W / 2, 495, a * ease((t - 6.9) / 0.4))
    # ---- 8-12 s: height counter, then the human comparison
    a, dy = window(t, 8.1, 12.5, fout=0.01)
    h = int(round(828 * ease((t - 8.25) / 2.2)))
    if a > 0:
        put(frame, L("الارتفاع", 62, WHITE, F800), W / 2, 200, a, dy)
        put(frame, L(f"{h} م", 160, GOLD), W / 2, 335, a, dy, 1.0 + 0.06 * max(0, 1 - abs(t - 10.5) / 0.25) * (h == 828))
    a3, dy3 = window(t, 10.55, 12.5, fout=0.01)
    put(frame, L("= 473 إنساناً فوق بعض!", 70, WHITE), W / 2, 470, a3, dy3)
    a4, _ = window(t, 11.15, 12.5, fout=0.01)
    put(frame, L("تابعنا لمقارنات أكثر", 50, WHITE, F800), W / 2, H - 230, a4 * 0.92)
    return frame


# ----------------------------------------------------------------------------- sound
SR = 48000
def score(path, secs=12.0):
    n = int(secs * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    Lc = np.zeros(n); Rc = np.zeros(n)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    # slow evolving pad: Am9 -> Fmaj7 -> Cadd9 (one chord per shot), detuned saws through a soft low-pass
    chords = [[45, 52, 57, 60, 64, 71], [41, 48, 53, 57, 60, 67], [36, 43, 48, 55, 62, 64]]
    for k, ch in enumerate(chords):
        s0, s1 = k * 4.0 - 0.6, k * 4.0 + 4.8
        m = (t >= max(0, s0)) & (t < min(secs, s1)); tt = t[m] - s0
        env = np.clip(tt / 1.2, 0, 1) * np.clip((s1 - s0 - tt) / 1.0, 0, 1)
        for i, note in enumerate(ch):
            for det, pan in ((-0.07, -0.6), (0.07, 0.6)):
                f = hz(note) * 2 ** (det / 12)
                ph = 2 * np.pi * f * tt + rng.uniform(0, 6.28)
                sig = (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * env * (0.05 if note > 50 else 0.08)
                Lc[m] += sig * (1 - pan) * 0.5; Rc[m] += sig * (1 + pan) * 0.5
    # sub swell + boom on the final reveal
    for tb, g in ((8.0, 0.55), (10.45, 0.8)):
        m = t >= tb; tt = t[m] - tb
        b = np.sin(2 * np.pi * (52 * np.exp(-tt * 1.5) + 30) * tt) * np.exp(-tt * 2.2) * g
        Lc[m] += b; Rc[m] += b
    # whooshes into the cuts (filtered noise swell)
    noise = rng.standard_normal(n)
    for tc in (4.0, 8.0):
        m = (t > tc - 0.9) & (t < tc + 0.35); tt = t[m] - (tc - 0.9)
        env = np.where(tt < 0.9, (tt / 0.9) ** 3, np.exp(-(tt - 0.9) * 9))
        nz = np.convolve(noise[m], np.ones(18) / 18, "same") * env * 0.35
        Lc[m] += nz * 0.8; Rc[m] += nz
    # soft ticks while counters run
    for t0, t1, rate in ((4.3, 6.9, 14), (8.25, 10.45, 16)):
        for tk in np.arange(t0, t1, 1 / rate):
            i = int(tk * SR); k = int(0.012 * SR)
            if i + k < n:
                click = np.sin(2 * np.pi * 2400 * np.arange(k) / SR) * np.exp(-np.arange(k) / (0.002 * SR)) * 0.06
                Lc[i:i + k] += click; Rc[i:i + k] += click
    fade = np.clip((secs - t) / 1.2, 0, 1) * np.clip(t / 0.3, 0, 1)
    st = np.stack([Lc * fade, Rc * fade], 1)
    st = np.tanh(st / max(1e-6, np.abs(st).max()) * 1.4) * 0.8
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def main():
    a = sys.argv[1:]
    src, dst = a[0], a[1]
    if "--preview" in a:
        ts = [float(x) for x in a[a.index("--preview") + 1].split(",")]
        ims = []
        for t in ts:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                                  "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
            fr = Image.frombytes("RGBA", (W, H), raw)
            ims.append(overlay(fr, t).convert("RGB").resize((360, 640)))
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for k, im in enumerate(ims): sheet.paste(im, (360 * k, 0))
        sheet.save(dst); print(dst); return
    wav = dst[:-4] + ".wav"; score(wav)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-i", wav, "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4: break
        fr = Image.frombytes("RGBA", (W, H), raw)
        enc.stdin.write(overlay(fr, i / FPS).tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print(dst, i, "frames")


if __name__ == "__main__":
    main()
