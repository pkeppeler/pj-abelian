#!/bin/bash
# Recompute c(W) (and the centre-column MY data) with lines/L16/hs.c on [W1, W2] and compare with data/c_W.tsv.
# usage: verify_data.sh W1 W2   (W1 from scratch, then the monotone chain; cost grows like W^3.5, ~1 h for 1..1600 on 1 core)
set -e
cd "$(dirname "$0")"
W1=${1:-1}; W2=${2:-400}
T=$(mktemp -d)
gcc -O3 -o $T/hs ../L16/hs.c -lm
HS_SEAM=$T/seam.txt $T/hs scan $W1 $W2 0.75 $T/scan.tsv > /dev/null
python3 build_table.py $T/c.tsv $T/scan.tsv -- $T/seam.txt
python3 - "$T/c.tsv" <<'PY'
import sys
from common import load_table
new = load_table(sys.argv[1]); old = load_table()
bad = [W for W in new if old.get(W) != new[W]]
print('compared %d widths: %s' % (len(new), 'IDENTICAL' if not bad else 'MISMATCH at %s' % bad[:10]))
PY
rm -rf $T
