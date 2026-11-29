"""Saves disk and read time: every complete block of 1000 frames (PNG and/or JPG) -> chunks/NNN.mp4
(x264 crf 12, 5 fps), then deletes its frames. Every 48th frame is kept in teaser/ (PNG) for the intro.
Re-run safe. Old PNGs on this disk read slowly, so each block is pre-read in parallel first."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
N = 36001; os.makedirs('chunks', exist_ok=True); os.makedirs('teaser', exist_ok=True)
def path(f):
    for ext in ('png', 'jpg'):
        p = f'frames/{f:06d}.{ext}'
        if os.path.exists(p): return p
def nframes(p):
    return subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                           'stream=nb_read_frames', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()
for k in range((N + 999) // 1000):
    s, e = k * 1000 + 1, min(N, k * 1000 + 1000); out = f'chunks/{k:03d}.mp4'
    if os.path.exists(out): continue
    fr = [path(f) for f in range(s, e + 1)]
    if None in fr: continue
    subprocess.run(f'printf "%s\\n" {" ".join(fr)} | xargs -P 32 -n 8 cat > /dev/null', shell=True)
    for f, p in zip(range(s, e + 1), fr):
        if (f - 1) % 48 == 0:
            t = f'teaser/{(f - 1) // 48:06d}.png'
            if os.path.exists(t): continue
            if p.endswith('png'): os.link(p, t)
            else: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, t], check=True)
    runs = []   # contiguous runs of one extension
    for f, p in zip(range(s, e + 1), fr):
        ext = p[-3:]
        if runs and runs[-1][0] == ext: runs[-1][2] = f
        else: runs.append([ext, f, f])
    segs, ok = [], True
    for i, (ext, a, b) in enumerate(runs):
        sp = f'chunks/{k:03d}_{i}.tmp.mp4'; segs.append(sp)
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '5', '-start_number', str(a), '-i', f'frames/%06d.{ext}',
                            '-frames:v', str(b - a + 1), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p',
                            '-r', '5', sp])
        ok &= r.returncode == 0
    tmp = out + '.tmp.mp4'
    if ok:
        open('chunks/list.tmp', 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in segs))
        ok = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'chunks/list.tmp', '-c', 'copy', tmp]).returncode == 0
    n = nframes(tmp) if ok else '?'
    for x in segs: os.path.exists(x) and os.remove(x)
    if n != str(e - s + 1): print('FAIL', k, n, flush=True); os.path.exists(tmp) and os.remove(tmp); continue
    os.rename(tmp, out)
    for p in fr: os.remove(p)
    print('packed', k, len(runs), 'runs', flush=True)
