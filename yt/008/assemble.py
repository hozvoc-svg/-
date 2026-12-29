"""Join parts with a soft 1.5 s crossfade over the silent tail between stories (audio stays in sync, 3 s pause kept).
Usage: python3 assemble.py out.mp4 mixed1.mp4 mixed2.mp4 ..."""
import sys, subprocess, json
X = 1.5
out, ins = sys.argv[1], sys.argv[2:]
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
D = [dur(f) for f in ins]
args = ['ffmpeg', '-y', '-loglevel', 'error']
for f in ins: args += ['-i', f]
fc, v, off = ['[0:v]settb=AVTB,fps=30[s0]'], '[s0]', 0.0
for i in range(1, len(ins)):
    off += D[i - 1]
    fc.append(f'[{i}:v]tpad=start_mode=clone:start_duration={X},settb=AVTB,fps=30[p{i}]')
    fc.append(f'{v}[p{i}]xfade=transition=fade:duration={X}:offset={off - X:.3f}[v{i}]')
    v = f'[v{i}]'
fc.append(''.join(f'[{i}:a]' for i in range(len(ins))) + f'concat=n={len(ins)}:v=0:a=1[a]')
args += ['-filter_complex', ';'.join(fc), '-map', v, '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', out]
subprocess.run(args, check=True); print(out, round(dur(out), 1), 'expected', round(sum(D), 1))
