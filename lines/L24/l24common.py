"""L24 common: build every tile odometer of Annals secs. 9-10 with L23's literal implementation
(lines/L23/annals_odo.py) and give each circle a GLOBAL evaluator g_C(x) for all x in Z^2.

Global evaluator. Lemma 10.1: g(x + v) = g(x) + x^T A v + const_v for v in Lambda_C. Put psi(x) = g(x) - x^T A x / 2;
then psi(x + v) - psi(x) = e(v) is additive on Lambda_C (e(v) = const_v - v^T A v / 2). So
    g(x) = x^T A x / 2 + psi0[class of x] + n1 e1 + n2 e2,   x = (rep) + n1 v1 + n2 v2 (n = floor coordinates).
psi0 is read off the vertices of T_0 (which hit every class, checked in annals_odo.global_check), e1, e2 off the
left-lattice neighbours (the glued g of global_check), and the formula is CHECKED against every value of that glued g.
For unit circles (1, 1+2z) A_C is integral and g = the quadratic (1+zr)(x1^2-x1)/2 - zr(x2^2-x2)/2 + zi x1 x2.
"""
import sys, os
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, dot, N4, verts_of, interior_boundary

def floorfr(a): return a.numerator // a.denominator

class Glob:
    """global odometer of circle C, normalised to agree with the canonical tile odometer q.h on T_0."""
    def __init__(self, q, g=None):
        self.C = q.C
        if q.kind == "unit":
            z = ((q.C[1][0] - 1) // 2, q.C[1][1] // 2)
            self.unit = z
            return
        self.unit = None
        A = AO.AC(q.C); self.A = A
        vs, as_ = AO.vi0(q)
        self.v1, self.v2 = vs[0], vs[1]
        self.det = self.v1[0] * self.v2[1] - self.v1[1] * self.v2[0]
        def coords(x):
            a_ = Fr(x[0] * self.v2[1] - x[1] * self.v2[0], self.det)
            b_ = Fr(self.v1[0] * x[1] - self.v1[1] * x[0], self.det)
            return a_, b_
        self.coords = coords
        def psi(x, gx): return gx - self.qf(x)
        self.psi0 = {}
        # e1, e2 from g on T0 and its neighbours
        e = []
        for v in (self.v1, self.v2):
            ev = None
            for x in q.h:
                y = ga(x, v)
                if y in g:
                    ev = psi(y, g[y]) - psi(x, g[x]); break
            assert ev is not None
            e.append(ev)
        self.e1, self.e2 = e
        for x, gx in q.h.items():
            a_, b_ = coords(x)
            key = (a_ - floorfr(a_), b_ - floorfr(b_))
            val = psi(x, gx) - floorfr(a_) * self.e1 - floorfr(b_) * self.e2
            if key in self.psi0: assert self.psi0[key] == val, ("GLOB inconsistent", q.C, x)
            else: self.psi0[key] = val
        assert len(self.psi0) == q.C[0]
        for x, gx in g.items():
            assert self(x) == gx, ("GLOB formula != glued g", q.C, x)
    def qf(self, x):
        A = self.A
        return (A[0] * x[0] * x[0] + 2 * A[1] * x[0] * x[1] + A[2] * x[1] * x[1]) / 2
    def __call__(self, x):
        if self.unit is not None:
            zr, zi = self.unit
            return Fr((1 + zr) * (x[0] * x[0] - x[0]) - zr * (x[1] * x[1] - x[1]), 2) + zi * x[0] * x[1]
        a_, b_ = self.coords(x)
        key = (a_ - floorfr(a_), b_ - floorfr(b_))
        r = self.qf(x) + self.psi0[key] + floorfr(a_) * self.e1 + floorfr(b_) * self.e2
        assert r.denominator == 1
        return int(r)

def lap_at(G, x):
    gx = G(x)
    return sum(G(ga(x, d)) for d in N4) - 4 * gx

def build_all(K, keep_g=True):
    """returns (quads, units, globs, laps, fd) with every canonical tile odometer built and checked by annals_odo."""
    quads = AO.enumerate_quads(K)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    globs = {}; laps = {}; fd = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        isfd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
        lap, g = AO.global_check(q, Counter(), isfd)
        fd[q.C] = isfd
        globs[q.C] = Glob(q, g)
        laps[q.C] = lap
    for C, u in units.items(): globs[C] = Glob(u)
    return quads, units, globs, laps, fd, get

def sub_glob(globs, u):
    """global extension G_S of a placed subodometer u (dict from q.subs, glue constant u['b'])."""
    G = globs[u["C"]]; t = u["t"]; al = u["al"]; b = u["b"]
    def GS(x):
        return G((x[0] - t[0], x[1] - t[1])) + dot(al, x) + b
    return GS

def sqs_at(x):
    return ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))   # NE, NW, SW, SE
