"""L10 core: exact constructed seam and pieces (float64).  Self-contained (no dependence on other lines' code).

Seam on [-1, 0] by the mediant rule (NOTES sec. 1.1); other unit intervals by X(c - n) = lam^n X(c), Y(c - n) = mu^n Y(c).
Integrals from -inf are exact sums of closed-form leaf moments (mean X = X(a) + thX dX, Var X = vX dX^2, mirror for Y);
see NOTES sec. 2.0 for why the closed-form moments are the true moments of the limit profile.
Piece = tuple (a, b, cc, gx, ge, r0): u = a xi^2/2 + b eta^2/2 + cc xi eta + gx xi + ge eta + r0.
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
LAM = _root([7, -10, 11, -4], 0.4, 0.6)
MU = 1 / K
X0 = (TAU + 1) / (TAU ** 2 + 1)
Y0 = 1 - X0
BETA = (X0 - Y0) / 2

def sX(r): return TAU * TAU * (r + TAU + 1) / ((r + TAU) * K)
def sY(r): return (r * TAU + TAU + 1) / ((r * TAU + 1) * K)
def thX(r): return TAU / (TAU + r)
def thY(r): return 1 / (1 + r * TAU)
def vX(r): return r * (TAU ** 2 - 1) / (2 * (TAU + r) ** 2)
def vY(r): return r * (TAU ** 2 - 1) / (2 * (1 + r * TAU) ** 2)

def unit_moments(Xa, Xb, Ya, Yb):
    """int over a unit interval (r = 1) of X, Y, X^2, Y^2."""
    dX, dY = Xb - Xa, Yb - Ya
    mX, mY = Xa + thX(1) * dX, Ya + thY(1) * dY
    return mX, mY, vX(1) * dX * dX + mX * mX, vY(1) * dY * dY + mY * mY

class Seam:
    """Seam on [-1, 0] to depth D, plus integrals from -inf. Points: dict Fraction -> [k, X, Y, IX, IY, IX2, IY2]."""
    def __init__(self, D=12):
        self.D = D
        Xa, Xb, Ya, Yb = X0 * LAM, X0, Y0 * MU, Y0
        # integrals up to c = -1: sum over n >= 1 of the unit interval [-n-1, -n] scaled
        m = unit_moments(Xa, Xb, Ya, Yb)  # unit interval [-1, 0]
        IX = m[0] * LAM / (1 - LAM); IY = m[1] * MU / (1 - MU)
        IX2 = m[2] * LAM ** 2 / (1 - LAM ** 2); IY2 = m[3] * MU ** 2 / (1 - MU ** 2)
        pts = {}; leaves = []
        def rec(ca, cb, ka, kb, xa, xb, ya, yb, d):
            if d == 0:
                leaves.append((ca, cb, ka, kb, xa, xb, ya, yb)); return
            r = kb / ka
            cm = Fr(ca.numerator + cb.numerator, ca.denominator + cb.denominator)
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
        self.cs = sorted(pts)

    def at(self, c):
        """data at any Farey point c <= 0 whose fractional part is in the tree: (k, Sxi, Seta, Ixi, Ieta, R)."""
        c = Fr(c); n = 0
        while c < -1: c += 1; n += 1
        k, X, Y, IX, IY, IX2, IY2 = self.pts[c]
        if n:
            X, Y, IX, IY = X * LAM ** n, Y * MU ** n, IX * LAM ** n, IY * MU ** n
            IX2, IY2 = IX2 * LAM ** (2 * n), IY2 * MU ** (2 * n)
        R = (IX2 - IY2) / 4
        return k, (X + Y) / 2, (X - Y) / 2, (IX + IY) / 2, (IX - IY) / 2, R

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
    """critical point and critical value of the quadratic p (nonsingular Hessian)."""
    H = hess(p); g = np.array([p[3], p[4]])
    z = np.linalg.solve(H, -g)
    return z, ev(p, *z)

def gap(p, q):
    return crit(sub(p, q))


class SeamPath(Seam):
    """Same data as Seam, but any Farey point is computed on demand by descending its Stern-Brocot path
    (exact closed-form interval integrals; O(depth) per point). Use for deep chains."""
    def __init__(self):
        Seam.__init__(self, D=1)
        self.cache = {}
    def _unit(self, c):
        """c in [-1, 0]: returns k, X, Y, IX, IY, IX2, IY2."""
        if c in self.cache: return self.cache[c]
        a, b = Fr(-1), Fr(0); ka, kb = 1, 1
        Xa, Xb, Ya, Yb = X0 * LAM, X0, Y0 * MU, Y0
        IX, IY, IX2, IY2 = self.pts[Fr(-1)][3:7]
        if c == a: res = (1, Xa, Ya, IX, IY, IX2, IY2)
        else:
            while True:
                if c == b:
                    # integral over [a, b]
                    r = kb / ka; L = float(b - a); dX, dY = Xb - Xa, Yb - Ya
                    mX, mY = Xa + thX(r) * dX, Ya + thY(r) * dY
                    res = (kb, Xb, Yb, IX + L * mX, IY + L * mY, IX2 + L * (vX(r) * dX * dX + mX * mX),
                           IY2 + L * (vY(r) * dY * dY + mY * mY))
                    break
                r = kb / ka
                m = Fr(a.numerator + b.numerator, a.denominator + b.denominator); km = ka + kb
                Xm, Ym = Xa + sX(r) * (Xb - Xa), Ya + sY(r) * (Yb - Ya)
                if c <= m:
                    b, kb, Xb, Yb = m, km, Xm, Ym
                else:
                    rL = km / ka; L = float(m - a); dX, dY = Xm - Xa, Ym - Ya
                    mX, mY = Xa + thX(rL) * dX, Ya + thY(rL) * dY
                    IX += L * mX; IY += L * mY
                    IX2 += L * (vX(rL) * dX * dX + mX * mX); IY2 += L * (vY(rL) * dY * dY + mY * mY)
                    a, ka, Xa, Ya = m, km, Xm, Ym
        self.cache[c] = res
        return res
    def at(self, c):
        c = Fr(c); n = 0
        while c < -1: c += 1; n += 1
        k, X, Y, IX, IY, IX2, IY2 = self._unit(c)
        if n:
            X, Y, IX, IY = X * LAM ** n, Y * MU ** n, IX * LAM ** n, IY * MU ** n
            IX2, IY2 = IX2 * LAM ** (2 * n), IY2 * MU ** (2 * n)
        return k, (X + Y) / 2, (X - Y) / 2, (IX + IY) / 2, (IX - IY) / 2, (IX2 - IY2) / 4
