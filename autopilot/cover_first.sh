#!/usr/bin/env bash
# Put the cover image in as the very first frame (0.5 s) so Instagram uses it as the Reel cover
# (vidIQ publishing has no cover field; Instagram takes the first frame by default).
# Usage: autopilot/cover_first.sh final.mp4 cover.png out.mp4
set -euo pipefail
in="$1"; cover="$2"; out="$3"; hold="${4:-0.5}"  # new dossier format: pass 0.1
ffmpeg -y -loglevel error -i "$in" -loop 1 -framerate 30 -t "$hold" -i "$cover" \
  -f lavfi -t "$hold" -i anullsrc=r=44100:cl=stereo \
  -filter_complex "[1:v]scale=1080:1920,setsar=1,format=yuv420p,fps=30[c];[0:v]fps=30,format=yuv420p[v];[0:a]aresample=44100,aformat=channel_layouts=stereo[a];[2:a]aformat=channel_layouts=stereo[s];[c][s][v][a]concat=n=2:v=1:a=1[ov][oa]" \
  -map "[ov]" -map "[oa]" -c:v libx264 -preset slow -b:v 5M -maxrate 7M -bufsize 10M -c:a aac -b:a 192k -movflags +faststart "$out"
