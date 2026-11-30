#!/bin/bash
# render every shot as a half-res preview and make a contact sheet
cd "$(dirname "$0")"
for s in window_hook house_ext note window_clock door stove note_cross window_figure door_light stove_out note_moon behind; do
  /opt/bpyenv/bin/python scenes.py -- $s preview > /dev/null 2>&1 < /dev/null || echo "FAIL $s"
done
ffmpeg -v error -y $(for s in window_hook house_ext note window_clock door stove note_cross window_figure door_light stove_out note_moon behind; do echo -i preview/$s.png; done) -filter_complex "$(for i in $(seq 0 11); do echo -n "[$i]scale=310:552[s$i];"; done)[s0][s1][s2][s3][s4][s5]hstack=6[a];[s6][s7][s8][s9][s10][s11]hstack=6[b];[a][b]vstack" contact.jpg
echo PREV DONE
