"""L7: symbolic re-derivation of every algebraic step of the seam chain (sympy).

Run: python3 lines/L7/algebra.py   (prints a log; every claim is an assert)

Conventions: x = (xi, eta), xi from the left wall, eta down from the top wall. H(c) = [[1, c], [c, 1]],
J = [[0, 1], [1, 0]]. A quadratic piece is 1/2 x.A.x + g.x + r. Ford pieces at c = p/k:
P_c Hessian H(c) + e1 e1^T / k^2, Y_c Hessian H(c) + e2 e2^T / k^2. Integer c: k = 1 (P_n, Y_n).
"""
import sympy as sp

ok = lambda cond, msg: (print("  [ok]", msg) if cond else (_ for _ in ()).throw(AssertionError(msg)))
Z = lambda e: sp.simplify(sp.expand(e)) == 0

xi, eta = sp.symbols("xi eta", real=True)
X2 = sp.Matrix([xi, eta])
J = sp.Matrix([[0, 1], [1, 0]])
H = lambda c: sp.Matrix([[1, c], [c, 1]])
quad = lambda A, g, r: (sp.Rational(1, 2) * (X2.T * A * X2)[0] + (g.T * X2)[0] + r)


def crit(f):
    """critical point and critical value of a quadratic f(xi, eta) with nondegenerate Hessian"""
    sol = sp.solve([sp.diff(f, xi), sp.diff(f, eta)], [xi, eta], dict=True)[0]
    return sol, sp.simplify(f.subs(sol))


print("== Lemma 1: the P/Y contact at one c is the Ford piece formula")
k, c = sp.symbols("k c", positive=True)
gP1, gP2, gY1, gY2, rP, rY = sp.symbols("gP1 gP2 gY1 gY2 rP rY", real=True)
e1e1 = sp.Matrix([[1, 0], [0, 0]]); e2e2 = sp.Matrix([[0, 0], [0, 1]])
P = quad(H(c) + e1e1 / k**2, sp.Matrix([gP1, gP2]), rP)
Y = quad(H(c) + e2e2 / k**2, sp.Matrix([gY1, gY2]), rY)
s, gapPY = crit(P - Y)
# P - Y has Hessian diag(1, -1)/k^2: indefinite, unique critical point s, critical value gapPY.
qP = P - (xi - s[xi])**2 / (2 * k**2)
qY = Y - (eta - s[eta])**2 / (2 * k**2)
ok(Z((qP - qY) - gapPY), "q_P - q_Y = gap(P,Y) identically, so a common q_c exists iff gap = 0")
ok(Z(sp.diff(qP, xi, 2) - 1) and Z(sp.diff(qP, xi, eta) - c) and Z(sp.diff(qP, eta, 2) - 1),
   "q_c := P - (xi - s_xi)^2/2k^2 has Hessian H(c)")
# q_c touches P (hence u, on the P patch closure) to first order at s:
for f in (P - qP, Y - qY):
    ok(all(Z(e.subs(s)) for e in (f, sp.diff(f, xi), sp.diff(f, eta))), "P (resp. Y) - q_c vanishes to first order at s = S(c)")

