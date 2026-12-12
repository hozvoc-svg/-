#!/bin/bash
cd "$(dirname "$0")"
for s in banya_hook banya_ext banya_note banya_bucket banya_shelf banya_note_torn banya_stones banya_figure banya_hand banya_door banya_hook2; do
  [ -f stills/$s.png ] && continue
  echo "$(date +%T) render $s"; /opt/bpyenv/bin/python scenes.py -- $s > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
echo "RENDER DONE"
python3 make_cover.py && python3 assemble.py && echo "EP04 DONE"
