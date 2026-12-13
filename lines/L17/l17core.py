"""L17 core: the L10 construction with free seam amplitudes (X0, Y0).  Float64, self-contained.

Same formulas as lines/L10/l10core.py (cross-checked in construct_check.py), except that the integer-level amplitudes
X(0) = X0, Y(0) = Y0 are parameters:
  band (L10):   X0 = (tau+1)/(tau^2+1), Y0 = 1 - X0               (S_xi(0) = 1/2, I_eta(0) = 1/2)
  pillar (L17): X0 = (rho+1)/(2 tau),   Y0 = tau (rho-1)/2         (I_xi(0) = rho/2, I_eta(0) = 1/2)
Piece = (a, b, cc, gx, ge, r0): u = a xi^2/2 + b eta^2/2 + cc xi eta + gx xi + ge eta + r0  (top-left quadrant,
xi from the left wall, eta down from the top wall, units of W+1).
"""
from fractions import Fraction as Fr
import numpy as np

def _root(coeffs, lo, hi):
    f = lambda x: sum(c * x ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs))
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) < 0) == (f(m) < 0): lo = m
        else: hi = m
    return (lo + hi) / 2

TAU = _root([2, -1, -3, -2], 1.5, 2.0)
K = TAU * TAU + TAU + 1
LAM = TAU * TAU / K          # = real root of 7l^3 - 10l^2 + 11l - 4 (L10 1.1, Lean lam_mul_K)
MU = 1 / K
RHOSTAR = (TAU ** 2 + 2 * TAU - 1) / (TAU ** 2 + 1)
BETA = (TAU + 1) / (TAU ** 2 + 1) - 0.5

def band_amps():
    X0 = (TAU + 1) / (TAU ** 2 + 1); return X0, 1 - X0
def pillar_amps(rho):
    return (rho + 1) / (2 * TAU), TAU * (rho - 1) / 2
def rho0_of(X0, Y0):
    """L10 Thm 4 invariant on the unit interval [-1, 0]: rho_0 = dY/dX there."""
    return Y0 * (1 - MU) / (X0 * (1 - LAM))

def sX(r): return TAU * TAU * (r + TAU + 1) / ((r + TAU) * K)
def sY(r): return (r * TAU + TAU + 1) / ((r * TAU + 1) * K)
def thX(r): return TAU / (TAU + r)
def thY(r): return 1 / (1 + r * TAU)
def vX(r): return r * (TAU ** 2 - 1) / (2 * (TAU + r) ** 2)
def vY(r): return r * (TAU ** 2 - 1) / (2 * (1 + r * TAU) ** 2)
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)

class Seam:
    """Seam on [-1, 0] by the mediant rule to depth D, integrals from -inf exact (closed-form leaf moments)."""
    def __init__(self, X0, Y0, D=10):
        self.X0, self.Y0, self.D = X0, Y0, D
        Xa, Xb, Ya, Yb = X0 * LAM, X0, Y0 * MU, Y0
        dX, dY = Xb - Xa, Yb - Ya
        mX, mY = Xa + thX(1) * dX, Ya + thY(1) * dY
        m2X, m2Y = vX(1) * dX * dX + mX * mX, vY(1) * dY * dY + mY * mY
        IX = mX * LAM / (1 - LAM); IY = mY * MU / (1 - MU)
        IX2 = m2X * LAM ** 2 / (1 - LAM ** 2); IY2 = m2Y * MU ** 2 / (1 - MU ** 2)
        pts = {}; leaves = []
        def rec(ca, cb, ka, kb, xa, xb, ya, yb, d):
            if d == 0:
                leaves.append((ca, cb, ka, kb, xa, xb, ya, yb)); return
            r = kb / ka; cm = med(ca, cb)
            xm, ym = xa + sX(r) * (xb - xa), ya + sY(r) * (yb - ya)
            rec(ca, cm, ka, ka + kb, xa, xm, ya, ym, d - 1)
            pts[cm] = [ka + kb, xm, ym]
            rec(cm, cb, ka + kb, kb, xm, xb, ym, yb, d - 1)
        pts[Fr(-1)] = [1, Xa, Ya]; pts[Fr(0)] = [1, Xb, Yb]
        rec(Fr(-1), Fr(0), 1, 1, Xa, Xb, Ya, Yb, D)
        pts[Fr(-1)] += [IX, IY, IX2, IY2]
        for (ca, cb, ka, kb, xa, xb, ya, yb) in leaves:
            r = kb / ka; L = float(cb - ca); dX, dY = xb - xa, yb - ya
            mX, mY = xa + thX(r) * dX, ya + thY(r) * dY
            IX += L * mX; IY += L * mY
            IX2 += L * (vX(r) * dX * dX + mX * mX); IY2 += L * (vY(r) * dY * dY + mY * mY)
            pts[cb] += [IX, IY, IX2, IY2]
        self.pts = pts

    def raw(self, c):
        c = Fr(c); n = 0
        while c < -1: c += 1; n += 1
        k, X, Y, IX, IY, IX2, IY2 = self.pts[c]
        if n:
            X, Y, IX, IY = X * LAM ** n, Y * MU ** n, IX * LAM ** n, IY * MU ** n
            IX2, IY2 = IX2 * LAM ** (2 * n), IY2 * MU ** (2 * n)
        return k, X, Y, IX, IY, IX2, IY2
    def at(self, c):
        k, X, Y, IX, IY, IX2, IY2 = self.raw(c)
        return k, (X + Y) / 2, (X - Y) / 2, (IX + IY) / 2, (IX - IY) / 2, (IX2 - IY2) / 4
    def q(self, c):
        k, sx, se, ix, ie, R = self.at(c)
        return (1.0, 1.0, float(c), -ie, -ix, R)
    def P(self, c):
        k, sx, se, ix, ie, R = self.at(c); k2 = float(k) ** 2
        return (1 + 1 / k2, 1.0, float(c), -ie - sx / k2, -ix, R + sx * sx / (2 * k2))
    def Yp(self, c):
        k, sx, se, ix, ie, R = self.at(c); k2 = float(k) ** 2
        return (1.0, 1 + 1 / k2, float(c), -ie, -ix - se / k2, R + se * se / (2 * k2))
    def S(self, c):
        return np.array(self.at(c)[1:3])

