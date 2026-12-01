#!/bin/bash
cd "$(dirname "$0")"
rm -f ep01/out/ep01_dom_za_500.mp4 ep02/out/ep02_dom_za_500_part2.mp4
(cd ep01 && python3 make_cover.py && python3 assemble.py) && (cd ep02 && python3 make_cover.py) && echo "USD DONE"
