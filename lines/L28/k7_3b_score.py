"""Scores K7-3b and K7-3b' (PREREG_K7_3.md). usage: python3 k7_3b_score.py [Wnew=3500]"""
import math, sys
from common import load_c
c = load_c(); Wn = int(sys.argv[1]) if len(sys.argv) > 1 else 3500
assert all(w in c for w in range(200, Wn + 1)), 'range not contiguous'
h = 0.68139706993302407; be = math.sqrt(0.5 - h * h); tor = lambda a: min(a % 1, 1 - a % 1)
k = {W: c[W] - math.floor(h * (W + 1)) for W in range(200, Wn + 1)}
tot = [0, 0]; new = [0, 0]
for s in range(2, Wn - 200, 2):
    d = math.hypot(tor(h * s), tor(be * s))
    if d >= 0.025 or Wn - 200 - s + 1 < 100: continue
    for W in range(200, Wn + 1 - s):
        x = k[W] != k[W + s]
        tot[0] += 1; tot[1] += x
        if W + s > 3002: new[0] += 1; new[1] += x
    print('shift s=%d |d|=%.4f' % (s, d))
def verdict(n, x, need):
    if n < need: return 'INCONCLUSIVE (pairs)'
    r = x / n
    return 'FAIL for K7_2' if r >= 0.03 else ('consistent with K7_2' if r <= 0.015 else 'INCONCLUSIVE')
print("K7-3b  (as worded, includes seen pairs): %d pairs, %d disagree, rate %.4f -> %s" % (tot[0], tot[1], tot[1] / tot[0], verdict(tot[0], tot[1], 500)))
print("K7-3b' (PRIMARY, pairs touching W > 3002): %d pairs, %d disagree, rate %.4f -> %s" % (new[0], new[1], new[1] / new[0], verdict(new[0], new[1], 500)))
