"""Exact identification of patch patterns with LPS's odometers (Levine-Pegden-Smart, arXiv 1309.3267 v4, sec. 4).

Implemented from the paper (statements only, re-derived code):
  * Ford circles C_pq (Lemma 4.1): A_pq = (1/q^2)[[1, pq], [pq, 0]], g_pq on [0, q]^2 from the frame rule
    g = ceil(p x1 x2 / q) on [0,q]^2 minus [2,q-2]^2 and the four parent-copy rules on E1..E4 (parents p1/q1 > p/q > p2/q2,
    q p1 - p q1 = 1), extended to Z^2 by g(x + (0,-q)) = g(x) + (-p, 0).x, g(x + (q, q1)) = g(x) + (p1, p).x + q1 p,
    g(x + (-q, q2)) = g(x) + (p2, -p).x - q p2. Base: g_{p,1} = x1(x1-1)/2 + p x1 x2.
  * Diamond circles C_k (Lemma 4.6): Delta g_k = 1 on T_k minus T'_k, (-1)^(x1+x2) - 1{x1 = 0} on T'_k,
    periodic under L_k = <(0, -2k), (k+1, k)>; T_k = {max(|x1|, |x2-k|, |x1| + |x2-k| - 1) <= k}, T'_k = {|x1|+|x2-k| <= k-1}.
Our normalisation: Lap U = e <= 3; g = U - (X(X-1) + Y(Y-1))/2 has Delta g = e - 2 and Hessian A - I.
Test: exists a signed permutation M with M^T A_LPS M = A - I (A_LPS = Mi^T (A - I) Mi) and a translation s with
  e_obs(seed + M (x + s)) = Delta g_LPS(x) + 2 for all x in a full period box (then equal everywhere, both periodic).
Output: results/lps_match_W.json; summary line.
"""
import os, sys, json, collections
from fractions import Fraction as Fr
from math import ceil
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from common import load_q

MS = [np.array(m) for m in ([[1, 0], [0, 1]], [[1, 0], [0, -1]], [[-1, 0], [0, 1]], [[-1, 0], [0, -1]],
                            [[0, 1], [1, 0]], [[0, 1], [-1, 0]], [[0, -1], [1, 0]], [[0, -1], [-1, 0]])]


def congr(M, A):
    return [[sum(M[k][i] * A[k][l] * M[l][j] for k in range(2) for l in range(2)) for j in range(2)] for i in range(2)]


def classify(A):
    B = [[A[0] - 1, A[2]], [A[2], A[1] - 1]]
    out = []
    for M in MS:
        Mi = np.round(np.linalg.inv(M)).astype(int)
        C = congr(Mi, B)
        a, c, b = C[0][0], C[0][1], C[1][1]
        if b == 0 and a > 0 and (1 / a).denominator == 1:
            q2 = int(1 / a); q = int(round(q2 ** 0.5))
            if q * q == q2 and (c * q).denominator == 1 and __import__("math").gcd(int(c * q), q) == 1:
                out.append(("ford", (int(c * q), q), M))
        for k in range(1, 60):
            if (a, c, b) == (Fr(k, 2 * (k + 1)), Fr(1, 2), Fr(1 - k, 2 * k)):
                out.append(("diamond", k, M))
    return out


def parents(p, q):
    for q1 in range(1, q):
        if (1 + p * q1) % q == 0:
            p1 = (1 + p * q1) // q
            return (p1, q1), (p - p1, q - q1)
    raise ValueError


