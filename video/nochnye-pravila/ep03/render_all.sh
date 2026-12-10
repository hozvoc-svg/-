#!/bin/bash
cd "$(dirname "$0")"
for s in phone phone_close phone_dark; do
  [ -f stills/$s.png ] && continue
  echo "$(date +%T) render $s"; /opt/bpyenv/bin/python scenes.py -- $s > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
echo "RENDER DONE"
python3 make_cover.py && python3 assemble.py && echo "EP03 DONE"
