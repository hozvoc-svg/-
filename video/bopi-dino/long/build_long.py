"""Long-form 16:9 compilation: 'Bopi Healthy Habits Songs' (intro, Brush song, Brush FASTER, Wash song, Wash FASTER, outro).
Needs: ep01-brush/shots/W_S1..W_S9.mp4, ep02-wash/shots/W_S1..W_S9.mp4 + W_HI.mp4 + W_BYE.mp4,
       <ep>/audio/mix_norm.wav, <ep>/audio/words.json, <ep>/audio_fast/mix.wav, <ep>/audio_fast/words.json.
Output: out/bopi_healthy_habits_songs.mp4 (1920x1080, 24 fps, -14 LUFS)."""
import json, os, subprocess, base64, urllib.request
import numpy as np, soundfile as sf, librosa, pyworld as pw
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
ROOT = os.path.abspath('..'); FONTS = os.path.join(ROOT, 'fonts')
SR = 44100; FAST = 144 / 120; VOICE = 'cgSgspJ2msm6clMCkdW9'
os.makedirs('audio', exist_ok=True); os.makedirs('tmp', exist_ok=True); os.makedirs('out', exist_ok=True)
rng = np.random.default_rng(7)
def run(*a): subprocess.run(list(a), check=True)

# ---------------------------------------------------------------- Bopi voice lines (cute pitched TTS, like the hooks)
def bopi_line(name, text):
    mp = f'audio/{name}.mp3'
    if not os.path.exists(mp):
        body = {"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.7}}
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST")
        open(mp, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
    x, _ = librosa.load(mp, sr=SR); x = x.astype(np.float64)
    f0, t = pw.harvest(x, SR, frame_period=5); sp = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR)
    fb = np.arange(sp.shape[1]); sp2 = np.array([np.interp(fb / 1.12, fb, r) for r in sp])
    y = pw.synthesize(f0 * 1.35, np.ascontiguousarray(sp2), ap, SR, 5); return y / np.max(np.abs(y))
LINES = {'hi': "Hi friends! I'm Bopi! Let's sing together!", 'faster': "Again! Faster!",
         'wash': "Now let's wash our hands!", 'bye': "Bye bye, friends! See you next time!"}
V = {k: bopi_line(k, v) for k, v in LINES.items()}

# ---------------------------------------------------------------- tiny jingle for intro / outro (ukulele + glockenspiel, 120 bpm)
def tt(d): return np.arange(int(d * SR)) / SR
def pluck(f, dur=0.5, bright=0.996):
    n = int(dur * SR); p = max(2, int(SR / f)); b = rng.uniform(-1, 1, p); o = np.zeros(n)
    for i in range(n): o[i] = b[i % p]; b[i % p] = 0.5 * (b[i % p] + b[(i + 1) % p]) * bright
    e = np.ones(n); r = int(0.08 * SR); e[-r:] = np.linspace(1, 0, r); return o * e
def glock(f, dur=0.8):
    x = tt(dur); return sum(a * np.sin(2 * np.pi * f * m * x) * np.exp(-x * k) for m, a, k in [(1, 1, 4), (2.76, .35, 8), (5.4, .15, 14)])
def hz(m): return 440 * 2 ** ((m - 5 - 69) / 12)
def add(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if j > i: buf[i:j] += g * x[:j - i]
def jingle(dur, ending=True):
    o = np.zeros(int(dur * SR)); B = 0.5
    prog = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]; mel = [72, 76, 79, 76, 74, 71, 72, 74, 76, 72, 69, 72, 77, 76, 74, 72]
    nb = int(dur / B) - (3 if ending else 0)
    for b in range(nb):
        ch = prog[(b // 2) % 4]; add(o, pluck(hz(ch[0] - 12), 0.45), b * B, 0.7)
        for k, m in enumerate(ch): add(o, pluck(hz(m + 12), 0.3), b * B + 0.25 + k * 0.012, 0.25)
        add(o, glock(hz(mel[b % 16] + 12), 0.5), b * B, 0.12)
    if ending: add(o, sum(pluck(hz(m), 1.5, 0.998) for m in [48, 60, 64, 67, 72]), nb * B, 0.5)
    return o

# ---------------------------------------------------------------- timeline
EP = {'brush': os.path.join(ROOT, 'ep01-brush'), 'wash': os.path.join(ROOT, 'ep02-wash')}
def song_seconds(ep): return 2.5 + 16 * 4 * 0.5 + 2.0             # 36.5 s at 120 bpm (hook 2.5 s + 32 s song + 2 s ending)
FAST_DUR = (song_seconds('x') - 2.5) / FAST                          # faster round skips the hook: 34 s / 1.2
SEGS = [('intro', 5.0), ('brush', 36.5), ('brush_fast', FAST_DUR), ('wash', 36.5), ('wash_fast', FAST_DUR), ('outro', 6.0)]
t = 0.0; START = {}
for name, d in SEGS: START[name] = t; t += d
TOTAL = t
print('segments', {k: round(v, 2) for k, v in START.items()}, 'total', round(TOTAL, 2))

# ---------------------------------------------------------------- audio
mix = np.zeros(int((TOTAL + 0.5) * SR))
add(mix, jingle(5.0), START['intro'], 0.5); add(mix, V['hi'], START['intro'] + 0.6, 0.9)
for ep in ('brush', 'wash'):
    a, _ = librosa.load(os.path.join(EP[ep], 'audio/mix_norm.wav'), sr=SR, mono=True); add(mix, a[:int(36.5 * SR)], START[ep], 1.0)
    f, _ = librosa.load(os.path.join(EP[ep], 'audio_fast/mix.wav'), sr=SR, mono=True)
    f = f / np.max(np.abs(f)) * np.max(np.abs(a)) * 0.95
    add(mix, f[int(2.5 * SR):int((2.5 + FAST_DUR) * SR)], START[ep + '_fast'], 1.0)
    add(mix, V['faster'], START[ep] + 34.9, 0.85)                # over the ending chord of the normal round
add(mix, V['wash'], START['brush_fast'] + FAST_DUR - 1.55, 0.85)
add(mix, jingle(6.0), START['outro'], 0.5); add(mix, V['bye'], START['outro'] + 0.3, 0.9)
mix = np.tanh(mix * 1.1) / 1.1; mix /= np.max(np.abs(mix)) * 1.05
sf.write('audio/long_mix.wav', np.stack([mix, mix], 1), SR)
run('ffmpeg', '-v', 'error', '-y', '-i', 'audio/long_mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', 'audio/long_mix_norm.wav')

# ---------------------------------------------------------------- video segments (normalized 1920x1080 @ 24 fps)
def norm(src_list, out, speed=1.0, trim_start=0.0, dur=None):
    lst = f'tmp/{os.path.basename(out)}.txt'; open(lst, 'w').write(''.join(f"file '{s}'\n" for s in src_list))
    vf = f"trim=start={trim_start},setpts=(PTS-STARTPTS)/{speed},scale=1920:1080:flags=lanczos,setsar=1,fps=24"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', vf]
    if dur: cmd += ['-t', f'{dur:.3f}']
    run(*cmd, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-an', out)
W = lambda ep, shots: [os.path.join(EP[ep], 'shots', f'W_{s}.mp4') for s in shots]
ALL = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9']
parts = []
norm(W('wash', ['HI']), 'tmp/p0.mp4', dur=5.0); parts.append('tmp/p0.mp4')
for i, ep in enumerate(('brush', 'wash')):
    norm(W(ep, ALL), f'tmp/p{2*i+1}.mp4', dur=36.5); parts.append(f'tmp/p{2*i+1}.mp4')
    norm(W(ep, ALL), f'tmp/p{2*i+2}.mp4', speed=FAST, trim_start=2.5, dur=FAST_DUR); parts.append(f'tmp/p{2*i+2}.mp4')
norm(W('wash', ['BYE']), 'tmp/p5.mp4', dur=6.0); parts.append('tmp/p5.mp4')
open('tmp/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'tmp/parts.txt', '-c', 'copy', 'tmp/video_only.mp4')

# ---------------------------------------------------------------- captions (karaoke + titles)
def ts(x): x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 0", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Lyric,Fredoka,78,&H0032D7FF,&H00FFFFFF,&H00602A4A,&H64000000,-1,0,0,0,100,100,1,0,1,7,3,2,120,120,70,1",
       "Style: Big,Fredoka,112,&H00FFFFFF,&H00FFFFFF,&H001E1EC8,&H64000000,-1,0,0,0,100,100,2,0,1,9,4,8,80,80,70,1",
       "Style: Title,Fredoka,120,&H0032D7FF,&H00FFFFFF,&H00602A4A,&H64000000,-1,0,0,0,100,100,2,0,1,10,4,8,80,80,60,1",
       "Style: Sub,Fredoka,64,&H00FFFFFF,&H00FFFFFF,&H00602A4A,&H64000000,-1,0,0,0,100,100,1,0,1,6,3,2,80,80,80,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
POP = "{\\fad(80,80)\\t(0,180,\\fscx112\\fscy112)\\t(180,320,\\fscx100\\fscy100)}"
def ev(a, b, style, text, layer=1): ass.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{text}")
def karaoke(ep, folder, seg_start, t_shift, bpm):
    d = json.load(open(os.path.join(EP[ep], 'song.json'))); words = json.load(open(os.path.join(EP[ep], folder, 'words.json')))
    B = 60 / bpm; i = 0
    for li, L in enumerate(d['lines']):
        n = len(L['notes']); ws = words[i:i + n]; i += n
        st = seg_start + 2.5 + li * 4 * B - t_shift; en = st + 4 * B
        lead = max(0, round((ws[0]['t'] - t_shift + seg_start - (st - 0.15)) * 100))
        txt = f"{{\\k{lead}}}" + ' '.join(f"{{\\k{round(w['d'] * 100)}}}{w['w']}{'!' if w is ws[-1] else ''}" for w in ws)
        ev(st - 0.15, en - 0.05, 'Lyric', "{\\fad(80,60)}" + txt, 0)
ev(0.3, 4.9, 'Title', POP + "BOPI DINO\\NHEALTHY HABITS SONGS")
ev(1.0, 4.9, 'Sub', "{\\fad(200,80)}Brush Your Teeth  •  Wash Your Hands")
for ep, hook, end, title in (('brush', "BOPI FORGOT\\NTO BRUSH!", "SHINY TEETH!", "Brush Your Teeth Song"),
                             ('wash', "DON'T TOUCH\\NTHE COOKIE!", "CLEAN HANDS!", "Wash Your Hands Song")):
    s0 = START[ep]
    ev(s0 + 0.15, s0 + 2.45, 'Big', POP + hook)
    karaoke(ep, 'audio', s0, 0.0, 120)
    ev(s0 + 34.3, s0 + 36.4, 'Title', POP + end)
    f0 = START[ep + '_fast']
    ev(f0 + 0.0, f0 + 1.9, 'Big', POP + "FASTER!")
    karaoke(ep, 'audio_fast', f0, 2.5, 144)
    ev(f0 + FAST_DUR - 1.7, f0 + FAST_DUR - 0.05, 'Title', POP + "YAY!")
ev(START['outro'] + 0.3, START['outro'] + 5.9, 'Title', POP + "BYE BYE, FRIENDS!\\NSEE YOU NEXT TIME!")
open('captions.ass', 'w').write('\n'.join(ass) + '\n')

run('ffmpeg', '-v', 'error', '-y', '-i', 'tmp/video_only.mp4', '-i', 'audio/long_mix_norm.wav',
    '-vf', f"ass=captions.ass:fontsdir={FONTS}", '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
    '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
    'out/bopi_healthy_habits_songs.mp4')
print('-> out/bopi_healthy_habits_songs.mp4', round(TOTAL, 2), 's')