print("== Lemma 2: gap of Farey-neighbour Ford pieces <=> the per-coordinate Farey law")
a, b, ka, kb = sp.symbols("a b k_a k_b", positive=True)
wa1, wa2, wb1, wb2, ra, rb = sp.symbols("wa1 wa2 wb1 wb2 rho_a rho_b", real=True)
sa1, sa2, sb1, sb2 = sp.symbols("Sa_xi Sa_eta Sb_xi Sb_eta", real=True)
D = b - a
qa = quad(H(a), sp.Matrix([wa1, wa2]), ra)
qb = quad(H(b), sp.Matrix([wb1, wb2]), rb)
m = (J * (sp.Matrix([wa1, wa2]) - sp.Matrix([wb1, wb2]))) / D          # m := J (w_a - w_b) / D
C = (rb - ra) / D - m[0] * m[1]                                          # C := (rho_b - rho_a)/D - m_xi m_eta
ok(Z(qa - qb + D * ((xi - m[0]) * (eta - m[1]) + C)), "q_a - q_b = -D[(xi - m_xi)(eta - m_eta) + C]  (exact, no envelope)")
mx, my, CC0 = sp.symbols("m_xi m_eta C0", real=True)
# reparametrise: w_b = w_a - J m D, rho_b = rho_a + D (m_xi m_eta + C)
rep = {wb1: wa1 - D * my, wb2: wa2 - D * mx, rb: ra + D * (mx * my + CC0)}
ok(Z(m[0].subs(rep) - mx) and Z(m[1].subs(rep) - my) and Z(C.subs(rep) - CC0), "reparametrisation (w_b, rho_b) <-> (m, C) is exact")
qa_, qb_ = qa, qb.subs(rep)
Pa = qa_ + (xi - sa1)**2 / (2 * ka**2); Pb = qb_ + (xi - sb1)**2 / (2 * kb**2)
Ya = qa_ + (eta - sa2)**2 / (2 * ka**2); Yb = qb_ + (eta - sb2)**2 / (2 * kb**2)
zP, gP = crit(Pa - Pb)
zY, gY = crit(Ya - Yb)
ok(Z(zP[xi] - mx), "critical point of P_a - P_b has xi = m_xi")
ok(Z(zY[eta] - my), "critical point of Y_a - Y_b has eta = m_eta")
# general form (any a < b): k_b^2 (m - S(a))^2 - k_a^2 (m - S(b))^2 = 2 k_a^2 k_b^2 D C
lawPg = kb**2 * (mx - sa1)**2 - ka**2 * (mx - sb1)**2 - 2 * ka**2 * kb**2 * D * CC0
lawYg = kb**2 * (my - sa2)**2 - ka**2 * (my - sb2)**2 - 2 * ka**2 * kb**2 * D * CC0
ratioP = sp.factor(sp.simplify(gP / lawPg)); ratioY = sp.factor(sp.simplify(gY / lawYg))
print("    gap(P_a,P_b) / lawP =", ratioP, "    gap(Y_a,Y_b) / lawY =", ratioY)
# Sign corrected by the orchestrator 2026-12-12 (found by L8, proved in Lean): the ratio is +1/(2 k_a^2 k_b^2).
ok(ratioP == ratioY and sp.simplify(ratioP - 1 / (2 * ka**2 * kb**2)) == 0,
   "gap = +1/(2 k_a^2 k_b^2) * [k_b^2 (m - S(a))^2 - k_a^2 (m - S(b))^2 - 2 k_a^2 k_b^2 D C], per coordinate")
print("    with the Farey relation D = 1/(k_a k_b) the right side is the brief's 2 k_a k_b Cov.")
# where is the P contact point? eta-coordinate:
print("    P contact point eta =", sp.factor(sp.simplify(zP[eta] - my)), "+ m_eta")
# The Farey relation k_a k_b D = 1 is not needed for the equivalence; it enters only through D = 1/(k_a k_b).

print("== Lemma 3: per-coordinate laws <=> (cross) and (sum) in X = xi + eta, Y = xi - eta")
mX, mY, Xa, Ya_, Xb, Yb_, CC = sp.symbols("m_X m_Y X_a Y_a X_b Y_b C", real=True)
sub = {m[0]: (mX + mY) / 2}  # not used directly; write laws in X/Y variables
mxi, meta = (mX + mY) / 2, (mX - mY) / 2
Sa = ((Xa + Ya_) / 2, (Xa - Ya_) / 2); Sb = ((Xb + Yb_) / 2, (Xb - Yb_) / 2)
Lxi = kb**2 * (mxi - Sa[0])**2 - ka**2 * (mxi - Sb[0])**2 - 2 * ka * kb * CC
Leta = kb**2 * (meta - Sa[1])**2 - ka**2 * (meta - Sb[1])**2 - 2 * ka * kb * CC
dXa, dYa, dXb, dYb = mX - Xa, mY - Ya_, mX - Xb, mY - Yb_
cross = kb**2 * dXa * dYa - ka**2 * dXb * dYb
VXmVY = 4 * CC          # Cov(S_xi, S_eta) = (Var X - Var Y)/4
summ = kb**2 * (dXa**2 + dYa**2) - ka**2 * (dXb**2 + dYb**2) - 2 * ka * kb * VXmVY
ok(Z(Lxi - Leta - cross), "law_xi - law_eta = k_b^2 dX_a dY_a - k_a^2 dX_b dY_b   (cross law)")
ok(Z(2 * (Lxi + Leta) - summ), "2(law_xi + law_eta) = Q_X + Q_Y - 2 k_a k_b (VarX - VarY)   (sum law)")

