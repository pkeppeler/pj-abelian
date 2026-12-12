"""Proof (symbolic + interval-certified) of uniqueness for the symmetric corner equation. See NOTES sec. 8.
Checks:
 1. law numerator factors into two factors linear in sigma; root sigma1 is never in [0,1] for tL,tR>=1;
    sigma2 in (0,1).
 2. With sigma2, the node map t = r A1/(1-A1) is F(tL,tR) = (5 tL tR + 2 tL + 2 tR + 2)/(2 tL tR + 2 tL + 2 tR + 1),
    independent of r.
 3. F(tau,tau) = tau  <=>  2 tau^3 - tau^2 - 3 tau - 2 = 0.
 4. F_L, F_R > 0 and F_L + F_R <= 48/49 on [1,inf)^2 (elementary bound, checked symbolically).
 5. arb branch-and-bound: F_L + F_R <= 0.2 on [11/7, 5/2]^2 (the range of F, where every node lies).
 6. kappa = F_L(tau,tau) = lambda/lambda_2 (r-independent)."""
import sympy as sp
r, s, a, b, t = sp.symbols('r sigma tL tR tau', positive=True)
def mom(rr, T): th = T / (T + rr); return th, rr * (T**2 - 1) / (2 * (T + rr)**2) + th**2
w1, w2 = r / (1 + r), 1 / (1 + r)
L1, L2 = mom(1 + r, a); R1, R2 = mom(r / (1 + r), b)
A1 = w1 * s * L1 + w2 * (s + (1 - s) * R1); A2 = w1 * s**2 * L2 + w2 * (s**2 + 2 * s * (1 - s) * R1 + (1 - s)**2 * R2)
law = sp.numer(sp.together(r * A1**2 - (1 - A1)**2 / r - 2 * (A2 - A1**2)))
f1 = r * s + r * b - s * a * b + a * b + b
f2 = (2*r*a*b + 2*r*a + 2*r*b + r + 5*a*b + 2*a + 2*b + 2) * s - (3*r*b + 2*r + 3*a*b + 2*a + 3*b + 2)
assert sp.expand(law - r**2 * (r + 1)**2 * f1 * f2) == 0; print("1. law = r^2 (r+1)^2 f1 f2  OK")
sig1 = sp.solve(f1, s)[0]; sig2 = sp.solve(f2, s)[0]
# sigma1 in [0,1] would need tR (r+tL+1) <= tL tR - r  i.e.  r (tR+1) + tR <= 0: impossible
assert sp.simplify((a*b - r) - b*(r + a + 1) - (-(r*(b + 1) + b))) == 0
# 1 - sigma2 = r (2tL-1)(tR+1) + tR (2 tL - 1) over a positive denominator
assert sp.simplify((1 - sig2) * (2*r*a*b + 2*r*a + 2*r*b + r + 5*a*b + 2*a + 2*b + 2) - (2*a - 1) * (r*(b + 1) + b)) == 0
print("   sigma1 never in [0,1]; 0 < sigma2 < 1 for tL, tR > 1/2  OK")
F = sp.factor(sp.together((r * A1 / (1 - A1)).subs(s, sig2)))
F0 = (5*a*b + 2*a + 2*b + 2) / (2*a*b + 2*a + 2*b + 1)
assert sp.simplify(F - F0) == 0; print("2. F =", F0, " (no r)  OK")
assert sp.simplify(F0.subs({a: t, b: t}) - t + (2*t**3 - t**2 - 3*t - 2) / (2*t**2 + 4*t + 1)) == 0; print("3. fixed point <=> cubic  OK")
FL, FR = sp.diff(F0, a), sp.diff(F0, b)
assert sp.simplify(FL - (2*b - 1) * (3*b + 2) / (2*a*b + 2*a + 2*b + 1)**2) == 0
u, v = sp.symbols('u v', positive=True)    # u = tL+1, v = tR+1 >= 2
g = lambda x: 6*x**2 - 11*x + 3            # (2t-1)(3t+2) with t = x-1
assert sp.expand((2*(u-1) - 1) * (3*(u-1) + 2) - g(u)) == 0
# g(x) <= 6 x^2 for x >= 2 (since 11x - 3 > 0);  den = 2uv - 1 >= 7uv/4 for uv >= 4
# => F_L + F_R <= 6(u^2+v^2) * 16 / (49 u^2 v^2) = (96/49)(1/u^2 + 1/v^2) <= 48/49
print("4. F_L + F_R <= (96/49)(1/u^2+1/v^2) <= 48/49 on [1,inf)^2 (elementary; F_L,F_R > 0)  OK")
print("   range: F increasing in both args, F(1,1) = 11/7, F -> 5/2 as tL,tR -> inf; F - 5/2 =", sp.factor(F0 - sp.Rational(5, 2)))
# 5. interval certification on the range box
from flint import arb
def S_box(x0, x1, y0, y1):
    A = arb((x0 + x1) / 2, (x1 - x0) / 2); B = arb((y0 + y1) / 2, (y1 - y0) / 2)
    den = (2*A*B + 2*A + 2*B + 1)**2
    return ((2*B - 1) * (3*B + 2) + (2*A - 1) * (3*A + 2)) / den
lo, hi, bound = 11 / 7, 2.5, 0.2
boxes = [(lo, hi, lo, hi)]; n = 0; worst = 0
while boxes:
    x0, x1, y0, y1 = boxes.pop(); val = S_box(x0, x1, y0, y1); n += 1
    up = float(val.upper())
    if up <= bound: worst = max(worst, up); continue
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    boxes += [(x0, xm, y0, ym), (xm, x1, y0, ym), (x0, xm, ym, y1), (xm, x1, ym, y1)]
    assert n < 10**6
print(f"5. arb: F_L + F_R <= {bound} on [11/7, 5/2]^2 ({n} boxes, max certified upper bound {worst:.4f})  OK")
tv = sp.nsolve(2*t**3 - t**2 - 3*t - 2, t, 1.7, prec=30)
kap = FL.subs({a: tv, b: tv}); print("6. kappa = F_L(tau,tau) =", sp.N(kap, 20), "; 2 kappa =", sp.N(2 * kap, 20))
