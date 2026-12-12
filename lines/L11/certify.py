"""L11 certification engine: sign of rational functions f(s, t) on s in [lo, hi], with t = tau the real root of
2t^3 - t^2 - 3t - 2.

Method (rigorous):
1. numerator and denominator are reduced modulo the cubic in t (exact, sympy); a reduced polynomial that is
   identically 0 is exactly 0 (the cubic is irreducible over Q, tau has degree 3, so 1, tau, tau^2 are independent).
2. each reduced polynomial is written in the Bernstein basis of the s-interval (exact rational transform), and every
   Bernstein coefficient (a polynomial of degree <= 2 in t with rational coefficients) is evaluated with arb on an
   enclosure of tau; exactly-zero coefficients are recognised exactly.
3. if all coefficients are >= 0 (some > 0) the polynomial is >= 0 on the interval and > 0 on its interior;
   otherwise the interval is bisected (exact rationals), up to a depth limit; leaves form the cover.
"""
from fractions import Fraction as F
import sympy as sp
from flint import arb, ctx

ctx.prec = 200
s, t = sp.symbols("s t")
CUBIC = 2 * t**3 - t**2 - 3 * t - 2

def _bisect_root(coeffs, lo, hi, n=230):
    f = lambda x: sum(F(c) * x ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs))
    lo, hi = F(lo), F(hi); flo = f(lo)
    assert flo * f(hi) < 0
    for _ in range(n):
        m = (lo + hi) / 2
        if (f(m) < 0) == (flo < 0): lo = m
        else: hi = m
    return (arb(lo.numerator) / lo.denominator).union(arb(hi.numerator) / hi.denominator)

assert sp.Poly(CUBIC, t).count_roots() == 1 and sp.Poly(CUBIC, t).is_irreducible
TAU = _bisect_root([2, -1, -3, -2], "3/2", 2)
LAM = _bisect_root([7, -10, 11, -4], "2/5", "3/5")

def reduce_t(p):
    p = sp.expand(p)
    if not p.has(t): return p
    return sp.expand(sp.rem(sp.Poly(p, t), sp.Poly(CUBIC, t)).as_expr())

def _arb_of(q):
    """arb enclosure of a polynomial in t (degree <= 2) with rational coefficients, or exact 0."""
    q = sp.Poly(q, t)
    v = arb(0)
    for (k,), c in q.terms():
        c = sp.Rational(c); v += arb(int(c.p)) / int(c.q) * TAU ** k
    return v

def _bernstein(p, lo, hi):
    """Bernstein coefficients (sympy expressions in t) of p(s) on [lo, hi]."""
    u = sp.symbols("u")
    q = sp.Poly(sp.expand(p.subs(s, sp.Rational(lo) + (sp.Rational(hi) - sp.Rational(lo)) * u)), u)
    n = q.degree()
    if n <= 0: return [q.as_expr()]
    a = [q.coeff_monomial(u**k) for k in range(n + 1)]
    return [sum(sp.binomial(i, k) / sp.binomial(n, k) * a[k] for k in range(i + 1)) for i in range(n + 1)]

class Cert:
    def __init__(self, maxdepth=12):
        self.maxdepth = maxdepth; self.cells = 0; self.minpos = None

    def poly_sign(self, p, lo=F(0), hi=F(1)):
        """+1 (>= 0 on [lo,hi], not identically 0), -1 (<= 0), 0 (identically zero), None (undecided)."""
        p = reduce_t(p)
        if p == 0: return 0
        self.glo, self.ghi, self.interior_zero = lo, hi, False
        res = self._rec(p, lo, hi, 0)
        return res
    def _rec(self, p, lo, hi, d):
        bs = _bernstein(p, lo, hi)
        vals = []
        for b in bs:
            b = reduce_t(b)
            vals.append(None if b == 0 else _arb_of(b))
        nz = [v for v in vals if v is not None]
        if not nz: return 0
        if (vals[0] is None and lo != self.glo) or (vals[-1] is None and hi != self.ghi):
            self.interior_zero = True          # p vanishes at an interior point of the global interval
        if all(v > 0 for v in nz):
            self.cells += 1; m = min(float(v.lower()) for v in nz)
            self.minpos = m if self.minpos is None else min(self.minpos, m); return 1
        if all(v < 0 for v in nz):
            self.cells += 1; m = min(float((-v).lower()) for v in nz)
            self.minpos = m if self.minpos is None else min(self.minpos, m); return -1
        if d >= self.maxdepth: return None
        mid = (lo + hi) / 2
        a = self._rec(p, lo, mid, d + 1); b = self._rec(p, mid, hi, d + 1)
        if a is None or b is None: return None
        signs = {x for x in (a, b) if x != 0}
        if len(signs) == 1: return signs.pop()
        return None if signs else 0

    def nonneg(self, expr, lo=F(0), hi=F(1)):
        """expr(s, t) >= 0 on the open interval (lo, hi) (and > 0 there unless identically 0); the denominator is
        certified nonzero on (lo, hi). returns (ok, text)."""
        expr = sp.factor(sp.together(expr))
        num, den = sp.fraction(expr)
        a = self.poly_sign(num, lo, hi)
        if a == 0: return True, "0 (exact)"
        iz_num = self.interior_zero          # referee 3b (B1): poly_sign(den) below resets the flag
        b = self.poly_sign(den, lo, hi)
        ok = a is not None and b is not None and b != 0 and a * b == 1 and not self.interior_zero and not iz_num
        return ok, ("> 0" if ok else f"UNDECIDED/NEGATIVE (num sign {a}, den sign {b})")
