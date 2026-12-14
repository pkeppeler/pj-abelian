"""Referee R30, sec. 19 (L33 dd57731): epsY on the real configuration. Exact arithmetic in Q(tau) (qtau.py).
Expected last line: ALL SEC19 CHECKS PASS.

Unit k = [n, n+1], n = -(k+1): X(n+1) = X0 lam^k, X(n) = X0 lam^(k+1), Y likewise with mu; w = (tau X - Y/tau)/2.
epsY k = 2 S_xi(n+1) + (259/60)(dX + dY) + 3 w_{n+1}
       = lam^k * A + mu^k * B,  A = X0 (1 + (259/60)(1 - lam) + 3 tau/2),  B = Y0 (1 + (259/60)(1 - mu) - 3/(2 tau)).
Checks: A > 0 and B > 0 (so epsY k > 0 and epsY k <= (A + B) lam^k -> 0, using 0 < mu < lam < 1); the A.7 decay
hypotheses of epsY_tendsto hold (S_xi(n+1), dX + dY, w_{n+1} are lam^k / mu^k combinations with positive leading
parts); QSeamBound.fle: f(S_xi) = S_eta = (X - Y)/2 <= (X + Y)/2 = S_xi iff Y >= 0, true since Y0 > 0.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qtau import Q, T, sign
from fractions import Fraction as F
ok = True
def check(n, c):
    global ok; print(("PASS " if c else "FAIL ") + n); ok &= bool(c)
t = T; K = t * t + t + 1; lam = t * t / K; mu = 1 / K
X0 = (t + 1) / (t * t + 1); Y0 = 1 - X0
check("1 0 < mu < lam < 1", sign(mu) > 0 and sign(lam - mu) > 0 and sign(1 - lam) > 0)
check("2 X0 > 0, Y0 > 0 (so fle: S_eta <= S_xi on the seam)", sign(X0) > 0 and sign(Y0) > 0)
A = X0 * (1 + F(259, 60) * (1 - lam) + 3 * t / 2)
B = Y0 * (1 + F(259, 60) * (1 - mu) - 3 / (2 * t))
check("3 epsY = lam^k A + mu^k B with A > 0, B > 0", sign(A) > 0 and sign(B) > 0)
# cross-check the decomposition at k = 0 against the definition
Xb, Xa, Yb, Ya = X0, X0 * lam, Y0, Y0 * mu
eps0 = 2 * (Xb + Yb) / 2 + F(259, 60) * ((Xb - Xa) + (Yb - Ya)) + 3 * (t * Xb - Yb / t) / 2
check("4 decomposition agrees with the definition at k = 0 (exact)", (eps0 - (A + B)).is_zero())
w1 = (t * X0 - Y0 / t) / 2
check("5 w_0 = (tau X0 - Y0/tau)/2 = 1/2 exactly (E1), consistent with the closed forms", (w1 - F(1, 2)).is_zero())
print(f"     A + B (the constant C in epsY k <= C lam^k) ~ {float(sum(F(c) * F(17148059167620, 10**13)**i for i, c in enumerate((A + B).c))):.6f}")
print("ALL SEC19 CHECKS PASS" if ok else "SOME SEC19 CHECK FAILED"); sys.exit(0 if ok else 1)
