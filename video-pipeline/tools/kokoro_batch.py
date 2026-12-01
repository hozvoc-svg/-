"""Synthesize many sentences with Kokoro in one process (run with the Python that has kokoro installed).
    python kokoro_batch.py jobs.json      jobs: {"voice": "am_adam", "speed": 1.0, "sr": 22050, "items": [[path, text], ...]}"""
import json, sys, wave
import numpy as np
from kokoro import KPipeline

job = json.load(open(sys.argv[1]))
p = KPipeline(lang_code="a")
for path, text in job["items"]:
    a = np.concatenate([x for _, _, x in p(text, voice=job["voice"], speed=job.get("speed", 1.0))])
    n = int(len(a) * job["sr"] / 24000)
    a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(job["sr"])
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
    print(path, flush=True)
