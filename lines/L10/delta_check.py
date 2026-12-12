"""Acute-gap contact triangles Delta(a,m,b) on [-1,0] to depth D: pairwise interior-disjoint? strictly off the seam?
Also: min over the tree of |Lam_Y| / Lam_P (Y-side degeneracy) and the orientation sign of Lam_Y. Log: delta_check.log"""
import sys
import numpy as np
from fractions import Fraction as Fr
from shapely.geometry import Polygon, LineString
from shapely.strtree import STRtree
from l10core import Seam, gap, TAU
D = int(sys.argv[1]) if len(sys.argv) > 1 else 12
s = Seam(D + 6)
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
seam_line = LineString([tuple(s.S(c)) for c in s.cs])
out = open("delta_check.log", "a")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
log(f"=== depth {D} ===")
lam_ratio = []; neg = 0
for side, F in [("P", s.P), ("Y", s.Yp)]:
    polys = []
    def rec(a, b, d):
        global neg
        if d == 0: return
        m = med(a, b)
        polys.append(Polygon([gap(F(a), F(m))[0], gap(F(m), F(b))[0], gap(F(a), F(b))[0]]))
        if side == "Y":
            ka, kb = s.at(a)[0], s.at(b)[0]; r = kb / ka
            Sa, Sb = s.S(a), s.S(b); dX = (Sb - Sa).sum(); dY = (Sb - Sa)[0] - (Sb - Sa)[1]
            LY = dX * (r * TAU + 1) - dY * (r + TAU); LP = dX * (r * TAU + 1) + dY * (r + TAU)
            lam_ratio.append(abs(LY) / LP); neg += LY < 0
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(-1), Fr(0), D)
    tree = STRtree(polys); bad = 0
    for i, p in enumerate(polys):
        for j in tree.query(p):
            if j > i and p.intersection(polys[j]).area > 1e-9 * min(p.area, polys[j].area): bad += 1
    cross = sum(1 for p in polys if p.area > 0 and p.buffer(-1e-9 * np.sqrt(p.area)).intersects(seam_line))
    log(f"{side}: {len(polys)} contact triangles; overlapping pairs {bad}; meeting the seam {cross}; "
        f"min area {min(p.area for p in polys):.2e}")
log(f"Y side: Lam_Y < 0 at {neg} of {len(lam_ratio)} nodes; min |Lam_Y|/Lam_P = {min(lam_ratio):.3e}")
out.close()
