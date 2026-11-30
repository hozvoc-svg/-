#!/bin/bash
# final stills (resumable): skips shots that already exist
cd "$(dirname "$0")"
for s in window_hook house_ext note window_clock door stove note_cross window_figure door_light stove_out note_moon behind; do
  [ -f stills/$s.png ] && continue
  echo "$(date +%T) render $s"
  /opt/bpyenv/bin/python scenes.py -- $s > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
echo "RENDER DONE"
