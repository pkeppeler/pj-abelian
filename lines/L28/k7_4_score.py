"""Scores PREREG_K7_4.md. usage: python3 k7_4_score.py"""
import math
from common import load_table
t = load_table()
assert all(w in t for w in range(200, 3801)), 'range not contiguous'
h = 0.68139706993302407
T = lambda n: n * (n + 1) // 2
def y(W):
    r = t[W]; MY = r['MY']; b = (math.isqrt(8 * MY + 1) - 1) // 2
    while T(b) < MY: b += 1
    return (r['ydef'] / b) if r['ydef'] > 0 else 0.0, r['ydef'] > 0
k = lambda W: t[W]['c'] - math.floor(h * (W + 1))
n = bad = cdis = 0
for s in (1720, 1990, 2784, 3054):
    for W2 in range(3501, 3801):
        W = W2 - s
        if W < 200: continue
        (y1, d1), (y2, d2) = y(W), y(W2)
        n += 1; bad += (d1 != d2) or abs(y1 - y2) > 0.1; cdis += k(W) != k(W2)
F = bad / n
print('pairs %d, F = %.4f -> %s' % (n, F, 'PASS (H supported)' if F <= 0.2 else ('FAIL' if F >= 0.5 else 'INCONCLUSIVE')))
print('c-disagreement rate on the same pairs (no decision): %.4f' % (cdis / n))
