"""Referee 3b: independent high-precision model of L10's construction (lines/L10/NOTES.md secs. 1.1, 2.1, 2.2, 3.1,
7.1, 8.1) and of L11's containers (lines/L11/NOTES.md 1.5, 2.5, 3.7). Written from the NOTES only; no code is imported
from lines/L10 or lines/L11. mpmath, 50 digits.

Conventions: X = S_xi + S_eta, Y = S_xi - S_eta, so S = ((X+Y)/2, (X-Y)/2). Unit interval [n, n+1], n <= -1.
"""
from fractions import Fraction as Fr
import os
import mpmath as mp

mp.mp.dps = int(os.environ.get("MODEL_DPS", "50"))   # all constants below are computed at this precision
TAU = mp.findroot(lambda x: 2 * x**3 - x**2 - 3 * x - 2, mp.mpf("1.7148"))
K = TAU**2 + TAU + 1
LAM = TAU**2 / K                      # L10: real root of 7l^3 - 10l^2 + 11l - 4 (checked below)
MU = 1 / K
X0 = (TAU + 1) / (TAU**2 + 1)
Y0 = 1 - X0
RHO0 = Y0 * (1 - MU) / (X0 * (1 - LAM))
assert abs(7 * LAM**3 - 10 * LAM**2 + 11 * LAM - 4) < mp.mpf(10)**(5 - mp.mp.dps)


def sX(r): return TAU**2 * (r + TAU + 1) / ((r + TAU) * K)
def sY(r): return (r * TAU + TAU + 1) / ((r * TAU + 1) * K)
def thX(r): return TAU / (TAU + r)
def thY(r): return 1 / (1 + r * TAU)
def sW(r): return (2 + r) / (3 * (1 + r))
def S(X, Y): return mp.matrix([(X + Y) / 2, (X - Y) / 2])
def V(x, y): return mp.matrix([x, y])
def Xint(n): return X0 * LAM**(-n)          # X(n), n <= 0 integer
def Yint(n): return Y0 * MU**(-n)
def wtop(n): return (TAU * Xint(n) - Yint(n) / TAU) / 2     # top-wall touch (L10 3.1)
def wleft(n): return (TAU * Xint(n) + Yint(n) / TAU) / 2    # left-wall touch (L10 11)

