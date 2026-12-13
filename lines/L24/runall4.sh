#!/bin/bash
# L24: rerun thick 1500 alone (after the other 1500 runs), since it was killed for memory.
cd "$(dirname "$0")"
while pgrep -f "runall3.sh|runall2.sh" > /dev/null; do sleep 30; done
(time python3 thick.py 1500 > thick_1500.log 2>&1) 2>> thick_1500.log
