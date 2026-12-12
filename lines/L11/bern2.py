"""L11: exact 2D sign certification for polynomials in (s, w) with coefficients in Q(tau).

A polynomial is given as a flint fmpq_mpoly in (t, s, w) (lex, t first); it is reduced modulo the tau cubic
2t^3 - t^2 - 3t - 2 (exact), split into its t^0, t^1, t^2 components (rational polynomials in s, w), and converted
EXACTLY (fmpq_mat products) to the tensor Bernstein basis of a box [s0, s1] x [w0, w1]. A Bernstein coefficient
b0 + b1 tau + b2 tau^2 is exactly 0 iff b0 = b1 = b2 = 0 (tau has degree 3); otherwise its sign is decided by arb with
an enclosure of tau (radius ~1e-58). If all coefficients are >= 0 the polynomial is >= 0 on the box; if not decided,
the s-interval is bisected (exact rationals) up to a depth limit.
"""
from fractions import Fraction as F
import flint
from flint import fmpq, fmpq_mat, arb, ctx
from certify import TAU

ctx.prec = 200
CTX = flint.fmpq_mpoly_ctx.get(("t", "s", "w"), "lex")
t_, s_, w_ = CTX.gens()
CUBIC = 2 * t_**3 - t_**2 - 3 * t_ - 2
TPOW = [arb(1), TAU, TAU * TAU]

def reduce(p):
    return p % CUBIC

def components(p):
    """p reduced; returns (ds, dw, [dict (i,j)->fmpq for k=0,1,2])."""
    comps = [dict(), dict(), dict()]
    ds = dw = 0
    for mon, c in zip(p.monoms(), p.coeffs()):
        k, i, j = mon
        comps[k][(i, j)] = fmpq(c)
        ds = max(ds, i); dw = max(dw, j)
    return ds, dw, comps

_binom = {}
def binom(n, k):
    if (n, k) not in _binom:
        from math import comb
        _binom[(n, k)] = comb(n, k)
    return _binom[(n, k)]

_mats = {}
def mono_to_bern(n, a, b):
    """matrix M (n+1)x(n+1): Bernstein coeffs on [a,b] = M * monomial coeffs (in the original variable)."""
    key = (n, a, b)
    if key in _mats: return _mats[key]
    a = fmpq(a.numerator, a.denominator) if isinstance(a, F) else fmpq(a)
    b = fmpq(b.numerator, b.denominator) if isinstance(b, F) else fmpq(b)
    h = b - a
    # p(a + h u) = sum_k c_k (a + h u)^k = sum_m u^m sum_{k>=m} c_k binom(k,m) a^(k-m) h^m
    Sh = fmpq_mat(n + 1, n + 1)
    for k in range(n + 1):
        for m in range(k + 1):
            Sh[m, k] = binom(k, m) * a ** (k - m) * h ** m
    # monomial (in u on [0,1]) -> Bernstein: b_i = sum_{m<=i} binom(i,m)/binom(n,m) c_m
    Bm = fmpq_mat(n + 1, n + 1)
    for i in range(n + 1):
        for m in range(i + 1):
            Bm[i, m] = fmpq(binom(i, m), binom(n, m))
    M = Bm * Sh
    _mats[key] = M
    return M

