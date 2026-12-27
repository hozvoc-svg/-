"""Assemble city_v2 renders into the final 1080x1920 / 24 fps clip.

usage: python3 make_video.py <render_dir> <out.mp4> [--full-shots 2]   (shots listed there were rendered at 24 fps
       into <render_dir>/frames24/ and are not interpolated)
Each 4 s shot is processed separately so frame interpolation never blends across a cut.
"""
import os, sys, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_v2

a = sys.argv[1:]
RD, OUTF = a[0], a[1]
FULL = [int(x) for x in a[a.index("--full-shots") + 1].split(",")] if "--full-shots" in a else []
PNG = os.path.join(RD, "png"); os.makedirs(PNG, exist_ok=True)


def post_dir(src, dst):
    os.makedirs(dst, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "*.exr"))):
        o = os.path.join(dst, os.path.basename(p)[:-4] + ".png")
        if not os.path.exists(o):
            post_v2.process(*post_v2.read(p)).save(o)


post_dir(os.path.join(RD, "frames"), os.path.join(PNG, "12"))
if FULL:
    post_dir(os.path.join(RD, "frames24"), os.path.join(PNG, "24"))

segs = []
for k in range(3):
    seg = os.path.join(RD, f"seg{k}.mp4"); segs.append(seg)
    grain = "noise=c0s=4:c0f=t+u"
    if k in FULL:
        src = ["-framerate", "24", "-start_number", str(k * 96), "-i", os.path.join(PNG, "24", "f_%04d.png")]
        vf = "trim=end_frame=96," + grain
    else:
        src = ["-framerate", "12", "-start_number", str(k * 48), "-i", os.path.join(PNG, "12", "f_%04d.png")]
        vf = "trim=end_frame=48,tpad=stop_mode=clone:stop=2,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none," + grain
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-vf", vf + ",format=yuv420p", "-r", "24",
                    "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-t", "4", seg], check=True)
lst = os.path.join(RD, "segs.txt")
open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", OUTF], check=True)
print(OUTF)
