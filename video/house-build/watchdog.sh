#!/bin/bash
# Keeps rendering until every frame chunk exists (restarts workers if they die), packs frames into
# chunks in parallel (saves disk), then assembles final.mp4.
cd "$(dirname "$0")"
( while ! python3 assemble.py check >/dev/null 2>&1; do python3 pack.py >> logs/pack.log 2>&1; sleep 60; done ) &
while true; do
  echo "$(date -u +%H:%M) frames $(ls frames | wc -l) chunks $(ls chunks | grep -c '^[0-9]*\.mp4$') workers $(pgrep -fc 'house.py render') disk $(df -h / | awk 'NR==2{print $4}')"
  if python3 assemble.py check >/dev/null 2>&1; then break; fi
  if [ "$(pgrep -fc 'house.py render')" = "0" ] && [ -n "$(python3 -c "
import os
ch={int(c[:3]) for c in os.listdir('chunks') if c[:3].isdigit() and c.endswith('.mp4') and 'tmp' not in c}
have={int(f[:6]) for f in os.listdir('frames')}
print(1 if any(f not in have and (f-1)//1000 not in ch for f in range(1,36002)) else '')")" ]; then
    echo restart; ./render_rest.sh > logs/rest.log 2>&1 & sleep 30; fi
  sleep 180
done
wait
[ -s final.mp4 ] || python3 assemble.py > logs/assemble.log 2>&1
echo "ASSEMBLED $(ls -la final.mp4)"
