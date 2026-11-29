#!/bin/bash
# Resumable full render of the time-lapse frames (skips frames that exist).
cd "$(dirname "$0")"; mkdir -p logs
EGL_PLATFORM=surfaceless /opt/bpyenv/bin/python house.py render a=0 b=${TOTAL:-7200} > logs/render.log 2>&1
echo "frames: $(ls frames | wc -l)"