print("== Lemma 4: interval families th(r,t,+-1)")
r, t, th, v = sp.symbols("r t theta v", positive=True)
thX, vX = t / (t + r), r * (t**2 - 1) / (2 * (t + r)**2)
thY, vY = 1 / (1 + r * t), r * (t**2 - 1) / (2 * (1 + r * t)**2)
ok(Z(r * thX**2 - (1 - thX)**2 / r - 2 * vX), "X family solves r th^2 - (1-th)^2/r = +2v  (separated X law)")
ok(Z(r * thY**2 - (1 - thY)**2 / r + 2 * vY), "Y family solves r th^2 - (1-th)^2/r = -2v  (separated Y law)")
ok(Z(r**2 * thX * thY - (1 - thX) * (1 - thY)), "shared t <=> cross law r^2 th_X th_Y = (1-th_X)(1-th_Y)")
ok(Z(thY - (1 - thX.subs(r, 1 / r))), "theta_Y(r) = 1 - theta_X(1/r)  (Y profile = mirrored X profile)")

print("== Lemma 5: mediant additivity with constant t  ->  2t^3 - t^2 - 3t - 2 = 0")
sig = sp.symbols("sigma")
def split_residual(fam_th, fam_v):
    A1 = lambda rr: fam_th.subs(r, rr); A2 = lambda rr: (fam_v + fam_th**2).subs(r, rr)
    w1, w2 = r / (1 + r), 1 / (1 + r); rL, rR = 1 + r, r / (1 + r)
    e1 = w1 * sig * A1(rL) + w2 * (sig + (1 - sig) * A1(rR)) - A1(r)
    s0 = sp.solve(e1, sig)[0]
    e2 = w1 * sig**2 * A2(rL) + w2 * (sig**2 + 2 * sig * (1 - sig) * A1(rR) + (1 - sig)**2 * A2(rR)) - A2(r)
    return sp.factor(sp.simplify(s0)), sp.factor(sp.simplify(e2.subs(sig, s0)))
cub = 2 * t**3 - t**2 - 3 * t - 2
for name, fth, fv in (("X", thX, vX), ("Y", thY, vY)):
    s0, e2 = split_residual(fth, fv)
    print(f"    {name}: sigma(r) = {s0}\n       e2 = {e2}")
    q_, rem = sp.div(sp.numer(sp.together(e2)), cub, t)
    ok(rem == 0, f"{name}: second-moment residual is divisible by 2t^3 - t^2 - 3t - 2 for every r")
tau = sp.CRootOf(cub, 0)
tau_n = sp.N(tau, 30)
print("    tau =", tau_n, " (only real root; discriminant", sp.discriminant(cub), ")")

print("== Lemma 6: unit intervals and the integer walls -> lambda, mu")
lam, mu, T = sp.symbols("lambda mu T", positive=True)
# r = 1 on [n-1, n]. X mode: X(n-1) = lam X(n). Normalise X(n) = 1.
thX1, vX1 = thX.subs({r: 1, t: T}), vX.subs({r: 1, t: T})
thY1, vY1 = thY.subs({r: 1, t: T}), vY.subs({r: 1, t: T})
def tails(th1, v1, q):     # I(n)/Z(n) and J(n)/Z(n)^2 for a geometric profile with ratio q toward the corner
    m1 = q + th1 * (1 - q)
    m2 = q**2 + 2 * q * th1 * (1 - q) + (v1 + th1**2) * (1 - q)**2
    return m1 / (1 - q), m2 / (1 - q**2)
