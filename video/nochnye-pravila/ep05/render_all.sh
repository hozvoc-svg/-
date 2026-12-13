#!/bin/bash
cd "$(dirname "$0")"
for s in scrap scrap_close banya_ext_eyes; do
  [ -f stills/$s.png ] && continue
  echo "$(date +%T) render $s"; /opt/bpyenv/bin/python scenes.py -- $s > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
echo "RENDER DONE"
python3 make_cover.py && python3 assemble.py && echo "EP05 DONE"
