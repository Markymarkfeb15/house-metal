#!/bin/bash
# Makes the campaign map's caravan pictures from the shapes in caravans.c: 24 headings, standing at 30 pixels a metre and six steps of a walk at 18.
# Needs gcc, python3 with Pillow and numpy; no browser. About five minutes on four cores.   bash tools/campaign-art/bake-caravans.sh
set -e; here="$(cd "$(dirname "$0")" && pwd)"; work="$(mktemp -d)"; gcc -O3 -march=native -ffast-math -o "$work/caravan" "$here/caravans.c" -lm
one(){ "$work/caravan" "$1" 24 "$2" "$3" 4 "$work/out-$1-$2-$4.raw" -1 "$4" 4 2> "$work/out-$1-$2.txt"; }
for p in 0 1 2 3; do (one wagon 0 30 $p; one cart 0 30 $p; one wagon 6 18 $p; one cart 6 18 $p)& done; wait
python3 "$here/pack-caravans.py" "$work" "$here/../../assets/campaign3d"