_cache = {}
def g_square(p, q):
    """LPS g_pq on [0, q]^2 (dict), checking consistency of the five prescriptions."""
    if (p, q) in _cache: return _cache[(p, q)]
    vals = {}
    def put(x, v):
        if x in vals and vals[x] != v: raise AssertionError(("inconsistent", p, q, x, vals[x], v))
        vals[x] = v
    if q == 1:
        for x1 in range(2):
            for x2 in range(2):
                put((x1, x2), x1 * (x1 - 1) // 2 + p * x1 * x2)
    else:
        (p1, q1), (p2, q2) = parents(p, q)
        for x1 in range(q + 1):
            for x2 in range(q + 1):
                if not (2 <= x1 <= q - 2 and 2 <= x2 <= q - 2):
                    put((x1, x2), -((-p * x1 * x2) // q))   # ceil
        G1 = g_square(p1, q1); G2 = g_square(p2, q2)
        for x1 in range(0, q1 + 1):
            for x2 in range(0, q1 + 1):
                put((x1, x2), G1[(x1, x2)])
        for x1 in range(q2, q + 1):
            for x2 in range(q2, q + 1):
                put((x1, x2), G1[(x1 - q2, x2 - q2)] + p2 * x1 + p2 * x2 - p2 * q2 + 1)
        for x1 in range(q1, q + 1):
            for x2 in range(0, q2 + 1):
                put((x1, x2), G2[(x1 - q1, x2)] + p1 * x2)
        for x1 in range(0, q2 + 1):
            for x2 in range(q1, q + 1):
                put((x1, x2), G2[(x1, x2 - q1)] + p1 * x1)
        assert len(vals) == (q + 1) ** 2, ("not covered", p, q, len(vals))
    _cache[(p, q)] = vals
    return vals


def ford_lap(p, q):
    """Delta g_pq on the fundamental box [0, q-1]^2 (dict), via the lattice rules."""
    if q == 1:
        q1, p1, q2, p2 = 0, 1, 1, p - 1   # unused for q = 1 (handled directly below)
    sq = g_square(p, q)
    if q == 1:
        f = lambda x1, x2: x1 * (x1 - 1) // 2 + p * x1 * x2
        return {(0, 0): f(1, 0) + f(-1, 0) + f(0, 1) + f(0, -1) - 4 * f(0, 0)}
    (p1, q1), (p2, q2) = parents(p, q)
    def g(x1, x2):
        # move into [0, q]^2 using the rules (x2 by (0, -q) steps after fixing x1 by (q, q1) steps)
        acc = 0
        while x1 < 0:   # x = y - (q, q1)  =>  g(x) = g(y) - [(p1, p).x + q1 p]
            y1, y2 = x1 + q, x2 + q1
            acc -= p1 * x1 + p * x2 + q1 * p
            x1, x2 = y1, y2
        while x1 > q:
            y1, y2 = x1 - q, x2 - q1   # x = y + (q, q1)
            acc += p1 * y1 + p * y2 + q1 * p
            x1, x2 = y1, y2
        while x2 < 0:   # x = y + (0, -q)
            y1, y2 = x1, x2 + q
            acc += -p * y1
            x1, x2 = y1, y2
        while x2 > q:   # x = y - (0, -q) i.e. y = x + (0, -q): g(y) = g(x) - p x1  => g(x) = g(y) + p x1
            y1, y2 = x1, x2 - q
            acc += p * x1
            x1, x2 = y1, y2
        return sq[(x1, x2)] + acc
    return {(x1, x2): g(x1 + 1, x2) + g(x1 - 1, x2) + g(x1, x2 + 1) + g(x1, x2 - 1) - 4 * g(x1, x2)
            for x1 in range(q) for x2 in range(q)}, (lambda v: v)


def diamond_lap(k):
    def lap(x1, x2):
        # reduce into T_k: T_k covers a residue system; search small lattice combos
        for m in range(-6, 7):
            for n in range(-6, 7):
                y1 = x1 + m * (k + 1); y2 = x2 + m * k - 2 * k * n
                if max(abs(y1), abs(y2 - k), abs(y1) + abs(y2 - k) - 1) <= k:
                    if abs(y1) + abs(y2 - k) <= k - 1:
                        return (-1) ** ((y1 + y2) % 2) - (1 if y1 == 0 else 0)
                    return 1
        raise ValueError
    return lap


def main():
    W = int(sys.argv[1])
    Z = load(W); Hq, Wq, H = Z["Hq"], Z["Wq"], Z["H"]
    eq, Uq, _ = load_q(W)
    def e(r, c):
        rr = r if r < Hq else H - 1 - r
        cc = c if c < Wq else W - 1 - c
        return int(eq[rr, cc])
    res = []; seen = {}
    cnt = collections.Counter()
    for P in sorted(Z["patches"], key=lambda P: -len(P.ys)):
        if P.A in seen: continue
        cls = classify(P.A)
        if not cls:
            continue
        seen[P.A] = True
        # compare on the torus: the patch's own periodic Laplacian pattern (from its fundamental box at the seed)
        la, lb, ld = P.lat
        sy, sx = P.seed
        pat = {}
        for i_ in range(la):
            for j_ in range(ld):
                r_, c_ = sy + i_, sx + j_
                q_ = r_ % la; kk = (r_ - q_) // la
                pat[(q_, (c_ - kk * lb) % ld)] = e(r_, c_)
        def eP(r_, c_, la=la, lb=lb, ld=ld, pat=pat):
            q_ = r_ % la; kk = (r_ - q_) // la
            return pat[(q_, (c_ - kk * lb) % ld)]
        y0, x0 = 0, 0
        found = None
        for kind, param, M in cls:
            if kind == "ford":
                p, q = param
                if q > 40: continue
                L = ford_lap(p, q)
                if q == 1: L = L
                else: L = L[0]
                box = [(x1, x2) for x1 in range(q) for x2 in range(q)]
                lapf = lambda x1, x2, L=L, q=q: L[(x1 % q, x2 % q)] if q == 1 else None
                eL = {x: L[x] + 2 for x in box}
                per = q
                shifts = [(s1, s2) for s1 in range(q) for s2 in range(q)]
            else:
                k = param; lap = diamond_lap(k)
                box = [(x1, x2) for x1 in range(k + 1) for x2 in range(2 * k)]
                eL = {x: lap(*x) + 2 for x in box}
                shifts = [(s1, s2) for s1 in range(k + 1) for s2 in range(2 * k)]
            for s in shifts:
                def eo(x):
                    v = M @ np.array([x[0] + s[0], x[1] + s[1]])
                    return eP(y0 + int(v[1]), x0 + int(v[0]))
                if all(eo(x) == eL[x] for x in box):
                    found = (kind, param, M.tolist(), s); break
            if found: break
        row = dict(A=[str(x) for x in P.A], cells=len(P.ys), lat=P.lat,
                   candidates=[(k, p) for k, p, _ in cls], match=found is not None,
                   kind=found[0] if found else None, param=found[1] if found else None, M=found[2] if found else None)
        res.append(row)
        cnt["tested"] += 1; cnt["matched"] += row["match"]
        if not row["match"]: print("NO MATCH", row)
    print(W, dict(cnt), "Hessians with no Ford/diamond representation (not tested):",
          len({P.A for P in Z["patches"]}) - cnt["tested"])
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"lps_match_{W}.json"), "w"), indent=0)


if __name__ == "__main__":
    main()
