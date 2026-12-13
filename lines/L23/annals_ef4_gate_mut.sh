#!/bin/sh
# L23 M65: non-vacuity of the cell gate (R21 referee_22 sec. 2.3/2.9 mutant S5): in a scratch copy, make
# annals_fordbase.cells() drop every breakpoint; annals_ef4_sym.py must then FAIL its GATE. Usage: sh annals_ef4_gate_mut.sh
set -u
D=$(mktemp -d); cp ./*.py "$D"/
sed -i 's/if r > 1: bps.add(r)/if False: bps.add(r)/' "$D/annals_fordbase.py"
grep -c "if False: bps.add(r)" "$D/annals_fordbase.py"
(cd "$D" && python3 -B annals_ef4_sym.py | grep "GATE\|RESULT" | cut -c1-160)
rm -rf "$D"
