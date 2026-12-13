"""L19: checks for the rho = 1 continuum write-up (rho1_continuum.md).

Part 1 [exact, sympy, reduction mod 2t^3 - t^2 - 3t - 2]: the rho = 1 numbers that replace the band's h in Lemma G:
  X0 = 1/tau, Y0 = 0; I_X(0) = tau X0 = 1, so v_0 = w_0 = 1/2; v_{-k} = w_{-k} = lam^k / 2;
  xiL = etaT = 1/(2 tau); Dv := v_0 - v_{-1} = (1 - lam)/2 < xiL (left-wall material of [-1, 0] has xi <= Dv);
  z^P_{-1,0} from the pure X mode (L11 2.2, r = 1): eta = X0 lam/2 + X0 (1 - lam)(2 tau + 1)/(2 (tau + 1)) < 1/2.
Part 2 [num, float64, l17core]: transposition symmetry Y_c = P_c^T and top wall = left wall^T; seam on the diagonal;
  P-side hexagons of [-1, 0] and [-2, -1] (depth 9) inside {xi < xiL, eta < 1/2, eta > xi}; margins printed.
usage: python3 rho1_checks.py   (writes nothing; log: rho1_checks.log by redirection)
"""
import os, sys
import sympy as sp
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L17'))
import l17core as C  # noqa: E402

ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print(f"  {'ok  ' if ok else 'FAIL'} {name} {extra}")

print('Part 1: exact algebra at rho = 1')
t = sp.symbols('t'); cub = 2 * t**3 - t**2 - 3 * t - 2
def red(e):
    n, d = sp.fraction(sp.together(e))
    return sp.rem(sp.expand(n), cub, t), sp.rem(sp.expand(d), cub, t)
tau_num = sp.nsolve(cub, t, 1.7, prec=50)
def val(e): return sp.N(e.subs(t, tau_num), 30)
K = t**2 + t + 1; lam = t**2 / K; mu = 1 / K
rho = 1
X0 = (rho + 1) / (2 * t); Y0 = t * (rho - 1) / 2
report('Y0 = 0 at rho = 1', sp.simplify(Y0) == 0)
# I_X(0) = X0 (lam/(1 - lam) + tau/(tau + 1)) (PROOF.md 4.2, unit interval r = 1, geometric series)
IX0 = X0 * (lam / (1 - lam) + t / (t + 1))
n_, d_ = red(IX0 - 1)
report('I_X(0) = tau X0 = 1 exactly (mod the cubic)', n_ == 0)
v0 = (IX0 + 0) / 2; xiL = (X0 + Y0) / 2
report('v_0 = w_0 = 1/2', red(v0 - sp.Rational(1, 2))[0] == 0)
report('xiL = S_xi(0) = 1/(2 tau)', red(xiL - 1 / (2 * t))[0] == 0)
Dv = (1 - lam) / 2
m1 = val(xiL - Dv)
report('Dv = (1 - lam)/2 < xiL', m1 > 0, f'(xiL - Dv = {m1:.10f}; Dv = {val(Dv):.10f}, xiL = {val(xiL):.10f})')
# pure X mode, unit interval [-1, 0]: S(-1) = (X0 lam/2) (1, 1), dX = X0 (1 - lam); shear frame point (x, y) =
# (tau/(tau+1), 1) mapped by L_X(x, y) = (x/2, (x + y)/2)
xs, ys = t / (t + 1), sp.Integer(1)
dX = X0 * (1 - lam)
zx = X0 * lam / 2 + dX * xs / 2; ze = X0 * lam / 2 + dX * (xs + ys) / 2
m2 = val(sp.Rational(1, 2) - ze)
report('eta(z^P_{-1,0}) < 1/2', m2 > 0, f'(eta = {val(ze):.10f}, xi = {val(zx):.10f}, margin {m2:.10f})')
report('xi(z^P_{-1,0}) < xiL', val(xiL - zx) > 0, f'(margin {val(xiL - zx):.10f})')
# the square side in units of W + 1
report('pillar side 1 - 2 xiL = 1 - 1/tau', red(1 - 2 * xiL - (1 - 1 / t))[0] == 0, f'= {val(1 - 1 / t):.10f}')

print('Part 2: l17core at rho = 1 (float64)')
X0f, Y0f = C.pillar_amps(1.0)
S = C.Seam(X0f, Y0f, D=10)
xiLf = (X0f + Y0f) / 2
cs = sorted(S.pts.keys())
dP = max(max(abs(u - v) for u, v in zip(S.Yp(c), (S.P(c)[1], S.P(c)[0], S.P(c)[2], S.P(c)[4], S.P(c)[3], S.P(c)[5])))
         for c in cs)
report('Y_c = P_c transposed, all Farey c in [-1, 0] to depth 10', dP < 1e-14, f'(max coeff diff {dP:.1e}, {len(cs)} points)')
dS = max(abs(S.S(c)[0] - S.S(c)[1]) for c in cs)
report('seam points on the diagonal', dS < 1e-15, f'(max |S_xi - S_eta| = {dS:.1e})')
dz = 0.0
for n in (-1, -2):
    top = C.build_wall(S, n, 8, swap=False); left = C.build_wall(S, n, 8, swap=True)
    dz = max(dz, max(abs(top[c][1] - left[c][1]) + abs(top[c][2] - left[c][2]) for c in top))
report('top-wall family = left-wall family transposed (touches and slopes), [-1,0], [-2,-1], depth 8', dz < 1e-14,
       f'(max diff {dz:.1e})')
# P-side hexagons
mx_xi, mx_eta, mn_below = -1, -1, 9
cnt = 0
def rec(a, b, d):
    global mx_xi, mx_eta, mn_below, cnt
    if d == 0: return
    Z = C.seam_hexagon(S, a, b, 'P'); cnt += 1
    mx_xi = max(mx_xi, Z[:, 0].max()); mx_eta = max(mx_eta, Z[:, 1].max()); mn_below = min(mn_below, (Z[:, 1] - Z[:, 0]).min())
    m = C.med(a, b); rec(a, m, d - 1); rec(m, b, d - 1)
for a in (Fr(-1), Fr(-2)):
    rec(a, a + 1, 9)
report(f'{cnt} P-side hexagons (depth 9 on [-1,0], [-2,-1]) have xi < xiL', mx_xi < xiLf, f'(max xi {mx_xi:.6f} vs xiL {xiLf:.6f})')
report('... and eta < 1/2', mx_eta < 0.5, f'(max eta {mx_eta:.6f})')
report('... and eta > xi (below the diagonal seam)', mn_below > 0, f'(min eta - xi {mn_below:.2e}; -> 0 at seam points)')
k, sx, se, ix, ie, R = S.at(Fr(0))
report('I_xi(0) = I_eta(0) = 1/2 (float)', abs(ix - 0.5) < 1e-14 and abs(ie - 0.5) < 1e-14, f'({ix!r}, {ie!r})')
print('RESULT:', 'ALL CHECKS TRUE' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
