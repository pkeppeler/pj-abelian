"""Check our contact geometry against LPS Def 5.1 / Thm 5.5 (packing coords: centre (a - b, 2c), radius a + b - 2 for
Hessian (a, b, c); physical coords (xi, eta); a direction at packing angle alpha corresponds to physical angle alpha/2).
(i) each edge of a Farey contact triangle, being a chord of one parent's boundary between its contacts with the other
two, is along l^{1/2}(centre(gasket) - centre(parent)), gasket = inner Descartes circle of the triple;
(ii) end-tangent rule: tested in lps_check3.py.
Log: lps_check.log"""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import fsolve
from l10core import Seam, gap
import wall
s = Seam(12)
def circ(p):
    a, b, c = p[0], p[1], p[2]
    return np.array([a - b, 2 * c]), a + b - 2
def inner(C1, C2, C3):
    (z1, r1), (z2, r2), (z3, r3) = C1, C2, C3
    z0 = (z1 * r2 * r3 + z2 * r1 * r3 + z3 * r1 * r2) / (r2 * r3 + r1 * r3 + r1 * r2)
    f = lambda v: [np.hypot(*(v[:2] - z)) - (v[2] + r) for z, r in ((z1, r1), (z2, r2), (z3, r3))]
    v = fsolve(f, [z0[0], z0[1], min(r1, r2, r3) / 10], xtol=1e-14)
    return v[:2], v[2]
def lineang(v):  # angle of a line direction in [0, pi)
    return np.arctan2(v[1], v[0]) % np.pi
def halfdir(v): return (np.arctan2(v[1], v[0]) / 2) % np.pi
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
def main():
    out = open("lps_check.log", "w")
    def log(*a):
        t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
    def angdiff(x, y): d = abs(x - y) % np.pi; return min(d, np.pi - d)
    fams = {"P": s.P, "Y": s.Yp}
    wfam = wall.build(-1, 8); wfamL = None
    fams["Wtop"] = lambda c: wall.W_piece(c, *wfam[c])
    for name, F in fams.items():
        worst = 0.0; n = 0
        lo, hi = (Fr(-1), Fr(0))
        def rec(a, b, d):
            nonlocal worst, n
            if d == 0: return
            m = med(a, b)
            pa, pm, pb = F(a), F(m), F(b)
            Ca, Cm, Cb = circ(pa), circ(pm), circ(pb)
            g = inner(Ca, Cm, Cb)
            zam, zmb, zab = gap(pa, pm)[0], gap(pm, pb)[0], gap(pa, pb)[0]
            for chord, parent in ((zam - zab, Ca), (zmb - zab, Cb), (zmb - zam, Cm)):
                worst = max(worst, angdiff(lineang(chord), halfdir(g[0] - parent[0]))); n += 1
            rec(a, m, d - 1); rec(m, b, d - 1)
        rec(lo, hi, 7)
        log(f"(i) {name}: {n} contact-triangle edges, max angle error vs LPS chord rule = {np.degrees(worst):.2e} deg")
    # (ii) end tangents: see lps_check3.py (tested through the gasket contacts)
    out.close()

if __name__ == "__main__":
    main()
