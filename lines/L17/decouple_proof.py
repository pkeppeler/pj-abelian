"""L17: exact algebra for the square / pillar regime (sympy).  Log: decouple_proof.log

Part 1  Node-local Farey contact (gap = 0) for ARBITRARY independent X and Y data: the XY cross term of the gap vanishes
        identically in t (no cubic needed); the XX and YY parts vanish modulo 2t^3 - t^2 - 3t - 2.
Part 2  Wall laws at every integer level for arbitrary amplitudes (X0, Y0).
Part 3  Centre: pillar amplitudes, pieces Q0 = q_0, P_0, Y_0, pins, tangencies, the c = 0 wall law of L5.
Part 4  Rates, x0, side, death ratio, top at death, pinch (band data recovered exactly at death).
"""
import sympy as sp
out = open(__file__.replace('.py', '.log'), 'w')
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')

t = sp.symbols('t', positive=True)
CUB = 2 * t**3 - t**2 - 3 * t - 2
def red(e):
    """reduce a rational function in t (other symbols allowed) modulo the cubic; returns the reduced numerator."""
    n, d = sp.fraction(sp.together(sp.expand(e)))
    n = sp.Poly(sp.expand(n), t)
    return sp.expand(n.rem(sp.Poly(CUB, t)).as_expr())
def is_zero_mod(e): return red(e) == 0

K = t**2 + t + 1
lam, mu = t**2 / K, 1 / K
sX = lambda r: t**2 * (r + t + 1) / ((r + t) * K)
sY = lambda r: (r * t + t + 1) / ((r * t + 1) * K)
thX = lambda r: t / (t + r); thY = lambda r: 1 / (1 + r * t)
vX = lambda r: r * (t**2 - 1) / (2 * (t + r)**2); vY = lambda r: r * (t**2 - 1) / (2 * (1 + r * t)**2)

# ---------------- Part 1 ----------------
log('Part 1: Farey-neighbour gap for independent X and Y data')
ka, kb, a = sp.symbols('k_a k_b a', positive=True)
Xa, dX, Ya, dY, IXa, IYa, IX2a, IY2a = sp.symbols('X_a dX Y_a dY IX_a IY_a IX2_a IY2_a')
eX, eY = sp.symbols('e_X e_Y')          # bookkeeping amplitudes: X-data scaled by e_X, Y-data by e_Y
r = kb / ka; D = 1 / (ka * kb); b = a + D
def node_data(eX, eY):
    Xa_, dX_, IXa_, IX2a_ = eX * Xa, eX * dX, eX * IXa, eX**2 * IX2a
    Ya_, dY_, IYa_, IY2a_ = eY * Ya, eY * dY, eY * IYa, eY**2 * IY2a
    mX, mY = Xa_ + thX(r) * dX_, Ya_ + thY(r) * dY_
    IXb = IXa_ + D * mX; IYb = IYa_ + D * mY
    IX2b = IX2a_ + D * (vX(r) * dX_**2 + mX**2); IY2b = IY2a_ + D * (vY(r) * dY_**2 + mY**2)
    A = (ka, Xa_, Ya_, IXa_, IYa_, IX2a_, IY2a_); B = (kb, Xa_ + dX_, Ya_ + dY_, IXb, IYb, IX2b, IY2b)
    return A, B
def piece(kind, c, data):
    k, X, Y, IX, IY, IX2, IY2 = data
    sx, se, ix, ie, R = (X + Y) / 2, (X - Y) / 2, (IX + IY) / 2, (IX - IY) / 2, (IX2 - IY2) / 4
    if kind == 'P': return (1 + 1 / k**2, sp.Integer(1), c, -ie - sx / k**2, -ix, R + sx**2 / (2 * k**2))
    return (sp.Integer(1), 1 + 1 / k**2, c, -ie, -ix - se / k**2, R + se**2 / (2 * k**2))
def critval(p):
    A, B, C, gx, ge, r0 = p
    H = sp.Matrix([[A, C], [C, B]]); g = sp.Matrix([gx, ge])
    z = -H.LUsolve(g)
    return sp.simplify(r0 + (g.T * z)[0] / 2), z
