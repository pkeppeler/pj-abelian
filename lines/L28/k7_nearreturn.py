"""PREREG_K7_3.md near-return test (measurement). usage: python3 k7_nearreturn.py"""
import math
import numpy as np
from common import load_c
c = load_c(); W = np.arange(200, max(c) + 1); C = np.array([c[w] for w in W])
h = 0.68139706993302407; be = math.sqrt(0.5 - h * h); L = W + 1
phi = (h * L) % 1; psi = (be * L) % 1; k = C - np.floor(h * L).astype(np.int64)
tor = lambda a: np.minimum(np.abs(a) % 1, 1 - np.abs(a) % 1)
res = {}
for par in (0, 1):
    m = W % 2 == par
    p, q, kk, ww = phi[m], psi[m], k[m], W[m]
    d = np.hypot(tor(p[:, None] - p[None, :]), tor(q[:, None] - q[None, :]))
    iu = np.triu_indices(len(p), 1)
    dd = d[iu]; dis = (kk[:, None] != kk[None, :])[iu]; dW = np.abs(ww[:, None] - ww[None, :])[iu]
    for delta in (0.04, 0.02, 0.01, 0.005):
        s = dd < delta
        a = res.setdefault(delta, [0, 0, {}])
        a[0] += s.sum(); a[1] += dis[s].sum()
        for x in dW[s]: a[2][int(x)] = a[2].get(int(x), 0) + 1
for delta in (0.04, 0.02, 0.01, 0.005):
    n, nd, dws = res[delta]
    top = sorted(dws.items(), key=lambda t: -t[1])[:4]
    print('delta %.3f: pairs %6d, disagreeing %5d, D = %.4f; most common W\'-W: %s' % (delta, n, nd, nd / n if n else float('nan'), top))
n5 = res[0.005][0]
r = (res[0.005][1] / res[0.005][0]) / (res[0.04][1] / res[0.04][0]) if n5 else float('nan')
verdict = 'INCONCLUSIVE (too few pairs)' if n5 < 30 else ('PASS' if r <= 0.35 else ('FAIL' if r >= 0.7 else 'INCONCLUSIVE'))
print('D(0.005)/D(0.04) = %.3f -> %s' % (r, verdict))
