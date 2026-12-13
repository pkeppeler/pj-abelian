#!/bin/bash
# L24: H(c) input certificates to c <= 1500 (run alongside runall2.sh).
cd "$(dirname "$0")"
run() { n=$1; shift; (time python3 "$@" > $n.log 2>&1) 2>> $n.log; }
run seamend_1500 seamend.py 1500 3
run sginherit_1500 sginherit.py 1500
run pairs_d2_1500 pairs.py 1500 2
