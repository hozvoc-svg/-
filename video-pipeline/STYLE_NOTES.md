# The Quiet Money: style rules (agreed with the channel owner, 11.12.2026)

- Videos that are already made and queued stay as they are (old infographic style).
- Every NEW video (long and Shorts) is made in the motion-graphics style from `mg_scenes.py`
  (bright animated gradient, camera drift, panel wipes, 3D kinetic type, glass cards, line-drawn icons,
  particle bursts). Sample: `episodes/qm_mg_sample.py`.
- No conveyor look: every video must change a little in everything, while keeping the brand (navy/violet + gold, voice Adam):
  - accent palette (e.g. gold+cyan, gold+magenta, gold+lime, gold+orange),
  - transition type (diagonal panels, circle reveal, vertical blinds, zoom-through),
  - background motif (floating shapes, light streaks, particles, line waves),
  - text treatment (plates, outlines, gradient fills) and layouts (split screen, centered, lower thirds),
  - music seed / tempo, thumbnail composition, title formula, description wording.
- One finance video per day through vidIQ (the other 2 daily vidIQ slots belong to the owner's other channel).

## Shorts cover (from 15.12)
- Every Short gets a cover card in the first ~1s (YouTube API can't set Short thumbnails; the feed shows the first frame).
- Add `COVER = [(text, "white"|"acc"|"gold"), ...]` (2–3 short lines, big number first) to the episode file.
- After `EPISODE=<ep> python3 build.py short` run `python3 tools/short_cover.py <ep>` — keeps the clean file as out/<ep>_short.raw.mp4.
- Vary cover text/colours per Short like everything else.
