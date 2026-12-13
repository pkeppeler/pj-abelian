"""K7 with a TWO-dimensional internal space (orchestrator's class), exact lower bound on the number of pieces.

Class K7_2(q): c(W) = floor(hL) + F({hL}, {beta L}, W mod 2), L = W + 1, F integer-valued and, for each parity,
constant on each of the sets of a partition of the square [0,1)^2 into at most q CONVEX sets (any polygon partition of
the torus refines into finitely many convex pieces of the square; q counts those).
Lemma [proved]. Let S be a set of points of one parity, all with F = v, such that every triangle with vertices in S
contains in its interior a data point of the same parity with F != v. A convex piece with value v contains the
triangle spanned by any 3 of its points, so it holds at most 2 points of S. Hence that parity needs at least
ceil(|S|/2) pieces of value v, and the sets S_v for different v give disjoint lower bounds.
Exactness: a point is x = (hL - fh, beta L - fb) with integers fh = floor(hL), fb = floor(beta L) (certified by
enclosures). Orientation signs det(b - a, c - a) are elements a0 + a1 h + a2 beta + a3 h^2 + a4 h beta + a5 beta^2
with integer a_i, evaluated with rational enclosures of h, beta (2^-120); sign undecided -> triangle treated as
unblocked (never happens here). Search uses floats; every triangle used is re-verified exactly.
usage: python3 check_k7_2d.py                      verify certs/k7_2d_blocking.json deterministically (default)
       python3 check_k7_2d.py search W0 seed tries  randomised search, writes certs/k7_2d_blocking.json
                                                    (the committed file: search 200 0 300)
"""
import sys, math, itertools, random, json, os
from fractions import Fraction as Fr
import numpy as np
from common import load_c, H_ENC, BETA_ENC, HERE

c = load_c(); Wmax = max(c)
SEARCH = len(sys.argv) > 1 and sys.argv[1] == 'search'
CERT = os.path.join(HERE, 'certs', 'k7_2d_blocking.json')
if SEARCH:
    W0, seed, tries = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
else:
    saved = json.load(open(CERT)); W0 = saved['W0']
hl, hh = H_ENC; bl, bh = BETA_ENC
hf, bf = float(hl), float(bl)
pts = {}
for W in range(W0, Wmax + 1):
    L = W + 1
    fh, fh2 = (hl * L).__floor__(), (hh * L).__floor__(); fb, fb2 = (bl * L).__floor__(), (bh * L).__floor__()
    assert fh == fh2 and fb == fb2
    pts[W] = (L, fh, fb, c[W] - fh)            # value F = c - floor(hL)


def coords(W):     # exact affine form: (x, y) = (L h - fh, L beta - fb) as (coef_h, coef_b, const)
    L, fh, fb, _ = pts[W]
    return (L, 0, -fh), (0, L, -fb)


def enc_mul(a, b):
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return min(p), max(p)


HI = (hl, hh); BI = (bl, bh)
def lin_val(f):   # f = (ch, cb, k) -> enclosure
    a = enc_mul((Fr(f[0]),) * 2, HI); b = enc_mul((Fr(f[1]),) * 2, BI)
    return a[0] + b[0] + f[2], a[1] + b[1] + f[2]


def orient(A, B, C):
    """exact sign of det(B - A, C - A); points given as W."""
    (ax, ay), (bx, by), (cx, cy) = coords(A), coords(B), coords(C)
    sub = lambda u, v: tuple(p - q for p, q in zip(u, v))
    ux, uy, vx, vy = sub(bx, ax), sub(by, ay), sub(cx, ax), sub(cy, ay)
    # det = ux*vy - uy*vx, each a product of two linear forms in (h, beta, 1): interval evaluation
    p1 = enc_mul(lin_val(ux), lin_val(vy)); p2 = enc_mul(lin_val(uy), lin_val(vx))
    lo, hi = p1[0] - p2[1], p1[1] - p2[0]
    if lo > 0: return 1
    if hi < 0: return -1
    return 0


def inside(Z, A, B, C):
    s1, s2, s3 = orient(A, B, Z), orient(B, C, Z), orient(C, A, Z)
    return 0 not in (s1, s2, s3) and s1 == s2 == s3


total = 0; report = []
for par in (0, 1):
    Ws = [W for W in pts if W % 2 == par]
    xy = {W: (pts[W][0] * hf - pts[W][1], pts[W][0] * bf - pts[W][2]) for W in Ws}
    vals = sorted({pts[W][3] for W in Ws})
    for v in vals:
        S_pool = [W for W in Ws if pts[W][3] == v]
        others = np.array([xy[W] for W in Ws if pts[W][3] != v]); oW = [W for W in Ws if pts[W][3] != v]
        P = np.array([xy[W] for W in S_pool])

        def blocked_f(a, b, cc):
            (ax, ay), (bx, by), (cx, cy) = a, b, cc
            d1 = (bx - ax) * (others[:, 1] - ay) - (by - ay) * (others[:, 0] - ax)
            d2 = (cx - bx) * (others[:, 1] - by) - (cy - by) * (others[:, 0] - bx)
            d3 = (ax - cx) * (others[:, 1] - cy) - (ay - cy) * (others[:, 0] - cx)
            m = ((d1 > 1e-12) & (d2 > 1e-12) & (d3 > 1e-12)) | ((d1 < -1e-12) & (d2 < -1e-12) & (d3 < -1e-12))
            idx = np.nonzero(m)[0]
            return [oW[i] for i in idx[:3]]
        if not SEARCH:
            best = saved['sets']['%d,%d' % (par, v)]
            assert all(W in pts and W % 2 == par and pts[W][3] == v for W in best)
        else:
          best = []
          rnd = random.Random(seed * 1000 + par * 10 + v + 5)
          for t in range(tries):
            order = S_pool[:]; rnd.shuffle(order)
            S = []
            for p in order:
                ok = True
                for a, b in itertools.combinations(S, 2):
                    if not blocked_f(xy[a], xy[b], xy[p]): ok = False; break
                if ok: S.append(p)
            if len(S) > len(best): best = S
        # exact verification of every triple of best
        S = best; ok_all = True
        for a, b, d in itertools.combinations(S, 3):
            wit = blocked_f(xy[a], xy[b], xy[d])
            if not wit:   # deterministic fallback: scan every other-valued point exactly
                wit = oW
            if not any(inside(z, a, b, d) and pts[z][3] != v for z in wit):
                ok_all = False; break
        lb = (len(S) + 1) // 2 if ok_all else 0
        total += lb
        report.append((par, v, len(S_pool), len(S), ok_all, lb, S))
        print('parity %d value %+d: %4d points; blocked set |S| = %d, exact check %s -> >= %d convex pieces of this value'
              % (par, v, len(S_pool), len(S), 'OK' if ok_all else 'FAILED', lb), flush=True)
if SEARCH:
    json.dump({'W0': W0, 'data': 'data/c_W.tsv', 'search': [seed, tries],
               'sets': {'%d,%d' % (r[0], r[1]): r[6] for r in report}}, open(CERT, 'w'), indent=0)
    print('wrote', CERT)
print('RESULT: on W = %d..%d, K7_2 needs >= %d convex pieces in total (both parities); fewer is excluded' % (W0, Wmax, total))
