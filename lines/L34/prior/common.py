"""Shared helpers for the exploratory prior analysis (reads repo data read-only; writes nothing to the repo)."""
import sys, math
sys.dont_write_bytecode = True
from fractions import Fraction as F
import numpy as np
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'L28', 'data', 'c_W.tsv')
WLO, WHI = 200, 3800

def load_c():
    c = {}
    with open(DATA) as f:
        f.readline()
        for line in f:
            p = line.split('\t'); c[int(p[0])] = int(p[1])
    return c

def cubic_root(coefs, lo, hi, bits=200):
    """root of integer polynomial (descending coefs) in [lo,hi] by exact bisection (sign change assumed)."""
    def p(x): 
        v = F(0)
        for a in coefs: v = v * x + a
        return v
    lo, hi = F(lo), F(hi); slo = p(lo) > 0
    assert (p(lo) > 0) != (p(hi) > 0)
    while hi - lo > F(1, 2**bits):
        mid = (lo + hi) / 2
        if (p(mid) > 0) == slo: lo = mid
        else: hi = mid
    return lo, hi
# 2h root of 13x^3+23x^2-21x-47 in [1.36,1.37]; tau root of 2t^3-t^2-3t-2 in [1.7,1.72]
_l, _h = cubic_root([13, 23, -21, -47], F(136, 100), F(137, 100)); H_LO, H_HI = _l / 2, _h / 2
T_LO, T_HI = cubic_root([2, -1, -3, -2], F(17, 10), F(172, 100))
H = float(H_LO); TAU = float(T_LO)
BETA_F = (1 + 16 * T_LO - 8 * T_LO**2) / 26      # rational approx to 2^-190 (monotone pieces not needed at this precision)
BETA = float(BETA_F)

def floor_hL(L):
    a, b = math.floor(H_LO * L), math.floor(H_HI * L)
    assert a == b
    return a

def frac_exact(xF, L):
    v = xF * L
    return float(v - math.floor(v))

def tribonacci(n):
    """prefix of length n of the Tribonacci fixed point 0->01, 1->02, 2->0 (letters 0,1,2)."""
    w = [0]
    sub = {0: [0, 1], 1: [0, 2], 2: [0]}
    while len(w) < n:
        w = [y for x in w for y in sub[x]]
    return np.array(w[:n], dtype=np.int8)

def subK(n):
    """calibration: prefix of the fixed point of 0->00001, 1->02, 2->0000. Incidence matrix = companion matrix of
    x^3 - 4x^2 - x - 4, the minimal polynomial of 2 tau + 1 = 4.4296 (smallest Pisot integer of K, non-unit, norm 4)."""
    w = [0]
    sub = {0: [0, 0, 0, 0, 1], 1: [0, 2], 2: [0, 0, 0, 0]}
    while len(w) < n:
        w = [y for x in w for y in sub[x]]
    return np.array(w[:n], dtype=np.int8)

def words(seed=0):
    """dict name -> int8 array indexed by W (index 0 unused, valid W = 1..3800; u(W)=c(W)-c(W-1) with c(0)=0)."""
    c = load_c(); N = max(c)
    assert sorted(c) == list(range(1, N + 1)) and N == 3800
    carr = np.zeros(N + 1, dtype=np.int64)
    for W, v in c.items(): carr[W] = v
    out = {}
    u = np.zeros(N + 1, dtype=np.int8); u[1:] = carr[1:] - carr[:-1]
    out['u'] = u
    fl = np.array([floor_hL(W + 1) for W in range(0, N + 1)], dtype=np.int64)   # floor(h(W+1)), W = 0..N
    k = (carr - fl).astype(np.int8); k[0] = 0
    out['k'] = k
    st = np.zeros(N + 1, dtype=np.int8); st[1:] = fl[1:] - fl[:-1]
    out['sturm'] = st
    phi = np.array([frac_exact(H_LO, W + 1) for W in range(0, N + 1)])
    psi = np.array([frac_exact(BETA_F, W + 1) for W in range(0, N + 1)])
    hL = H * np.arange(1, N + 2)
    def torus(a, b, par=0.0):
        cn = np.floor(hL + a * psi + b + par * (np.arange(0, N + 1) % 2)).astype(np.int64)
        t = np.zeros(N + 1, dtype=np.int64); t[1:] = cn[1:] - cn[:-1]
        return t, cn
    def torus2(pe, po):
        W = np.arange(0, N + 1); ev = (W % 2 == 0)
        cn = np.where(ev, np.floor(hL + pe[0] * psi + pe[1]), np.floor(hL + po[0] * psi + po[1])).astype(np.int64)
        t = np.zeros(N + 1, dtype=np.int64); t[1:] = cn[1:] - cn[:-1]
        return t, cn
    # polygon-window 2-torus codings c_null = floor(h L + a {beta L} + b); A, B parity-free, C parity-dependent.
    # A and C are tuned (post hoc) so that k_null = c_null - floor(hL) has roughly the letter statistics of the real k.
    specs = {'torusA': ((-0.35, 0.07), (-0.35, 0.07)), 'torusB': ((0.6, 0.15), (0.6, 0.15)), 'torusC': ((-0.4, 0.02), (-0.25, 0.1))}
    for nm, (pe, po) in specs.items():
        t, cn = torus2(pe, po)
        out[nm] = t.astype(np.int8); out[nm + '_k'] = (cn - fl).astype(np.int8)
    sk = subK(N)
    out['subK'] = np.concatenate([[0], sk]).astype(np.int8)
    sb = (sk == 0).astype(np.int8); out['subK_bin'] = np.concatenate([[0], sb]).astype(np.int8)   # letter 0 -> 1, letters 1,2 -> 0
    out['trib'] = np.concatenate([[0], tribonacci(N)]).astype(np.int8)
    tb = out['trib'].copy(); tb[tb == 2] = 1; tb = 1 - tb; tb[0] = 0     # binary coding: letter 0 -> 1, letters 1,2 -> 0
    out['trib_bin'] = tb.astype(np.int8)
    return out, carr, fl, phi, psi

def markov_like(u, lo, hi, rng, order=1):
    """random word on [lo,hi] from the order-`order` Markov chain fitted to u[lo..hi] (preserves 1..order+1 block stats in expectation)."""
    seg = u[lo:hi + 1]
    from collections import Counter, defaultdict
    trans = defaultdict(Counter)
    for i in range(order, len(seg)):
        trans[tuple(seg[i - order:i])][int(seg[i])] += 1
    i0 = rng.integers(0, len(seg) - order)
    state = tuple(seg[i0:i0 + order]); outw = list(state)
    while len(outw) < len(seg):
        cnt = trans.get(state)
        if not cnt:
            i0 = rng.integers(0, len(seg) - order); state = tuple(seg[i0:i0 + order]); continue
        ks = list(cnt.keys()); ps = np.array([cnt[x] for x in ks], dtype=float); ps /= ps.sum()
        nx = ks[rng.choice(len(ks), p=ps)]
        outw.append(nx); state = tuple(outw[-order:])
    full = np.zeros(len(u), dtype=np.int8); full[lo:hi + 1] = outw
    return full