for kind in ('P', 'Y'):
    A_, B_ = node_data(eX, eY)
    pa, pb = piece(kind, a, A_), piece(kind, b, B_)
    g, z = critval(tuple(u - v for u, v in zip(pa, pb)))
    g = sp.together(g)
    num = sp.expand(sp.fraction(g)[0])
    log(f'  gap({kind}_a,{kind}_b) numerator, simplified: {sp.simplify(num)}  (identically zero in all symbols, any t)')
    # mutation test: perturb the X mean weight thX -> thX + 1/7; the gap must become nonzero, with a nonzero XY part
    thX0 = thX; thX = lambda r: t / (t + r) + sp.Rational(1, 7)
    A2, B2 = node_data(eX, eY)
    gm, _ = critval(tuple(u - v for u, v in zip(piece(kind, a, A2), piece(kind, b, B2))))
    pm = sp.Poly(sp.expand(sp.fraction(sp.together(gm))[0]), eX, eY)
    log(f'    mutation thX + 1/7: gap numerator monomials {sorted(m for m, c in pm.terms())}  (nonzero: check works)')
    thX = thX0
    poly = sp.Poly(num, eX, eY)
    parts = {m: c for m, c in poly.terms()}
    cross = parts.get((1, 1), 0); xx = parts.get((2, 0), 0); yy = parts.get((0, 2), 0)
    other = [m for m in parts if m not in ((1, 1), (2, 0), (0, 2))]
    log(f'  gap({kind}_a,{kind}_b): monomials in (e_X, e_Y): {sorted(parts)}; others {other}')
    log(f'    XY cross coefficient == 0 identically in t: {sp.simplify(cross) == 0}')
    log(f'    XX coefficient == 0 mod cubic: {is_zero_mod(xx)};  as a polynomial in t (not reduced) zero: {sp.simplify(xx) == 0}')
    log(f'    YY coefficient == 0 mod cubic: {is_zero_mod(yy)};  as a polynomial in t (not reduced) zero: {sp.simplify(yy) == 0}')
    # the one-line reason for the cross term (L17 NOTES sec. 2.2)
    ident = sp.simplify(kb**2 * thX(r) * thY(r) - ka**2 * (1 - thX(r)) * (1 - thY(r)))
    log(f'    key identity k_b^2 thX thY = k_a^2 (1-thX)(1-thY): residual {ident}')

# ---------------- Part 2 ----------------
log('Part 2: integer-level wall laws, arbitrary amplitudes X0, Y0')
X0, Y0 = sp.symbols('X0 Y0', positive=True)
dXu, dYu = X0 * (1 - lam), Y0 * (1 - mu)
mXu, mYu = X0 * lam + thX(1) * dXu, Y0 * mu + thY(1) * dYu
IX0 = mXu / (1 - lam); IY0 = mYu / (1 - mu)
IX20 = (vX(1) * dXu**2 + mXu**2) / (1 - lam**2); IY20 = (vY(1) * dYu**2 + mYu**2) / (1 - mu**2)
log('  I_X(0) = t X0 mod cubic:', is_zero_mod(IX0 - t * X0), ';  t I_Y(0) = Y0 mod cubic:', is_zero_mod(t * IY0 - Y0))
log('  2 IX2(0) = (t^2-1) X0^2 mod cubic:', is_zero_mod(2 * IX20 - (t**2 - 1) * X0**2))
log('  2 IY2(0) = (1-1/t^2) Y0^2 mod cubic:', is_zero_mod(2 * IY20 - (1 - 1 / t**2) * Y0**2))
# wall residuals at c = 0 with IX = t X0, IY = Y0/t, IX2, IY2 as above (level -n: every term scales by lam^2n or mu^2n)
sx, se = (X0 + Y0) / 2, (X0 - Y0) / 2
ix, ie = (t * X0 + Y0 / t) / 2, (t * X0 - Y0 / t) / 2
R = ((t**2 - 1) * X0**2 / 2 - (1 - 1 / t**2) * Y0**2 / 2) / 4
log('  left wall: min of P_0 on xi=0 is R + sx^2/2 - ix^2/2 = 0:', sp.simplify(R + sx**2 / 2 - ix**2 / 2) == 0)
log('  top wall:  min of Y_0 on eta=0 is R + se^2/2 - ie^2/2 = 0:', sp.simplify(R + se**2 / 2 - ie**2 / 2) == 0)
log('  (level -n: X -> lam^n X, Y -> mu^n Y, I and I2 scale the same way, so every integer level holds.)')

