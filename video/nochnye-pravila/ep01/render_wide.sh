#!/bin/bash
# after the vertical stills: wide versions for the banner / long video
cd "$(dirname "$0")"
until grep -q "RENDER DONE" render.log; do sleep 30; done
for s in house_ext window_figure behind; do
  [ -f stills/W_$s.png ] && continue
  echo "$(date +%T) render W_$s"; /opt/bpyenv/bin/python scenes.py -- $s wide > /dev/null 2>&1 < /dev/null || echo "FAIL W_$s"
done
echo "WIDE DONE"
