"""Free Ukrainian voiceover with Piper (runs locally), plus word timings in the same align.json format
that engine.py and mix.py use (ElevenLabs-style character timings).
Each sentence is synthesised separately, so sentence timing is exact; words inside a sentence are spread by length.
Usage (inside a reel folder): python3 ../autopilot/voice_ua.py script.txt [speed=0.92]
Numbers must be written as words in script.txt (Piper does not read digits)."""
import sys, os, re, json, wave, subprocess, urllib.request
import numpy as np
MODEL_DIR = os.path.expanduser('~/.cache/piper')
MODEL = os.path.join(MODEL_DIR, 'uk_UA-ukrainian_tts-medium.onnx')
URL = 'https://huggingface.co/rhasspy/piper-voices/resolve/main/uk/uk_UA/ukrainian_tts/medium/'
os.makedirs(MODEL_DIR, exist_ok=True)
for f in (MODEL, MODEL + '.json'):
    if not os.path.exists(f): urllib.request.urlretrieve(URL + os.path.basename(f), f)
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 0.92
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.22  # pause between sentences, s
text = open(sys.argv[1]).read().replace('\n', ' ').strip()
sents = [s.strip() for s in re.split(r'(?<=[.!?…])\s+', text) if s.strip()]
sr = None; audio = []; chars = []; starts = []; ends = []; t = 0.0
for i, s in enumerate(sents):
    tmp = f'/tmp/_piper_{i}.wav'
    subprocess.run([sys.executable, '-m', 'piper', '-m', MODEL, '--length-scale', str(speed), '-f', tmp],
                   input=s.lower().encode(), check=True, capture_output=True)
    w = wave.open(tmp); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16); w.close()
    nz = np.nonzero(np.abs(x) > 300)[0]  # trim silence at the edges
    x = x[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.05 * sr)] if len(nz) else x
    dur = len(x) / sr
    words = s.split(' '); total = sum(len(wd) + 1 for wd in words)
    pos = t
    for j, wd in enumerate(words):
        wdur = dur * (len(wd) + 1) / total
        for k, ch in enumerate(wd + (' ' if j < len(words) - 1 else '')):
            chars.append(ch); cs = pos + wdur * k / (len(wd) + 1); starts.append(cs); ends.append(cs + wdur / (len(wd) + 1))
        pos += wdur
    gap = GAP if i < len(sents) - 1 else 0.0
    audio.append(x); audio.append(np.zeros(int(gap * sr), np.int16))
    if i < len(sents) - 1: chars.append(' '); starts.append(t + dur); ends.append(t + dur + gap)
    t += dur + gap
y = np.concatenate(audio)
w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'voice.wav', '-af', 'highpass=f=70,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-16',
                '-b:a', '160k', 'voice.mp3'], check=True)
os.remove('voice.wav')
json.dump(dict(characters=chars, character_start_times_seconds=starts, character_end_times_seconds=ends), open('align.json', 'w'), ensure_ascii=False)
print(f'voice.mp3 {t:.1f}s, {len(sents)} sentences')
for s in sents: print(' -', s[:60])