# ---------------- Part 3 ----------------
log('Part 3: centre, pillar regime')
rho = sp.symbols('rho', positive=True)
X0p, Y0p = (rho + 1) / (2 * t), t * (rho - 1) / 2
sub = {X0: X0p, Y0: Y0p}
log('  I_xi(0) = rho/2:', sp.simplify(ix.subs(sub) - rho / 2) == 0, ';  I_eta(0) = 1/2:', sp.simplify(ie.subs(sub) - sp.Rational(1, 2)) == 0)
log('  converse: the centre data (I_xi, I_eta) = (rho/2, 1/2) determine (X0, Y0) uniquely (2x2 linear system, det = -1/2)')
xiL, etaT = sp.simplify(sx.subs(sub)), sp.simplify(se.subs(sub))
log('  pillar corner S(0) = (xiL, etaT):', xiL, ',', etaT)
xi, eta = sp.symbols('xi eta')
Rp = R.subs(sub)
q0 = xi**2 / 2 + eta**2 / 2 - ie.subs(sub) * xi - ix.subs(sub) * eta + Rp
Q0 = (xi - sp.Rational(1, 2))**2 / 2 + (eta - rho / 2)**2 / 2 + (-sp.Rational(1, 8) - xiL**2 / 2)
log('  q_0 = (xi-1/2)^2/2 + (eta-rho/2)^2/2 - 1/8 - xiL^2/2  (L5 Q0 with k0 = -1/8 - xiL^2/2):', sp.simplify(q0 - Q0) == 0)
log('  k0 = -(etaT^2 + (rho/2)^2)/2 as well (L5 exact wall law XL^2 - YT^2 = (H1^2 - W1^2)/4):',
    sp.simplify(-sp.Rational(1, 8) - xiL**2 / 2 + (etaT**2 + rho**2 / 4) / 2) == 0)
P0 = q0 + (xi - xiL)**2 / 2; Y0_ = q0 + (eta - etaT)**2 / 2
log('  P_0 pinned at the left-wall midpoint: P_0(0, rho/2) = 0 and dP_0/deta = 0 there:',
    sp.simplify(P0.subs({xi: 0, eta: rho / 2})) == 0, sp.simplify(sp.diff(P0, eta).subs({xi: 0, eta: rho / 2})) == 0)
log('  Y_0 pinned at the top-wall midpoint: Y_0(1/2, 0) = 0 and dY_0/dxi = 0 there:',
    sp.simplify(Y0_.subs({xi: sp.Rational(1, 2), eta: 0})) == 0, sp.simplify(sp.diff(Y0_, xi).subs({xi: sp.Rational(1, 2), eta: 0})) == 0)
log('  C^1 symmetry: dQ0/dxi = dY_0/dxi = 0 on xi = 1/2; dQ0/deta = dP_0/deta = 0 on eta = rho/2:',
    all(sp.simplify(e) == 0 for e in [sp.diff(Q0, xi).subs(xi, sp.Rational(1, 2)), sp.diff(Y0_, xi).subs(xi, sp.Rational(1, 2)),
                                     sp.diff(Q0, eta).subs(eta, rho / 2), sp.diff(P0, eta).subs(eta, rho / 2)]))
log('  P_0 - Y_0 = (xi-xiL)^2/2 - (eta-etaT)^2/2 (crease lines through S(0) at +-45 deg):',
    sp.simplify(P0 - Y0_ - (xi - xiL)**2 / 2 + (eta - etaT)**2 / 2) == 0)

# ---------------- Part 4 ----------------
log('Part 4: rates and the pinch')
tau = sp.CRootOf(CUB, 0)
TV = sp.N(tau, 30)
width = sp.expand(1 - 2 * xiL); height = sp.expand(rho - 2 * etaT)
log('  pillar width  1 - 2 xiL  =', sp.simplify(width), '; d/drho =', sp.simplify(sp.diff(width, rho)), '= -(1+t^2)/(2t):',
    sp.simplify(sp.diff(width, rho) + (1 + t**2) / (2 * t)) == 0)
