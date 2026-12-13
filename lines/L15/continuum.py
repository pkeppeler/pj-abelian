"""Continuum pieces of the constructed u* (L10 closed forms), as exact-Hessian lookup.

Piece = (a, b, cc, gx, ge, r0): u = a xi^2/2 + b eta^2/2 + cc xi eta + gx xi + ge eta + r0 on the top-left quadrant
(xi from the left wall, eta down from the top wall; u = U/L^2, xi = X/L, eta = Y/L, L = W + 1).
Families: seam P_c (1 + 1/k^2, 1, c), seam Y_c (1, 1 + 1/k^2, c), top wall W_c (1/k^2, 2, c), left wall V_c (2, 1/k^2, c),
central band (2, 0, 0) = xi(xi - 1). P_0 = (2, 1, 0) and Y_n = (1, 2, n) are both seam and wall pieces.
Gasket (fill) pieces are not in this table.
"""
import os, sys
from fractions import Fraction as Fr
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
sys.path.insert(0, os.path.join(ROOT, "lines/L10"))
from l10core import Seam  # noqa: E402

_S = None
def seam():
    global _S
    if _S is None: _S = Seam(14)
    return _S

def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
def sW(r): return (2 + r) / (3 * (1 + r))

def swap(p):
    a, b, cc, gx, ge, r0 = p
    return (b, a, cc, ge, gx, r0)

def _wall_family(seedfun, n, D):
    """generic wall family on [n, n+1] (L10 Theorem 3), seeds given as top-wall-form pieces."""
    fam = {}
    for c in (Fr(n), Fr(n + 1)):
        a, b, cc, gx, ge, r0 = seedfun(c)
        w = -gx / a
        fam[c] = (1, w, ge)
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

_walls = {}
def wall_piece(c, side):
    """side 'top': (1/k^2, 2, c); side 'left': (2, 1/k^2, c)."""
    c = Fr(c); n = c.numerator // c.denominator
    if c == n: n = n - 1 if n > -1 else n   # integer c: use the interval [c, c+1] or [-1, 0]
    if c == 0: n = -1
    key = (side, n)
    if key not in _walls:
        s = seam()
        seedf = s.Yp if side == "top" else (lambda cc: swap(s.P(cc)))
        _walls[key] = _wall_family(seedf, n, 14)
    k, w, g = _walls[key][c]
    p = (1.0 / k ** 2, 2.0, float(c), -w / k ** 2, g, w * w / (2 * k ** 2))
    return p if side == "top" else swap(p)

def lookup(A):
    """all closed-form pieces with Hessian A = (a, b, c) (Fractions). Returns list of (name, piece)."""
    a, b, c = (Fr(x) for x in A)
    out = []
    s = seam()
    if (a, b, c) == (2, 0, 0):
        out.append(("band", (2.0, 0.0, 0.0, -1.0, 0.0, 0.0)))
    if c > 0:
        return out
    k = c.denominator
    try:
        if b == 1 and a == 1 + Fr(1, k * k): out.append((f"P[{c}]", s.P(c)))
        if a == 1 and b == 1 + Fr(1, k * k): out.append((f"Y[{c}]", s.Yp(c)))
        if b == 2 and a == Fr(1, k * k) and c < 0: out.append((f"Wtop[{c}]", wall_piece(c, "top")))
        if a == 2 and b == Fr(1, k * k) and c < 0: out.append((f"Wleft[{c}]", wall_piece(c, "left")))
    except KeyError:
        pass
    return out

if __name__ == "__main__":
    for A in [(2, 1, 0), (1, 2, 0), (1, 2, -1), (Fr(5, 4), 1, Fr(-1, 2)), (Fr(1, 4), 2, Fr(-1, 2)), (2, Fr(1, 4), Fr(-1, 2))]:
        print(A, lookup(A))
