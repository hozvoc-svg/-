"""Voiceover with word timings (ElevenLabs, key injected by the proxy).
Usage (inside a reel folder): python3 ../autopilot/voice.py script.txt ["phrase to time" ...]"""
import json, sys, os, urllib.request, base64
# Ukrainian channel voice: Daniel (premade, works on the free plan), chosen by the owner.
# The old English channel used VOICE_ID=nPczCjzI2devNBz1zQrb (Brian).
VOICE = os.environ.get('VOICE_ID', 'onwK4e9ZLuTAKqWW03F9')
LANG = os.environ.get('VOICE_LANG', 'uk')
SPEED = float(os.environ.get('VOICE_SPEED', '1.05'))
txt = open(sys.argv[1]).read().replace('\n', ' ').strip()
body = json.dumps({"text": txt, "model_id": "eleven_multilingual_v2", "language_code": LANG,
                   "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "speed": SPEED}}).encode()
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps", data=body,
                             headers={"Content-Type": "application/json", "xi-api-key": "dummy"})
d = json.load(urllib.request.urlopen(req, timeout=120))
open('voice.mp3', 'wb').write(base64.b64decode(d['audio_base64']))
json.dump(d['alignment'], open('align.json', 'w'))
a = d['alignment']; t = ''.join(a['characters']); st = a['character_start_times_seconds']
for p in sys.argv[2:]:
    k = t.find(p); print(p, round(st[k], 2) if k >= 0 else 'NOT FOUND')
print('end', a['character_end_times_seconds'][-1])
