"""Narration + horror sound design -> audio/mix.wav, plus audio/timing.json (line + word timings for the edit and captions).
Everything except the voice is synthesized here (numpy), so there are no music licensing issues."""
import json, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; rng = np.random.default_rng(7)
d = json.load(open('script.json')); al = json.load(open('audio/align.json'))
ch, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']

# ---------- timings: words and lines from the character alignment
words = []; cur = None
for i, c in enumerate(ch):
    if c.isalnum() or c in "'-ё":
        if cur is None: cur = [i, i]
        else: cur[1] = i
    elif cur: words.append(cur); cur = None
if cur: words.append(cur)
W = [{'w': ''.join(ch[a:b + 1]), 't': st[a], 'e': en[b], 'i': a} for a, b in words]
text = '\n\n'.join(l['text'] for l in d['lines']); assert ''.join(ch) == text
LEAD = 0.6                       # a short breath before the voice starts
off = 0; lines = []
for li, l in enumerate(d['lines']):
    a, b = off, off + len(l['text']) - 1
    ws = [w for w in W if a <= w['i'] <= b]
    lines.append({'shot': l['shot'], 't': ws[0]['t'] + LEAD, 'e': ws[-1]['e'] + LEAD,
                  'words': [{'w': w['w'], 't': round(w['t'] + LEAD, 3), 'e': round(w['e'] + LEAD, 3)} for w in ws]})
    off = b + 3
voice, _ = librosa.load('audio/voice.mp3', sr=SR)
TOTAL = LEAD + len(voice) / SR + 2.2
N = int(TOTAL * SR)
def T(x): return np.arange(int(x * SR)) / SR
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def add(buf, x, at, g=1.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    j = min(len(buf), i + len(x)); buf[i:j] += g * x[:j - i]
def find(word, nth=0):
    hits = [w for l in lines for w in l['words'] if w['w'].lower().startswith(word)]
    return hits[nth]
def line_of(shot): return next(l for l in lines if l['shot'] == shot)

# ---------- voice: close, slightly dark, small wooden-room reverb
v = np.zeros(N); add(v, voice, LEAD)
v = lp(v, 9000) + 0.15 * lp(v, 300)
ir_t = T(0.7); ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 9); ir = lp(ir, 4000); ir /= np.abs(ir).sum() / 6
v = v + 0.10 * fftconvolve(v, ir)[:N]

# ---------- sound design
amb = np.zeros(N); sfx = np.zeros(N)
# wind: band noise with slow gusts
tt = T(TOTAL); gust = 0.55 + 0.45 * np.sin(2 * np.pi * 0.07 * tt + 1) * np.sin(2 * np.pi * 0.023 * tt)
wind = bp(rng.normal(0, 1, N), 250, 1200) * gust * 0.10 + bp(rng.normal(0, 1, N), 1500, 3500) * gust ** 3 * 0.03
# low drone: detuned sines + slow beating, rises at the end
f0 = 43.65
drone = sum(np.sin(2 * np.pi * f * tt + p) for f, p in [(f0, 0), (f0 * 1.007, 1), (f0 * 1.5, 2), (f0 * 2.01, 3)]) * 0.06
drone *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.11 * tt)
amb += wind + drone
def knock(g=1.0):
    x = T(0.25); body = np.sin(2 * np.pi * 120 * x) * np.exp(-x * 28) + 0.6 * np.sin(2 * np.pi * 310 * x) * np.exp(-x * 45)
    click = hp(rng.normal(0, 1, len(x)), 1800) * np.exp(-x * 120) * 0.5
    glass = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * 30) for f in (2100, 3300, 4700)) * 0.08
    return (body + click + glass) * g
def creak(dur=1.3):
    x = T(dur); f = 180 + 60 * np.sin(2 * np.pi * 0.7 * x) + 25 * rng.normal(0, 1, len(x)).cumsum() / np.sqrt(len(x)) * 30
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.97).astype(float)
    y = bp(pulses + 0.2 * rng.normal(0, 1, len(x)), 300, 2500) * np.sin(np.pi * x / dur) ** 0.5
    return y * 0.8
def boom(dur=2.5):
    x = T(dur); f = 55 * np.exp(-x * 0.8) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 2.2) + lp(rng.normal(0, 1, len(x)), 200) * np.exp(-x * 6) * 0.5
