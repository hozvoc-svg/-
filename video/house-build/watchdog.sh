#!/bin/bash
# Keeps rendering until every frame exists (restarts workers if they die), then assembles final.mp4.
cd "$(dirname "$0")"
while true; do
  n=$(ls frames | wc -l)
  echo "$(date -u +%H:%M) frames $n workers $(pgrep -fc 'house.py render')"
  if python3 assemble.py check >/dev/null 2>&1; then break; fi
  if [ "$(pgrep -fc 'house.py render')" = "0" ]; then echo restart; ./render_rest.sh > logs/rest.log 2>&1 & sleep 30; fi
  sleep 240
done
[ -s final.mp4 ] || python3 assemble.py > logs/assemble.log 2>&1
echo "ASSEMBLED $(ls -la final.mp4)"
