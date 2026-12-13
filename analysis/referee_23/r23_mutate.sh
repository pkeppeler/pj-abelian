#!/bin/bash
# R22 (referee_23) mutation runs of lines/L27/sinst_check.py from a clean archive of HEAD. Usage: r23_mutate.sh K
set -u; K=${1:-300}; export PYTHONDONTWRITEBYTECODE=1
REPO=$(git rev-parse --show-toplevel); W=$(mktemp -d); git -C "$REPO" archive HEAD | tar -x -C "$W"
mut() {  # name file python-old python-new
  local d="$W/m_$1"; rm -rf "$d"; mkdir -p "$d/lines"; cp -r "$W/lines/L23" "$W/lines/L27" "$d/lines/"
  python3 - "$d/lines/$2" "$3" "$4" <<'PY'
import sys; p, a, b = sys.argv[1:4]; s = open(p).read(); n = s.count(a)
assert n >= 1, ("mutation site not found", a); open(p, "w").write(s.replace(a, b)); print("   sites replaced:", n)
PY
  echo "== $1"; (cd "$d/lines/L27" && ulimit -v 4000000 && nice python3 sinst_check.py "$K" 2>&1 | tail -40 | grep -v "PROBE")
}
echo "== baseline"; (cd "$W/lines/L27" && nice python3 sinst_check.py "$K" | tail -3)
# SM1: inner factor not conjugated in the TWIN prediction ((a + i a)/2 where the twin is (a - i a)/2, and vice versa)
mut SM1_inner_unconj L27/sinst_check.py 'pred = (Yn, Zn, mul(powr((0, -1), s_), ai), half(mul(powr((0, -1), s_), gs(ai, gi(ai)))),' 'pred = (Yn, Zn, mul(powr((0, -1), s_), ai), half(mul(powr((0, -1), s_), ga(ai, gi(ai)))),'
# SM1b: same for the T5 rows
mut SM1b_inner_unconj_T5 L27/sinst_check.py 'pred = (Yn, Zn, half(mul(powr((0, -1), s_), gs(ai, gi(ai)))), half(mul(powr((0, -1), s_), ga(aj, gi(aj)))),' 'pred = (Yn, Zn, half(mul(powr((0, -1), s_), ga(ai, gi(ai)))), half(mul(powr((0, -1), s_), gs(aj, gi(aj)))),'
# SM2: Def. 9.3 slope shift not accumulated for children (actual slope bookkeeping broken)
mut SM2_no_al L27/sinst_check.py '(al[0] + u["al"][0], al[1] + u["al"][1])' 'al'
# SM3: gate probe: classify no nesting target as a T_Q copy (the "every sub into a T_Q copy" claim)
mut SM3_target_class L27/sinst_check.py '"a T_Q copy" if tc == D0' '"a T_Q copy" if False'
# SM4: gate probe: chains cut after level 0
mut SM4_depth1 L27/sinst_check.py 'for lev in range(40):' 'for lev in range(1):'
# SM5: annals_odo Def. 9.3 slope offset un-conjugated: +-(a - i a)/2
mut SM5_odo_d93 L23/annals_odo.py 'sa = half(gk(sg, ga(a, gi(a))))' 'sa = half(gk(sg, gs(a, gi(a))))'
rm -rf "$W"
