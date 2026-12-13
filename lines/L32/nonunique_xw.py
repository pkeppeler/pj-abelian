"""L32: cross-width pattern uniqueness for non-circle Hessians (tangency points, "other"): for every Hessian present
(mod c -> c + integer) in two or more of the L29 dumps (W = 3001, 4800, 7801), compare the sandpile Laplacian patterns
on one period (exact) up to translation. L15 reports 27 non-unique patches at tangency points over 19 widths, without
naming them (lines/L15/patterns.py prints NONUNIQUE, no log); L29 finds 0 within 7801. This tests the three dumps we
have.  Usage: python3 nonunique_xw.py DATA_DIR ANNALS_DIR"""
import sys, os, numpy as np
from fractions import Fraction as Fr
from collections import defaultdict
DATA, ANN = sys.argv[1], sys.argv[2]
sys.argv = ["x", DATA, ANN, "3001", "4800", "7801"]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "noncircle.py")).read()
exec(src[:src.index("# ---------------- run")])
def lap_pattern(f):
    D = f.den; n_y, n_x = f.a_, f.d_
    Y, X = np.mgrid[0:3 * n_y + 2, 0:3 * n_x + 2]
    V = f.scaled(X + 1, Y + 1, D)
    L = (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2] - 4 * V[1:-1, 1:-1]) // D
    return L      # shape (3a, 3d): contains every translate's one-period window
groups = defaultdict(list)
for R in REC:
    A = R["A"]; k = kind_of(A)
    if k in ("tangency", "other"):
        groups[(k, A[0], A[1], A[2] - (A[2].numerator // A[2].denominator))].append(R)
n_multi = n_same = 0; diff = []
for key, Rs in sorted(groups.items(), key=str):
    if len({R["W"] for R in Rs}) < 2 and len(Rs) < 2: continue
    n_multi += 1
    f0 = Fn(Rs[0]["r"]); P0 = lap_pattern(f0); a, d = f0.a_, f0.d_
    win0 = P0[:a, :d]
    same = True
    for R in Rs[1:]:
        f = Fn(R["r"])
        if (f.a_, f.d_) != (a, d): same = False; break
        P = lap_pattern(f)
        if not any((P[ty:ty + a, tx:tx + d] == win0).all() for ty in range(a) for tx in range(d)): same = False; break
    n_same += same
    if not same: diff.append((key, [(R["W"], R["r"]["A"], R["r"]["lattice_hnf"]) for R in Rs]))
print("non-circle Hessian classes (mod c -> c+1) with >= 2 patches across W = 3001, 4800, 7801:", n_multi)
print("same Laplacian pattern up to translation:", n_same, "; DIFFERENT:", len(diff))
for k, info in diff: print("  DIFFERENT", k[0], [str(x) for x in k[1:]], info)
# control: patterns of DIFFERENT Hessians with the same period box must compare as different (non-vacuity)
reps = {}
for key, Rs in groups.items():
    f = Fn(Rs[0]["r"]); reps.setdefault((f.a_, f.d_), []).append((key, f))
nctl = ndiff = 0
for box, L in reps.items():
    for (k1, f1), (k2, f2) in zip(L, L[1:]):
        # exclude pairs equivalent under the integer harmonic quadratics (X(X-1) - Y(Y-1))/2 and XY, which shift A by
        # diag(1, -1) resp. c by 1 and leave the Laplacian pattern unchanged; also c -> -c (a reflection), reported apart
        A1, A2 = f1.A, f2.A
        if A1[0] + A1[1] == A2[0] + A2[1] and (A1[0] - A2[0]).denominator == 1 and ((A1[2] - A2[2]).denominator == 1 or (A1[2] + A2[2]).denominator == 1):
            nequiv = globals().setdefault("nequiv", 0) + 1; globals()["nequiv"] = nequiv; continue
        P1 = lap_pattern(f1); P2 = lap_pattern(f2); a, d = box
        w = P1[:a, :d]; nctl += 1
        ndiff += not any((P2[ty:ty + a, tx:tx + d] == w).all() for ty in range(a) for tx in range(d))
print("control: excluded %d pairs equivalent under integer harmonic quadratics / c -> -c" % globals().get("nequiv", 0))
print("control: %d pairs of different Hessians with equal period box; %d compare as different" % (nctl, ndiff))
print("# RESULT", "PASS" if ndiff == nctl and nctl > 0 else "CHECK")
