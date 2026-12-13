"""[proved by exact algebra] h and beta = sqrt(1/2 - h^2) lie in Q(tau), tau the real root of 2t^3 - t^2 - 3t - 2:
  h    = (-21 + 2 tau + 12 tau^2) / 26     (2h is the real root of 13x^3 + 23x^2 - 21x - 47)
  beta = (1 + 16 tau - 8 tau^2) / 26       (root of 104x^3 + 60x^2 + 22x - 7),  beta^2 = 1/2 - h^2, beta > 0
and 1, h, beta are linearly independent over Q. Checked in Q[t]/(2t^3 - t^2 - 3t - 2) with sympy (exact)."""
import sympy as sp
t, x = sp.symbols('t x')
m = sp.Poly(2 * t ** 3 - t ** 2 - 3 * t - 2, t)
assert m.is_irreducible
red = lambda e: sp.Poly(sp.expand(e), t).rem(m).as_expr()
h = (-21 + 2 * t + 12 * t ** 2) / sp.Integer(26)
be = (1 + 16 * t - 8 * t ** 2) / sp.Integer(26)
assert red(13 * (2 * h) ** 3 + 23 * (2 * h) ** 2 - 21 * (2 * h) - 47) == 0
assert red(be ** 2 - (sp.Rational(1, 2) - h ** 2)) == 0
assert red(104 * be ** 3 + 60 * be ** 2 + 22 * be - 7) == 0
# numeric sign/identification at the real root (tau ~ 1.7148): h ~ 0.68140, beta ~ 0.18894 > 0
tau = sp.nsolve(2 * t ** 3 - t ** 2 - 3 * t - 2, t, 1.7)
hv, bv = h.subs(t, tau), be.subs(t, tau)
assert abs(hv - 0.681397069933) < 1e-11 and abs(bv - 0.188939231200) < 1e-11
# independence: coordinates of 1, h, beta in the basis 1, t, t^2 form a nonsingular matrix
M = sp.Matrix([[1, 0, 0], [sp.Rational(-21, 26), sp.Rational(2, 26), sp.Rational(12, 26)], [sp.Rational(1, 26), sp.Rational(16, 26), sp.Rational(-8, 26)]])
assert M.det() != 0
print('h, beta in Q(tau), beta^2 = 1/2 - h^2, {1, h, beta} Q-independent: VERIFIED (det = %s)' % M.det())
