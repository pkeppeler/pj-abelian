#!/bin/bash
# L24: second batch of certificate runs (after runall.sh), generic circles to c <= 1500.
cd "$(dirname "$0")"
run() { n=$1; shift; (time python3 "$@" > $n.log 2>&1) 2>> $n.log; }
while pgrep -f runall.sh > /dev/null; do sleep 20; done
run thick_1500 thick.py 1500
run thickweb_1500 thickweb.py 1500
