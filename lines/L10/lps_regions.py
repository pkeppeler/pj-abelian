"""(G2) redone with the LPS fill regions (orchestrator, from LPS Def 5.7, Thm 5.5, Thm 7.1): the fill of the acute gap
(a, m, b) is convex and lies in the hexagon conv{z_ab, c_a, z_am, c_m, z_mb, c_b}, c_i = intersection of the end tangents
of parent i's boundary arc, the tangent of parent i at its contact with j being at physical angle arg(C_j - C_i)/2.
Checks to depth D on [-1, 0] for the seam P side, seam Y side, top wall: hexagons pairwise interior-disjoint,
right angles at the contacts, outward c's, no hexagon meets the seam (or the wall). Log: lps_regions.log"""
import sys
import numpy as np
from fractions import Fraction as Fr
from shapely.geometry import Polygon, LineString
from shapely.strtree import STRtree
from l10core import Seam, gap
from lps_check import circ, med
from lps_check2 import tangent_line_intersect
import wall
D = int(sys.argv[1]) if (__name__ == "__main__" and len(sys.argv) > 1) else 10
s = Seam(D + 6)
seam_line = LineString([tuple(s.S(c)) for c in s.cs])
wfam = wall.build(-1, D + 1)
wall_line = LineString([(0, 0), (1, 0)])
def ang(v): return np.arctan2(v[1], v[0])
def hexagon(pa, pm, pb):
    Ca, Cm, Cb = (circ(p)[0] for p in (pa, pm, pb))
    zab, zam, zmb = gap(pa, pb)[0], gap(pa, pm)[0], gap(pm, pb)[0]
    ca = tangent_line_intersect(zab, ang(Cb - Ca) / 2, zam, ang(Cm - Ca) / 2)
    cm = tangent_line_intersect(zam, ang(Ca - Cm) / 2, zmb, ang(Cb - Cm) / 2)
    cb = tangent_line_intersect(zmb, ang(Cm - Cb) / 2, zab, ang(Ca - Cb) / 2)
    return [zab, ca, zam, cm, zmb, cb], (zam, zmb, zab)
def main():
    out = open("lps_regions.log", "a")
    def log(*a):
        t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
    log(f"=== depth {D} ===")
    for name, F, barrier in [("P", s.P, seam_line), ("Y", s.Yp, seam_line), ("Wtop", lambda c: wall.W_piece(c, *wfam[c]), wall_line)]:
        hexes = []; nonconvex = 0; inward = 0
        def rec(a, b, d):
            nonlocal nonconvex, inward
            if d == 0: return
            m = med(a, b)
            pts, tri = hexagon(F(a), F(m), F(b))
            H = Polygon(pts); T = Polygon(tri)
            if not H.is_valid or abs(H.convex_hull.area - H.area) > 1e-9 * H.area: nonconvex += 1
            if H.area < T.area * (1 - 1e-12): inward += 1
            hexes.append(H)
            rec(a, m, d - 1); rec(m, b, d - 1)
        rec(Fr(-1), Fr(0), D)
        tree = STRtree(hexes); bad = 0; worst = 0
        for i, p in enumerate(hexes):
            for j in tree.query(p):
                if j > i:
                    ar = p.intersection(hexes[j]).area
                    if ar > 1e-9 * min(p.area, hexes[j].area): bad += 1; worst = max(worst, ar / min(p.area, hexes[j].area))
        cross = sum(1 for p in hexes if p.buffer(-1e-9 * np.sqrt(p.area)).intersects(barrier))
        log(f"{name}: {len(hexes)} LPS fill hexagons; non-convex {nonconvex}; smaller than contact triangle {inward}; "
            f"overlapping pairs {bad} (worst rel {worst:.2e}); meeting {'seam' if name != 'Wtop' else 'wall'}: {cross}")
    out.close()

if __name__ == "__main__":
    main()
