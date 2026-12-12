"""L12 task 2: regularity of the Apollonian curve (normal frame c=0, p1=e1, p2=e2).
[1] exact: gamma(2^-n) = (1 - (n+1)/3^n, 3^-n); l1-arc p1..gamma(2^-n) = (n+2)/3^n; tangent u-span = 1/(n+1)  (n <= 40)
[2] certificate: with h(z) = -(z-1/2)^2/3,  G(z) = (1/2)[log((2-z)(1+z)) + h(1/(2-z)) + h(z/(1+z))] - h(z) <= c0 < log(3/2)
    on [0,1] (grid + Lipschitz bound |G'| <= 5/3)  =>  Lyapunov exponent of the Stern-Brocot walk < log(3/2)
[3] Monte Carlo (numerical only): (a) (1/n) log(q+q') along Lebesgue-random t; (b) log(qq')/n along Lebesgue-random u;
    (c) local exponent log Leb_u(I_n)/log nu(I_n) along nu-random paths (nu = arclength measure in the tangent variable)
"""
import math, random
from fractions import Fraction as F
import numpy as np
ok = True
# [1]
def stern(m):
    s = [0, 1]
    for i in range(2, m + 1): s.append(s[i // 2] if i % 2 == 0 else s[i // 2] + s[i // 2 + 1])
    return s
S = stern(2 ** 12 + 2)
for n in range(0, 13):   # from Corollary 2 directly: v0 = (-s(2^n), 0) = (-1, 0), v1 = (-s(2^n - 1), s(1))
    g = (1 - F(S[2 ** n] + S[2 ** n - 1], 3 ** n), F(S[0] + S[1], 3 ** n))
    ok &= g == (1 - F(n + 1, 3 ** n), F(1, 3 ** n)) and F(S[1], S[2 ** n + 1]) == F(1, n + 1)
print("[1] gamma(2^-n) = (1-(n+1)/3^n, 3^-n), tangent u(2^-n) = 1/(n+1) for n<=12:", ok)
print("    => l1 arc length (n+2)/3^n, tangent span 1/(n+1): dtheta/dsigma -> inf at p1; modulus >= c/log(1/delta)")
# [2]
h = lambda z: -(z - 0.5) ** 2 / 3
G = lambda z: 0.5 * (np.log((2 - z) * (1 + z)) + h(1 / (2 - z)) + h(z / (1 + z))) - h(z)
N = 200000; z = np.linspace(0, 1, N + 1); gmax = G(z).max(); bound = gmax + (5 / 3) / (2 * N) + 1e-12
print(f"[2] max_grid G = {gmax:.6f}, rigorous bound {bound:.6f} < log(3/2) = {math.log(1.5):.6f}: {bound < math.log(1.5)}")
ok &= bound < math.log(1.5)
# [3]
rng = random.Random(1)
def walk_t(n):
    qa, qb = 1, 1
    for _ in range(n):
        if rng.random() < 0.5: qb = qa + qb
        else: qa = qa + qb
    return math.log(qa + qb) / n
a = [walk_t(4000) for _ in range(200)]
print(f"[3a] Lebesgue-t: (1/n)log(q+q'), n=4000: mean {np.mean(a):.4f} sd {np.std(a):.4f}  (log 1.5 = 0.4055)")
def walk_u(n):
    x = F(rng.getrandbits(4000) | 1, 2 ** 4000)    # Lebesgue-random u to 4000 bits
    pa, qa, pb, qb = 0, 1, 1, 1
    for _ in range(n):
        pm, qm = pa + pb, qa + qb
        if x < F(pm, qm): pb, qb = pm, qm
        else: pa, qa = pm, qm
    return math.log(qa * qb) / n
b = [walk_u(n) for n in (500, 1000, 2000) for _ in range(20)]
bb = np.array(b).reshape(3, 20).mean(axis=1)
print(f"[3b] Lebesgue-u: log(qq')/n at n=500,1000,2000: {bb.round(4)}  (-> 0 slowly; nu(I)<=(2/3)^n so nu/Leb_u -> 0)")
def walk_nu(n):
    qa, qb = 1, 1; lnu = 0.0
    for _ in range(n):
        pL = (2 * qa + qb) / (3 * (qa + qb))
        if rng.random() < pL: qb = qa + qb; lnu += math.log(pL)
        else: qa = qa + qb; lnu += math.log(1 - pL)
    # nu(I) = 3^-n (qa+qb)/2 (normalised to total 1); Leb_u(I) = 1/(qa qb)
    lnu_check = -n * math.log(3) + math.log(qa + qb) - math.log(2)
    assert abs(lnu - lnu_check) < 1e-6 * n
    return math.log(qa * qb) / (-lnu)
c = [walk_nu(4000) for _ in range(200)]
print(f"[3c] nu-typical local exponent of theta(sigma): mean {np.mean(c):.4f} sd {np.std(c):.4f} (n=4000)")
print("PASS" if ok else "FAIL")
