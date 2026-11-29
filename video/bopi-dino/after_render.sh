#!/bin/bash
# waits for the render queue, assembles the ep02 Short as soon as its shots exist, then the long-form video
cd "$(dirname "$0")"
until [ -f ep02-wash/shots/S9.mp4 ]; do sleep 30; done
(cd ep02-wash && python3 assemble.py) && echo "SHORT DONE"
until grep -q "QUEUE DONE" render_queue.log; do sleep 60; done
(cd long && python3 build_long.py) && echo "LONG DONE"
