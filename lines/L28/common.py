"""Shared exact-arithmetic helpers for L28 (no floats anywhere in decisions).

* load_c(path): {W: c} from data/c_W.tsv (columns W, c, MY, ...).
* H_ENC: rational enclosure (lo, hi) of h, where 2h is the unique root of p(x) = 13x^3 + 23x^2 - 21x - 47 in
  [1.36, 1.37]. Certified here by sign change plus p' > 0 on the interval (p' = 39x^2 + 46x - 21 > 0 for x > 0.4).
"""
from fractions import Fraction as F
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data', 'c_W.tsv')


def load_table(path=DATA):
    rows = {}
    with open(path) as f:
        hdr = f.readline().rstrip('\n').split('\t')
        for line in f:
            p = line.rstrip('\n').split('\t')
            rows[int(p[0])] = dict(zip(hdr, (int(x) for x in p)))
    return rows


def load_c(path=DATA):
    return {W: r['c'] for W, r in load_table(path).items()}


def p2h(x):
    return 13 * x ** 3 + 23 * x ** 2 - 21 * x - 47


def h_enclosure(bits=120):
    lo, hi = F(136, 100), F(137, 100)
    assert p2h(lo) < 0 < p2h(hi)
    # p' = 39x^2 + 46x - 21 > 0 on [1.36, 1.37] (its roots are < 0.4), so the root is unique there.
    assert 39 * lo ** 2 + 46 * lo - 21 > 0
    while hi - lo > F(1, 2 ** bits):
        mid = (lo + hi) / 2
        if p2h(mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo / 2, hi / 2      # enclosure of h


H_ENC = h_enclosure()


def sign_lin(k, n, enc=H_ENC):
    """Exact sign of k - n*h (k, n integers), using the enclosure; raises if undecided (never at our sizes:
    k - n h != 0 for n != 0 since h is irrational; |n| <= 10^6 and the enclosure is 2^-121 wide)."""
    lo, hi = enc
    a, b = (k - n * hi, k - n * lo) if n >= 0 else (k - n * lo, k - n * hi)
    if a > 0:
        return 1
    if b < 0:
        return -1
    if n == 0 and k == 0:
        return 0
    raise ValueError('enclosure too coarse')


P = 2147483647   # 2^31 - 1, prime; products < 2^62 fit in int64 exactly


def rank_mod_p(M):
    A = np.array(M, dtype=np.int64) % P
    n, m = A.shape; r = 0
    for col in range(m):
        piv = np.nonzero(A[r:, col])[0]
        if len(piv) == 0: continue
        p = r + piv[0]
        if p != r: A[[r, p]] = A[[p, r]]
        inv = pow(int(A[r, col]), P - 2, P)
        A[r] = (A[r] * inv) % P
        rows = np.nonzero(A[:, col])[0]; rows = rows[rows != r]
        if len(rows):
            f = A[rows, col][:, None]
            A[rows] = (A[rows] - (f * A[r][None, :]) % P) % P
        r += 1
        if r == n: break
    return r


def root_enclosure(poly, lo, hi, bits=120):
    """Bisection enclosure of the unique root of an increasing polynomial on [lo, hi] (caller certifies monotonicity)."""
    lo, hi = F(lo), F(hi)
    assert poly(lo) < 0 < poly(hi)
    while hi - lo > F(1, 2 ** bits):
        mid = (lo + hi) / 2
        if poly(mid) < 0: lo = mid
        else: hi = mid
    return lo, hi


# beta = sqrt(1/2 - h^2) = root of 104x^3 + 60x^2 + 22x - 7 (check_beta_field.py); derivative > 0 for x > 0.
BETA_ENC = root_enclosure(lambda x: 104 * x ** 3 + 60 * x ** 2 + 22 * x - 7, F(18, 100), F(19, 100))


def lin_enclosure(a, b):
    """Enclosure of a*h + b*beta (a, b integers)."""
    hl, hh = H_ENC; bl, bh = BETA_ENC
    xs = [a * hl, a * hh]; ys = [b * bl, b * bh]
    return min(xs) + min(ys), max(xs) + max(ys)


def frac_order(Ws, enc):
    """Exact ordering of {t W} for W in Ws (t in enclosure enc, t irrational). Returns (order, floor dict).
    Certified: floors agree at both enclosure ends and adjacent enclosures of {tW} are disjoint."""
    lo, hi = enc
    fl = {}; iv = {}
    for W in Ws:
        a, b = (lo * W).__floor__(), (hi * W).__floor__()
        assert a == b, 'floor undecided'
        fl[W] = a; iv[W] = (lo * W - a, hi * W - a)
    order = sorted(Ws, key=lambda W: iv[W][0])
    for A, B in zip(order, order[1:]):
        assert iv[A][1] < iv[B][0], 'order undecided'
    return order, fl
