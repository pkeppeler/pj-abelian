"""Wall contact triangles on [-1,0] and [-2,-1] (top wall) to depth D: pairwise disjoint, strictly above the wall,
and every subtree contact inside the box [w_a, w_b] x (0, w_b - w_a]. Log: wall_check.log"""
import sys
import numpy as np
from fractions import Fraction as Fr
from shapely.geometry import Polygon
from shapely.strtree import STRtree
import wall
D = int(sys.argv[1]) if len(sys.argv) > 1 else 12
out = open("wall_check.log", "a")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
for n in [-1, -2]:
    fam = wall.build(n, D + 1)
    def z(a, b):
        ka, wa, _ = fam[a]; kb, wb, _ = fam[b]
        return np.array([(kb * wa + ka * wb) / (ka + kb), wb - wa])
    polys = []; boxviol = 0
    def rec(a, b, d):
        global boxviol
        if d == 0: return
        m = wall.med(a, b)
        polys.append(Polygon([z(a, m), z(m, b), z(a, b)]))
        wa, wb = fam[a][1], fam[b][1]
        for p in (z(a, m), z(m, b)):
            if not (wa <= p[0] <= wb and 0 < p[1] <= wb - wa): boxviol += 1
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(n), Fr(n + 1), D)
    tree = STRtree(polys); bad = 0
    for i, p in enumerate(polys):
        for j in tree.query(p):
            if j > i and p.intersection(polys[j]).area > 1e-9 * min(p.area, polys[j].area): bad += 1
    log(f"depth {D}, [{n},{n+1}]: {len(polys)} wall contact triangles, overlapping pairs {bad}, box violations {boxviol}, "
        f"min height {min(min(np.array(p.exterior.coords)[:, 1]) for p in polys):.2e}")
out.close()
