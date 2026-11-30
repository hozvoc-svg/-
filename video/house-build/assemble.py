"""Builds labels.ass + YouTube chapters from phases.json, then encodes final.mp4 (1080p30) with the music.
Run after pack.py has made all chunks: python3 assemble.py [check]   ('check' only verifies frames)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
TOTAL = 7200; RFPS = 5
INTRO = 25.0   # fast-forward teaser of the whole build (every 48th frame) before the real-time build
ph = json.load(open('phases.json'))

CH = [(0, 'Start: the empty plot'), (ph['C_EXCAVATION'], 'Excavation'), (ph['C_FOUNDATION'], 'Gravel & formwork'),
      (ph['P3'], 'Rebar'), (ph['P5'] - 90, 'Concrete foundation'), (ph['C_WALLS1'], 'Ground floor walls'),
      (ph['C_FLOOR'], 'Floor joists & second floor walls'), (ph['C_GABLES'], 'Gables'), (ph['C_ROOF'], 'Roof trusses & tiles'),
      (ph['C_WINDOWS'], 'Windows & doors'), (ph['C_PLASTER'], 'Plaster'), (ph['C_LANDSCAPE'], 'Landscaping'),
      (TOTAL - 70, 'Finished house')]
def hms(t):
    t = int(t); return f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}'
def ts(x):
    x += INTRO
    return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
open('chapters.txt', 'w').write('0:00 The whole build in 25 seconds\n' + '\n'.join(f'{hms(t + INTRO)} {name}' for t, name in CH) + '\n')

ev = [f'Dialogue: 1,{ts(1.0 - INTRO)},{ts(8.0 - INTRO)},Title,,0,0,0,,{{\\fad(600,600)}}BUILDING A HOUSE\\N{{\\fs44}}FROM START TO FINISH']
for i, (t, name) in enumerate(CH[1:], 1):
    ev.append(f'Dialogue: 0,{ts(t + 1)},{ts(t + 9)},Step,,0,0,0,,{{\\fad(500,500)}}STEP {i}  ·  {name.upper()}')
ev.append(f'Dialogue: 1,{ts(TOTAL - 12)},{ts(TOTAL - 1)},Title,,0,0,0,,{{\\fad(800,800)}}FINISHED')
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Inter ExtraBold,96,&H00FFFFFF,&H00FFFFFF,&H00202020,&H80000000,1,0,0,0,100,100,4,0,1,5,3,5,60,60,0,1
Style: Step,Inter ExtraBold,40,&H00FFFFFF,&H00FFFFFF,&H00202020,&H80000000,1,0,0,0,100,100,3,0,1,4,2,1,70,70,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open('labels.ass', 'w').write(head + '\n'.join(ev) + '\n')

need = int(TOTAL * RFPS) + 1
nch = (need + 999) // 1000
missing = [k for k in range(nch) if not os.path.exists(f'chunks/{k:03d}.mp4')]
print('chunks missing:', len(missing), missing[:5])
if 'check' in sys.argv or missing: sys.exit(0 if not missing else 1)
open('chunks.txt', 'w').write(''.join(f"file 'chunks/{k:03d}.mp4'\n" for k in range(nch)))

L = TOTAL + INTRO
subprocess.run(['ffmpeg', '-v', 'error', '-stats', '-y', '-framerate', '30', '-i', 'teaser/%06d.png',
    '-f', 'concat', '-safe', '0', '-i', 'chunks.txt', '-i', 'audio/music.wav',
    '-filter_complex', f"[0:v]scale=1920:1080,setsar=1,format=yuv420p,trim=duration={INTRO},setpts=PTS-STARTPTS[iv];[1:v]scale=1920:1080,setsar=1,format=yuv420p,fps=30,setpts=PTS-STARTPTS[mv];[iv][mv]concat=n=2:v=1:a=0,"
                       f"eq=saturation=1.15:contrast=1.04,ass=labels.ass,fade=in:0:20,fade=out:st={L - 4}:d=4,format=yuv420p[v];"
                       f'[2:a]afade=in:d=2,afade=out:st={L - 6}:d=6,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'faster', '-crf', '20', '-tune', 'animation',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', str(L), 'final.mp4'], check=True)
print('final.mp4 done')
