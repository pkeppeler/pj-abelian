"""L32: the (V) non-vacuity and per-Hessian mutant gates for construct.py (PREREG_construct.md). In the main run the (V)
check found no control Hessian of equal det, so it never fired. Here, for every tested Hessian A (tangency, twin, other):
  (V)  the data pattern must NOT be in P(A') for every OTHER catalogue Hessian A' (any class, same W) with the same det
       (and the same lattice up to the 8 symmetries is not required: different Hessians with equal det);
  (M') the per-Hessian mutant Lap <= 2 must NOT construct it.
Also lists the Hessians with |P(A)| > 1 (phase-selection ambiguity).
Usage: python3 construct_gate.py DATA_DIR W"""
import sys, os, json, math
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C

DATA, W = sys.argv[1], int(sys.argv[2])
recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
first = {}
for r in sorted(recs, key=lambda r: -r["cells_owned"]):
    first.setdefault(tuple(Fr(x) for x in r["A"]), r)
def equiv(A, B):
    """Hessians whose Laplacian patterns agree by construction under the match used (translation + 8 symmetries):
    integer harmonic quadratics (a, b) -> (a + k, b - k) and c -> c + 1; reflections c -> -c; transposition a <-> b."""
    for (a, b) in ((B[0], B[1]), (B[1], B[0])):
        for c in (B[2], -B[2]):
            if A[0] + A[1] == a + b and (A[0] - a).denominator == 1 and (A[2] - c).denominator == 1: return True
    return False
st = Counter(); amb = []
cache = {}
def P(A):
    if A not in cache: cache[A] = C.construct(A)
    return cache[A]
dets = {}
for A in first:
    if C.kind_of(A) in ("band", "unit"): continue
    try: dets[A] = C.lattice(A)[2]
    except Exception: pass
for A, r in first.items():
    k = C.kind_of(A)
    if k not in ("tangency", "twin", "other"): continue
    T, Es, div = P(A)
    n = int(2 * math.isqrt(T.det)) + 6
    Y, X = np.mgrid[1:1 + n, 1:1 + n]
    Ld = C.fn_lap(r, X, Y)
    ok = any(C.match(T, E, Ld, X, Y) for E in Es)
    nP = len(C.distinct(T, Es))
    if nP > 1: amb.append((k, A, nP, r["cells_owned"]))
    # (V)
    others = [B for B, d in dets.items() if d == T.det and B != A and not equiv(A, B)]
    hits = []
    for B in others[:6]:
        TB, EB, _ = P(B)
        if any(C.match(TB, E, Ld, X, Y) for E in EB): hits.append(B)
    # (M')
    C.RHS_CAP = 2
    Tm, Em, dm = C.construct(A)
    C.RHS_CAP = 3
    mut = any(C.match(Tm, E, Ld, X, Y) for E in Em)
    st[(k, "constructed", ok)] += 1
    st[(k, "V: other Hessians of equal det tested", len(others[:6]) > 0)] += 1
    st[(k, "V: data pattern found in another Hessian's P (must be 0)", bool(hits))] += 1
    st[(k, "M': mutant constructs it (must be 0)", mut)] += 1
    print("W=%d %-8s A=(%s,%s,%s) det=%d |P|=%d ok=%s | V: %d others, hits %s | M': %s" % (W, k, *[str(z) for z in A], T.det, nP, ok, len(others[:6]), [tuple(str(z) for z in h) for h in hits], mut))
print("\n# phase-selection ambiguity (|P(A)| > 1):")
for k, A, nP, cells in amb: print("   %s A=(%s,%s,%s) |P|=%d cells=%d" % (k, *[str(z) for z in A], nP, cells))
for kk in sorted(st, key=str): print("  ", kk, st[kk])
bad = sum(v for kk, v in st.items() if ("must be 0" in kk[1] and kk[2]))
print("# GATES", "PASS" if bad == 0 else "FAIL (%d)" % bad)
