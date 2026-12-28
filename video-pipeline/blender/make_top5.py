"""Assemble top5 renders: post every EXR, interpolate 12 -> 24 fps per shot (never across the cut), grain, concat.

usage: python3 make_top5.py <render_dir> <out.mp4> [--small]
"""
import os, sys, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_v2
post_v2.SKY = [(0.0, (0.18, 0.098, 0.07)), (0.005, (0.17, 0.094, 0.071)), (0.018, (0.075, 0.064, 0.105)),
               (0.06, (0.04, 0.048, 0.115)), (0.2, (0.018, 0.032, 0.095)), (0.55, (0.007, 0.014, 0.05))]
post_v2.SHARPEN = False                                  # plain Lanczos: no halo on spire edges
post_v2.FOG_START, post_v2.FOG_SCALE = 2300.0, 6000.0     # the five towers (1.25-1.9 km away) stay clear

a = sys.argv[1:]
RD, OUTF = a[0], a[1]
SMALL = "--small" in a
SHOTS = [(0, 138), (138, 180)]                 # 12 fps frame ranges [a, b): shot A 0-11.5 s, shot B 11.5-15 s
GRAIN = "noise=c0s=4:c0f=t+u"
INTERP = "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"

png = os.path.join(RD, "png"); os.makedirs(png, exist_ok=True)
for p in sorted(glob.glob(os.path.join(RD, "frames", "*.exr"))):
    o = os.path.join(png, os.path.basename(p)[:-4] + ".png")
    if not os.path.exists(o):
        im = post_v2.process(**post_v2.read_full(p), cam=post_v2.cam_for(p))
        if SMALL: im = im.resize((540, 960))
        im.save(o)
segs = []
for k, (f0, f1) in enumerate(SHOTS):
    seg = os.path.join(RD, f"seg{k}.mp4"); n = f1 - f0; secs = n / 12
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "12", "-start_number", str(f0), "-i", os.path.join(png, "f_%04d.png"),
                    "-vf", f"trim=end_frame={n},tpad=stop_mode=clone:stop=2,{INTERP},{GRAIN},format=yuv420p",
                    "-t", f"{secs:.4f}", "-r", "24", "-c:v", "libx264", "-crf", "15", "-preset", "slow", seg], check=True)
    segs.append(seg)
lst = os.path.join(RD, "segs.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", OUTF], check=True)
print(OUTF)
