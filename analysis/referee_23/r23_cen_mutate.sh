#!/bin/bash
# R22 (referee_23 sec. 10): mutants of L21 c4z3.py / c4z_derive.py on a clean archive. Usage: r23_cen_mutate.sh [commit]
set -u; C=${1:-fc3d413}; export PYTHONDONTWRITEBYTECODE=1; ulimit -v 4000000
W=$(mktemp -d); git -C "$(git rev-parse --show-toplevel)" archive "$C" | tar -x -C "$W"; cd "$W/lines/L21"
for s in c4z3 c4z_derive; do nice python3 $s.py > b.log; echo "== baseline $s: exit $? $(tail -1 b.log)"; diff -q b.log $s.log && echo "   byte-identical to committed log"; done
mut() {  # name file old new
  cp $2.py m_$1.py; python3 - m_$1.py "$3" "$4" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); assert s.count(a) == 1, ("site", a); open(p, "w").write(s.replace(a, b))
PY
  nice python3 m_$1.py > m.log 2>&1; echo "== $1 ($2): exit $? $(tail -1 m.log) | failing lines: $(grep -c 'FAIL\|sat OK' m.log >/dev/null; grep -c 'FAIL' m.log)"
  grep "CEN" m.log | grep -v " OK" | head -4
}
mut CM1_coset_swapped c4z3 'for coset_B, cond in ((False, a < b), (True, a > b)):' 'for coset_B, cond in ((False, a > b), (True, a < b)):'
mut CM2_T1minus_shift c4z3 '"T1-": ((0, n), (-b, n - b))' '"T1-": ((0, n), (-b + 1, n - b + 1))'
mut CM3_d71_sign c4z_derive 'w = sp.expand((vkj[m] - I * vkj[m]) / 2)' 'w = sp.expand((vkj[m] + I * vkj[m]) / 2)'
# CM3b: the same rotation applied to the level-2 pieces only (not absorbable by g_X)
mut CM3b_d71_level2_only c4z_derive 'pcs = [(sg, sp.expand(gX(w)), s) for (m, sg, w, s) in pieces(v, sizes) if s != 0]' 'pcs = [(sg, sp.expand(gX(I * w)), s) for (m, sg, w, s) in pieces(v, sizes) if s != 0]'
mut CM4_child_rule c4z_derive 'return (sp.expand(b21 - I * b32), b32, sp.expand(b13 + I * b32))' 'return (sp.expand(b21 + I * b32), b32, sp.expand(b13 - I * b32))'
mut CM5_H_swapped c4z_derive 'H = {1: lambda z: I * sp.conjugate(z), 2: lambda z: I * z}' 'H = {2: lambda z: I * sp.conjugate(z), 1: lambda z: I * z}'
rm -rf "$W"
