"""Scores PREREG_K7_2.md (measurement; floats). usage: python3 score_prereg_k7_2.py"""
import math, re, os
import numpy as np
from common import load_c, load_table, HERE
h = 0.68139706993302407; be = math.sqrt(0.5 - h * h)
c = load_c(); Wtr = np.arange(200, 2964); Ctr = np.array([c[w] for w in Wtr])
test = {}
for line in open(os.path.join(HERE, '..', 'L16', 'switch_rows_verified.md')):
    m = re.match(r'\| (\d+) \| \d+ \| [^|]+ \| (\d+) \|', line)
    if m and int(m.group(1)) > 2963: test[int(m.group(1))] = int(m.group(2))
for W, r in load_table(os.path.join(HERE, 'data', 'c_W_4779_4830.tsv')).items(): test[W] = r['c']
test[19200] = 13083; test[24000] = 16354
feat = lambda W: (((W + 1) * h) % 1, ((W + 1) * be) % 1)
k = lambda W, cc: cc - math.floor(h * (W + 1))
P = np.array([feat(w) for w in Wtr]); K = np.array([k(w, cc) for w, cc in zip(Wtr, Ctr)])
tor = lambda a: np.minimum(np.abs(a) % 1, 1 - np.abs(a) % 1)
err2 = err1 = 0
for W, cc in sorted(test.items()):
    f = feat(W); same = (Wtr % 2 == W % 2)
    d2 = np.where(same, np.hypot(tor(P[:, 0] - f[0]), tor(P[:, 1] - f[1]) / 3), 9)
    d1 = np.where(same, tor(P[:, 0] - f[0]), 9)
    p2 = np.bincount(K[np.argsort(d2)[:5]] + 2).argmax() - 2; p1 = np.bincount(K[np.argsort(d1)[:5]] + 2).argmax() - 2
    kk = k(W, cc); err2 += p2 != kk; err1 += p1 != kk
n = len(test)
print('test widths: %d (W = %d..%d)' % (n, min(test), max(test)))
print('2-D predictor errors %d (%.3f), phi-only baseline errors %d (%.3f)' % (err2, err2 / n, err1, err1 / n))
print('T4:', 'PASS' if err2 / n <= 0.06 and err2 <= err1 else 'FAIL')