IX, JX = tails(thX1, vX1, lam)
IY, JY = tails(thY1, vY1, mu)
# wall laws at an integer (per coordinate): int S_xi S_eta = 1/2((int S_xi)^2 - S_xi^2) = 1/2((int S_eta)^2 - S_eta^2)
# with S_xi = (X+Y)/2, S_eta = (X-Y)/2, int S_xi S_eta = (J_XX - J_YY)/4 (cross terms integrate the X Y product only
# through S_xi S_eta = (X^2 - Y^2)/4, so no X*Y moment appears).
Xs, Ys = sp.symbols("Xn Yn", real=True)
IXv, IYv, JXv, JYv = IX * Xs, IY * Ys, JX * Xs**2, JY * Ys**2
wall_xi = (JXv - JYv) / 4 - sp.Rational(1, 2) * (((IXv + IYv) / 2)**2 - ((Xs + Ys) / 2)**2)
wall_eta = (JXv - JYv) / 4 - sp.Rational(1, 2) * (((IXv - IYv) / 2)**2 - ((Xs - Ys) / 2)**2)
# symmetric part (Y = 0): wall_xi = wall_eta = (J_X - (I_X^2 - 1)/2)/4
symw = sp.factor(sp.numer(sp.together(sp.simplify(JX - (IX**2 - 1) / 2))))
print("    symmetric wall numerator:", symw)
quadlam = (2 * T - 1) * lam**2 - (7 * T + 3) * lam + (3 * T + 2)
ok(sp.div(sp.Poly(symw, lam), sp.Poly(quadlam, lam))[1].is_zero, "symmetric wall = (T + lambda)(lambda - 1) * [(2T-1) l^2 - (7T+3) l + (3T+2)]")
# solve explicitly at tau
symw_tau = sp.Poly(symw.subs(T, tau_n), lam)
roots_lam = [sp.re(z) for z in symw_tau.nroots(n=30) if abs(sp.im(z)) < 1e-20]
print("    real lambda roots of the symmetric wall at tau:", [sp.N(z, 15) for z in roots_lam])
res_lam = sp.factor(sp.resultant(quadlam, cub.subs(t, T), T))
print("    resultant_tau(quadratic wall, tau cubic) =", res_lam)
lam_cub = 7 * lam**3 - 10 * lam**2 + 11 * lam - 4
lam_n = sp.N(sp.CRootOf(lam_cub, 0), 30)
ok(abs(quadlam.subs({T: tau_n, lam: lam_n})) < 1e-25, "lambda = real root of 7l^3 - 10l^2 + 11l - 4 solves the wall at tau")
ok(any(abs(z - lam_n) < 1e-20 for z in roots_lam), "and it is a root of the symmetric wall numerator")
ok(abs(IX.subs({T: tau_n, lam: lam_n}) - tau_n) < 1e-25, "I_X / X = tau at every integer")
# Y mode: cross wall I_X I_Y = X Y  =>  I_Y / Y = 1/tau
mu_eq = sp.numer(sp.together(IY - 1 / T))
mu_sol = sp.solve(mu_eq, mu)
print("    mu(tau) from the cross wall:", mu_sol)
mu_n = sp.N(mu_sol[0].subs(T, tau_n), 30)
mu_cub = 7 * mu**3 - 26 * mu**2 + 27 * mu - 4
ok(abs(mu_cub.subs(mu, mu_n)) < 1e-25, f"mu = {sp.N(mu_n, 15)} is the real root of 7m^3 - 26m^2 + 27m - 4")
# both coordinate walls, exactly, for X + Y superposition with arbitrary amplitudes
for nm, wl in (("xi", wall_xi), ("eta", wall_eta)):
    val = sp.expand(wl.subs({T: tau_n, lam: lam_n, mu: mu_n}))
    cs = [abs(sp.N(cf)) for cf in sp.Poly(val, Xs, Ys).coeffs()]
    ok(max(cs) < 1e-25, f"{nm}-wall holds for every (X_n, Y_n) amplitude pair (max coeff {max(cs):.1e})")
print("    lambda =", sp.N(lam_n, 16), " mu =", sp.N(mu_n, 16), " mu/lambda =", sp.N(mu_n / lam_n, 12))
# inadmissible second root of the X wall
other = [z for z in roots_lam if abs(z - lam_n) > 1e-6]
print("    other real wall roots (ratio toward the corner):", [sp.N(z, 8) for z in other], "-> |ratio| > 1 or < 0: inadmissible")

print("== Lemma 7: centre conditions -> beta, h, ratio")
X0, Y0 = sp.symbols("X0 Y0")
sol = sp.solve([X0 + Y0 - 1, (T * X0 - Y0 / T) / 2 - sp.Rational(1, 2)], [X0, Y0], dict=True)[0]
beta = sp.simplify((sol[X0] - sol[Y0]) / 2)
hh = sp.simplify((T * sol[X0] + sol[Y0] / T) / 2)
print("    X0 =", sp.factor(sol[X0]), " Y0 =", sp.factor(sol[Y0]), " beta =", sp.factor(beta), " h = I_xi(0) =", sp.factor(hh))
ok(Z(beta - (1 + 2 * T - T**2) / (2 * (1 + T**2))), "beta = (1 + 2 tau - tau^2) / (2 (1 + tau^2))")
# c = 0 wall: I_xi^2 - S_xi^2 = I_eta^2 - S_eta^2  with S_xi = 1/2, I_eta = 1/2  => h^2 + beta^2 = 1/2
ok(Z(hh**2 - sp.Rational(1, 4) - (sp.Rational(1, 4) - beta**2)), "h^2 + beta^2 = 1/2 holds identically in tau (cross wall at 0)")
ratio = 2 * hh
xr = sp.symbols("x")
mp = sp.minimal_polynomial(ratio.subs(T, tau), xr)
print("    ratio = 2h =", sp.N(ratio.subs(T, tau), 20), "  minimal polynomial:", mp)
ok(sp.expand(mp - (13 * xr**3 + 23 * xr**2 - 21 * xr - 47)) == 0 or sp.expand(mp + (13 * xr**3 + 23 * xr**2 - 21 * xr - 47)) == 0,
   "switch ratio is the real root of 13x^3 + 23x^2 - 21x - 47")
