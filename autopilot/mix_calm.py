"""Calm music bed for long «story for sleep» videos: slow soft pads, no drums, no SFX.
Usage (inside a video folder): python3 ../../autopilot/mix_calm.py video.mp4 voice.mp3 out.mp4 [key=minor]"""
import sys, wave, subprocess
import numpy as np
vid, voice, out = sys.argv[1:4]; key = sys.argv[4] if len(sys.argv) > 4 else 'minor'
sr = 44100
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vid]))
n = int(sr * (dur + 1)); bed = np.zeros(n)
CH = {'minor': [[110, 164.8, 220, 261.6], [87.3, 130.8, 174.6, 220], [130.8, 196, 261.6, 329.6], [98, 146.8, 196, 246.9]],
      'major': [[130.8, 196, 261.6, 329.6], [98, 146.8, 196, 246.9], [110, 164.8, 220, 261.6], [87.3, 130.8, 174.6, 220]]}[key]
L = 8.0; rng = np.random.default_rng(1)
for i in range(int(dur / L) + 2):
    s = int(i * L * sr); e = min(n, s + int((L + 4) * sr))
    if s >= n: break
    tt = np.arange(e - s) / sr
    env = np.minimum(1, tt / 3.0) * np.minimum(1, np.maximum(0, (L + 4 - tt) / 4.0))
    for f in CH[i % 4]:
        ph = rng.uniform(0, 6.28)
        bed[s:e] += env * (np.sin(2 * np.pi * f * tt + ph) + 0.25 * np.sin(2 * np.pi * f * 1.003 * tt) + 0.1 * np.sin(2 * np.pi * 2 * f * tt)) * 0.03
k = np.ones(40) / 40; bed = np.convolve(bed, k, 'same')
w = wave.open('bed.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.clip(bed, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', voice, '-i', 'bed.wav',
                '-filter_complex', '[1]adelay=0|0,apad[v];[2]volume=0.5[m];[v][m]amix=2:duration=shortest:normalize=0,acompressor=threshold=0.25:ratio=2.5:attack=20:release=300,loudnorm=I=-16:TP=-1.5[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
print('ok', out)
