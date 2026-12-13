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

def hiss(dur=1.6):
    x = T(dur); env = np.minimum(1, x / 0.05) * np.exp(-x * 1.8)
    return bp(rng.normal(0, 1, len(x)), 2500, 9000) * env * 0.6 + bp(rng.normal(0, 1, len(x)), 600, 2000) * env * 0.2
def drips(dur, rate=0.8):
    y = np.zeros(int(dur * SR)); k = rng.uniform(0, 1)
    while k < dur - 0.2:
        x = T(0.12); f = rng.uniform(900, 1500); add(y, np.sin(2 * np.pi * (f + 2500 * x) * x) * np.exp(-x * 45) * 0.5, k); k += rng.uniform(0.6, 1.8) / rate
    return y
# outside: wind only on the exterior shot; inside: stove crackle + water drips under everything
add(sfx, boom(), 0.0, 0.45)
add(amb, crackle(TOTAL), 0, 0.22); add(amb, drips(TOTAL), 0, 0.35)
le_ = line_of('banya_ext_eyes'); i0 = int((le_['t'] - 0.2) * SR)
wind_only = np.zeros(N); wind_only[i0:] = 1.0
amb = amb - wind * (1 - wind_only) * 0.8          # wind only outside, at the end
lh = line_of('banya_hand'); add(sfx, heartbeat(lh['e'] - lh['t'] + 3, 80), lh['t'], 0.5)
add(sfx, sting(), find('внучком')['t'] + 0.3, 0.8)
for j in range(2):
    w = find('шаг', j); add(sfx, creak(0.7), w['t'], 0.9); add(sfx, knock(0.5), w['t'] + 0.05)
add(sfx, hiss(2.2), find('зашипели')['t'], 0.9); add(sfx, hiss(1.5), find('плеснул')['t'] + 0.2, 0.6)
lf = line_of('banya_figure'); add(sfx, riser(lf['e'] - lf['t']), lf['t'], 0.4)
add(sfx, sting(), find('уха')['t'] + 0.15, 1.0); add(sfx, boom(2.0), find('уха')['t'] + 0.1, 0.5)
add(sfx, boom(3.0), find('было')['t'] + 0.2, 0.6)
END = line_of('banya_ext_eyes')['e'] + 1.4
fade = np.ones(N); e0 = int(END * SR); fade[e0:] = 0
mix = (v * 1.0 + amb * 0.9 + sfx * 0.75) * fade
mix = np.tanh(mix * 1.1) / 1.1; mix /= np.max(np.abs(mix)) * 1.05
sf.write('audio/mix.wav', np.stack([mix, mix], 1), SR)
json.dump({'total': round(min(TOTAL, END + 0.4), 2), 'lead': LEAD, 'lines': lines, 'events': {'knocks': [find('уха')['t'] + 0.1, find('было')['t'] + 0.2], 'end': END}},
          open('audio/timing.json', 'w'), ensure_ascii=False, indent=1)
print('mix', round(len(mix) / SR, 2), 's; end', round(END, 2))
