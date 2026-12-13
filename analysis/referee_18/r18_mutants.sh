#!/bin/bash
# Referee R17 mutants for L23 REPORT 10.15. Run on a clean tree:  bash r18_mutants.sh <root of git archive HEAD>
# Each mutant is a copy edited by one sed line; each must FAIL (nonzero exit / RESULT FAIL / assertion).
set -u
ROOT=$(cd "$1" && pwd); T=$(mktemp -d)
cp -r "$ROOT/lines/L23" "$T/L23"; cp -r "$ROOT/analysis" "$T/analysis"
run() { echo "== $1"; shift; ( "$@" ) > "$T/out" 2>&1; rc=$?; tail -n 3 "$T/out" | sed 's/^/   /'; echo "   exit $rc"; }

# M1: 10.15(1)'s CERT (annals_unitstep.py) with the two unit diagonals swapped (the "one diagonal per circle, wrong
#     way round" rule). Expect FAIL: the strings change and their pairs are not L*.
sed -i 's/dg = (1, 1) if (P\[1\]\[1\] \/\/ 2) % 2 == 0 else (1, -1)/dg = (1, -1) if (P[1][1] \/\/ 2) % 2 == 0 else (1, 1)/' "$T/L23/annals_unitstep.py"
grep -q "dg = (1, -1) if" "$T/L23/annals_unitstep.py" || echo "   M1 sed did not apply"
run "M1 annals_unitstep.py 300, diagonals swapped" bash -c "cd $T/L23 && python3 annals_unitstep.py 300"

# M2: 10.15(1)'s J-equivariance: translate the packing to class 1 but do NOT shift the base a-data by J v.
#     Expect the engine's own e.lattice.matrix assertion to fire.
sed -e 's/src = src.replace(OLD_A, "BASE_A = ((1, %d), (-1, 0), (0, %d))" % (1 + m, -1 - m))/pass/' \
    "$T/analysis/referee_18/r18_dec.py" > "$T/analysis/referee_18/m2.py"
grep -q "^    pass$" "$T/analysis/referee_18/m2.py" || echo "   M2 sed did not apply"
run "M2 r18_dec.py 150 1 without a -> a + Jv" python3 -I "$T/analysis/referee_18/m2.py" 150 1

# M3: shift by -Jv instead of +Jv (wrong sign of J). Expect the same assertion.
sed -e 's/% (1 + m, -1 - m))/% (1 - m, -1 + m))/' "$T/analysis/referee_18/r18_dec.py" > "$T/analysis/referee_18/m3.py"
grep -q "(1 - m, -1 + m)" "$T/analysis/referee_18/m3.py" || echo "   M3 sed did not apply"
run "M3 r18_dec.py 150 1 with a -> a - Jv" python3 -I "$T/analysis/referee_18/m3.py" 150 1

# M4: R^+- slope offsets swapped ((a + ia)/2 <-> (a - ia)/2, i.e. Lemma 9.7's slope with the wrong sign).
#     Expect DEC slope mismatches / LSTAR failures.
sed -e 's/Rm = {"C": Ci, "X": add(h\["X"\], sub(v, mi(v))), "S": add(h\["S"\], add(a, mi(a)))}/Rm = {"C": Ci, "X": add(h["X"], sub(v, mi(v))), "S": add(h["S"], sub(a, mi(a)))}/' \
    "$T/analysis/referee_18/r18_dec.py" > "$T/analysis/referee_18/m4.py"
grep -q '"S": add(h\["S"\], sub(a, mi(a)))}$' "$T/analysis/referee_18/m4.py" || echo "   M4 sed did not apply"
run "M4 r18_dec.py 150 0 with the R^- slope offset sign flipped" python3 -I "$T/analysis/referee_18/m4.py" 150 0
rm -rf "$T"
