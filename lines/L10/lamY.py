"""Lam_Y != 0 at every node. Invariant Q = rho (r + tau)/(r tau + 1) (rho = dY/dX, r = k_b/k_a).
Claim: Q_left = Q / tau^2, Q_right = tau^2 Q exactly (sympy, mod the cubic), so on every Farey interval
Q = rho_0 tau^(2j), j = #right - #left steps from its unit interval minus the level n; Lam_Y/Lam_P = (1 - Q)/(1 + Q).
Log: lamY.log"""
import sympy as sp
import numpy as np
from fractions import Fraction as Fr
r, t, rho = sp.symbols("r t rho", positive=True)
K = t**2 + t + 1
sX = t**2*(r + t + 1)/((r + t)*K); sY = (r*t + t + 1)/((r*t + 1)*K)
Q = lambda rr, pp: pp*(rr + t)/(rr*t + 1)
mp = sp.Poly(2*t**3 - t**2 - 3*t - 2, t)
def red0(e):
    n, d = sp.fraction(sp.together(e)); return sp.Poly(sp.expand(n), t).rem(mp).is_zero, sp.simplify(e) == 0
out = open("lamY.log", "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
QL = Q(1 + r, rho*sY/sX); QR = Q(r/(1 + r), rho*(1 - sY)/(1 - sX))
log("Q_left - Q/t^2  == 0 for all t:", sp.simplify(QL - Q(r, rho)/t**2) == 0)
log("Q_right - t^2 Q == 0 for all t:", sp.simplify(QR - t**2*Q(r, rho)) == 0)
from l10core import Seam, TAU, X0, Y0, LAM, MU
rho0 = Y0*(1 - MU)/(X0*(1 - LAM))
log(f"rho_0 = {rho0:.15f}; log_{{tau^2}} rho_0 = {np.log(rho0)/np.log(TAU**2):.15f} (not an integer)")
s = Seam(12); worst = 0
def rec(a, b, j, d):
    global worst
    Sa, Sb = s.S(a), s.S(b); dX = (Sb - Sa).sum(); dY = (Sb - Sa)[0] - (Sb - Sa)[1]
    rr = s.at(b)[0]/s.at(a)[0]; q = dY/dX*(rr + TAU)/(rr*TAU + 1)
    worst = max(worst, abs(q/(rho0*TAU**(2*j)) - 1))
    if d == 0: return
    m = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
    rec(a, m, j - 1, d - 1); rec(m, b, j + 1, d - 1)
for n in range(3):
    rec(Fr(-n - 1), Fr(-n), -n, 10)
log(f"numerical check, depth 10 on [-3, 0]: max |Q/(rho_0 tau^(2j)) - 1| = {worst:.2e}")
log(f"min over j of |1 - Q|/(1 + Q) = {min(abs(1 - rho0*TAU**(2*j))/(1 + rho0*TAU**(2*j)) for j in range(-40, 40)):.6f}")
out.close()

# interval certificate: tau^-2 < rho_0 < 1, so rho_0 tau^(2j) != 1 for every integer j
import mpmath as mpm
iv = mpm.iv; iv.dps = 30
T = iv.mpf([1.714805916733985, 1.714805916733987])
f = lambda x: 2*x**3 - x**2 - 3*x - 2
lo, hi = mpm.mpf("1.714805916733985"), mpm.mpf("1.714805916733987")
assert f(lo) < 0 < f(hi)                                   # tau is in T (f increasing there)
Kt = T**2 + T + 1; mu_ = 1/Kt; lam_ = T**2*mu_             # lam = tau^2 mu (orchestrator; resultant check)
X0_ = (T + 1)/(T**2 + 1); Y0_ = 1 - X0_
rho0_ = Y0_*(1 - mu_)/(X0_*(1 - lam_))
out = open("lamY.log", "a")
s = f"interval: rho_0 in {rho0_}, tau^-2 in {1/T**2}; certified tau^-2 < rho_0 < 1: {bool((1/T**2).b < rho0_.a and rho0_.b < 1)}"
print(s); out.write(s + "\n"); out.close()