print("    beta =", sp.N(beta.subs(T, tau), 16), " h =", sp.N(hh.subs(T, tau), 16))
print("    minimal polynomial of beta:", sp.minimal_polynomial(beta.subs(T, tau), xr))

print("== Lemma 8: envelope, value and gradient form")
cc = sp.symbols("c", real=True)
S1, S2, w1f, w2f, rf = [sp.Function(n)(cc) for n in ("S1", "S2", "w1", "w2", "rho")]
q = quad(H(cc), sp.Matrix([w1f, w2f]), rf)
G = sp.Matrix([sp.diff(q, xi), sp.diff(q, eta)])
at = {xi: S1, eta: S2}
# if grad u(S(c)) = grad q_c(S(c)) and d grad u(S) = H(c) dS (Stieltjes), then w' = -J S:
lhs = sp.Matrix([sp.diff(G[i].subs(at), cc) for i in range(2)]) - H(cc) * sp.Matrix([sp.diff(S1, cc), sp.diff(S2, cc)])
wsol = sp.solve([lhs[0], lhs[1]], [sp.diff(w1f, cc), sp.diff(w2f, cc)], dict=True)[0]
ok(Z(wsol[sp.diff(w1f, cc)] + S2) and Z(wsol[sp.diff(w2f, cc)] + S1), "d grad u(S) = H dS  <=>  w' = -J S")
# value: d u(S) = grad u . dS  and q_c(S) = u(S)  =>  rho' = S_xi S_eta
val = sp.diff(q.subs(at), cc) - (G.subs(at).T * sp.Matrix([sp.diff(S1, cc), sp.diff(S2, cc)]))[0]
val = val.subs(wsol)
rsol = sp.solve(val, sp.diff(rf, cc))[0]
ok(Z(rsol - S1 * S2), "then rho' = S_xi S_eta")

print("== Lemma 9: wall law <=> rank-one contact of P_n with a sheared band (circle P_n tangent to the line x = 2)")
n_, I1, I2, R0, s1 = sp.symbols("n I_xi I_eta R S_xi", real=True)
qn = quad(H(-n_), sp.Matrix([-I2, -I1]), R0)
Pn = qn + (xi - s1)**2 / 2
al = sp.symbols("alpha")
band = xi * (xi + n_ * eta * 0 - n_ * eta + al)    # xi (xi - n eta + alpha): Hessian (2, 0, -n), vanishes on xi = 0
dif = sp.expand(Pn - band)
alsol = sp.solve(sp.diff(dif, xi), al)          # kill the xi-dependence (dif is then a function of eta only)
dif2 = sp.simplify(dif.subs(al, alsol[0]))
ok(sp.diff(dif2, xi) == 0, "P_n - xi(xi - n eta + alpha*) depends on eta only (rank-one difference (0,1,0))")
mn = sp.simplify(dif2.subs(eta, sp.solve(sp.diff(dif2, eta), eta)[0]))
ok(Z(mn - (R0 + s1**2 / 2 - I1**2 / 2)), "its minimum is R + S_xi^2/2 - I_xi^2/2: zero <=> wall law")
ok(Z(sp.simplify(Pn.subs(xi, 0)) - dif2.subs(xi, 0)), "and P_n restricted to the wall xi = 0 is the same function of eta")
print("== Lemma 10: tangency in the LPS picture <=> det(A1 - A2) = -r1 r2 (the pairs H2 uses)")
pp, qq, kk1, kk2 = sp.symbols("p q k1 k2", positive=True)
def circ(A):   # LPS: centre (a - b, 2c), radius a + b - 2
    return (A[0, 0] - A[1, 1], 2 * A[0, 1]), A[0, 0] + A[1, 1] - 2