H = lambda r: [(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
D2 = lambda r: (6 * TAU**2 + 10 * TAU + 4) * r**2 + (17 * TAU**2 + 17 * TAU + 10) * r + (6 * TAU**2 + 10 * TAU + 4)
cc = lambda r: TAU * (TAU + 1) / D2(r)


class Node:
    """Farey node [a, b] in unit interval [n, n+1] of the seam family."""
    __slots__ = ("a", "b", "ka", "kb", "Xa", "Xb", "Ya", "Yb", "depth", "path", "n")

    def __init__(self, a, b, ka, kb, Xa, Xb, Ya, Yb, depth, path, n):
        self.a, self.b, self.ka, self.kb = a, b, ka, kb
        self.Xa, self.Xb, self.Ya, self.Yb = Xa, Xb, Ya, Yb
        self.depth, self.path, self.n = depth, path, n

    @property
    def r(self): return mp.mpf(self.kb) / self.ka
    @property
    def dX(self): return self.Xb - self.Xa
    @property
    def dY(self): return self.Yb - self.Ya
    @property
    def Sa(self): return S(self.Xa, self.Ya)
    @property
    def Sb(self): return S(self.Xb, self.Yb)

    def children(self):
        r = self.r
        m = Fr(self.a.numerator + self.b.numerator, self.a.denominator + self.b.denominator)
        Xm = self.Xa + sX(r) * self.dX
        Ym = self.Ya + sY(r) * self.dY
        km = self.ka + self.kb
        L = Node(self.a, m, self.ka, km, self.Xa, Xm, self.Ya, Ym, self.depth + 1, self.path + "L", self.n)
        R = Node(m, self.b, km, self.kb, Xm, self.Xb, Ym, self.Yb, self.depth + 1, self.path + "R", self.n)
        return L, R

    # ---------------- contacts (L10 2.1) and hexagons (L10 Thm 2, Thm 5)
    def mean(self):
        mX = self.Xa + thX(self.r) * self.dX
        mY = self.Ya + thY(self.r) * self.dY
        return S(mX, mY)

    def zP(self):
        m = self.mean(); r = self.r
        return V(m[0], m[1] + r * (m[0] - self.Sa[0]) + (self.Sb[0] - m[0]) / r)

    def zY(self):
        m = self.mean(); r = self.r
        return V(m[0] + r * (m[1] - self.Sa[1]) + (self.Sb[1] - m[1]) / r, m[1])

    def LamP(self): return self.dX * (self.r * TAU + 1) + self.dY * (self.r + TAU)
    def LamY(self): return self.dX * (self.r * TAU + 1) - self.dY * (self.r + TAU)

    def hexP(self):
        z = self.zP(); f = cc(self.r) * self.LamP()
        return [z + f * V(h[0], h[1]) for h in H(self.r)]   # [z_ab, c_a, z_am, c_m, z_mb, c_b]

    def hexY(self):
        z = self.zY(); f = cc(self.r) * self.LamY()
        return [z + f * V(h[1], h[0]) for h in H(self.r)]

    def Q(self): return (self.dY / self.dX) * (self.r + TAU) / (self.r * TAU + 1)

    # ---------------- L11 3.7 octagon container of the Y side (from the NOTES' verbal definition)
    def octY(self):
        Z, ca, zam, cm, zmb, cb = self.hexY()
        Sa, Sb, r = self.Sa, self.Sb, self.r
        # A: on the line through c_a in direction (r+1, 1), at eta = S_eta(a)
        A = ca + (Sa[1] - ca[1]) * V(r + 1, 1)
        # B: on the line through c_b in direction (r+1, -r), at eta = S_eta(b)
        B = cb + ((Sb[1] - cb[1]) / (-r)) * V(r + 1, -r)
        # Ap: slope +1 line through Sa meets slope -1 line through Sb
        x = (Sb[0] + Sb[1] + Sa[0] - Sa[1]) / 2
        Ap = V(x, Sa[1] + (x - Sa[0]))
        return [Sa, A, ca, Z, cb, B, Sb, Ap]


def unit_root(n):
    """root node of [n, n+1], n <= -1."""
    return Node(Fr(n), Fr(n + 1), 1, 1, Xint(n), Xint(n + 1), Yint(n), Yint(n + 1), 0, "", n)


def tree(root, depth):
    out = [root]; frontier = [root]
    for _ in range(depth):
        nxt = []
        for nd in frontier:
            nxt.extend(nd.children())
        out.extend(nxt); frontier = nxt
    return out


# ---------------- wall families (L10 3.1): node carries touches wa, wb
class WNode:
    __slots__ = ("a", "b", "ka", "kb", "wa", "wb", "depth", "path", "n")

    def __init__(self, a, b, ka, kb, wa, wb, depth, path, n):
        self.a, self.b, self.ka, self.kb, self.wa, self.wb = a, b, ka, kb, wa, wb
        self.depth, self.path, self.n = depth, path, n

    @property
    def r(self): return mp.mpf(self.kb) / self.ka
    @property
    def Dw(self): return self.wb - self.wa

    def children(self):
        m = Fr(self.a.numerator + self.b.numerator, self.a.denominator + self.b.denominator)
        wm = self.wa + sW(self.r) * self.Dw
        km = self.ka + self.kb
        return (WNode(self.a, m, self.ka, km, self.wa, wm, self.depth + 1, self.path + "L", self.n),
                WNode(m, self.b, km, self.kb, wm, self.wb, self.depth + 1, self.path + "R", self.n))

    def z(self):
        return V((self.kb * self.wa + self.ka * self.wb) / (self.ka + self.kb), self.Dw)

    def hexW(self):
        """(along, height) coordinates; top wall: (xi, eta); left wall: swap to (xi, eta) = (height, along)."""
        z = self.z(); f = self.Dw / (3 * (1 + self.r))
        return [z + f * V(h[0], h[1]) for h in H(self.r)]


def wall_root(n, left=False):
    w = wleft if left else wtop
    return WNode(Fr(n), Fr(n + 1), 1, 1, w(n), w(n + 1), 0, "", n)


# ---------------- planar helpers
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def orient(p, q, x): return cross(q - p, x - p)


def seg_dist(p, a, b):
    ab = b - a; t = ((p - a).T * ab)[0] / max((ab.T * ab)[0], mp.mpf(10)**-80)
    t = min(max(t, 0), 1)
    d = p - (a + t * ab)
    return mp.sqrt(d[0]**2 + d[1]**2)


def winding(poly, p):
    w = 0
    n = len(poly)
    for i in range(n):
        a, b = poly[i] - p, poly[(i + 1) % n] - p
        w += mp.atan2(cross(a, b), (a.T * b)[0])
    return w / (2 * mp.pi)


def signed_inside(poly, p):
    """>0 inside a simple polygon (distance to boundary), <0 outside (minus distance), via winding number."""
    d = min(seg_dist(p, poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly)))
    w = winding(poly, p)
    return d if abs(w) > mp.mpf("0.5") else -d


def is_simple(poly):
    n = len(poly)
    def inter(a, b, c, d):
        o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
        return (o1 * o2 < 0) and (o3 * o4 < 0)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1: continue
            if inter(poly[i], poly[(i + 1) % n], poly[j], poly[(j + 1) % n]): return False
    return True
