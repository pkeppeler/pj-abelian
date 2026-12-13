"""Build the solver's pattern catalogue from LPS's construction (L23's annals_odo.py, read-only).
For each circle Hessian A of a reference list: circle C of A (or of its transpose, mirrored by X <-> Y), its Def. 9.3
odometer g extended to a box by the lattice cocycle g(y + u) = g(y) + al.(y + u) + beta (annals global_check's
neighbour data), U = g + (X(X-1) + Y(Y-1))/2 + k X Y (vertical period shift), in the orientation found by gen_catalog
(identity). The exact data (A, beta, gamma, p, lattice) are read off this integer function with L15's exact_data, the
same reader the data catalogue uses; A must come out equal to the target Hessian.
Output: pickle {A: patch-like object} for the circle Hessians; the others are listed as not generated.
usage: python gencat.py W ANNALS_ODO_PY K OUT.pkl     (W = the width whose catalogue lists the Hessians)
"""
import sys, json, pickle, importlib.util, time
from fractions import Fraction as Fr
import numpy as np
from prep import segmentation
import segment as S
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../L15"))
from inspect_patches import lps_lattice_hnf

ao = quads = None; K = None; units = {}; stats = __import__("collections").Counter(); built = {}; keys = {}
t0 = time.time()


def init(annals_path, K_):
    """load L23's annals_odo.py (read-only) and enumerate the band packing's circles up to curvature K_."""
    global ao, quads, K
    K = K_
    spec = importlib.util.spec_from_file_location("ao", annals_path); ao = importlib.util.module_from_spec(spec)
    argv = sys.argv; sys.argv = [argv[0]]; spec.loader.exec_module(ao); sys.argv = argv
    quads = ao.enumerate_quads(K)
    keys.clear()
    for C in quads: keys.setdefault((C[0], C[1][0]), []).append(C)
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = ao.unit_quad(C)
        return units[C]
    return quads[C]
def odo(C):
    if C in built: return built[C]
    q = quads[C]
    for Pc in q.P:
        if Pc[0] > 1: odo(Pc)
    ao.build(q, get, stats)
    fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
    lap, g = ao.global_check(q, stats, fd)
    built[C] = (dict(q.h), q.nb)
    return built[C]
def extend(h, nb, box):
    """values of the global odometer on every point of box (set), from T0 values h and the 6 translations nb."""
    g = dict(h); todo = list(h)
    need = set(box) - set(g)
    lo = (min(x for x, y in box) - 200, min(y for x, y in box) - 200); hi = (max(x for x, y in box) + 200, max(y for x, y in box) + 200)
    while need and todo:
        nxt = []
        for y in todo:
            for (u, al, beta) in nb:
                x = (y[0] + u[0], y[1] + u[1])
                if x in g or not (lo[0] <= x[0] <= hi[0] and lo[1] <= x[1] <= hi[1]): continue
                g[x] = g[y] + al[0] * x[0] + al[1] * x[1] + beta
                nxt.append(x); need.discard(x)
        todo = nxt
    if need: raise RuntimeError("box not covered")
    return g


class GP: pass
def integer_quadratic(A):
    """integer Hessian: F0 = a X(X-1)/2 + b Y(Y-1)/2 + c X Y is integer-valued with constant second differences."""
    a, b, c = (int(x) for x in A)
    R = 12
    Ua = np.array([[a * X * (X - 1) // 2 + b * Y * (Y - 1) // 2 + c * X * Y for X in range(1, R + 1)] for Y in range(1, R + 1)], np.int64)
    A_, beta, gamma, p = S.exact_data(Ua, R // 2, R // 2, 1, 0, 1)
    P = GP(); P.A = tuple(A_); P.beta = beta; P.gamma = gamma; P.p = p; P.lat = (1, 0, 1); P.source = ("integer quadratic",)
    return P


def generate(A):
    a, b, c = A; r = a + b - 2
    if all(x.denominator == 1 for x in A) and (r == 0 or r == 1 or A == (2, 0, 0)):
        P = integer_quadratic(A)
        return (P, "generated (integer quadratic)") if tuple(P.A) == tuple(A) else (None, "integer quadratic mismatch")
    if r <= 0 or (1 / r).denominator != 1: return None, "tangency point (radius 0)" if r == 0 else "other (not a circle)"
    c0 = int(1 / r)
    w1 = c0 * (a - b); w2 = c0 * 2 * c
    tr = False
    cands = [C for C in keys.get((c0, int(w1)), []) if (C[1][1] - int(w2)) % (2 * c0) == 0]
    if not cands:
        cands = [C for C in keys.get((c0, -int(w1)), []) if (C[1][1] - int(w2)) % (2 * c0) == 0]; tr = True
    if not cands: return None, f"circle not in annals enumeration (K = {K})"
    C = cands[0]; k = (int(w2) - C[1][1]) // (2 * c0)
    h, nb = odo(C)
    la, lb, ld = lps_lattice_hnf(A)
    R = 6 * max(la, ld) + 40
    x0 = min(h)            # anchor: a vertex of T0
    box = {(x0[0] + i, x0[1] + j) for i in range(R) for j in range(R)}
    g = extend(h, nb, box)
    Ua = np.zeros((R, R), dtype=object)
    for i in range(R):          # array row = Y - 1, col = X - 1 (absolute coordinates X = col + 1, Y = row + 1)
        for j in range(R):
            X, Y = j + 1, i + 1
            xa = (X, Y) if not tr else (Y, X)
            Ua[i, j] = g[(x0[0] + xa[0] - 1, x0[1] + xa[1] - 1)] + (X * (X - 1) + Y * (Y - 1)) // 2 + k * X * Y
    Ua = Ua.astype(np.int64)
    A_, beta, gamma, p = S.exact_data(Ua, R // 2, R // 2, la, lb, ld)
    if tuple(A_) != tuple(A): return None, f"Hessian mismatch: generated {A_}"
    P = GP(); P.A = tuple(A_); P.beta = beta; P.gamma = gamma; P.p = p; P.lat = (la, lb, ld); P.source = ("annals", C, k, tr)
    return P, "generated"


if __name__ == "__main__":
    W = int(sys.argv[1]); OUT = sys.argv[4]
    init(sys.argv[2], int(sys.argv[3]))
    pats = segmentation(W)["pats"]
    As = sorted({tuple(P.A) for P in pats}, key=lambda A: (A[0] + A[1], A))
    out = {}; report = []
    for A in As:
        try:
            P, why = generate(A)
        except ao.Fail as e:
            P, why = None, "annals check failed"
        if P is not None: out[A] = P; why = why if why.startswith("generated") else why
        report.append(dict(A=[str(x) for x in A], status=why))
    pickle.dump({A: dict(A=P.A, beta=P.beta, gamma=P.gamma, p=P.p, lat=P.lat, source=P.source) for A, P in out.items()}, open(OUT, "wb"))
    from collections import Counter
    print(json.dumps(dict(W=W, K=K, hessians=len(As), generated=len(out), status_counts=Counter(r["status"].split(":")[0].split(" (K")[0] for r in report), seconds=round(time.time() - t0, 1))))
    for r in report:
        if not r["status"].startswith("generated"): print(json.dumps(r))
