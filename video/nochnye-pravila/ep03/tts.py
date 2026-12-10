"""One TTS call for the whole narration (with timestamps) -> audio/voice.mp3 + audio/align.json."""
import json, os, base64, urllib.request
d=json.load(open('script.json'))
text='\n\n'.join(l['text'] for l in d['lines'])
if not os.path.exists('audio/align.json'):
    body={"text":text,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0.35}}
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{d['voice']}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(body).encode(),headers={"Content-Type":"application/json"},method="POST")
    r=json.load(urllib.request.urlopen(req,timeout=300))
    open('audio/voice.mp3','wb').write(base64.b64decode(r['audio_base64'])); json.dump(r['alignment'],open('audio/align.json','w'))
al=json.load(open('audio/align.json'))
print('chars',len(al['characters']),'end',al['character_end_times_seconds'][-1])
