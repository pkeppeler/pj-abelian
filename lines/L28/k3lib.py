"""Exact stencil lemma used for K3 (shared by gen_k3.py and check_k3.py).

Lemma (St) [proved]. Let f_1..f_q be real functions and w_0..w_k integers, not all zero, at points X_0..X_k with
sum_i w_i f_j(X_i) = 0 for every j. Put pos = sum_{w_i > 0} w_i, neg = sum_{w_i < 0} |w_i|. If c(X) = floor(F(X)) with
F in span(f_j), then  -pos < sum_i w_i c(X_i) < neg.
Proof: c <= F < c + 1. sum_i w_i c(X_i) <= sum_{w>0} w F - sum_{w<0} |w| c < sum_{w>0} w F - sum_{w<0} |w| (F - 1)
= sum w F + neg = neg; the other side is symmetric.  So |sum w c| out of (-pos, neg) excludes every such F.
"""
from fractions import Fraction as Fr
from math import comb, lcm


def poly_stencil(d):
    """(d+1)-th forward difference: weights for X, X+s, ..., X+(d+1)s; annihilates polynomials of degree <= d."""
    return [(-1) ** (d + 1 - k) * comb(d + 1, k) for k in range(d + 2)]


def null_weights(funcs, X):
    """Integer weights w (len(X) = len(funcs) + 1) with sum w_i f(X_i) = 0 for all f, by exact elimination."""
    n = len(X); q = len(funcs)
    A = [[Fr(f(x)) for x in X] for f in funcs]          # q x n
    # reduced row echelon
    piv = []; r = 0
    for col in range(n):
        p = next((i for i in range(r, q) if A[i][col] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][col]; A[r] = [a / pv for a in A[r]]
        for i in range(q):
            if i != r and A[i][col] != 0:
                fct = A[i][col]; A[i] = [a - fct * b for a, b in zip(A[i], A[r])]
        piv.append(col); r += 1
        if r == q: break
    free = [j for j in range(n) if j not in piv]
    assert len(free) == 1
    fj = free[0]
    w = [Fr(0)] * n; w[fj] = Fr(1)
    for i, col in enumerate(piv): w[col] = -A[i][fj]
    den = lcm(*[x.denominator for x in w])
    return [int(x * den) for x in w]


FAMILIES = {
    'poly1': [lambda x: 1, lambda x: x],
    'poly2': [lambda x: 1, lambda x: x, lambda x: x * x],
    'poly3': [lambda x: 1, lambda x: x, lambda x: x ** 2, lambda x: x ** 3],
    'poly4': [lambda x: 1, lambda x: x, lambda x: x ** 2, lambda x: x ** 3, lambda x: x ** 4],
    'lin_inv': [lambda x: 1, lambda x: x, lambda x: Fr(1, x)],
}


def verify(c, fam, X, w=None):
    """Recompute exact null weights from the family on points X and check the lemma's exclusion. Returns (ok, S, pos, neg)."""
    funcs = FAMILIES[fam]
    if w is None:
        w = null_weights(funcs, X)
    for f in funcs:
        assert sum(wi * Fr(f(x)) for wi, x in zip(w, X)) == 0
    S = sum(wi * c[x] for wi, x in zip(w, X))
    pos = sum(wi for wi in w if wi > 0); neg = -sum(wi for wi in w if wi < 0)
    return (S >= neg or S <= -pos), S, pos, neg
