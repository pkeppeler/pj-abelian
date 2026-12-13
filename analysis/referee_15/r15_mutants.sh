#!/bin/bash
# Referee 15: mutation tests on the lines' own scripts.
# Usage: bash r15_mutants.sh <clean git-archive tree of 84ea6db> <scratch dir> [<git-archive tree of 44db0ce>]
# Each mutant is a one-line sed edit of a copy; the sed is checked to have applied.
set -u
C=$1; M=$2; rm -rf $M; mkdir -p $M
cp -r $C/lines $M/lines
run() {  # name, dir, file, sed-expr, grep-pattern, [args...]
  local nm=$1 d=$2 f=$3 ex=$4 pat=$5; shift 5
  cp $M/lines/$d/$f $M/lines/$d/_orig_$f
  sed -i "$ex" $M/lines/$d/$f
  if cmp -s $M/lines/$d/$f $M/lines/$d/_orig_$f; then echo "== $nm: SED DID NOT APPLY"; else
    echo "== $nm"; (cd $M/lines/$d && timeout 1200 python3 $f "$@" 2>&1 | grep -E "$pat" | head -8); fi
  mv $M/lines/$d/_orig_$f $M/lines/$d/$f
}
# ---- item 1: sssym.py
run "sssym M1: printed a30 = -p i (expected: no effect, a30 is never read by sssym)" L24 sssym.py \
  's/a10, a20, a30 = p1 + p \* I, p2 - p \* I, -p$/a10, a20, a30 = p1 + p * I, p2 - p * I, -p * I/' 'step B|RESULT'
run "sssym M2: placements rotated the wrong way, i^s -> (-i)^s" L24 sssym.py \
  's/H\["H%d%d" % (i, s)\] = (i, sp.expand(cent0 + I\*\*s \*/H["H%d%d" % (i, s)] = (i, sp.expand(cent0 + (-I)**s */' 'step B|RESULT'
run "sssym M3: exclude the OPPOSITE-sign ends instead of the same-sign ones" L24 sssym.py \
  's/notend = z3.Not(z3.Or(z3.And(x\[0\] == Q1, x\[1\] == 0), z3.And(x\[0\] == Q2, x\[1\] == Qz)))/notend = z3.Not(z3.Or(z3.And(x[0] == 0, x[1] == Q1), z3.And(x[0] == Qz, x[1] == Q2)))/' 'step B|RESULT'
run "sssym M4: line relation slope sign flipped" L24 sssym.py \
  's/if zero(d - sg \* (-QI\[ci\] \* I)) and zero(e - sg \* (-PI\[ci\])): out.append("L(line)")/if zero(d - sg * (-QI[ci] * I)) and zero(e - sg * (PI[ci])): out.append("L(line)")/' 'step B|RESULT'
run "sssym M5: a10 = p1 - p i" L24 sssym.py \
  's/a10, a20, a30 = p1 + p \* I, p2 - p \* I, -p$/a10, a20, a30 = p1 - p * I, p2 - p * I, -p/' 'step B|RESULT'
# ---- item 2: lesym.py
run "lesym M1: v10 = q - q1 i" L24 lesym.py \
  's/    v10, v20, v30 = q + q1 \* I, -q + q2 \* I, -q \* I$/    v10, v20, v30 = q - q1 * I, -q + q2 * I, -q * I/' 'S3|RESULT'
run "lesym M2: line step tested as +-q_i (real) instead of +-q_i i" L24 lesym.py \
  's/one = any(sp.simplify(dD - sg \* qi \* I) == 0 for sg in (1, -1))/one = any(sp.simplify(dD - sg * qi) == 0 for sg in (1, -1))/' 'S3|RESULT'
run "lesym M3: A_C off-diagonal sign flipped in one entry" L24 lesym.py \
  's/Ax = x \/ qi\*\*2 + pi \* y \/ qi; Ay = pi \* x \/ qi/Ax = x \/ qi**2 - pi * y \/ qi; Ay = pi * x \/ qi/' 'S3|RESULT'
# ---- item 3: dsz3.py
run "dsz3 M1: lattice neighbour (k+1, k) -> (k+2, k+1) (one of six)" L24 dsz3.py \
  's/NB = \[(0, -2 \* k), (k + 1, k), (-k - 1, k)/NB = [(0, -2 * k), (k + 2, k + 1), (-k - 1, k)/' 'D1/D2/D3|RESULT'
run "dsz3 M2: split hypothesis negated (one common owner required)" L24 dsz3.py \
  's/        split = z3.Not(z3.Or(\*\[z3.And(u, w) for u, w in zip(oa, ob)\]))$/        split = z3.Or(*[z3.And(u, w) for u, w in zip(oa, ob)])/' 'D1/D2/D3|RESULT'
# ---- item 4: fact1_check.py (K = 60 to keep it short)
run "fact1_check M1: split must NOT be a corner of the children" L27 fact1_check.py \
  's/            good = corner_of(W\[a\]\["sq"\], x) and corner_of(W\[b\]\["sq"\], x)/            good = not corner_of(W[a]["sq"], x) and corner_of(W[b]["sq"], x)/' 'RESULT|FAIL' 60
run "fact1_check M2: side point must stay a corner (inverted)" L27 fact1_check.py \
  's/                good = not corner_of(W\[a\]\["sq"\], x)$/                good = corner_of(W[a]["sq"], x)/' 'RESULT|FAIL' 60
# ---- item 5: L25
run2() {  # name, dir, edited file, sed-expr, script to run, grep-pattern, [args...]
  local nm=$1 d=$2 f=$3 ex=$4 sc=$5 pat=$6; shift 6
  cp $M/lines/$d/$f $M/lines/$d/_orig_$f
  sed -i "$ex" $M/lines/$d/$f
  if cmp -s $M/lines/$d/$f $M/lines/$d/_orig_$f; then echo "== $nm: SED DID NOT APPLY"; else
    echo "== $nm"; (cd $M/lines/$d && timeout 1800 python3 $sc "$@" 2>&1 | grep -E "$pat" | head -6); fi
  mv $M/lines/$d/_orig_$f $M/lines/$d/$f
}
run2 "mproof M1: L* slope test perturbed by +1 for unit circles only (K = 200)" L25 l25common.py \
  's/        return (p2\[2\]\[0\] - p1\[2\]\[0\], p2\[2\]\[1\] - p1\[2\]\[1\]) == (Fr(Al\[0\]), Fr(Al\[1\]))/        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al[0]) + (1 if p1[0][0] == 1 else 0), Fr(Al[1]))/' mproof.py 'RESULT|Error|FAIL' 200
run2 "k2proof M1: S-seam pairs required to be R-related instead of S (K = 150)" L25 k2proof.py \
  's/                    assert "S" in W.rel(A, B), "A96"/                    assert "R" in W.rel(A, B), "A96"/' k2proof.py 'RESULT|Error|FAIL' 150
# unit_cross.py lives only on claude/line-L25-chains 44db0ce; pass that tree as the third argument
if [ $# -ge 3 ]; then
  cp $3/lines/L25/unit_cross.py $M/lines/L25/
  run2 "unit_cross M1 (44db0ce): U taken on the wrong side of C_i (K = 300)" L25 unit_cross.py \
    's/            sgn = 1 if z0i > 0 else -1/            sgn = -1 if z0i > 0 else 1/' unit_cross.py 'RESULT|FAIL' 300
fi
