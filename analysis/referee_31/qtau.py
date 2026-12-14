"""Exact arithmetic in Q(tau), tau the real root of 2t^3 - t^2 - 3t - 2 (irreducible over Q: no rational root
among +-1, +-2, +-1/2). Elements are c0 + c1 tau + c2 tau^2 with Fraction coefficients. Used by
witness_check_sec18.py."""
from fractions import Fraction as F

class Q:
    def __init__(s, c0=0, c1=0, c2=0): s.c = (F(c0), F(c1), F(c2))
    @staticmethod
    def lift(x): return x if isinstance(x, Q) else Q(x)
    def __add__(s, o): o = Q.lift(o); return Q(*(a + b for a, b in zip(s.c, o.c)))
    __radd__ = __add__
    def __neg__(s): return Q(*(-a for a in s.c))
    def __sub__(s, o): return s + (-Q.lift(o))
    def __rsub__(s, o): return Q.lift(o) - s
    def __mul__(s, o):
        o = Q.lift(o); p = [F(0)] * 5
        for i, a in enumerate(s.c):
            for j, b in enumerate(o.c): p[i + j] += a * b
        # tau^3 = (tau^2 + 3 tau + 2)/2 ; tau^4 = tau * tau^3
        for d in (4, 3):
            c = p[d]; p[d] = F(0)
            p[d - 1] += c / 2; p[d - 2] += 3 * c / 2; p[d - 3] += c
        return Q(p[0], p[1], p[2])
    __rmul__ = __mul__
    def inv(s):
        # solve (s * x) = 1: columns of the multiplication matrix are s*1, s*tau, s*tau^2
        cols = [(s * Q(*e)).c for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        M = [[cols[j][i] for j in range(3)] + [F(1 if i == 0 else 0)] for i in range(3)]
        for c in range(3):
            piv = next(r for r in range(c, 3) if M[r][c] != 0); M[c], M[piv] = M[piv], M[c]
            M[c] = [v / M[c][c] for v in M[c]]
            for r in range(3):
                if r != c and M[r][c] != 0: M[r] = [a - M[r][c] * b for a, b in zip(M[r], M[c])]
        return Q(M[0][3], M[1][3], M[2][3])
    def __truediv__(s, o): return s * Q.lift(o).inv()
    def __rtruediv__(s, o): return Q.lift(o) * s.inv()
    def __eq__(s, o): return s.c == Q.lift(o).c
    def is_zero(s): return all(a == 0 for a in s.c)

T = Q(0, 1)

# ---- signs: tau enclosed in [LO, HI] (bisection of 2t^3 - t^2 - 3t - 2 from Lean's tau_mem), width < 2^-200
_p = lambda t: 2 * t**3 - t**2 - 3 * t - 2
LO, HI = F(17148059167, 10**10), F(17148059168, 10**10)
assert _p(LO) < 0 < _p(HI)
for _ in range(200):
    _m = (LO + HI) / 2
    if _p(_m) < 0: LO = _m
    else: HI = _m

def sign(x):
    """Exact sign of x in Q(tau): 0 iff all coefficients vanish (tau irreducible, degree 3); otherwise the sign of a
    rational interval enclosure, which must exclude 0 (raises if the enclosure is too wide)."""
    x = Q.lift(x)
    if x.is_zero(): return 0
    c0, c1, c2 = x.c
    lo = c0 + min(c1 * LO, c1 * HI) + min(c2 * LO * LO, c2 * HI * HI)
    hi = c0 + max(c1 * LO, c1 * HI) + max(c2 * LO * LO, c2 * HI * HI)
    if lo > 0: return 1
    if hi < 0: return -1
    raise ArithmeticError("enclosure too wide")
