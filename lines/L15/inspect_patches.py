"""Summaries of segmented patches: lattice law, curvature, sizes, coverage vs size s."""
import os, sys, pickle, collections
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SCR

class Patch:
    pass

def load(W):
    import __main__
    if not hasattr(__main__, "Patch"): __main__.Patch = Patch
    with open(os.path.join(SCR, f"patches_{W}.pkl"), "rb") as f:
        return pickle.load(f)

def lps_lattice_hnf(A):
    """HNF (a, b, d) in (dy, dx) of {v in Z^2 : A v in Z^2}, A = [[a, c], [c, b]] (x, y)."""
    aa, bb, cc = A
    best = None
    D = 1
    for x in (aa, bb, cc): D = D * x.denominator // np.gcd(D, x.denominator)
    # brute force: lattice contains D Z^2; find vectors in [0, D) box
    vecs = [(dy, dx) for dy in range(0, D + 1) for dx in range(0, D + 1)
            if (aa * dx + cc * dy).denominator == 1 and (cc * dx + bb * dy).denominator == 1]
    # (0, d): minimal dx > 0 with dy = 0
    d = min(dx for dy, dx in vecs if dy == 0 and dx > 0)
    a = min(dy for dy, dx in vecs if dy > 0)
    b = min(dx % d for dy, dx in vecs if dy == a)
    return (a, b, d)

if __name__ == "__main__":
    W = int(sys.argv[1]); s = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    Z = load(W); Hq, Wq = Z["Hq"], Z["Wq"]
    ps = Z["patches"]
    bad = 0; curv_bad = 0
    byA = collections.defaultdict(list)
    for P in ps:
        q = (P.ys < Hq) & (P.xs < Wq)
        P.nq = int(q.sum())
        if P.nq < s: continue
        aa, bb, cc = P.A
        lat = lps_lattice_hnf(P.A)
        if lat != tuple(P.lat): bad += 1; print("lattice mismatch", P.id, P.A, P.lat, lat)
        r = aa + bb - 2
        if r != 0 and (1 / r).denominator == 1 and 1 / r != P.lat[0] * P.lat[2]: curv_bad += 1
        byA[P.A].append(P)
    print("patches with >= s quarter cells:", sum(len(v) for v in byA.values()), "distinct Hessians:", len(byA),
          "lattice != {v: Av in Z^2}:", bad, "det != curvature:", curv_bad)
    tot = Hq * Wq
    cov = np.zeros(Hq * Wq, bool)
    for thr in (1, 10, 100, 1000, 10000, 100000):
        n = sum(P.nq for P in ps if P.nq >= thr)
        print(f"  cells in patches of size >= {thr}: {n / tot:.4f}  ({sum(1 for P in ps if P.nq >= thr)} patches)")
    for A, L in sorted(byA.items(), key=lambda kv: -sum(P.nq for P in kv[1]))[:40]:
        r = A[0] + A[1] - 2
        print(f"A=({A[0]},{A[1]},{A[2]}) curv={'inf' if r == 0 else 1 / r} lat={L[0].lat} patches={len(L)} cells={sum(P.nq for P in L)}")
