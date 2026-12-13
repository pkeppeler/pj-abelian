#!/bin/bash
# L24: the long certificate runs, sequentially (memory). Logs next to the scripts.
cd "$(dirname "$0")"
run() { n=$1; shift; (time python3 "$@" > $n.log 2>&1) 2>> $n.log; }
while pgrep -f "ghostrule.py 1500" > /dev/null; do sleep 20; done
run thick_600 thick.py 600
run thickweb_400 thickweb.py 400
run pairs_d3_200 pairs.py 200 3
run k3pair_600 k3pair.py 600 k2 3
