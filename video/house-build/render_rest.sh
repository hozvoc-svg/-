#!/bin/bash
# Renders all missing frames with 4 parallel workers (resumable); waits for them.
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless
python3 - > /tmp/ranges.txt <<'PY'
import os
have=set(int(f[:6]) for f in os.listdir('frames') if f.endswith('.png'))
m=[f for f in range(1,36002) if f not in have]
q=max(1,len(m)//4)
for i in range(4):
    c=m[i*q:(i+1)*q] if i<3 else m[i*q:]
    if c: print((c[0]-1)/5,(c[-1]-1)/5+0.2)
PY
while read a b; do /opt/bpyenv/bin/python house.py render a=$a b=$b > logs/w_$a.log 2>&1 & done < /tmp/ranges.txt
wait; ls frames | wc -l