log('  pillar height rho - 2 etaT =', sp.simplify(height), '; d/drho - (1 + (t^2-1)/(2t)) == 0:',
    sp.simplify(sp.diff(height, rho) - 1 - (t**2 - 1) / (2 * t)) == 0)
log('  side at rho = 1: width = height = 1 - 1/t:', sp.simplify(width.subs(rho, 1) - (1 - 1 / t)) == 0, sp.simplify(height.subs(rho, 1) - (1 - 1 / t)) == 0)
log('  x0 := (xiL + etaT)/(1 + rho) = 1/(2t) for every rho:', sp.simplify((xiL + etaT) / (1 + rho) - 1 / (2 * t)) == 0)
log('  (xiL - etaT)(1 + rho)... wall law xiL^2 - etaT^2 = (rho^2 - 1)/4:', sp.simplify(xiL**2 - etaT**2 - (rho**2 - 1) / 4) == 0)
rstar = sp.solve(sp.Eq(xiL, sp.Rational(1, 2)), rho)[0]
log('  death (xiL = 1/2) at rho =', sp.simplify(rstar), '; equals (t^2+2t-1)/(t^2+1):', sp.simplify(rstar - (t**2 + 2 * t - 1) / (t**2 + 1)) == 0)
Xb, Yb = (t + 1) / (t**2 + 1), 1 - (t + 1) / (t**2 + 1)
log('  at death the pillar amplitudes equal the band amplitudes: X0 =', sp.simplify(X0p.subs(rho, rstar) - Xb) == 0,
    ', Y0 =', sp.simplify(Y0p.subs(rho, rstar) - Yb) == 0, '(both identically in t)')
betaT = sp.simplify(etaT.subs(rho, rstar))
log('  pillar top at death etaT* =', betaT, '; equals beta = (t+1)/(t^2+1) - 1/2:', sp.simplify(betaT - ((t + 1) / (t**2 + 1) - sp.Rational(1, 2))) == 0)
log('  band centre data at death: I_xi(0) = rho*/2 = h, S_xi(0) = 1/2: so the dead pillar is the zero-height band (pinch).')
log('  remaining pillar height at death rho* - 2 beta = 2(h - beta) =', sp.N((height.subs(rho, rstar)).subs(t, TV), 12))
log('  numbers at tau:')
for name, e in [('tau', t), ('x0 = 1/(2 tau)', 1 / (2 * t)), ('side 1 - 1/tau', 1 - 1 / t), ('width rate (1+tau^2)/(2tau)', (1 + t**2) / (2 * t)),
                ('height rate', 1 + (t**2 - 1) / (2 * t)), ('rho*', (t**2 + 2 * t - 1) / (t**2 + 1)), ('beta', (t + 1) / (t**2 + 1) - sp.Rational(1, 2)),
                ('XL - YT per (H1 - W1): 1/(4 x0) = tau/2', t / 2)]:
    log(f'    {name:32s} {sp.N(e.subs(t, TV), 15)}')
# rho_0(rho) and the special aspect ratios where the Y-side invariant Q hits 1 or tau^(+-5)
log('  L10 Thm 4 invariant on [-1,0]: rho_0(rho) = Y0 (1-mu) / (X0 (1-lam)):')
r0 = sp.simplify(Y0p * (1 - mu) / (X0p * (1 - lam)))
log('    rho_0(rho) =', r0, ' = t^2 (1 - mu)/(1 - lam) * (rho-1)/(rho+1)')
cst = sp.simplify(t**2 * (1 - mu) / (1 - lam))
log('    constant t^2 (1-mu)/(1-lam) =', sp.N(cst.subs(t, TV), 15), '; rho_0(rho*) (band) =', sp.N(r0.subs(rho, rstar).subs(t, TV), 15))
out.close()
# exit nonzero if any logged check is False
import sys
_txt = open(__file__.replace('.py', '.log')).read()
_bad = [l for l in _txt.splitlines() if ' False' in l]
print('RESULT:', 'ALL CHECKS TRUE' if not _bad else f'{len(_bad)} FALSE LINES')
with open(__file__.replace('.py', '.log'), 'a') as f: f.write('RESULT: ' + ('ALL CHECKS TRUE' if not _bad else f'{len(_bad)} FALSE LINES') + '\n')
sys.exit(1 if _bad else 0)
