#!/bin/bash
# Referee 22, item 2: mutation tests of annals_ef4_sym.py, annals_ef4_c4z.py, annals_ef4_diam.py on a clean archive.
# Usage: bash r22_ef4_mutate.sh <scratch dir>   (run from the repository root). c4z run at K = 200, diam at K = 100.
set -u
export PYTHONDONTWRITEBYTECODE=1
REPO=$(pwd); W=$1; rm -rf "$W"; mkdir -p "$W"; cd "$W"
git -C "$REPO" archive HEAD lines/L23 | tar -x; cd lines/L23
mut(){ python3 -c "
import sys;p,o,n=sys.argv[1:4];s=open(p).read();assert s.count(o)==1,'pattern count %d'%s.count(o);open(p,'w').write(s.replace(o,n))" "$1" "$2" "$3"; }
run(){ out=$(python3 "$@" 2>&1); rc=$?; echo "  rc=$rc $(echo "$out" | grep -E 'RESULT' | tail -1) $(echo "$out" | grep -E 'Error|assert' | tail -1 | cut -c1-80)"; }
case_(){ name=$1; f=$2; o=$3; n=$4; shift 4; echo "== $name"; cp "$f" "$f.bak"; mut "$f" "$o" "$n" && run "$@"; mv "$f.bak" "$f"; }
echo "== baselines"; run annals_ef4_sym.py; run annals_ef4_c4z.py 200; run annals_ef4_diam.py 100
case_ "S1 sym: T4 Z at (v_i0 - v_0i)/2" annals_ef4_sym.py 'Z = ptile(i, vadd(CENT, R(vsc(Fr(1, 2), vadd(V0[i], V0i[i])))))' 'Z = ptile(i, vadd(CENT, R(vsc(Fr(1, 2), vadd(V0[i], vneg(V0i[i]))))))' annals_ef4_sym.py
case_ "S2 sym: partner at 2 r_i e_i" annals_ef4_sym.py 'part = (o[0] + r * e[0], o[1] + r * e[0], o[2] + r * e[1], o[3] + r * e[1])' 'part = (o[0] + 2 * r * e[0], o[1] + 2 * r * e[0], o[2] + 2 * r * e[1], o[3] + 2 * r * e[1])' annals_ef4_sym.py
case_ "S3 sym: PIECES T2+ moved (annals_fordbase)" annals_fordbase.py '"T2+": [rect(Q1, QQ, Q1, QQ)]' '"T2+": [rect(Q2, Q2 if False else QQ, Q1, QQ)]' annals_ef4_sym.py
case_ "S4 sym: also check opposite-sign splits (sign test removed)" annals_ef4_sym.py 'if na[-1] != nb[-1]:' 'if False:' annals_ef4_sym.py
case_ "S5 sym: no breakpoints (one cell only)" annals_fordbase.py 'if r > 1: bps.add(r)' 'if False: bps.add(r)' annals_ef4_sym.py
case_ "C1 c4z: copy- at F + w' (sign of w')" annals_ef4_c4z.py 'cm = copy((-w[0], -w[1]))' 'cm = copy((w[0], w[1]))' annals_ef4_c4z.py 200
case_ "C2 c4z: level-3 Q/S pieces not searched" annals_ef4_c4z.py 'for n2, R2 in B[2] if R2 == part' 'for n2, R2 in [] if R2 == part' annals_ef4_c4z.py 200
case_ "C3 c4z: Def 7.1 w = v32 + i v32" annals_ef4_c4z.py 'w = expand(nv[1] - I * nv[1])' 'w = expand(nv[1] + I * nv[1])' annals_ef4_c4z.py 200
case_ "D1 diam: partner at 2 r_i e_i" annals_ef4_diam.py 'part = {(a + r * e[0], b + r * e[1]) for (a, b) in S_}' 'part = {(a + 2 * r * e[0], b + 2 * r * e[1]) for (a, b) in S_}' annals_ef4_diam.py 100
case_ "D2 diam: also check opposite-sign splits" annals_ef4_diam.py 'if la[1][1] != lb[1][1]:' 'if False:' annals_ef4_diam.py 100
echo "== baselines again"; run annals_ef4_sym.py; run annals_ef4_c4z.py 200; run annals_ef4_diam.py 100
