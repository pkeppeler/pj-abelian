#!/bin/bash
# Referee 4: mutation tests of the L13 scripts. Each mutation is applied to a fresh copy of lines/L13 (+ L10) from
# commit 138c105 and must make the script exit nonzero. Usage: bash mutate_l13.sh <scratch dir>
set -u
SRC=/home/user/pj-abelian; W=$1/mut; 
run() {  # name, script, args, python expression applied as a literal replacement old -> new
  local name=$1 script=$2 args=$3 old=$4 new=$5
  rm -rf $W; mkdir -p $W; (cd $SRC && git archive 138c105 lines/L13 lines/L10 | tar -x -C $W)
  python3 - "$W/lines/L13/$script" "$old" "$new" <<'PY'
import sys; p, old, new = sys.argv[1:4]; s = open(p).read(); assert s.count(old) >= 1, ("pattern not found", old); open(p, "w").write(s.replace(old, new))
PY
  (cd $W/lines/L13 && python3 $script $args > out.txt 2>&1); rc=$?
  if [ $rc -ne 0 ]; then v="FAILS as required (exit $rc)"; else v="STILL PASSES (mutation not caught)"; fi
  echo "$name [$script]: $v; last line: $(tail -1 $W/lines/L13/out.txt)"
}
run "M1 identity k_s/k_0 -> k_s/(k_0+k_s)" anchor_exact.py "" "kk[s] / k0) == 0" "kk[s] / (k0 + kk[s])) == 0"
run "M2 identity 1/3 -> 1/4" anchor_exact.py "" "== R(1, 3)" "== R(1, 4)"
run "(E) target m(C'_u)^- -> m(C_u)^-" anchor_exact.py "" "good = minus(m_of(Cn))" "good = minus(m_of(C[u]))"
run "(ii) apex: tangent rule rotated (swap end tangents)" anchor_exact.py "" "cap.append(inter(x[t], half(C[u][0] - C[s][0]), x[u], half(C[t][0] - C[s][0])))" "cap.append(inter(x[t], half(C[t][0] - C[s][0]), x[u], half(C[u][0] - C[s][0])))"
run "M4 kappa formula 3*sum k -> 2*sum k" omega_scan.py "" "4 * k0 / (3 * (7 * k0 + 3 * sum(kk)))" "4 * k0 / (3 * (7 * k0 + 2 * sum(kk)))"
run "kappa bound 2/15 -> 0.134" omega_scan.py "" 'check(stats["kmin"] > 2 / 15' 'check(stats["kmin"] > 0.134'
run "A5 angle theta/2 -> theta/2.01" omega_scan.py "" "abs(ang - th / 2)" "abs(ang - th / 2.01)"
run "filler without positive part" fill_c11_check.py 3 "            if ds > 0: gr = gr + a[s] * ds * n[s]" "            gr = gr + a[s] * ds * n[s]"
run "Lipschitz bound L -> 0.97 L" fill_c11_check.py 3 "check(ratio <= Lc * (1 + 1e-6) and rl <= Lc * (1 + 1e-6)" "check(ratio <= 0.97 * Lc and rl <= 0.97 * Lc"
run "level-0 hypothesis: wrong Soddy root (B = m(C_u)^- in normal form)" fill_c11_check.py 3 "    B = minus(m_of(*C0))
    x = g[\"x\"]" "    B = minus(m_of(*P[0][:2]))
    x = g[\"x\"]"