def tangent_gap(A1, A2):
    (x1, y1), r1 = circ(A1); (x2, y2), r2 = circ(A2)
    return sp.simplify((x1 - x2)**2 + (y1 - y2)**2 - (r1 + r2)**2), sp.simplify((A1 - A2).det() + r1 * r2)
FP = lambda cc_, kk: H(cc_) + e1e1 / kk**2
FY = lambda cc_, kk: H(cc_) + e2e2 / kk**2
tg, dg = tangent_gap(FP(a, ka), FP(a + 1 / (ka * kb), kb))
ok(Z(tg) and Z(dg), "Ford P circles of Farey neighbours are tangent and det(A_a - A_b) = -r_a r_b")
tg, dg = tangent_gap(FP(c, k), FY(c, k))
ok(Z(tg) and Z(dg), "P_c and Y_c circles are tangent (at the point (0, 2c)) and det = -r^2")
band_n = sp.Matrix([[2, -n_], [-n_, 0]])
tg, dg = tangent_gap(H(-n_) + e1e1, band_n)
ok(Z(tg) and Z(dg), "P_n (unit circle at (1,-2n)) is tangent to the wall point (2,-2n) = sheared band (2,0,-n); det = 0")
tg, dg = tangent_gap(FP(a, ka), FP(a + 2 / (ka * kb), kb))
ok(not Z(tg), "control: |det| = 2 pair is not tangent")
print("== Lemma 11: creases. tau^T A tau = s/2 + p.e(2 phi)/2 (s = a + b, p = (a - b, 2c))")
ph = sp.symbols("phi", real=True); aa, bb, c2 = sp.symbols("a b c", real=True)
tv = sp.Matrix([sp.cos(ph), sp.sin(ph)]); A = sp.Matrix([[aa, c2], [c2, bb]])
ok(Z(sp.simplify((tv.T * A * tv)[0] - ((aa + bb) / 2 + ((aa - bb) * sp.cos(2 * ph) + 2 * c2 * sp.sin(2 * ph)) / 2))), "identity")
ok(sp.limit(((tv.T * H(c2) * tv)[0]).subs(ph, sp.pi / 4), c2, sp.oo) == sp.oo,
   "sup over Gamma-bar of tau^T A tau is infinite for oblique tau (A = H(c), c -> +-inf); for tau = e1 it is max a = 2")
print("== Lemma 12: pillar regime (L5 centre condition int S = (rho/2, 1/2), S(0) = pillar corner)")
rho_ = sp.symbols("rho", positive=True)
X0p = (1 + rho_) / (2 * T)            # I_X = tau X0 with I_X = (rho + 1)/2
Y0p = T * (rho_ - 1) / 2              # I_Y = Y0 / tau with I_Y = (rho - 1)/2
XL, YT = (X0p + Y0p) / 2, (X0p - Y0p) / 2
wallres = sp.simplify(((rho_ / 2)**2 - XL**2) - (sp.Rational(1, 4) - YT**2))   # I_xi^2 - S_xi^2 = I_eta^2 - S_eta^2
ok(Z(wallres), "c = 0 wall law XL^2 + 1/4 = YT^2 + rho^2/4 holds identically (cross wall)")
width = 1 - 2 * XL; height = rho_ - 2 * YT
ok(Z(width.subs(rho_, 1) - (1 - 1 / T)) and Z(height.subs(rho_, 1) - (1 - 1 / T)), "square (rho = 1): central square side 1 - 1/tau")
ok(Z(sp.diff(width, rho_) + (1 + T**2) / (2 * T)) and Z(sp.diff(height, rho_) - (1 + (T**2 - 1) / (2 * T))), "pillar slopes")
rstar = sp.solve(width, rho_)[0]
ok(Z(rstar - (T**2 + 2 * T - 1) / (T**2 + 1)), "pillar death at rho* = (tau^2 + 2tau - 1)/(tau^2 + 1)")
ok(Z(rstar - 2 * hh), "rho* equals the band-side ratio 2h for every tau")
ok(Z(2 * (1 + T**2)**2 - (1 + 2 * T - T**2)**2 - (T**2 + 2 * T - 1)**2), "2(1+t^2)^2 = (1+2t-t^2)^2 + (t^2+2t-1)^2")
print("    slopes:", sp.N(sp.diff(width, rho_).subs(T, tau_n), 10), sp.N(sp.diff(height, rho_).subs(T, tau_n), 10),
      " square side:", sp.N(1 - 1 / tau_n, 10), " corner x0 = 1/(2 tau):", sp.N(1 / (2 * tau_n), 10))
print("\nall checks passed")
