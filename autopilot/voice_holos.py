"""Free Ukrainian voiceover with HolosTTS (ONNX, CPU), voice chosen by the owner: Speaker_84.
Writes voice.mp3 and align.json (same format as ElevenLabs alignment, used by engine.py captions and mix.py).

Stress marks: put "+" right AFTER the stressed vowel in script.txt (e.g. "сигаре+та", "життя+").
Mark every word of 2+ syllables you are not 100% sure the model stresses correctly; the "+" is removed from
captions. Numbers must be written as words. Long texts are fine (10-min videos synthesise in ~2 min).

Usage (inside a reel folder): python3 ../../autopilot/voice_holos.py script.txt [speed=1.05] [gap=0.2]
Install once per container:  pip install -q holos-tts-onnx git+https://github.com/patriotyk/ipa-uk.git
"""
import sys, re, json, wave, subprocess, unicodedata, os
import numpy as np
from holos_onnx import HolosTTS
from ipa_uk import ipa

VOICE = os.environ.get('HOLOS_VOICE', 'Speaker_84')
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.05
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stress_fix.py'), sys.argv[1]], check=True)
# pauses: GAP between sentences, PARA_GAP (env) at each line break, TAIL (env) of silence at the very end
PARA = float(os.environ.get('PARA_GAP', GAP)); TAIL = float(os.environ.get('TAIL', 0))
sents, para_end = [], []
for line in open(sys.argv[1]).read().split('\n'):
    ss = [s.strip() for s in re.split(r'(?<=[.!?…])\s+', line.strip()) if s.strip()]
    sents += ss; para_end += [False] * (len(ss) - 1) + [True] * (len(ss) > 0)

m = HolosTTS('patriotyk/HolosTTS/onnx', providers=['CPUExecutionProvider'])
sr = m.sample_rate
audio, chars, starts, ends = [], [], [], []
t = 0.0
for i, s in enumerate(sents):
    synth = unicodedata.normalize('NFKC', s.replace('+', '́'))
    synth = re.sub(r'[᠆‐‑‒–—―⁻₋−⸺⸻]', '-', synth).replace('"', '').replace('«', '').replace('»', '')
    if synth[-1] not in '.?!:…':
        synth += '.'
    x = m.generate_with_details(ipa(synth), voice=VOICE, speed=speed).audio.astype(np.float32)
    nz = np.nonzero(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.05 * sr)]
    dur = len(x) / sr
    shown = s.replace('+', '')                         # captions without stress marks
    words = shown.split(' '); total = sum(len(w) + 1 for w in words)
    pos = t
    for j, w in enumerate(words):
        wdur = dur * (len(w) + 1) / total
        seg = w + (' ' if j < len(words) - 1 else '')
        for k, ch in enumerate(seg):
            cs = pos + wdur * k / len(seg); chars.append(ch); starts.append(cs); ends.append(cs + wdur / len(seg))
        pos += wdur
    gap = (PARA if para_end[i] else GAP) if i < len(sents) - 1 else TAIL
    audio += [x, np.zeros(int(gap * sr), np.float32)]
    if gap > 0:
        chars.append(' '); starts.append(t + dur); ends.append(t + dur + gap)
    t += dur + gap
y = np.concatenate(audio); y = y / max(1e-6, np.abs(y).max()) * 0.9
w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'voice.wav', '-af',
                'highpass=f=70,acompressor=threshold=-18dB:ratio=2.5,loudnorm=I=-16', '-ar', '44100', '-b:a', '160k', 'voice.mp3'], check=True)
os.remove('voice.wav')
json.dump(dict(characters=chars, character_start_times_seconds=starts, character_end_times_seconds=ends),
          open('align.json', 'w'), ensure_ascii=False)
print(f'voice.mp3 {t:.1f}s, {len(sents)} sentences, voice {VOICE}')
