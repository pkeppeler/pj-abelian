#!/bin/bash
# L24: after the container restart, rerun the unfinished 1500 certificates one at a time (memory).
cd "$(dirname "$0")"
run() { n=$1; shift; (time python3 "$@" > $n.log 2>&1) 2>> $n.log; }
run thick_1500 thick.py 1500
run thickweb_1500 thickweb.py 1500
run pairs_d2_1500 pairs.py 1500 2
