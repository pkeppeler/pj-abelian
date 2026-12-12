"""L12 standalone check of the seam's de Rham form (Thm 7), independent of the Stern-Brocot recursion.
Builds Phi_X, Phi_Y from the IFS maps only:  f0(v) = a U v,  f1(v) = b U^T v + a U pi,  U = [[1,1],[0,1]],
(a, b, pi) = (tau^2/K, 1/K, (tau,1)) for X and (1/K, tau^2/K, (1,tau)) for Y.  For a random Farey c in [-n-1,-n]:
t = ?(c+n+1) is computed from the continued fraction of c+n+1 (exact dyadic rational), Phi(t) = f_{b1} o ... o f_{bk}(0)
for t = 0.b1...bk, and X0 lam^n [lam + (1-lam)|Phi_X(t)|_1/(tau+1)] is compared with l10core's X(c) (same for Y).
"""
import sys, os, random
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L10"))
import l10core as C
tau, K, lam, mu, X0, Y0 = C.TAU, C.K, C.LAM, C.MU, C.X0, C.Y0
U = np.array([[1., 1.], [0., 1.]])
def maps(a, b, pi): return [lambda v: a * U @ v, lambda v: b * U.T @ v + a * U @ pi]
FX = maps(tau ** 2 / K, 1 / K, np.array([tau, 1.])); FY = maps(1 / K, tau ** 2 / K, np.array([1., tau]))
def qmark(x):        # x in [0,1] rational -> ?(x) exact dyadic, via CF: ?(x) = 2 sum (-1)^(k+1) 2^-(a1+...+ak)
    if x in (0, 1): return Fr(x)
    a = []; num, den = x.numerator, x.denominator
    while den:
        q, r = divmod(num, den); a.append(q); num, den = den, r
    a = a[1:]                                        # x = [0; a1, a2, ...]
    s, tot = Fr(0), 0
    for k, ak in enumerate(a):
        tot += ak; s += (-1) ** k * Fr(2, 2 ** tot)
    return s
def phi(F, t):        # t dyadic in [0,1]
    bits = []
    while t:
        t *= 2; b = int(t >= 1); bits.append(b); t -= b
    v = np.zeros(2)
    for b in reversed(bits): v = F[b](v)
    return v
S = C.Seam(D=16)
rng = random.Random(11); err = 0.0; N = 0
assert qmark(Fr(1, 2)) == Fr(1, 2) and qmark(Fr(1, 3)) == Fr(1, 4) and qmark(Fr(2, 5)) == Fr(3, 8)
inner = [c for c in S.cs if -1 < c < 0]
for _ in range(3000):
    c0 = rng.choice(inner); n = rng.randrange(4); c = c0 - n
    t = qmark(c0 + 1)
    vX, vY = phi(FX, t), phi(FY, t)
    X = X0 * lam ** n * (lam + (1 - lam) * vX.sum() / (tau + 1))
    Y = Y0 * mu ** n * (mu + (1 - mu) * vY.sum() / (tau + 1))
    k, xi, eta = S.at(c)[:3]
    err = max(err, abs(xi - (X + Y) / 2), abs(eta - (X - Y) / 2)); N += 1
print(f"{N} random Farey c in [-4,0] (depth <= 16): max |S(c) [l10core] - S from IFS-only Phi_X, Phi_Y at ?(c - floor c)| = {err:.2e}")
print("PASS" if err < 1e-13 else "FAIL")
