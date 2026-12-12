"""(beta3) for the left wall, all n <= -1, by interval arithmetic: every left-wall hexagon lies strictly in the P side.
Argument (NOTES 12.1): left-wall hexagons of [c, c'] inside [n, n+1] lie in [Dv/3, Dv] x (v_c, v_c') (B1 mirrored), with
Dv <= Dv_n and v_c >= v_n. For x <= S_xi(c1): f(x) = S_eta(c(x)) <= X(c(x))/2 <= X(c1)/2 (Y >= 0, X and S_xi increasing).
So it suffices to find c1 in [n, n+1] with (i) S_xi(c1) >= Dv_n and (ii) X(c1)/2 < v_n. Writing c1 = n + 1 + d (d in [-1, 0]
fixed) and dividing by lam^(k-1) (k = -n), with eps = (mu/lam)^(k-1) in (0, 1]:
  (i)  X(d) + eps Y(d) - [tau X0 (1 - lam) + eps Y0 (1 - mu)/tau] >= 0
  (ii) tau X0 lam + eps Y0 mu/tau - X(d) > 0
Both are affine in eps, so they hold on [0, 1] iff they hold at eps = 0 and eps = 1. Here X(d), Y(d) are the seam values at d.
Certified with mpmath interval arithmetic for d = -41/76. Log: leftwall_beta3.log"""
import mpmath as mp
import os, sys
from fractions import Fraction as Fr
iv = mp.iv; iv.dps = 40
f = lambda x: 2*x**3 - x**2 - 3*x - 2
lo, hi = mp.mpf("1.714805916733985"), mp.mpf("1.714805916733987")
assert f(lo) < 0 < f(hi)
T = iv.mpf([lo, hi]); K = T**2 + T + 1; LAM = T**2/K; MU = 1/K
X0 = (T + 1)/(T**2 + 1); Y0 = 1 - X0
sX = lambda r: T**2*(r + T + 1)/((r + T)*K)
sY = lambda r: (r*T + T + 1)/((r*T + 1)*K)
def seam_at(c):
    """X(c), Y(c) for c in [-1, 0] by the mediant path (interval arithmetic)."""
    a, b = Fr(-1), Fr(0); ka, kb = 1, 1
    Xa, Xb, Ya, Yb = X0*LAM, X0, Y0*MU, Y0
    while True:
        if c == a: return Xa, Ya
        if c == b: return Xb, Yb
        r = iv.mpf(kb)/ka
        m = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
        Xm, Ym = Xa + sX(r)*(Xb - Xa), Ya + sY(r)*(Yb - Ya)
        if c <= m: b, kb, Xb, Yb = m, ka + kb, Xm, Ym
        else: a, ka, Xa, Ya = m, ka + kb, Xm, Ym
d = Fr(-41, 76)
Xd, Yd = seam_at(d)
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "leftwall_beta3.log"), "w")
OK = True
def log(*x):
    s = " ".join(str(v) for v in x); print(s); out.write(s + "\n")
log("d =", d, " X(d) in", Xd, " Y(d) in", Yd)
for eps in (iv.mpf(0), iv.mpf(1)):
    i_ = Xd + eps*Yd - (T*X0*(1 - LAM) + eps*Y0*(1 - MU)/T)
    ii = T*X0*LAM + eps*Y0*MU/T - Xd
    log(f"eps = {eps}: (i) in {i_}  certified > 0: {i_.a > 0};   (ii) in {ii}  certified > 0: {ii.a > 0}")
    OK = OK and bool(i_.a > 0) and bool(ii.a > 0)
log("ALL CERTIFIED" if OK else "FAILURE")
out.close()
sys.exit(0 if OK else 1)
