"""Scores PREREG_K7.md on data/c_W.tsv (test range W >= 1365). Floats are fine here: this is a measurement, not a
certificate. usage: python3 score_prereg_k7.py [Wlo=1365] [Whi=max]"""
import sys, math
import numpy as np
from common import load_table

t = load_table()
Wlo = int(sys.argv[1]) if len(sys.argv) > 1 else 1365
Whi = int(sys.argv[2]) if len(sys.argv) > 2 else max(t)
h = 0.68139706993302407; be = math.sqrt(0.5 - h * h)
W = np.array([w for w in sorted(t) if Wlo <= w <= Whi])
assert len(W) == Whi - Wlo + 1, 'test range not contiguous'
c = np.array([t[w]['c'] for w in W]); L = W + 1
phi = (h * L) % 1; k = c - np.floor(h * L).astype(np.int64)
res = np.zeros(len(W))
for par in (0, 1):
    for b in range(40):
        m = (W % 2 == par) & (np.floor(phi * 40) == b)
        if m.any(): res[m] = k[m] - k[m].mean()
th = np.arange(0, 0.5 + 1e-12, 1e-5)
P = np.zeros_like(th)
for i in range(0, len(th), 4000):
    P[i:i + 4000] = np.abs(np.exp(2j * np.pi * np.outer(th[i:i + 4000], W)) @ res) ** 2 / len(W)
# local maxima, greedy separation > 0.002
loc = [i for i in range(1, len(th) - 1) if P[i] >= P[i - 1] and P[i] >= P[i + 1]]
if P[0] >= P[1]: loc.append(0)
if P[-1] >= P[-2]: loc.append(len(th) - 1)
loc.sort(key=lambda i: -P[i])
peaks = []
for i in loc:
    if all(abs(th[i] - th[j]) > 0.002 for j in peaks): peaks.append(i)
    if len(peaks) == 10: break
fold = lambda x: min(x % 1, 1 - x % 1)
S7 = [fold(x) for x in (h + be + .5, 2 * h + be + .5, 3 * h + be, 4 * h + be, be, .5 - be, h - be)]
mod = sorted({fold(a * h + b * be + e / 2) for a in range(-4, 5) for b in range(-4, 5) for e in (0, 1) if abs(a) + abs(b) <= 4})
print('test range W = %d..%d (N = %d), mean P = %.4f' % (Wlo, Whi, len(W), P.mean()))
hit1 = hit2 = 0
for r, i in enumerate(peaks):
    d7 = min(abs(th[i] - s) for s in S7); dm = min(abs(th[i] - s) for s in mod)
    if r < 5: hit1 += d7 <= 5e-4
    hit2 += dm <= 5e-4
    print('  #%2d theta = %.5f  P = %.3f  dist to S7 = %.5f  dist to module(|a|+|b|<=4) = %.5f' % (r + 1, th[i], P[i], d7, dm))
print('T1: %d of top 5 within 5e-4 of S7 -> %s' % (hit1, 'PASS' if hit1 >= 3 else 'FAIL'))
mod5 = sorted({fold(a * h + b * be + e / 2) for a in range(-5, 6) for b in range(-5, 6) for e in (0, 1) if abs(a) + abs(b) <= 5})
hit3 = sum(min(abs(th[i] - s) for s in mod5) <= 5e-4 for i in peaks[:6])
print('T2: %d of top 10 within 5e-4 of the module -> %s' % (hit2, 'PASS' if hit2 == 10 else 'FAIL'))
print('T3: %d of top 6 within 5e-4 of the module(|a|+|b|<=5) -> %s' % (hit3, 'PASS' if hit3 == 6 else 'FAIL'))
