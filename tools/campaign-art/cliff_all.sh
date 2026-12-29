#!/bin/bash
# cliff_all.sh python out-dir design name [ppu] ["1" for snow only] : every picture of a mountain castle, six castle levels (LEVELS="1 2 3" for some), summer and winter
# gate C 16, hearthwick B 14.2, marrowkeep A 14.2, pearlstrand D 14.1 1 (it always lies in snow)
cd "$(dirname "$0")"; mkdir -p /tmp/cc; for s in ${LEVELS:-1 2 3 4 5 6}; do for w in ${6:-0 1}; do n=cliff-$4-$s$([ $w = 1 ] && echo -snow); $1 cliff_castle.py $3 /tmp/cc/$n $s $w ${5:-16} ${SPP:-110} >/tmp/cc/$n.log 2>&1; $1 cliff_pack.py /tmp/cc/$n $2/$n; done; done
