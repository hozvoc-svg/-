#!/bin/bash
# final stills (resumable): skips shots that already exist
cd "$(dirname "$0")"
until grep -q 'WIDE DONE' ../ep01/render_wide.log; do sleep 30; done
for s in match house_morning note_back house_eyes; do
  [ -f stills/$s.png ] && continue
  echo "$(date +%T) render $s"
  /opt/bpyenv/bin/python scenes.py -- $s > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
echo "RENDER DONE"
python3 make_cover.py && python3 assemble.py && echo "EP02 DONE"
