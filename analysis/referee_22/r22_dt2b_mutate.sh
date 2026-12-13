#!/bin/bash
# Referee 22, item 1: mutation tests of lines/L27/dt2b_sym.py and of r22_dt2b_indep.py, on a clean archive of HEAD.
# Usage: bash r22_dt2b_mutate.sh <scratch dir>   (run from the repository root)
set -u
export PYTHONDONTWRITEBYTECODE=1
REPO=$(pwd); W=$1; rm -rf "$W"; mkdir -p "$W"; cd "$W"
git -C "$REPO" archive HEAD lines/L23 lines/L27 | tar -x
mkdir -p analysis/referee_22; cp "$REPO/analysis/referee_22/r22_dt2b_indep.py" analysis/referee_22/
find . -name __pycache__ -exec rm -rf {} + 2>/dev/null
mut(){ python3 -c "
import sys;p,o,n=sys.argv[1:4];s=open(p).read();assert s.count(o)==1,'pattern count %d'%s.count(o);open(p,'w').write(s.replace(o,n))" "$1" "$2" "$3"; }
runboth(){ echo "  L27 dt2b_sym : $(cd lines/L27 && python3 dt2b_sym.py 2>&1 | grep RESULT | cut -c1-12)"
           echo "  R22 indep    : $(python3 analysis/referee_22/r22_dt2b_indep.py 2>&1 | grep -E 'RESULT' ) $(python3 analysis/referee_22/r22_dt2b_indep.py 2>&1 | grep -c 'SIGN MISMATCH') sign mismatches"; }
case_(){ name=$1; f=$2; o=$3; n=$4; echo "== $name"; cp "$f" "$f.bak"; mut "$f" "$o" "$n"; runboth; mv "$f.bak" "$f"; }
echo "== baseline"; runboth
case_ "M1 T4: Z at i^s(v - iv)/2 instead of i^s(v + iv)/2 (dt2b_sym)" lines/L27/dt2b_sym.py \
  '(i, rot(s, sc(HALF, add(vi[i], sc(I, vi[i])))))]))' '(i, rot(s, sc(HALF, sub(vi[i], sc(I, vi[i])))))]))'
case_ "M1' same mutation in R22 indep" analysis/referee_22/r22_dt2b_indep.py \
  '(i, rot(s, mul(HALF, add(vi[i], mul(I, vi[i])))))]' '(i, rot(s, mul(HALF, sub(vi[i], mul(I, vi[i])))))]'
case_ "M2 rotation direction -i (dt2b_sym)" lines/L27/dt2b_sym.py 'for _ in range(s): x = sc(I, x)' 'for _ in range(s): x = sc(S.gq(0,-1), x)'
case_ "M2' rotation direction -i (R22 indep)" analysis/referee_22/r22_dt2b_indep.py 'for _ in range(s % 4): x = mul(I, x)' 'for _ in range(s % 4): x = mul(S.gq(0, -1), x)'
case_ "M3 FACES: T5+ source R31 -> R30 (annals_rho)" lines/L23/annals_rho.py '("R10", "R31", "T2+")' '("R10", "R30", "T2+")'
case_ "M4 lattice test demands even A, B (dt2b_sym)" lines/L27/dt2b_sym.py 'A[0].denominator == 1 and B[0].denominator == 1' '(A[0]/2).denominator == 1 and (B[0]/2).denominator == 1'
case_ "M4' lattice test demands even A, B (R22 indep)" analysis/referee_22/r22_dt2b_indep.py 'a1.denominator != 1 or b1.denominator != 1' '(a1/2).denominator != 1 or (b1/2).denominator != 1'
case_ "M5 T5: Y at i^s(v - iv)/2 (dt2b_sym)" lines/L27/dt2b_sym.py '[(0, S.ZERO), (i, rot(s, sc(HALF, add(vi[i], sc(I, vi[i])))))' '[(0, S.ZERO), (i, rot(s, sc(HALF, add(vi[i], sc(S.gq(0,-1), vi[i])))))'
case_ "M6 R31 placement shifted by v01 (annals_96sym)" lines/L23/annals_96sym.py 'pl["T0"] = (0, ZERO, ZERO)' 'pl["T0"] = (0, ZERO, ZERO); pl["R31"] = (3, vadd(pl["R31"][1], v[(0, 1)]), pl["R31"][2])'
case_ "M7 Lemma 5.1(b) sign: v10 = v13 + i v21 (annals_96sym)" lines/L23/annals_96sym.py 'v[(i, 0)] = vadd(v[(i, k)], vneg(vscale(I, v[(j, i)])))' 'v[(i, 0)] = vadd(v[(i, k)], vscale(I, v[(j, i)]))'
case_ "M8 mirror genealogy v23 = -i v32 in annals_96sym (should NOT change anything: placements do not use v23)" lines/L23/annals_96sym.py 'v[(2, 3)] = vscale(I, v[(3, 2)])' 'v[(2, 3)] = vscale(gq(0, -1), v[(3, 2)])'
echo "== baseline again"; runboth
