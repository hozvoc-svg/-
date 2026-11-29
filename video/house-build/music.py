"""Generative lo-fi / chill background music, copyright-free (synthesized here).
Makes N different tracks (key, tempo, progression, groove, instruments vary) and joins them with crossfades
into audio/music.wav of the requested length.
Usage: python3 music.py [seconds=7260] [seed=1]
"""
import sys, subprocess, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 44100
args = dict(a.split('=') for a in sys.argv[1:])
LENGTH = float(args.get('seconds', 7260)); SEED = int(args.get('seed', 1))
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{HERE}/audio/tracks', exist_ok=True)

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def add(buf, x, at, g=1.0):
    i = int(at * SR); j = min(buf.shape[-1], i + x.shape[-1])
    if j > i: buf[..., i:j] += g * x[..., : j - i]

QUAL = {'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10], '7': [0, 4, 7, 10], 'm9': [0, 3, 7, 10, 14],
        'maj9': [0, 4, 7, 11, 14], 'add9': [0, 4, 7, 14], 'sus2': [0, 2, 7, 12]}
PROGS = [
    [(2, 'm9'), (7, '7'), (0, 'maj9'), (9, 'm7')],
    [(0, 'maj7'), (9, 'm7'), (5, 'maj7'), (7, '7')],
    [(9, 'm9'), (5, 'maj7'), (0, 'add9'), (7, 'sus2')],
    [(5, 'maj9'), (4, 'm7'), (2, 'm9'), (0, 'maj7')],
    [(0, 'maj9'), (4, 'm7'), (9, 'm9'), (5, 'maj7')],
    [(9, 'm7'), (2, 'm9'), (7, '7'), (0, 'maj7')],
    [(5, 'maj7'), (7, 'sus2'), (9, 'm9'), (9, 'm7')],
]
PENTA = [0, 2, 4, 7, 9]

