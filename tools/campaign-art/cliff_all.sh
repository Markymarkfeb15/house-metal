#!/bin/bash
# cliff_all.sh python out-dir : every picture of the Gate of the mountain, three stages, summer and winter
cd "$(dirname "$0")"; for s in 1 2 3; do for w in 0 1; do n=cliff-gate-$s$([ $w = 1 ] && echo -snow); $1 cliff_castle.py C /tmp/cc/$n $s $w ${PPU:-16} ${SPP:-110} >/tmp/cc/$n.log 2>&1; $1 cliff_pack.py /tmp/cc/$n $2/$n; done; done
