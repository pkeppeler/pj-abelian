"""Proof of uniqueness of the integer-level wall recursion (symmetric part) and of the Y-mode ratio. NOTES sec. 0/9.
Setup: X_n = X(c = -n) > 0, ell_n = X_{n+1}/X_n in (0,1) (X increasing in c), I_n = int_{-inf}^{-n} X < inf,
J_n = int X^2. Unit-interval moments from the (proved) tau profile: int over [-n-1,-n] of X = X_n a1(ell),
of X^2 = X_n^2 a2(ell). Walls J_n = (I_n^2 - X_n^2)/2 at every integer n >= 0.
Subtracting the walls at n and n+1 and dividing by X_n^2: q_{n+1} := I_{n+1}/X_{n+1} = g(ell_n); and q_n = ell_n q_{n+1} + a1 = h(ell_n)."""
import sympy as sp
l, t, m = sp.symbols('ell tau mu', positive=True)
cub = 2*t**3 - t**2 - 3*t - 2
th = t / (1 + t); Q = (t**2 - 1) / (2 * (1 + t)**2) + th**2
a1 = l + th * (1 - l); a2 = l**2 + 2 * l * th * (1 - l) + Q * (1 - l)**2
g = sp.together((2 * a2 - a1**2 + 1 - l**2) / (2 * l * a1)); h = sp.together(l * g + a1)
assert sp.simplify(g - ((3*t + 2) - (2*t + 1) * l) / (2 * (t + 1) * l)) == 0
assert sp.simplify(h - ((5*t + 2) - (2*t - 1) * l) / (2 * (t + 1))) == 0
print("g(ell) = ((3t+2) - (2t+1) ell)/(2(t+1) ell)  [strictly decreasing, invertible];  h(ell) = ((5t+2) - (2t-1) ell)/(2(t+1))")
# g(ell_{n-1}) = q_n = h(ell_n)  =>  ell_{n-1} = psi(ell_n)
psi = (3*t + 2) / (7*t + 3 - (2*t - 1) * l)
lp = sp.symbols('lp', positive=True)
sol = sp.solve(sp.Eq(g.subs(l, lp), h), lp); assert len(sol) == 1 and sp.simplify(sol[0] - psi) == 0
print("psi(ell) = (3t+2)/(7t+3 - (2t-1) ell)  OK")
tv = sp.nsolve(cub, t, 1.7, prec=40)
dpsi = sp.diff(psi, l)
lo, hi = psi.subs({l: 0, t: tv}), psi.subs({l: 1, t: tv}); kmax = dpsi.subs({l: 1, t: tv})
print(f"psi maps [0,1] into [{sp.N(lo,8)}, {sp.N(hi,8)}] (increasing; denominator >= 5t+4 > 0)")
print(f"0 < psi' <= psi'(1) = (3t+2)(2t-1)/(5t+4)^2 = {sp.N(kmax,10)} < 1  => contraction")
# fixed points <=> (2t-1) l^2 - (7t+3) l + (3t+2) = 0
assert sp.expand(sp.numer(sp.together(psi - l)) + ((2*t - 1)*l**2 - (7*t + 3)*l + (3*t + 2))) == 0 or \
       sp.expand(sp.numer(sp.together(psi - l)) - ((2*t - 1)*l**2 - (7*t + 3)*l + (3*t + 2))) == 0
lam = sp.nsolve(((2*t - 1)*l**2 - (7*t + 3)*l + (3*t + 2)).subs(t, tv), l, 0.52, prec=40)
print(f"fixed point in [0,1]: lambda = {sp.N(lam, 20)}; psi'(lambda) = {sp.N(dpsi.subs({l: lam, t: tv}), 15)} (kappa = 0.0919409)")
print(f"q = g(lambda) = {sp.N(g.subs({l: lam, t: tv}), 15)} = tau  (I_X/X = tau)")
# Y mode (given separation): cross wall I_X I_Y = X Y with I_X = tau X  =>  I_Y/Y = 1/tau at every level.
# Then 1/tau = m/tau + m + thY (1 - m) for m = Y_{n+1}/Y_n: linear, unique.
thY = 1 / (1 + t)
msol = sp.solve(sp.Eq(1 / t, m / t + m + thY * (1 - m)), m)[0]
print("Y ratio m =", sp.simplify(msol), "=", sp.N(msol.subs(t, tv), 15), "(mu = 0.176823238819)")
