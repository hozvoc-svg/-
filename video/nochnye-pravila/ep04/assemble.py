"""Edit: stills + camera motion + flicker/shake/snow/grain/vignette (numpy) -> ASS captions/titles -> mix -> out/ep01.mp4
Run after render_all.sh and build_audio.py.  Usage: python3 assemble.py [wide]"""
import json, os, subprocess, sys, math, numpy as np
from PIL import Image
WIDE = 'wide' in sys.argv
FPS = 30; OW, OH = (1920, 1080) if WIDE else (1080, 1920)
tm = json.load(open('audio/timing.json')); L = tm['lines']; EV = tm['events']
END = EV['end']; TOTAL = END + 1.8
os.makedirs('out', exist_ok=True)
FONTS = os.path.abspath('../fonts')

# ---------------- shot list from the narration timing
shots = []
for k, l in enumerate(L):
    s = 0.0 if k == 0 else l['t'] - 0.18
    e = L[k + 1]['t'] - 0.18 if k + 1 < len(L) else END
    shots.append({'shot': l['shot'], 's': s, 'e': e})
MOTION = {  # zoom start, zoom end, pan x start/end, pan y start/end (fractions of free space; 0.5 = centre)
    'banya_hook': (1.0, 1.15, .55, .5, .5, .4), 'banya_ext': (1.0, 1.08, .4, .55, .6, .5), 'banya_note': (1.0, 1.12, .5, .5, .5, .45),
    'banya_bucket': (1.0, 1.1, .5, .45, .5, .55), 'banya_shelf': (1.0, 1.1, .5, .55, .5, .45), 'banya_note_torn': (1.0, 1.15, .5, .5, .45, .65),
    'banya_stones': (1.08, 1.0, .5, .5, .5, .5), 'banya_figure': (1.0, 1.18, .55, .62, .5, .38), 'banya_hand': (1.0, 1.2, .5, .5, .5, .5),
    'banya_door': (1.0, 1.1, .5, .55, .5, .5), 'banya_hook2': (1.12, 1.0, .5, .5, .4, .5)}
FLICKER = {'banya_hook', 'banya_stones', 'banya_figure', 'banya_hand', 'banya_hook2', 'banya_bucket', 'banya_door'}
SHAKES = EV['knocks']
imgs = {}
def still(name):
    if name not in imgs:
        p = f"stills/{'W_' if WIDE else ''}{name}.png"
        if not os.path.exists(p): p = f"preview/{'W_' if WIDE else ''}{name}.png"   # fall back to the preview while finals render
        imgs[name] = Image.open(p).convert('RGB')
    return imgs[name]
yy, xx = np.mgrid[0:OH, 0:OW]
vig = 1 - 0.55 * (((xx - OW / 2) / (OW * 0.62)) ** 2 + ((yy - OH / 2) / (OH * 0.62)) ** 2).clip(0, 1) ** 1.3
vig = vig[..., None].astype(np.float32)
rng = np.random.default_rng(5)
snow = np.c_[rng.uniform(0, OW, 260), rng.uniform(0, OH, 260), rng.uniform(1.0, 4.5, 260), rng.uniform(40, 160, 260)]
GRAIN = [rng.normal(0, 2.5, (OH, OW, 1)).astype(np.float32) for _ in range(6)]   # fine, soft grain (heavy grain breaks YouTube compression)
# drifting steam (2D): two wrapped noise layers scrolling up at different speeds, denser toward the top
from scipy.ndimage import gaussian_filter
SW, SH = OW // 4, OH // 4
def _field(sig, seed):
    r = np.random.default_rng(seed).normal(0, 1, (SH, SW)); f = gaussian_filter(r, sig, mode='wrap'); f = (f - f.min()) / (f.max() - f.min())
    return np.clip((f - 0.35) / 0.5, 0, 1) ** 1.5
STEAM_A, STEAM_B = _field(22, 1), _field(9, 2)
STEAM_MASK = (0.35 + 0.65 * (1 - np.linspace(0, 1, SH))[:, None] ** 1.2)
STEAM = {'banya_hook': .55, 'banya_bucket': .3, 'banya_shelf': .5, 'banya_stones': .6, 'banya_figure': .55, 'banya_hand': .5, 'banya_door': .35, 'banya_hook2': .5,
         'banya_note': .15, 'banya_note_torn': .12}
