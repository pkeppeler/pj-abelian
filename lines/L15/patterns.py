"""Pattern identification for segmented patches.

For every patch: e = Lap U on one fundamental domain of its lattice Lambda (HNF (a, b, d), dy-dx coords), canonicalised
over the det(Lambda) translations (lexicographically least). Phase t = the translation taking the canonical pattern to
the patch's pattern (as the residue of the patch cell that carries the canonical origin).
Checks (exact):
  (L) Lambda == {v in Z^2 : A v in Z^2}  (LPS Thm 1.2, eq. 1.4: L_C), and det Lambda == curvature 1/(a + b - 2)
      when a + b > 2 (circle points);
  (U) one canonical pattern per Hessian A over all patches (and all widths, when several are given);
  (S) [dropped] a torus version of LPS's maximality clause is NOT equivalent (LPS restrict to infinite connected X;
      a periodic X may be disconnected), so it is not used. Identity with LPS odometers: see lps_match.py.
  (Z) Lap of the LPS-normalised function: e - 2 = Delta g <= 1 with g = U - (X(X-1) + Y(Y-1))/2, i.e. e <= 3 (trivial)
      and mean(e) == tr A (consistency of A with the pattern).
Usage: python patterns.py W [W ...]   -> results/patterns.json (one entry per Hessian), summary on stdout.
"""
import os, sys, json, collections
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load, lps_lattice_hnf
from common import load_q
from packing import classify as pclass

HERE = os.path.dirname(os.path.abspath(__file__))


def residue(r, c, a, b, d):
    i = r % a; k = (r - i) // a
    return i, (c - k * b) % d


def pattern_of(eU, P, Hq, Wq, W, H):
    a, b, d = P.lat
    y0, x0 = P.seed
    pat = np.zeros((a, d), np.int8)
    for i in range(a):
        for j in range(d):
            r, c = y0 + i, x0 + j
            pat[residue(r, c, a, b, d)] = eU(r, c)
    return pat


def canonical(pat, a, b, d):
    """least translate; returns (canon bytes, (ty, tx) such that canon[res] = pat[res + t])."""
    best = None
    for ty in range(a):
        for tx in range(d):
            q = np.zeros_like(pat)
            for i in range(a):
                for j in range(d):
                    q[i, j] = pat[residue(i + ty, j + tx, a, b, d)]
            key = q.tobytes()
            if best is None or key < best[0]:
                best = (key, (ty, tx))
    return best


def torus_test(pat, a, b, d):
    n = a * d
    idx = lambda i, j: residue(i, j, a, b, d)
    cells = [(i, j) for i in range(a) for j in range(d)]
    nb = {}
    for (i, j) in cells:
        nb[(i, j)] = [idx(i + 1, j), idx(i - 1, j), idx(i, j + 1), idx(i, j - 1)]   # multigraph (small tori)
    for z in cells:
        Y = set(cells) - {z}
        changed = True
        while changed and Y:
            changed = False
            for y in list(Y):
                if sum(1 for w in nb[y] if w in Y) <= pat[y]:
                    Y.discard(y); changed = True
        if Y:
            return False
    return True


def main():
    Ws = [int(x) for x in sys.argv[1:]]
    cat = {}
    stats = collections.Counter()
    for W in Ws:
        Z = load(W); Hq, Wq, H = Z["Hq"], Z["Wq"], Z["H"]
        eq, Uq, _ = load_q(W)
        def eU(r, c):
            rr = r if r < Hq else H - 1 - r
            cc = c if c < Wq else W - 1 - c
            return int(eq[rr, cc])
        for P in Z["patches"]:
            a, b, d = P.lat
            pat = pattern_of(eU, P, Hq, Wq, W, H)
            key, t = canonical(pat, a, b, d)
            A = P.A
            k = (str(A[0]), str(A[1]), str(A[2]))
            stats["patches"] += 1
            cl = pclass(A) if A != (2, 0, 0) else "band"
            P.cls = cl
            stats["patches, " + cl] += 1
            stats["quarter cells, " + cl] += int(((P.ys < Hq) & (P.xs < Wq)).sum())
            if lps_lattice_hnf(A) != tuple(P.lat): stats["lattice_mismatch"] += 1
            r = A[0] + A[1] - 2
            if cl == "circle" and 1 / r != a * d: stats["det_ne_curv (circle)"] += 1
            if Fr(int(pat.astype(int).sum()), a * d) != A[0] + A[1]: stats["mean_e_ne_trace"] += 1; print("MEAN", W, P.id, k if False else A, P.lat, len(P.ys))
            if k not in cat:
                ok = None
                cat[k] = dict(cls=cl, A=list(k), lat=[a, b, d], det=a * d, curv=None if r == 0 else str(1 / r), canon=key.hex(),
                              canon_rows=["".join(str(int(v)) for v in row) for row in np.frombuffer(key, np.int8).reshape(a, d)],
                              n=0, cells=0, widths=[])
            else:
                if cat[k]["canon"] != key.hex():
                    stats["pattern_not_unique"] += 1
                    stats["pattern_not_unique, " + P.cls] += 1
                    print("NONUNIQUE", W, P.id, k)
            cat[k]["n"] += 1; cat[k]["cells"] += len(P.ys)
            if W not in cat[k]["widths"]: cat[k]["widths"].append(W)
            P.phase = t
    stats["hessians"] = len(cat)
    print(dict(stats))
    # equivalence c -> c + 1 (adding an integer xy term does not change e)
    byab = collections.defaultdict(set)
    for k, v in cat.items():
        A = [Fr(x) for x in k]
        byab[(A[0], A[1], A[2] - (A[2].numerator // A[2].denominator))].add(v["canon"])
    print("Hessian classes mod c -> c+1:", len(byab), " with >1 distinct canonical pattern:", sum(1 for s in byab.values() if len(s) > 1))
    import gzip
    with gzip.open(os.path.join(HERE, "results", "patterns.json.gz"), "wt") as f:
        json.dump(dict(widths=Ws, stats=dict(stats), catalogue=sorted(cat.values(), key=lambda v: -v["cells"])), f, indent=0)


if __name__ == "__main__":
    main()
