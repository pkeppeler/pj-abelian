"""L12 task 3: closed form of the Apollonian curve (normal frame c=0, p1=e1, p2=e2).
[1] depth D=22 exact Stern formula y(k/2^D) = 3^-D sum_{j<k} s(2j+1), x(t) = y(1-t), vs the IFS (f0, f1) evaluated
    with mpmath at 60 digits along the binary address, at 2000 random dyadic t.  Also tangent u = ?^-1(t) (exact Farey).
[2] candidate closed forms in one natural parameter (plain fits, expected to FAIL to match):
    y(t) vs ?(t), ?^-1(t), t^2 ; curve vs superellipse x^p + y^p = 1 (best p).
[3] Stern-Brocot measure formula: the l1 arc between gamma(j/2^n), gamma((j+1)/2^n) equals 3^-n (q_j + q_{j+1}),
    q = Farey denominators = s(2^n + j).
"""
import random, math
import numpy as np
import mpmath as mp
mp.mp.dps = 60
D = 22
ok = True
s = np.zeros(2 ** (D + 1) + 2, dtype=np.int64); s[1] = 1
for i in range(2, len(s)):
    s[i] = s[i // 2] if i % 2 == 0 else s[i // 2] + s[i // 2 + 1]
odd = s[1:2 ** (D + 1):2]                     # s(2j+1), j = 0..2^D - 1
Y = np.concatenate([[0], np.cumsum(odd)])     # 3^D * y(k/2^D), exact integers
assert Y[-1] == 3 ** D
def y_exact(k): return mp.mpf(int(Y[k])) / 3 ** D
def x_exact(k): return mp.mpf(int(Y[2 ** D - k])) / 3 ** D
third = mp.mpf(1) / 3
f = [lambda p: (2 * third + (p[0] - p[1]) * third, p[1] * third), lambda p: (p[0] * third, 2 * third + (p[1] - p[0]) * third)]
rng = random.Random(7); err = mp.mpf(0)
for _ in range(2000):
    k = rng.randrange(2 ** D + 1)
    # gamma(k/2^D): k/2^D = 0.b1 b2 ... bD, gamma = f_b1 o ... o f_bD (gamma(0)) with gamma(0) = (1,0) ; k = 2^D -> (0,1)
    if k == 2 ** D: p = (mp.mpf(0), mp.mpf(1))
    else:
        p = (mp.mpf(1), mp.mpf(0))
        for i in range(D):          # innermost first: bit D (least significant)
            b = (k >> i) & 1; p = f[b](p)
    err = max(err, abs(p[0] - x_exact(k)), abs(p[1] - y_exact(k)))
print(f"[1] D={D}: max |IFS(mpmath 60 dps) - Stern formula| over 2000 dyadic t = {mp.nstr(err, 3)}")
ok &= err < mp.mpf(10) ** -50
# [2] candidates
t = np.arange(2 ** D + 1) / 2 ** D; yv = Y / 3.0 ** D; xv = Y[::-1] / 3.0 ** D
def qmark(x, depth=60):           # Minkowski ? via continued fraction (float, fine for a plain comparison)
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    res, sign, tot = 0.0, 1.0, 0
    for _ in range(depth):
        a = int(1 / x); x = 1 / x - a
        tot += a; res += sign * 2.0 ** (1 - tot); sign = -sign
        if x < 1e-15: break
    return res
def qinv(tt, depth=60):           # ?^-1 by Stern-Brocot bisection
    pa, qa, pb, qb = 0, 1, 1, 1; lo, hi = 0.0, 1.0
    for _ in range(depth):
        m = (lo + hi) / 2
        if tt < m: pb, qb = pa + pb, qa + qb; hi = m
        else: pa, qa = pa + pb, qa + qb; lo = m
    return (pa + pb) / (qa + qb)
idx = np.linspace(0, 2 ** D, 4097).astype(int)
cands = {"?(t)": np.array([qmark(v) for v in t[idx]]), "?^-1(t)": np.array([qinv(v) for v in t[idx]]), "t^2": t[idx] ** 2}
for name, cv in cands.items():
    print(f"[2] max |y(t) - {name}| = {np.abs(yv[idx] - cv).max():.4f}")
best = min(((np.abs(xv[idx] ** p + yv[idx] ** p - 1).max(), p) for p in np.linspace(0.2, 0.99, 7901)))
print(f"[2] curves x^p+y^p=1 tangent to both axes (p=1/2: the parabola = quadratic Bezier): best p = {best[1]:.4f}, max residual {best[0]:.2e} (no match)")
# local scaling: an analytic convex curve would have y(2^-n) ~ C x-deficit^2; here y = 3^-n, 1-x = (n+1)/3^n
# [3] arc-length formula at n = 12
n = 12; q = s[2 ** n: 2 ** (n + 1) + 1]
step = 2 ** (D - n)
arc = (Y[step::step] - Y[:-step:step]) + (Y[::-1][:-step:step] - Y[::-1][step::step])   # 3^D*(dy - dx)
ok3 = np.array_equal(arc, 3 ** (D - n) * (q[:-1] + q[1:]))
print(f"[3] n={n}: l1 arc on each depth-n interval = 3^-n (q_j + q_(j+1)) exactly: {ok3}")
ok &= ok3
print("PASS" if ok else "FAIL")