IA = Image.fromarray(np.tile(STEAM_A, (2, 2)).astype(np.float32), 'F'); IB = Image.fromarray(np.tile(STEAM_B, (2, 2)).astype(np.float32), 'F')
MASK_F = np.asarray(Image.fromarray(STEAM_MASK.repeat(SW, 1).astype(np.float32), 'F').resize((OW, OH), Image.BILINEAR))
def _crop(im, ox, oy):
    ox %= SW; oy %= SH
    return np.asarray(im.resize((OW, OH), Image.BILINEAR, box=(ox, oy, ox + SW, oy + SH)))
def steam(t, amt):
    d = 0.65 * _crop(IA, 3 * math.sin(t * 0.25), t * 9) + 0.35 * _crop(IB, -t * 2, t * 17)
    return (d * MASK_F * amt)[..., None]
def ease(x): return x * x * (3 - 2 * x)
def frame(t):
    sh = next((s for s in shots if s['s'] <= t < s['e']), None)
    if sh is None: return np.zeros((OH, OW, 3), np.uint8)
    im = still(sh['shot']); u = ease(min(1, (t - sh['s']) / max(0.01, sh['e'] - sh['s'])))
    z0, z1, px0, px1, py0, py1 = MOTION[sh['shot']]; z = z0 + (z1 - z0) * u
    W, H = im.size; cw, ch = W / z * (OW / OH) / (W / H) if False else W / z, H / z
    cw = min(cw, W); ch = min(ch, H)
    px = px0 + (px1 - px0) * u; py = py0 + (py1 - py0) * u
    x0 = (W - cw) * px; y0 = (H - ch) * py
    for k0 in SHAKES:   # knock shake
        if 0 <= t - k0 < 0.22:
            a = (1 - (t - k0) / 0.22) * 10 * (W / OW); x0 += a * math.sin((t - k0) * 90); y0 += a * math.cos((t - k0) * 70)
    x0 = min(max(0, x0), W - cw); y0 = min(max(0, y0), H - ch)
    f = np.asarray(im.resize((OW, OH), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), np.float32)
    # grade: lift shadows a touch, cool them, keep warm highlights
    f = 255 * (f / 255) ** 0.88; f[..., 2] += 6 * (1 - f[..., 0] / 255); f[..., 0] *= 0.97
    if sh['shot'] in FLICKER:
        fl = 1 + 0.035 * math.sin(t * 5.1) * math.sin(t * 2.3 + 1) + 0.012 * math.sin(t * 9.7)
        f *= fl
    if sh['shot'] in ('banya_ext',):   # falling snow
        for x, y, r, sp in snow:
            yy_ = (y + sp * t * 1.6) % OH; xx_ = (x + 25 * math.sin(t * 0.8 + y)) % OW; ri = int(r)
            a, b = int(yy_), int(xx_)
            f[max(0, a - ri):a + ri, max(0, b - ri):b + ri] = f[max(0, a - ri):a + ri, max(0, b - ri):b + ri] * 0.4 + 0.6 * 225
    if sh['shot'] in STEAM:
        d = steam(t, STEAM[sh['shot']]); f = f + (np.array([200, 185, 170], np.float32) - f) * d * 0.55
    f *= vig
    g = GRAIN[int(t * FPS) % len(GRAIN)]
    f += g
    # dip to black around the stove going out, flash on the final creak
    return f.clip(0, 255).astype(np.uint8)

