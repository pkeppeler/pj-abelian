"""K6: 2-automatic / 2-regular corrections. Exact recomputation (integers, Fractions for h); prints the bounds.

(a) Correction class: c(W) = floor(hW + b) + e(W), b real, e 2-automatic (equivalently, since e is bounded, 2-regular:
    Allouche-Shallit Thm 16.1.5). The 2-kernel of e is {n -> e(2^k n + r) : k >= 0, 0 <= r < 2^k}; its size is the
    number of states of the minimal DFAO reading W least-significant digit first [Allouche-Shallit Thm 6.6.2 and
    sec. 6.6]. Lemma (K) [proved]: kernel elements whose restrictions to a common index set n = 1..n1 differ are
    distinct, so #distinct restricted vectors is a lower bound on the kernel size. For an msd-first DFAO with t states
    and output alphabet A, every kernel element is tau o f o delta(q0, [n]) with f: Q -> Q, so kernel <= |A|^t.
    b only matters through which W have {hW} >= 1 - {b}: N+1 classes for N widths, all enumerated here, ordered
    exactly by {hW} (adjacent comparisons certified with the rational enclosure of h).
(b) c itself 2-regular of rank <= s: the Q-span of the kernel restricted to n = 1..n1 has rank >= rank of the matrix
    of restricted kernel vectors (rank computed mod p; rank mod p <= rank over Q).
usage: python3 check_k6.py [W0=1] [base=2]
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from common import load_c, H_ENC, sign_lin, rank_mod_p

c = load_c(); Wmax = max(c)
W0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1
KB = int(sys.argv[2]) if len(sys.argv) > 2 else 2
Ws = list(range(W0, Wmax + 1))
lo, hi = H_ENC
fl = {}
for W in Ws:
    a, b = (lo * W).__floor__(), (hi * W).__floor__()
    assert a == b
    fl[W] = a
order = sorted(Ws, key=lambda W: lo * W - fl[W], reverse=True)       # descending {hW}
for A, B in zip(order, order[1:]):     # certify {hA} > {hB}: h(A-B) - (fA - fB) > 0
    assert sign_lin(fl[A] - fl[B], A - B) < 0
rank = {W: i for i, W in enumerate(order)}
print('exact order of {hW} for W in [%d, %d] certified (%d adjacent comparisons)' % (W0, Wmax, len(order) - 1))

base = np.zeros(Wmax + 1, dtype=np.int64); rk = np.full(Wmax + 1, 10 ** 9, dtype=np.int64)
for W in Ws: base[W] = c[W] - fl[W]; rk[W] = rank[W]


def designs():
    out = []
    for K in range(2, 12):
        n1 = (Wmax + 1) // KB ** K - 1        # need B^k n + r <= Wmax for n <= n1, all k <= K, r < B^k
        if n1 < 2: break
        nlo = max(1, -(-W0 // 1))           # n >= 1 and 2^k n + r >= W0 (checked below)
        idx = [];
        for k in range(K + 1):
            for r in range(KB ** k):
                row = [KB ** k * n + r for n in range(1, n1 + 1)]
                if row[0] >= W0: idx.append(row)
        out.append((K, n1, np.array(idx)))
    return out


best_auto = None
for K, n1, idx in designs():
    worst = None
    for j in range(len(Ws) + 1):        # b-class j: the j widths with largest {hW} get floor(hW + b) = fW + 1
        e = base - (rk < j)
        cnt = len(np.unique(e[idx], axis=0))
        if worst is None or cnt < worst[0]: worst = (cnt, j)
    print('  (a) depth K=%d, n=1..%d, %d kernel elements: min over all %d b-classes of #distinct = %d'
          % (K, n1, len(idx), len(Ws) + 1, worst[0]))
    if best_auto is None or worst[0] > best_auto[0]: best_auto = (worst[0], K, n1)
amax = max(len(set((base - (rk < j))[W0:].tolist())) for j in range(len(Ws) + 1))
import math
tmin = next(t for t in range(1, 1000) if amax ** t >= best_auto[0])
print('(a) RESULT (base %d): for every real b, the kernel' % KB + ' of e = c - floor(hW+b) on [%d, %d] has >= %d elements: no lsd-first'
      ' DFAO with < %d states; e takes <= %d values for every b, so no msd-first DFAO with < %d states'
      % (W0, Wmax, best_auto[0], best_auto[0], amax, tmin))
best_reg = None
for K, n1, idx in designs():
    M = c_arr = np.array([[c[w] for w in row] for row in idx])
    r = rank_mod_p(M)
    print('  (b) depth K=%d, %d x %d kernel matrix of c: rank mod p = %d' % (K, M.shape[0], M.shape[1], r))
    if best_reg is None or r > best_reg: best_reg = r
print('(b) RESULT (base %d): c restricted to [%d, %d] is not %d-regular with a kernel module of rank < %d' % (KB, W0, Wmax, KB, best_reg))
