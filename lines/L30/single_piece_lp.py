"""WINDOW.md sec. 10: exact certificate that whole-record barriers (no domains) have error Theta(L^2).

Class K_glob(W, Kp): functions f = q + p on Z^2 with q(X, Y) = a X^2/2 + c XY + b Y^2/2 + d X + e Y + g real,
p periodic with |p| <= Kp, Lap f <= 3 everywhere, and f >= 0 on the sink ring of the W x H grid.
Every f in K_glob is an upper barrier (f >= U*), and so is a min of members. min_i f_i(p0) = f_j(p0) for some j, so the
best min-barrier at p0 is the best single member.
Necessary conditions used: a + b <= 3 (the mean of Lap f over a period is a + b); q >= -Kp on the sink.
LP: minimise q(p0) under these. A dual vector lam >= 0 with G^T lam = objective, found by HiGHS and then re-solved
EXACTLY in rationals on its support, certifies q(p0) >= bound for every member [weak duality]. Hence
    f(p0) - U*(p0) >= bound - Kp - U*(p0)   for every f in K_glob and every min of members.
usage: python3 single_piece_lp.py W H y0 Ustar_at_p0 Kp
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

W, H, y0, Us, Kp = (int(t) for t in sys.argv[1:6]); L = W + 1; x0 = W // 2 + 1


def mono(X, Y): return [Fr(X * X, 2), Fr(Y * Y, 2), Fr(X * Y), Fr(X), Fr(Y), Fr(1)]   # (a, b, c, d, e, g)


sink = [(0, y) for y in range(H + 2)] + [(W + 1, y) for y in range(H + 2)] + \
       [(x, 0) for x in range(1, W + 1)] + [(x, H + 1) for x in range(1, W + 1)]
G = [mono(*z) for z in sink] + [[Fr(-1), Fr(-1), 0, 0, 0, 0]]
h = [Fr(-Kp)] * len(sink) + [Fr(-3)]
obj = mono(x0, y0)
res = linprog([float(t) for t in obj], A_ub=-np.array([[float(t) for t in r] for r in G]), b_ub=-np.array([float(t) for t in h]),
              bounds=[(None, None)] * 6, method='highs')
assert res.status == 0, res.message
lam = -res.ineqlin.marginals
supp = [i for i in range(len(G)) if lam[i] > 1e-9]
# exact: solve G_S^T lam_S = obj on the support (least squares in rationals via normal equations if overdetermined)
import itertools
best = None
for S in itertools.combinations(supp, min(6, len(supp))):
    M = [[G[i][k] for i in S] for k in range(6)]  # 6 x |S|
    # Gaussian elimination in Fractions
    n = len(S); A = [row[:] + [obj[k]] for k, row in enumerate(M)]
    r = 0; piv = []
    for col in range(n):
        pr = next((i for i in range(r, 6) if A[i][col] != 0), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        for i in range(6):
            if i != r and A[i][col] != 0:
                fct = A[i][col] / A[r][col]; A[i] = [u - fct * v for u, v in zip(A[i], A[r])]
        piv.append(col); r += 1
    if any(all(A[i][j] == 0 for j in range(n)) and A[i][n] != 0 for i in range(6)): continue
    sol = [Fr(0)] * n
    for i, col in enumerate(piv): sol[col] = A[i][n] / A[i][col]
    if all(s >= 0 for s in sol):
        lamS = dict(zip(S, sol))
        assert all(sum(lamS[i] * G[i][k] for i in S) == obj[k] for k in range(6))   # exact dual feasibility
        bound = sum(lamS[i] * h[i] for i in S)
        if best is None or bound > best[0]: best = (bound, lamS)
        break
assert best is not None, 'no exact dual certificate found on the support'
bound, lamS = best
print(f'W={W} H={H} p0=({x0},{y0}) Kp={Kp}: LP optimum {res.fun:.1f}; exact dual certificate on '
      f'{len(lamS)} constraints: q(p0) >= {float(bound):.1f}')
for i, l in lamS.items():
    print(f'   lambda = {l}  on ' + (f'sink point {sink[i]}' if i < len(sink) else 'a + b <= 3'))
gap = bound - Kp - Us
print(f'  certified: every whole-record barrier has f(p0) - U*(p0) >= {float(gap):.1f} = {float(gap) / L**2:.4f} L^2'
      f' = {float(gap) / L:.1f} L')