def ev(p, x, y):
    a, b, cc, gx, ge, r0 = p
    return a * x * x / 2 + b * y * y / 2 + cc * x * y + gx * x + ge * y + r0
def grad(p, x, y):
    a, b, cc, gx, ge, r0 = p
    return np.array([a * x + cc * y + gx, b * y + cc * x + ge])
def sub(p, q): return tuple(u - v for u, v in zip(p, q))
def hess(p): return np.array([[p[0], p[2]], [p[2], p[1]]])
def crit(p):
    H = hess(p); g = np.array([p[3], p[4]])
    z = np.linalg.solve(H, -g)
    return z, ev(p, *z)
def gap(p, q): return crit(sub(p, q))

# ---- walls (L10 Thm 3) ----
def sW(r): return (2 + r) / (3 * (1 + r))
def wall_data_of(p, swap=False):
    """(w, g) of a piece touching the top wall (swap=False) or left wall (swap=True)."""
    a, b, cc, gx, ge, r0 = p
    if swap: a, b, gx, ge = b, a, ge, gx
    w = -gx / a
    return w, ge, r0 - a * w * w / 2           # last entry: wall residual (must be 0)
def W_piece(c, k, w, g, swap=False):
    p = (1.0 / k ** 2, 2.0, float(c), -w / k ** 2, g, w * w / (2 * k ** 2))
    if swap: p = (p[1], p[0], p[2], p[4], p[3], p[5])
    return p
def build_wall(seam, n, D, swap=False):
    """top (swap=False, seeded by Y_n) or left (swap=True, seeded by P_n) wall family on [n, n+1]."""
    fam = {}
    for c in (Fr(n), Fr(n + 1)):
        p = seam.P(c) if swap else seam.Yp(c)
        w, g, res = wall_data_of(p, swap)
        fam[c] = (1, w, g)
    def rec(a, b, d):
        if d == 0: return
        ka, wa, ga = fam[a]; kb, wb, gb = fam[b]
        m = med(a, b); km = ka + kb; r = kb / ka
        wm = wa + sW(r) * (wb - wa)
        xam = (km * wa + ka * wm) / (ka + km)
        fam[m] = (km, wm, ga - float(m - a) * xam)
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(n), Fr(n + 1), D)
    return fam

# ---- hexagons (L10 Thm 5) ----
def Hr(r):
    return np.array([(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)], float)
def cscale(r):
    D2 = (6 * TAU ** 2 + 10 * TAU + 4) * r * r + (17 * TAU ** 2 + 17 * TAU + 10) * r + (6 * TAU ** 2 + 10 * TAU + 4)
    return TAU * (TAU + 1) / D2
def seam_hexagon(seam, a, b, side):
    """LPS hexagon of the seam triple (a, mediant, b); side 'P' or 'Y'."""
    ka, Xa, Ya = seam.raw(a)[:3]; kb, Xb, Yb = seam.raw(b)[:3]
    r = kb / ka; dX, dY = Xb - Xa, Yb - Ya
    F = seam.P if side == 'P' else seam.Yp
    zab = gap(F(a), F(b))[0]
    if side == 'P':
        lamv = dX * (r * TAU + 1) + dY * (r + TAU)
        return zab + cscale(r) * lamv * Hr(r)
    lamv = dX * (r * TAU + 1) - dY * (r + TAU)
    return zab + cscale(r) * lamv * Hr(r)[:, ::-1]

def pillar_corner(rho):
    X0, Y0 = pillar_amps(rho)
    return (X0 + Y0) / 2, (X0 - Y0) / 2
