#!/bin/bash
# when all stills are rendered: cover, final edit; when wide renders are done: banner
cd "$(dirname "$0")"
until grep -q "RENDER DONE" ep01/render.log; do sleep 30; done
(cd ep01 && python3 make_cover.py && python3 assemble.py) && echo "EP01 DONE"
until grep -q "WIDE DONE" ep01/render_wide.log; do sleep 30; done
python3 branding/make_banner.py && echo "BANNER DONE"
