"""Numerical consistency of the seam-gap decomposition (P and Y sides) on [-1, 0] to depth D.

For every Farey triple (a, m, b) inside [-1, 0]:
  * contact triangle  Delta(a,m,b) = (z_am, z_mb, z_ab)  (acute gap, filled by LPS);
  * vertex triangle   V(m)         = (z_am, z_mb, S(m))   (contains the patch of P_m if patches lie inside their
                                                            vertex triangles, as LPS prove for gasket pieces).
Checks: (1) all these triangles have pairwise disjoint interiors; (2) all lie strictly on their side of the seam;
(3) diameter bound: every contact z_cc' with [c, c'] in [a, b] lies within C (dX + dY) of S(a); report sup C.
Log: tiling_check.log
"""
import sys
import numpy as np
from fractions import Fraction as Fr
from shapely.geometry import Polygon, LineString
from shapely.strtree import STRtree
from l10core import Seam, gap

D = int(sys.argv[1]) if len(sys.argv) > 1 else 8
s = Seam(D + 8)
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
seam_line = LineString([tuple(s.S(c)) for c in s.cs])
out = open("tiling_check.log", "a")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
log(f"=== depth {D} ===")
for side, F in [("P", s.P), ("Y", s.Yp)]:
    tris = []; Cmax = 0.0
    contacts = {}
    def z(a, b):
        if (a, b) not in contacts: contacts[(a, b)] = gap(F(a), F(b))[0]
        return contacts[(a, b)]
    def rec(a, b, d):
        if d == 0: return
        m = med(a, b)
        tris.append(("Delta", a, b, Polygon([z(a, m), z(m, b), z(a, b)])))
        tris.append(("V", m, None, Polygon([z(a, m), z(m, b), s.S(m)])))
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(-1), Fr(0), D)
    # diameter constant
    def subtree_contacts(a, b, d, acc):
        acc.append(z(a, b))
        if d == 0: return
        m = med(a, b); subtree_contacts(a, m, d - 1, acc); subtree_contacts(m, b, d - 1, acc)
    def walk(a, b, d):
        global_C = 0.0
        if d < 2: return 0.0
        acc = []; subtree_contacts(a, b, min(d, 6), acc)
        Sa, Sb = s.S(a), s.S(b); X = lambda P: P[0] + P[1]; Y = lambda P: P[0] - P[1]
        scale = (X(Sb) - X(Sa)) + (Y(Sb) - Y(Sa))
        C = max(np.linalg.norm(p - Sa) for p in acc) / scale
        m = med(a, b)
        return max(C, walk(a, m, d - 1), walk(m, b, d - 1))
    Cmax = walk(Fr(-1), Fr(0), D)
    polys = [t[3] for t in tris]
    tree = STRtree(polys)
    overl = 0; worst = 0.0
    for i, p in enumerate(polys):
        for j in tree.query(p):
            if j <= i: continue
            inter = p.intersection(polys[j]).area
            if inter > 1e-14 * max(p.area, polys[j].area, 1e-30) and inter > 1e-22:
                overl += 1; worst = max(worst, inter / min(p.area, polys[j].area))
    cross = sum(1 for p in polys if p.buffer(-1e-12 * np.sqrt(p.area)).intersects(seam_line))
    log(f"{side}: {len(polys)} triangles; overlapping pairs {overl} (worst relative overlap {worst:.2e}); "
        f"triangles whose interior meets the seam {cross}; sup |z - S(a)|/(dX+dY) = {Cmax:.4f}")
out.close()
