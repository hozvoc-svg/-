"""Assemble city_v2 renders into the final 1080x1920 / 24 fps clip.

usage: python3 make_video.py <render_dir> <out.mp4> [--full-shots 1] [--street 1] [--box x0,x1,y0,y1] [--shots 0,1,2]
  <render_dir>/frames/    : 12 fps EXRs (all shots)
  <render_dir>/frames24/  : 24 fps EXRs for shots listed in --full-shots (no interpolation)
  <render_dir>/s24/frames/: 24 fps border renders (odd frames) of the street zone for shots listed in --street;
                            the in-between frames are interpolated, then the true street zone is pasted in with a soft edge
Each 4 s shot is processed separately so frame interpolation never blends across a cut.
"""
import os, sys, glob, subprocess, shutil
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_v2

a = sys.argv[1:]
RD, OUTF = a[0], a[1]
opt = lambda n, d: a[a.index(n) + 1] if n in a else d
FULL = [int(x) for x in opt("--full-shots", "").split(",") if x]
STREET = [int(x) for x in opt("--street", "").split(",") if x]
BOX = [float(x) for x in opt("--box", "0,0.62,0,0.3").split(",")]
SHOTS = [int(x) for x in opt("--shots", "0,1,2").split(",")]
W, H = 1080, 1920
PNG = os.path.join(RD, "png"); os.makedirs(PNG, exist_ok=True)
GRAIN = "noise=c0s=4:c0f=t+u"
INTERP = "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"


def post_dir(src, dst):
    os.makedirs(dst, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "*.exr"))):
        o = os.path.join(dst, os.path.basename(p)[:-4] + ".png")
        if not os.path.exists(o):
            post_v2.process(*post_v2.read(p), cam=post_v2.cam_for(p)).save(o)


def box_mask(feather=56):
    """1 inside the border box, soft ramp along the box edges that lie inside the frame."""
    x0, x1 = BOX[0] * W, BOX[1] * W
    y0, y1 = (1 - BOX[3]) * H, (1 - BOX[2]) * H          # blender border y is bottom-up
    xs = np.arange(W) + 0.5; ys = np.arange(H) + 0.5
    def ramp(v, lo, hi, n):
        r = np.ones_like(v)
        if lo > 0.5: r = np.minimum(r, np.clip((v - lo) / feather, 0, 1))
        if hi < n - 0.5: r = np.minimum(r, np.clip((hi - v) / feather, 0, 1))
        return r
    mx, my = ramp(xs, x0, x1, W), ramp(ys, y0, y1, H)
    m = np.outer(my, mx)
    m = m * m * (3 - 2 * m)
    return m[..., None].astype(np.float32)


def encode(src_args, vf, seg):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src_args, "-vf", vf + ",format=yuv420p", "-r", "24",
                    "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-t", "4", seg], check=True)


if os.path.isdir(os.path.join(RD, "frames")):
    post_dir(os.path.join(RD, "frames"), os.path.join(PNG, "12"))
if FULL:
    post_dir(os.path.join(RD, "frames24"), os.path.join(PNG, "24"))
if STREET:
    post_dir(os.path.join(RD, "s24", "frames"), os.path.join(PNG, "street"))

segs = []
for k in SHOTS:
    seg = os.path.join(RD, f"seg{k}.mp4"); segs.append(seg)
    if k in FULL:
        encode(["-framerate", "24", "-start_number", str(k * 96), "-i", os.path.join(PNG, "24", "f_%04d.png")],
               "trim=end_frame=96," + GRAIN, seg)
        continue
    src = ["-framerate", "12", "-start_number", str(k * 48), "-i", os.path.join(PNG, "12", "f_%04d.png")]
    pre = "trim=end_frame=48,tpad=stop_mode=clone:stop=2," + INTERP
    if k not in STREET:
        encode(src, pre + "," + GRAIN, seg)
        continue
    tmp = os.path.join(RD, f"interp{k}"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-vf", pre, "-frames:v", "96", os.path.join(tmp, "i_%03d.png")], check=True)
    mask = box_mask()
    for i in range(1, 96, 2):                       # odd output frames are the interpolated ones
        f24 = k * 96 + i
        sp = os.path.join(PNG, "street", f"f_{f24:04d}.png")
        ip = os.path.join(tmp, f"i_{i + 1:03d}.png")
        if not (os.path.exists(sp) and os.path.exists(ip)):
            continue
        A_ = np.asarray(Image.open(ip).convert("RGB"), np.float32); S = np.asarray(Image.open(sp).convert("RGB"), np.float32)
        Image.fromarray((A_ * (1 - mask) + S * mask + 0.5).astype(np.uint8)).save(ip)
    encode(["-framerate", "24", "-i", os.path.join(tmp, "i_%03d.png")], GRAIN, seg)

lst = os.path.join(RD, "segs.txt")
open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", OUTF], check=True)
print(OUTF)
