#!/bin/bash
cd "$(dirname "$0")"
(cd ep01 && python3 assemble.py) && (cd ep02 && python3 assemble.py) && echo "REASSEMBLE DONE"
