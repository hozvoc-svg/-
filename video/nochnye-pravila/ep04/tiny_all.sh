#!/bin/bash
cd "$(dirname "$0")"
for s in "$@"; do /opt/bpyenv/bin/python scenes.py -- $s tiny > /dev/null 2>&1 < /dev/null || echo "FAIL $s"; echo "done $s"; done
python3 -c "
from PIL import Image;import sys
n=sys.argv[1:];ims=[Image.open(f'preview/{s}.png') for s in n];w,h=ims[0].size
g=Image.new('RGB',(w*len(ims),h))
for i,im in enumerate(ims): g.paste(im,(i*w,0))
g.save('/tmp/claude-0/-home-user--/3c0ebe3c-91de-5696-85f0-1e4386ba3c0b/scratchpad/ep4_tiny.jpg')" "$@"
echo ALLDONE