class Cert2:
    def __init__(self, maxdepth=10):
        self.maxdepth = maxdepth; self.cells = 0; self.minpos = None; self.polys = 0

    def nonneg(self, p, s0=F(0), s1=F(1), w0=F(0), w1=F(1)):
        """p (fmpq_mpoly in t,s,w) >= 0 on [s0,s1] x [w0,w1]?  True / False (undecided or negative)."""
        p = reduce(p)
        self.polys += 1
        if p.is_zero(): return True
        ds, dw, comps = components(p)
        mats = []
        for comp in comps:
            A = fmpq_mat(ds + 1, dw + 1)
            for (i, j), c in comp.items(): A[i, j] = c
            mats.append(A)
        Mw = mono_to_bern(dw, w0, w1) if dw > 0 else None
        return self._rec(mats, ds, dw, Mw, s0, s1, 0)

    def _rec(self, mats, ds, dw, Mw, s0, s1, d):
        Ms = mono_to_bern(ds, s0, s1) if ds > 0 else None
        Bs = []
        for A in mats:
            B = A
            if Ms is not None: B = Ms * B
            if Mw is not None: B = B * Mw.transpose()
            Bs.append(B)
        ok = True; mn = None
        for i in range(ds + 1):
            for j in range(dw + 1):
                c = [Bs[k][i, j] for k in range(3)]
                if all(x == 0 for x in c): continue
                v = sum((arb(int(x.p)) / int(x.q)) * TPOW[k] for k, x in enumerate(c) if x != 0)
                if v > 0:
                    lo = float(v.lower()); mn = lo if mn is None else min(mn, lo)
                else:
                    ok = False; break
            if not ok: break
        if ok:
            self.cells += 1
            if mn is not None: self.minpos = mn if self.minpos is None else min(self.minpos, mn)
            return True
        if d >= self.maxdepth: return False
        m = (s0 + s1) / 2
        return self._rec(mats, ds, dw, Mw, s0, m, d + 1) and self._rec(mats, ds, dw, Mw, m, s1, d + 1)

    # ---------------------------------------------------------------- strict version
    def positive(self, p, s0=F(0), s1=F(1), w0=F(0), w1=F(1), open_edges=frozenset()):
        """p > 0 on the box [s0,s1] x [w0,w1] minus the global edges listed in open_edges, a subset of
        {('s',0), ('s',1), ('w',0), ('w',1)} (meaning s = 0, s = 1, w = 0, w = 1 of the UNIT square are not
        required). Criterion on each leaf: all Bernstein coefficients >= 0 (exact zeros allowed), some coefficient
        > 0, and for every required (closed) edge of the leaf its edge row/column has a positive coefficient and
        every required corner has a positive corner coefficient. This implies p > 0 on the required set
        (Bernstein basis functions are positive on the open box and on the open edges)."""
        p = reduce(p)
        self.polys += 1
        if p.is_zero(): return False
        ds, dw, comps = components(p)
        mats = []
        for comp in comps:
            A = fmpq_mat(ds + 1, dw + 1)
            for (i, j), c in comp.items(): A[i, j] = c
            mats.append(A)
        Mw = mono_to_bern(dw, w0, w1) if dw > 0 else None
        req_w0 = not (w0 == 0 and ("w", 0) in open_edges)
        req_w1 = not (w1 == 1 and ("w", 1) in open_edges)
        return self._prec(mats, ds, dw, Mw, s0, s1, req_w0, req_w1, open_edges, 0)

    def _prec(self, mats, ds, dw, Mw, s0, s1, rw0, rw1, open_edges, d):
        Ms = mono_to_bern(ds, s0, s1) if ds > 0 else None
        Bs = []
        for A in mats:
            B = A
            if Ms is not None: B = Ms * B
            if Mw is not None: B = B * Mw.transpose()
            Bs.append(B)
        sgn = [[0] * (dw + 1) for _ in range(ds + 1)]
        ok = True; mn = None
        for i in range(ds + 1):
            for j in range(dw + 1):
                c = [Bs[k][i, j] for k in range(3)]
                if all(x == 0 for x in c): continue
                v = sum((arb(int(x.p)) / int(x.q)) * TPOW[k] for k, x in enumerate(c) if x != 0)
                if v > 0:
                    sgn[i][j] = 1; lo = float(v.lower()); mn = lo if mn is None else min(mn, lo)
                else:
                    ok = False; break
            if not ok: break
        rs0 = not (s0 == 0 and ("s", 0) in open_edges)
        rs1 = not (s1 == 1 and ("s", 1) in open_edges)
        if ok:
            ok = any(any(row) for row in sgn)
            if rs0: ok = ok and any(sgn[0][j] for j in range(dw + 1))
            if rs1: ok = ok and any(sgn[ds][j] for j in range(dw + 1))
            if rw0: ok = ok and any(sgn[i][0] for i in range(ds + 1))
            if rw1: ok = ok and any(sgn[i][dw] for i in range(ds + 1))
            for (ri, rj, ii, jj) in ((rs0, rw0, 0, 0), (rs0, rw1, 0, dw), (rs1, rw0, ds, 0), (rs1, rw1, ds, dw)):
                if ri and rj: ok = ok and sgn[ii][jj] == 1
        if ok:
            self.cells += 1
            if mn is not None: self.minpos = mn if self.minpos is None else min(self.minpos, mn)
            return True
        if d >= self.maxdepth: return False
        m = (s0 + s1) / 2
        return (self._prec(mats, ds, dw, Mw, s0, m, rw0, rw1, open_edges, d + 1) and
                self._prec(mats, ds, dw, Mw, m, s1, rw0, rw1, open_edges, d + 1))