class Track:
    def __init__(self, idx, rng):
        self.rng = rng; self.key = int(rng.integers(0, 12)); self.bpm = float(rng.uniform(68, 86))
        self.prog = PROGS[int(rng.integers(0, len(PROGS)))]
        self.bars_per_chord = int(rng.choice([1, 2], p=[0.7, 0.3]))
        self.swing = float(rng.uniform(0.54, 0.62)); self.idx = idx
        self.epiano_bright = float(rng.uniform(0.15, 0.45)); self.pad_amt = float(rng.uniform(0.2, 0.6))
        self.cut = float(rng.uniform(3500, 6500)); self.hat_pattern = int(rng.integers(0, 3))

    # ---- instruments ----
    def epiano(self, f, d, v):
        n = int(d * SR); t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * t) + self.epiano_bright * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3)
             + 0.08 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6))
        env = np.minimum(1, t / 0.006) * np.exp(-t * 1.1) * (1 - np.clip((t - d + 0.08) / 0.08, 0, 1))
        trem = 1 + 0.12 * np.sin(2 * np.pi * 4.5 * t)
        return s * env * trem * v
    def pad(self, fs, d):
        n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
        for f in fs:
            for dt in (0.997, 1.003): s += 2 * ((f * dt * t) % 1) - 1
        s = lp(s / (2 * len(fs)), 900)
        a = min(1.2, d / 3); env = np.minimum(1, t / a) * np.minimum(1, (d - t) / a)
        return s * env
    def bass(self, f, d):
        n = int(d * SR); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
        return s * np.minimum(1, t / 0.01) * np.exp(-t * 1.6) * np.minimum(1, (d - t) / 0.05)
    def kick(self):
        t = np.arange(int(0.35 * SR)) / SR; f = 50 + 70 * np.exp(-t * 35)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    def snare(self):
        n = int(0.25 * SR); t = np.arange(n) / SR; nz = self.rng.uniform(-1, 1, n)
        return (bp(nz, 1200, 6000) * 0.8 + 0.4 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 18)
    def hat(self, open_=False):
        n = int((0.18 if open_ else 0.05) * SR); t = np.arange(n) / SR
        return hp(self.rng.uniform(-1, 1, n), 7000) * np.exp(-t * (14 if open_ else 70))
    def bell(self, f, d=1.6):
        t = np.arange(int(d * SR)) / SR
        return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in ((1, 1, 2.2), (2.0, .3, 4), (3.01, .12, 7))) * np.minimum(1, t / 0.004)

    def render(self, seconds):
        rng = self.rng; beat = 60 / self.bpm; bar = 4 * beat
        nbars = int(seconds / bar); L = nbars * bar
        mix = np.zeros((2, int((L + 3) * SR)))
        def put(x, at, g, pan=0.0):
            add(mix, np.vstack([x * (1 - pan) , x * (1 + pan)]) * 0.5, at, g)
        intro, brk0, brk1, outro = 8, nbars // 2 - 4, nbars // 2 + 4, nbars - 8
        for b in range(nbars):
            t0 = b * bar
            root, q = self.prog[(b // self.bars_per_chord) % len(self.prog)]
            r = 48 + (self.key + root) % 12
            notes = [r + 12 + i for i in QUAL[q]]
            drums = intro <= b < outro and not (brk0 <= b < brk1)
            # chords: comp on 1 and the "and" of 2 or 3
            hits = [0.0, rng.choice([1.5, 2.5])] if rng.random() < 0.75 else [0.0]
            for h in hits:
                d = (bar - h * beat) if h == hits[-1] else (hits[1] - h) * beat
                for k, n in enumerate(notes):
                    put(self.epiano(mtof(n), d + 0.3, rng.uniform(0.18, 0.26)), t0 + h * beat + k * 0.012, 1.0, rng.uniform(-0.3, 0.3))
            if b % self.bars_per_chord == 0:
                put(self.pad([mtof(n) for n in notes[:3]], bar * self.bars_per_chord + 0.5), t0, self.pad_amt * 0.5)
            if b >= 4:
                put(self.bass(mtof(r - 12), beat * 1.8), t0, 0.55)
                put(self.bass(mtof(r - 12 + rng.choice([0, 7, 12])), beat * 1.6), t0 + 2 * beat, 0.45)
            if drums:
                for k in range(8):
                    st = t0 + (k // 2) * beat + (k % 2) * beat * self.swing
                    if k in (0,) or (k == 5 and rng.random() < 0.6) or (k == 4 and rng.random() < 0.15):
                        put(self.kick(), st, 0.9)
                    if k in (2, 6): put(self.snare(), st + 0.01, 0.42, 0.1)
                    hp_ = self.hat_pattern
                    if hp_ == 0 or (hp_ == 1 and k % 2 == 0) or (hp_ == 2 and k != 7):
                        put(self.hat(k == 7 and rng.random() < 0.3), st, rng.uniform(0.10, 0.18), 0.4)
            # sparse melody
            if intro // 2 <= b < outro and rng.random() < 0.55:
                for k in range(int(rng.integers(1, 4))):
                    n = 72 + self.key % 12 + PENTA[int(rng.integers(0, 5))] + 12 * int(rng.random() < 0.2)
                    put(self.bell(mtof(n)), t0 + rng.choice([0, 1, 1.5, 2, 2.5, 3]) * beat, 0.07, rng.uniform(-0.5, 0.5))
        # lo-fi master: vinyl crackle + hiss, lowpass, soft saturation, fades
        n = mix.shape[1]
        crackle = np.zeros(n); idx = rng.integers(0, n, int(L * 6)); crackle[idx] = rng.uniform(-1, 1, len(idx))
        crackle = lp(crackle, 3000) * 0.6 + lp(rng.uniform(-1, 1, n), 5000) * 0.004
        mix += crackle * 0.5
        mix = np.vstack([lp(mix[0], self.cut), lp(mix[1], self.cut)])
        mix = np.tanh(mix * 1.4) / 1.4
        mix = mix[:, : int(L * SR)]
        f = int(4 * SR); ramp = np.linspace(0, 1, f)
        mix[:, :f] *= ramp; mix[:, -f:] *= ramp[::-1]
        return mix / (np.max(np.abs(mix)) + 1e-9) * 0.8

rng = np.random.default_rng(SEED)
files = []; total = 0.0; i = 0
while total < LENGTH + 5:
    tr = Track(i, rng); dur = float(rng.uniform(200, 280))
    x = tr.render(dur); p = f'{HERE}/audio/tracks/{i:02d}.wav'
    wavfile.write(p, SR, x.T.astype(np.float32)); files.append(p)
    total += x.shape[1] / SR - 3.0; i += 1
    print(f'track {i:02d}: key {tr.key} bpm {tr.bpm:.0f} {x.shape[1] / SR:.0f}s', flush=True)
# join with 3 s crossfades
inputs = sum([['-i', p] for p in files], [])
chain = ''; last = '[0:a]'
for k in range(1, len(files)):
    out = f'[a{k}]'; chain += f'{last}[{k}:a]acrossfade=d=3:c1=tri:c2=tri{out};'; last = out
fc = ['-filter_complex', chain.rstrip(';'), '-map', last] if len(files) > 1 else []
cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + fc + ['-t', str(LENGTH), '-c:a', 'pcm_s16le', f'{HERE}/audio/music.wav']
subprocess.run(cmd, check=True)
print('music.wav', LENGTH, 's,', len(files), 'tracks')
