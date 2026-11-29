#!/bin/bash
# Renders all missing frames with 4 parallel workers (resumable); waits for them.
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless
python3 - > /tmp/ranges.txt <<'PY'
import os
have=set(int(f[:6]) for f in os.listdir('frames') if f.endswith(('.png', '.jpg')))
ch=set(int(c[:3]) for c in os.listdir('chunks') if c.endswith('.mp4') and c[:3].isdigit() and 'tmp' not in c) if os.path.isdir('chunks') else set()
m=[f for f in range(1,36002) if f not in have and (f-1)//1000 not in ch]
q=max(1,len(m)//4)
for i in range(4):
    c=m[i*q:(i+1)*q] if i<3 else m[i*q:]
    if c: print((c[0]-1)/5,(c[-1]-1)/5+0.2)
PY
while read a b; do /opt/bpyenv/bin/python house.py render a=$a b=$b > logs/w_$a.log 2>&1 & done < /tmp/ranges.txt
wait; ls frames | wc -l
