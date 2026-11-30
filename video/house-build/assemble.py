"""Builds labels.ass + YouTube chapters, then encodes final.mp4 (1080p30) with the music.
Layout: 25 s teaser -> the build at 2x speed (7200 s of animation in 3600 s) -> 60 min showcase of the finished house
(12 stills from house.py stills: day, golden hour, night; 5 min each with a slow zoom).
Run after pack.py has made all chunks and house.py stills has made stills/: python3 assemble.py [check]"""
import json, os, subprocess, sys, glob
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
TOTAL = 7200; RFPS = 5; SPEED = 2
INTRO = 25.0; BUILD = TOTAL / SPEED; SEG = 300.0
ph = json.load(open('phases.json'))
stills = sorted(glob.glob('stills/*.png')); SHOW = SEG * len(stills)

CH = [(0, 'Start: the empty plot'), (ph['C_EXCAVATION'], 'Excavation'), (ph['C_FOUNDATION'], 'Gravel & formwork'),
      (ph['P3'], 'Rebar'), (ph['P5'] - 90, 'Concrete foundation'), (ph['C_WALLS1'], 'Ground floor walls'),
      (ph['C_FLOOR'], 'Floor joists & second floor walls'), (ph['C_GABLES'], 'Gables'), (ph['C_ROOF'], 'Roof trusses & tiles'),
      (ph['C_WINDOWS'], 'Windows & doors'), (ph['C_PLASTER'], 'Plaster'), (ph['C_LANDSCAPE'], 'Landscaping')]
CH = [(t / SPEED, n) for t, n in CH]
moods = [os.path.basename(s)[3:-4] for s in stills]
SHOWCH = [(BUILD + SEG * moods.index(m), n) for m, n in (('day', 'The finished house'), ('golden', 'Golden hour'), ('night', 'Night: lights on')) if m in moods]
def hms(t):
    t = int(t); return f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}'
def ts(x):
    x += INTRO
    return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
open('chapters.txt', 'w').write('0:00 The whole build in 25 seconds\n' + '\n'.join(f'{hms(t + INTRO)} {n}' for t, n in CH + SHOWCH) + '\n')

ev = [f'Dialogue: 1,{ts(1.0 - INTRO)},{ts(8.0 - INTRO)},Title,,0,0,0,,{{\\fad(600,600)}}BUILDING A HOUSE\\N{{\\fs44}}FROM START TO FINISH']
for i, (t, name) in enumerate(CH[1:], 1):
    ev.append(f'Dialogue: 0,{ts(t + 1)},{ts(t + 9)},Step,,0,0,0,,{{\\fad(500,500)}}STEP {i}  ·  {name.upper()}')
ev.append(f'Dialogue: 1,{ts(BUILD + 2)},{ts(BUILD + 12)},Title,,0,0,0,,{{\\fad(800,800)}}FINISHED')
for t, name in SHOWCH[1:]:
    ev.append(f'Dialogue: 0,{ts(t + 2)},{ts(t + 10)},Step,,0,0,0,,{{\\fad(500,500)}}{name.upper()}')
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
print('chunks missing:', len(missing), missing[:5], '| stills:', len(stills))
if 'check' in sys.argv or missing or not stills: sys.exit(0 if not missing and stills else 1)
open('chunks.txt', 'w').write(''.join(f"file 'chunks/{k:03d}.mp4'\n" for k in range(nch)))

# showcase segments: slow zoom 1.00 -> 1.08 (alternating in/out), 1 s fade from/to black
os.makedirs('show', exist_ok=True)
def seg(i):
    out = f'show/{i:02d}.mp4'
    if os.path.exists(out): return
    n = int(SEG * 30); z = f'1+0.08*on/{n}' if i % 2 == 0 else f'1.08-0.08*on/{n}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', stills[i], '-vf',
        f"scale=3840:2160,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30,"
        f"fade=in:0:30,fade=out:st={SEG - 1}:d=1,setsar=1,format=yuv420p",
        '-t', str(SEG), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', out + '.tmp.mp4'], check=True)
    os.rename(out + '.tmp.mp4', out)
with ThreadPoolExecutor(4) as ex: list(ex.map(seg, range(len(stills))))
open('show.txt', 'w').write(''.join(f"file 'show/{i:02d}.mp4'\n" for i in range(len(stills))))

L = INTRO + BUILD + SHOW
subprocess.run(['ffmpeg', '-v', 'error', '-stats', '-y', '-framerate', '30', '-i', 'teaser/%06d.png',
    '-f', 'concat', '-safe', '0', '-i', 'chunks.txt', '-f', 'concat', '-safe', '0', '-i', 'show.txt', '-i', 'audio/music.wav',
    '-filter_complex',
    f"[0:v]scale=1920:1080,setsar=1,format=yuv420p,trim=duration={INTRO},setpts=PTS-STARTPTS[iv];"
    f"[1:v]scale=1920:1080,setsar=1,format=yuv420p,setpts=(PTS-STARTPTS)/{SPEED},fps=30[mv];"
    f"[2:v]setsar=1,format=yuv420p,fps=30,setpts=PTS-STARTPTS[sv];"
    f"[iv][mv][sv]concat=n=3:v=1:a=0,eq=saturation=1.15:contrast=1.04,ass=labels.ass,fade=in:0:20,fade=out:st={L - 4}:d=4,format=yuv420p[v];"
    f'[3:a]afade=in:d=2,afade=out:st={L - 6}:d=6,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'faster', '-crf', '20', '-tune', 'animation',
    '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', '-t', str(L), 'final.mp4'], check=True)
print('final.mp4 done', L)