# ---------------- ASS: captions + titles
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'
S = 1 if not WIDE else 0.62
ass = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: {OW}
PlayResY: {OH}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Russo One,{int(76*S)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,6,2,2,60,60,{int(560*S) if not WIDE else 120},1
Style: Title,Russo One,{int(96*S)},&H00FFFFFF,&H00FFFFFF,&H001010B0,&H96000000,0,0,0,0,100,100,2,0,1,9,4,8,40,40,{int(250*S)},1
Style: Rule,Russo One,{int(92*S)},&H002A2AE6,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,3,0,1,7,3,8,40,40,{int(270*S)},1
Style: Clock,Russo One,{int(190*S)},&H002A2AE6,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,6,0,1,8,0,8,40,40,{int(390*S)},1
Style: End,Russo One,{int(110*S)},&H00FFFFFF,&H00FFFFFF,&H001010B0,&H96000000,0,0,0,0,100,100,2,0,1,8,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
def ev(st, s, e, txt, layer=0): ass.append(f'Dialogue: {layer},{ts(s)},{ts(e)},{st},,0,0,0,,{txt}')
# captions: 2-3 words per card, current word in red; «три ноль семь» shown as 03:07
toks = []
for l in L:
    ws = l['words']; i = 0
    while i < len(ws):
        if i + 2 < len(ws) and [w['w'].lower() for w in ws[i:i + 3]] == ['три', 'ноль', 'семь']:
            toks.append({'w': '03:07', 't': ws[i]['t'], 'e': ws[i + 2]['e'], 'br': False}); i += 3; continue
        toks.append({'w': ws[i]['w'].upper(), 't': ws[i]['t'], 'e': ws[i]['e'], 'br': i == len(ws) - 1}); i += 1
cards = []; cur = []
for tk in toks:
    cur.append(tk)
    if len(cur) == 3 or tk['br'] or sum(len(x['w']) for x in cur) > 16: cards.append(cur); cur = []
if cur: cards.append(cur)
for ci, c in enumerate(cards):
    end_c = cards[ci + 1][0]['t'] if ci + 1 < len(cards) else c[-1]['e'] + 0.4
    end_c = min(end_c, c[-1]['e'] + 0.6)
    for wi, w in enumerate(c):
        s = w['t']; e = c[wi + 1]['t'] if wi + 1 < len(c) else end_c
        txt = ' '.join(('{\\c&H2A2AE6&\\fscx112\\fscy112}' + x['w'] + '{\\r}') if xi == wi else x['w'] for xi, x in enumerate(c))
        ev('Cap', s, e, txt, 1)
def sh(name): return next(s for s in shots if s['shot'] == name)
ev('Clock', sh('banya_stones')['s'] + 0.15, sh('banya_stones')['e'], '{\\fad(100,300)}00:00', 2)
ev('Title', 0.0, 2.9, '{\\fad(0,200)\\t(0,180,\\fscx100\\fscy100)\\fscx125\\fscy125}ПРАВИЛА БАНИ\\N{\\c&H2A2AE6&}ЧАСТЬ 1', 2)
for name, txt in (('banya_bucket', 'ПРАВИЛО №1'), ('banya_shelf', 'ПРАВИЛО №2'), ('banya_note_torn', 'ПРАВИЛО №3 ?')):
    s = sh(name); ev('Rule', s['s'] + 0.1, s['e'], '{\\fad(120,0)\\t(0,150,\\fscx100\\fscy100)\\fscx130\\fscy130}' + txt, 2)
ev('End', END + 0.05, TOTAL, '{\\fad(150,0)}ЧАСТЬ 2\\N{\\fs72\\c&H2A2AE6&}ЗАВТРА', 3)
open('captions.ass', 'w').write('\n'.join(ass) + '\n')

# ---------------- render frames -> video
nf = int(TOTAL * FPS); tag = 'W_' if WIDE else ''
raw = f'out/{tag}video_only.mp4'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', raw], stdin=subprocess.PIPE)
for i in range(nf):
    p.stdin.write(frame(i / FPS).tobytes())
    if i % 300 == 0: print('frame', i, '/', nf, flush=True)
p.stdin.close(); p.wait()
final = f'out/{tag}ep04_banya_part1.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-i', 'audio/mix.wav', '-vf', f'ass=captions.ass:fontsdir={FONTS}',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-crf', '20', '-maxrate', '11M', '-bufsize', '22M', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest', '-movflags', '+faststart', final], check=True)
print('->', final, round(TOTAL, 2), 's')
