#!/bin/bash
# R22: (S-trace) cert check of L27 SINST sec. 4 on a clean archive. Usage: r23_strace_check.sh [commit] [K]
set -u; C=${1:-18c11ca}; K=${2:-600}; export PYTHONDONTWRITEBYTECODE=1; ulimit -v 4000000
W=$(mktemp -d); git -C "$(git rev-parse --show-toplevel)" archive "$C" | tar -x -C "$W"; cd "$W/lines/L27"
echo "== baseline $K"; nice python3 sinst_check.py $K > b.log; diff -q b.log sinst_check_$K.log && echo "byte-identical to committed log"; grep "S-trace\|GATE\|RESULT" b.log
echo "== built-in --mutant-R $K"; nice python3 sinst_check.py $K --mutant-R > m.log; [ -f sinst_check_mutR_$K.log ] && diff -q m.log sinst_check_mutR_$K.log && echo "byte-identical to committed log"; grep "S-trace\|MUTANT\|RESULT" m.log
mk() { cp sinst_check.py $1.py; python3 - $1.py "$2" "$3" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, a; open(p, "w").write(s.replace(a, b))
PY
echo "== $1: $4"; nice python3 $1.py $K | grep "S-trace\|RESULT"; }
mk ST1 'for nm, base, w in (("R%d0" % i, "T%d+" % i, a0[k]),' 'for nm, base, w in (("R%d0" % i, "T%d+" % i, a0[j]),' "R_i0 figure slope with a_0j in place of a_0k"
mk ST2 'Su[0] + u["al"][0] + t1["al"][0], Su[1] + u["al"][1] + t1["al"][1]' 'Su[0] + u["al"][0], Su[1] + u["al"][1]' "Q/S figure slope without the T1+- shift (hits level-0 rows)"
mk ST3 'offs = {(slope(act[n])[0] - Fq[n][0], slope(act[n])[1] - Fq[n][1]) for n in src}' 'offs = {(slope(act[n])[0] - Fq[n][0] + (n[0] == "R"), slope(act[n])[1] - Fq[n][1]) for n in src}' "R members' offset perturbed by 1 (gate reachability)"
rm -rf "$W"
