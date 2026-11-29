"""Different instruments for each Bounce Lab video, so no two videos share the same sound."""
import math, wave
import numpy as np

SR = 44100
_R = np.random.default_rng(1)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _t(d):
    return np.arange(int(d * SR)) / SR


def lowpass(x, k=5):
    return np.convolve(x, np.ones(k) / k, "same").astype(np.float32)


def noise(d, seed=None):
    r = np.random.default_rng(seed) if seed is not None else _R
    return r.standard_normal(int(d * SR)).astype(np.float32)


def marimba(f, d=0.6):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30) \
        + 0.08 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 60)
    return (s * np.minimum(1, t / 0.002)).astype(np.float32)


def musicbox(f, d=1.4):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.8) + 0.4 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 7) \
        + 0.15 * np.sin(2 * np.pi * f * 5.98 * t) * np.exp(-t * 12)
    return (s * np.minimum(1, t / 0.001)).astype(np.float32)


def square(f, d=0.14, duty=0.25):
    t = _t(d)
    ph = (f * t) % 1
    s = np.where(ph < duty, 1.0, -1.0) * np.exp(-t * 6) * np.minimum(1, (d - t) / 0.01)
    return (s * 0.5).astype(np.float32)


def xylo(f, d=0.5):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 14) + 0.5 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 35)
    return (s * np.minimum(1, t / 0.001)).astype(np.float32)


def bell(f, d=2.5):
    t = _t(d)
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dd) for k, a, dd in
            ((1, 1, 1.4), (2.76, 0.4, 2.5), (5.4, 0.2, 4), (8.9, 0.08, 7)))
    return (s * np.minimum(1, t / 0.002)).astype(np.float32)


def clack(v=1.0):
    t = _t(0.06)
    s = np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 120) + np.diff(noise(0.06), prepend=0) * np.exp(-t * 90) * 0.3
    return (s * min(1.0, v)).astype(np.float32)


def thud(f=70, d=0.35):
    t = _t(d)
    return (np.sin(2 * np.pi * (f * t + 30 * (1 - np.exp(-t * 20)) / 20)) * np.exp(-t * 12)).astype(np.float32)


def pad(freqs, d, att=1.5):
    t = _t(d)
    env = np.minimum(1, t / att) * np.minimum(1, (d - t) / att)
    s = sum(np.sin(2 * np.pi * f * (1 + det) * t + k) for k, f in enumerate(freqs) for det in (-0.003, 0.003))
    return (s * env / (2 * len(freqs))).astype(np.float32)


def zap(d=0.5):
    t = _t(d)
    f = 1200 * np.exp(-t * 6) + 80
    return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 5) * 0.4).astype(np.float32)


class Track:
    def __init__(self, dur):
        self.x = np.zeros(int((dur + 3) * SR), np.float32)

    def put(self, sig, t, g=1.0):
        i = int(t * SR)
        if 0 <= i < len(self.x):
            n = min(len(sig), len(self.x) - i)
            self.x[i:i + n] += sig[:n] * g

    def save(self, path, drive=1.2):
        x = np.tanh(self.x * drive)
        x /= max(1e-6, np.abs(x).max()) / 0.9
        # small stereo spread with a short delay on the right
        k = int(0.012 * SR)
        r = np.concatenate([np.zeros(k, np.float32), x[:-k]]) * 0.6 + x * 0.4
        st = np.stack([x, r], 1)
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((st * 32767).astype(np.int16).tobytes())
