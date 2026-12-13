#!/bin/bash
# L24: rerun thickweb 1500 alone after runall4 (thick 1500): both were killed for memory when run alongside others.
cd "$(dirname "$0")"
while pgrep -f "runall3.sh|runall2.sh|runall4.sh" > /dev/null; do sleep 30; done
(time python3 thickweb.py 1500 > thickweb_1500.log 2>&1) 2>> thickweb_1500.log