def riser(dur):
    x = T(dur); y = bp(rng.normal(0, 1, len(x)), 400, 6000) * (x / dur) ** 2.5
    return y * 0.35 + np.sin(2 * np.pi * (200 + 600 * (x / dur) ** 2) * x) * (x / dur) ** 3 * 0.05
def crackle(dur):
    y = np.zeros(int(dur * SR)); n = int(dur * 14)
    for _ in range(n):
        i = rng.integers(0, len(y) - 2000); y[i:i + 600] += hp(rng.normal(0, 1, 600), 2500) * np.exp(-np.arange(600) / 80) * rng.uniform(0.2, 1)
    return y + lp(rng.normal(0, 1, len(y)), 500) * 0.06
def heartbeat(dur, bpm=70):
    y = np.zeros(int(dur * SR)); x = T(0.18); thump = np.sin(2 * np.pi * 52 * x) * np.exp(-x * 25)
    k = 0.0
    while k < dur - 0.4:
        add(y, thump, k, 1.0); add(y, thump, k + 0.22, 0.6); k += 60 / bpm
    return y
def sting():
    x = T(3.0); fs = [233, 247, 311, 466, 494]
    y = sum(np.sin(2 * np.pi * f * x + rng.uniform(0, 6)) for f in fs) * np.exp(-x * 1.1)
    return hp(y, 150) * 0.12 + bp(rng.normal(0, 1, len(x)), 2000, 8000) * np.exp(-x * 2) * 0.2

# hook: three knocks right on «постучат», low boom when the title hits
k0 = find('постучат')['t']
for j in range(3): add(sfx, knock(0.9), k0 + 0.05 + j * 0.32)
add(sfx, boom(), 0.0, 0.5)
# rule 1 again (quieter knocks under the clock shot)
k1 = find('постучат', 1)['t']
for j in range(3): add(sfx, knock(0.35), k1 + 0.1 + j * 0.3)
# stove crackle while the fire burns (rule 3 shot)
ls = line_of('stove'); add(amb, crackle(ls['e'] - ls['t'] + 1.5), ls['t'] - 0.3, 0.5)
# real knocks on «Тук. Тук. Тук.»
for j in range(3):
    w = find('тук', j); add(sfx, knock(1.2), w['t'] - 0.06)
# the voice behind the door: a low riser
ld = line_of('door_light'); add(sfx, riser(ld['e'] - ld['t']), ld['t'], 0.6)
# stove goes out: everything drops to silence for a beat
lo = line_of('stove_out'); so = find('погасла')['t']
cut = np.ones(N); i0, i1 = int((so + 0.3) * SR), int((so + 1.6) * SR)
cut[i0:i1] = np.linspace(1, 0.08, i1 - i0); cut[i1:] = 0.08
lm = line_of('note_moon'); i2 = int(lm['t'] * SR); cut[i2:] = np.linspace(0.08, 0.9, len(cut) - i2).clip(0.08, 0.9)
amb *= cut
add(sfx, boom(3.0), so + 0.1, 0.45)
# heartbeat under the reveal
add(sfx, heartbeat(lm['e'] - lm['t'] + 3, 78), lm['t'], 0.55)
# creak on «скрипнула», sting
cr = find('скрипнула')['t']; add(sfx, creak(1.4), cr - 0.2, 0.9); add(sfx, sting(), cr + 0.9, 0.9)
# music-free final second: hard cut
END = line_of('behind')['e'] + 1.6
fade = np.ones(N); e0 = int(END * SR); fade[e0:] = 0

mix = (v * 1.0 + amb * 0.9 + sfx * 0.75) * fade
mix = np.tanh(mix * 1.1) / 1.1; mix /= np.max(np.abs(mix)) * 1.05
sf.write('audio/mix.wav', np.stack([mix, mix], 1), SR)
json.dump({'total': round(min(TOTAL, END + 0.4), 2), 'lead': LEAD, 'lines': lines, 'events': {'knock_hook': k0, 'knocks': [find('тук', j)['t'] for j in range(3)], 'stove_out': so, 'creak': cr, 'end': END}},
          open('audio/timing.json', 'w'), ensure_ascii=False, indent=1)
print('mix', round(len(mix) / SR, 2), 's; end', round(END, 2))
