"""L10 task 1: the seam curve S(c), c in (-inf, 0].  Symbolic proofs + numerical cross-checks.

Construction (L3/L3c/L6 `seam.py`, separated branch S5, constant tau):
  X = S_xi + S_eta, Y = S_xi - S_eta.
  Integers: X(-n) = X0 lam^n, Y(-n) = Y0 mu^n, X0 = (tau+1)/(tau^2+1), Y0 = 1 - X0 (centre S_xi(0) = 1/2).
  Farey interval [a, b], denominators k_a, k_b, r = k_b/k_a, mediant m:
      X(m) = X(a) + sX(r) (X(b) - X(a)),   Y(m) = Y(a) + sY(r) (Y(b) - Y(a)).
Run: python3 seam_curve.py   (writes seam_curve.log next to it)
"""
import sys, os, math
from fractions import Fraction
import sympy as sp
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L6", "ustar"))
out = open(os.path.join(HERE, "seam_curve.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")

r, t = sp.symbols("r t", positive=True)
# --- 1. sigma from mean additivity (L3c sec. 8.1 / seam_solver.sigma), constant t, both families
def theta(rr, tt, s): return tt/(tt+rr) if s > 0 else 1/(1+rr*tt)
def sigma_gen(s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, TL, TR = theta(r, t, s), theta(rL, t, s), theta(rR, t, s)
    return sp.simplify((T - wR*TR)/(wL*TL + wR*(1-TR)))
K = t**2 + t + 1
sX_closed = t**2*(r+t+1)/((r+t)*K)
sY_closed = (r*t+t+1)/((r*t+1)*K)
log("[1] sX from additivity == closed form:", sp.simplify(sigma_gen(1) - sX_closed) == 0)
log("[1] sY from additivity == closed form:", sp.simplify(sigma_gen(-1) - sY_closed) == 0)
log("[1] reversal symmetry sY(r) = 1 - sX(1/r):", sp.simplify(sY_closed - (1 - sX_closed.subs(r, 1/r))) == 0)

# --- 2. bounds: for r, t > 0 every one of the following is a polynomial with nonnegative coefficients (not identically 0)
def numer_pos(expr, name):
    n, d = sp.fraction(sp.together(expr))
    n, d = sp.expand(n), sp.expand(d)
    pn, pd = sp.Poly(n, r, t), sp.Poly(d, r, t)
    okn = all(c > 0 for c in pn.coeffs()); okd = all(c > 0 for c in pd.coeffs())
    sgn_n = 1 if okn else (-1 if all(c < 0 for c in pn.coeffs()) else 0)
    log(f"[2] {name}: numerator {n} | denominator {d} | numerator coeffs all >0: {okn}, denominator coeffs all >0: {okd}")
    return okn and okd
ok = True
ok &= numer_pos(sX_closed, "sX > 0")
ok &= numer_pos(1 - sX_closed, "1 - sX > 0")
ok &= numer_pos(sY_closed, "sY > 0")
ok &= numer_pos(1 - sY_closed, "1 - sY > 0")
# monotone in r: derivative sign
log("[2] d sX/dr =", sp.factor(sp.diff(sX_closed, r)), "  d sY/dr =", sp.factor(sp.diff(sY_closed, r)))
# kappa = 1 - 1/K bounds max(s, 1-s) for both families (all r > 0)
kap = 1 - 1/K
ok &= numer_pos(kap - sX_closed, "kappa - sX > 0")
ok &= numer_pos(kap - (1 - sY_closed), "kappa - (1 - sY) > 0")
# these two need t > 1: substitute t = 1 + e, e > 0
e = sp.symbols("e", positive=True)
def numer_pos_shift(expr, name):
    n, d = sp.fraction(sp.together(expr))
    pn = sp.Poly(sp.expand(n.subs(t, 1+e)), r, e); pd = sp.Poly(sp.expand(d.subs(t, 1+e)), r, e)
    okk = all(c > 0 for c in pn.coeffs()) and all(c > 0 for c in pd.coeffs())
    log(f"[2] {name} (t = 1+e): numerator {pn.as_expr()} | all coeffs > 0: {okk}")
    return okk
ok &= numer_pos_shift(kap - (1 - sX_closed), "kappa - (1 - sX) > 0")
ok &= numer_pos_shift(kap - sY_closed, "kappa - sY > 0")
log("[2] all positivity certificates:", ok)

TAU = sp.nsolve(2*t**3 - t**2 - 3*t - 2, t, 1.7)
tau = float(TAU)
Kv = tau*tau + tau + 1
lam = float(sp.nsolve(7*t**3 - 10*t**2 + 11*t - 4, t, 0.52))
mu = 1/Kv
log(f"[3] tau={tau:.15f} lam={lam:.15f} mu={mu:.15f} kappa=1-1/K={1-1/Kv:.6f}")
X0 = (tau+1)/(tau**2+1); Y0 = 1 - X0
log(f"[3] X0={X0:.15f} Y0={Y0:.15f} beta=(X0-Y0)/2={(X0-Y0)/2:.13f}")

sX = lambda rr: tau*tau*(rr+tau+1)/((rr+tau)*Kv)
sY = lambda rr: (rr*tau+tau+1)/((rr*tau+1)*Kv)

# --- 3. build S on [-1, 0] to depth D; increments carried multiplicatively (no cancellation)
def build(D, Xa, Xb, Ya, Yb):
    """returns sorted list of (c, X, Y) and the leaf increments (dX, dY, dc)."""
    pts = [(Fraction(-1), Xa, Ya)]; leaves = []
    def rec(ca, cb, ka, kb, xa, dx, ya, dy, d):
        if d == 0:
            leaves.append((float(cb-ca), dx, dy)); return
        rr = kb/ka; px, py = sX(rr), sY(rr)
        cm = Fraction(ca.numerator+cb.numerator, ca.denominator+cb.denominator)
        rec(ca, cm, ka, ka+kb, xa, px*dx, ya, py*dy, d-1)
        pts.append((cm, xa+px*dx, ya+py*dy))
        rec(cm, cb, ka+kb, kb, xa+px*dx, (1-px)*dx, ya+py*dy, (1-py)*dy, d-1)
    rec(Fraction(-1), Fraction(0), 1, 1, Xa, Xb-Xa, Ya, Yb-Ya, D)
    pts.append((Fraction(0), Xb, Yb)); pts.sort(key=lambda p: p[0])
    return pts, leaves

D = 16
pts, leaves = build(D, X0*lam, X0, Y0*mu, Y0)
L = np.array(leaves)
dxi = (L[:, 1] + L[:, 2])/2; deta = (L[:, 1] - L[:, 2])/2
log(f"[4] depth {D} on [-1,0]: {len(L)} leaf intervals; min dX={L[:,1].min():.3e}, min dY={L[:,2].min():.3e} (both > 0)")
sl = deta/dxi
log(f"[4] leaf chord slopes d eta/d xi in [{sl.min():.6f}, {sl.max():.6f}]")
for q in [0.5, 0.9, 0.99]:
    log(f"[4]   fraction of xi-length with |slope| > {q}: {dxi[np.abs(sl) > q].sum()/dxi.sum():.4f}")
# slope concentration vs depth (is f' = +-1 a.e.?)
for DD in [4, 8, 12, 16]:
    _, lv = build(DD, X0*lam, X0, Y0*mu, Y0); A = np.array(lv)
    dxi_ = (A[:, 1]+A[:, 2])/2; s_ = (A[:, 1]-A[:, 2])/(A[:, 1]+A[:, 2])
    log(f"[5] depth {DD:2d}: xi-weighted mean |slope| = {np.sum(dxi_*np.abs(s_))/dxi_.sum():.4f}; "
        f"xi-length with |slope| > 0.9: {dxi_[np.abs(s_) > 0.9].sum()/dxi_.sum():.4f}; max leaf dX {A[:,1].max():.2e}, max leaf dc {A[:,0].max():.2e}")

# --- 4. compare with L6 seam.py (independent code path through L3's solver)
try:
    import seam as l6seam
    A, res = l6seam.seam_data(N=6, depth=6)
    mine = {}
    p6, _ = build(6, X0*lam, X0, Y0*mu, Y0)
    for c, x, y in p6: mine[float(c)] = ((x+y)/2, (x-y)/2)
    err = 0.0
    for row in A:
        c = row[0]
        if -1 <= c <= 0 and c in mine:
            err = max(err, abs(mine[c][0]-row[2]), abs(mine[c][1]-row[3]))
    log(f"[6] max |S(L10) - S(L6 seam.py)| over Farey points of depth <= 6 in [-1,0]: {err:.2e}")
except Exception as e:
    log("[6] L6 comparison skipped:", e)
out.close()
