"""Shared loader for the anatomy analysis (post hoc EDA; W <= 3800 only; never reads scratchpad/table)."""
import gzip, json, math, os, sys
from fractions import Fraction as F
import numpy as np
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
T = lambda n: n * (n + 1) // 2

def load_cw():
    rows = {}
    with open(REPO + '/lines/L28/data/c_W.tsv') as f:
        hdr = f.readline().split()
        for line in f:
            p = line.split()
            rows[int(p[0])] = dict(zip(hdr, map(int, p)))
    return rows

def load_l16():
    rows = {}
    for line in open(REPO + '/lines/L16/cW.tsv'):
        if line.startswith('#') or line.startswith('W'): continue
        p = line.split()
        if '-' in p[2:]: continue
        rows[int(p[0])] = dict(zip(['W', 'c', 'MY', 'b', 'ydef', 'pdef', 's0'], map(int, p)))
    return rows

def load_l31():
    rows = {}; hdr = None
    for line in open(REPO + '/lines/L31/data/table.tsv'):
        if line.startswith('#'): continue
        p = line.rstrip('\n').split('\t')
        if hdr is None: hdr = p; continue
        rows[int(p[0])] = {k: (None if v == '-' else int(v)) for k, v in zip(hdr, p)}
    return rows

# exact h, beta enclosures: tau root of 2t^3 - t^2 - 3t - 2
def _root(poly, lo, hi, bits=200):
    lo, hi = F(lo), F(hi)
    s = poly(lo) < 0
    assert (poly(hi) < 0) != s
    while hi - lo > F(1, 2 ** bits):
        m = (lo + hi) / 2
        if (poly(m) < 0) == s: lo = m
        else: hi = m
    return lo, hi
TAU = _root(lambda t: 2 * t ** 3 - t * t - 3 * t - 2, F(17, 10), F(18, 10))
tau_f = float((TAU[0] + TAU[1]) / 2)
# use the midpoint rational (error < 2^-200) as "exact" for all sign decisions at our sizes, with a guard
tauQ = (TAU[0] + TAU[1]) / 2
hQ = (-21 + 2 * tauQ + 12 * tauQ ** 2) / 26
betaQ = (1 + 16 * tauQ - 8 * tauQ ** 2) / 26
h = float(hQ); beta = float(betaQ)
assert abs(h - 0.681397069933) < 1e-11 and abs(beta - 0.188939231200) < 1e-11

def triroot(n):
    """real t >= 0 with t(t+1)/2 = n"""
    return math.sqrt(2 * n + 0.25) - 0.5

def gxc(W):
    xc = W // 2 + 1
    return xc * (W + 1 - xc)

def frac(x): return x - math.floor(x)
