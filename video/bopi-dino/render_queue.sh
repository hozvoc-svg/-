#!/bin/bash
# Render queue: "<episode dir> <shot> [wide]" per line. Resumable (skips existing frames and finished shots/<tag>.mp4).
cd "$(dirname "$0")"
while read -r dir shot mode; do
  [ -z "$dir" ] && continue
  tag=$shot; [ "$mode" = wide ] && tag=W_$shot
  if [ -f "$dir/shots/$tag.mp4" ]; then echo "skip $dir $tag"; continue; fi
  echo "$(date +%T) render $dir $tag"
  (cd "$dir" && /opt/bpyenv/bin/python bopi_scenes.py -- $shot $mode > /dev/null 2>&1 < /dev/null)
  mkdir -p "$dir/shots"
  ffmpeg -nostdin -v error -y -framerate 12 -i "$dir/frames/$tag/f_%04d.png" -c:v libx264 -crf 14 -pix_fmt yuv420p "$dir/shots/$tag.mp4" && echo "$(date +%T) done $dir $tag"
done < "${1:-queue.txt}"
echo "QUEUE DONE"
