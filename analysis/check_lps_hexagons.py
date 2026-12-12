"""Orchestrator check: LPS geometry of the seam acute gaps, with L10's explicit contacts.

For every Farey triple (a, m, b) in [-1, 0] down to depth D, on both seam sides (P and Y pieces from
lines/L10/l10core.py), with circles from Hessians (A, B, C) -> centre (A - B, 2C), radius A + B - 2:

1. Chord rule (LPS GAFA Def. 5.1): for outer piece C0 with the other two C1, C2, the chord between its contacts
   lies on the half-angle line l_{1/2}(s(C1, C2)), where s = successor (circle tangent to all three) and the
   angle is that of centre(s) - centre(C0).
2. Hexagon Z (LPS Thm. 7.1, Def. 5.7, Sec. 7.2): the closure of the gap's Apollonian triangulation is the convex
   hexagon with vertices the three contacts and the three apexes c_i, where c_i is the intersection of the end
   tangents of outer piece i's curve: at its contact with C_j the tangent is at angle alpha(C_j)/2 (Thm. 5.5),
   alpha(C_j) = angle of centre(C_j) - centre(C_i). The proper (gap) region lies in Z, not in the contact triangle.
3. (G2) for hexagons: pairwise interior-disjoint, and none meets the seam polyline. Also reports area(Z)/area(tri).

Exits nonzero if the chord rule misses by more than 1e-7 rad (float64; the miss grows to ~1e-9 at depth 8 as gaps shrink) or any overlap / seam hit occurs.
Usage: python3 analysis/check_lps_hexagons.py [D]   (needs numpy, scipy, shapely)
"""
import os, sys
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import fsolve
from shapely.geometry import Polygon, LineString, MultiPoint, Point

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lines", "L10"))
from l10core import Seam, crit, sub  # noqa: E402

D = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seam = Seam(D=D + 4)


def circ(p):
    A, B, C = p[0], p[1], p[2]
    return np.array([A - B, 2 * C]), A + B - 2


def ang(v):
    return np.arctan2(v[1], v[0])


def linediff(a, b):
    d = (a - b) % np.pi
    return min(d, np.pi - d)


def successor(c0, r0, c1, r1, c2, r2):
    g = (c0 * r1 * r2 + c1 * r0 * r2 + c2 * r0 * r1) / (r1 * r2 + r0 * r2 + r0 * r1)
    f = lambda v: [np.hypot(*(v[:2] - c)) - (v[2] + r) for c, r in ((c0, r0), (c1, r1), (c2, r2))]
    sol = fsolve(f, [g[0], g[1], 0.1 * min(r0, r1, r2)], xtol=1e-13)
    return sol[:2]


def meet(p, t1, q, t2):
    d1 = np.array([np.cos(t1), np.sin(t1)])
    d2 = np.array([np.cos(t2), np.sin(t2)])
    st = np.linalg.solve(np.array([d1, -d2]).T, q - p)
    return p + st[0] * d1


triples = []


def rec(a, b, d):
    if d == 0:
        return
    m = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
    triples.append((a, m, b))
    rec(a, m, d - 1)
    rec(m, b, d - 1)


rec(Fr(-1), Fr(0), D)
fail = False
for side, F in (("P", seam.P), ("Y", seam.Yp)):
    hexes, tris, chord_miss, ratios, apex_out = [], [], 0.0, [], np.inf
    for (a, m, b) in triples:
        P = {c: F(c) for c in (a, m, b)}
        C = {c: circ(P[c]) for c in (a, m, b)}
        z = lambda u, v: crit(sub(P[min(u, v)], P[max(u, v)]))[0]
        tri = Polygon([z(a, m), z(m, b), z(a, b)])
        apexes = []
        for i, j, k in ((a, m, b), (m, a, b), (b, a, m)):
            s = successor(C[i][0], C[i][1], C[j][0], C[j][1], C[k][0], C[k][1])
            chord_miss = max(chord_miss, linediff(ang(z(i, j) - z(i, k)), ang(s - C[i][0]) / 2))
            ap = meet(z(i, j), ang(C[j][0] - C[i][0]) / 2, z(i, k), ang(C[k][0] - C[i][0]) / 2)
            apexes.append(ap)
            pt = Point(ap)
            apex_out = min(apex_out, -tri.exterior.distance(pt) if tri.contains(pt) else tri.exterior.distance(pt))
        Z = MultiPoint([z(a, m), z(m, b), z(a, b)] + apexes).convex_hull
        hexes.append(Z)
        tris.append(tri)
        ratios.append(Z.area / tri.area)
    curve = LineString([seam.S(c) for c in sorted(seam.pts)])
    n = len(hexes)
    overlaps = [(i, j) for i in range(n) for j in range(i + 1, n)
                if hexes[i].intersection(hexes[j]).area > 1e-12 * min(hexes[i].area, hexes[j].area)]
    seam_hits = [i for i, Z in enumerate(hexes) if curve.intersection(Z.buffer(-1e-12 * np.sqrt(Z.area))).length > 0]
    print(f"{side} side, depth {D}, {n} acute gaps: chord-rule max miss {chord_miss:.2e} rad; "
          f"area(Z)/area(tri) in [{min(ratios):.15f}, {max(ratios):.15f}]; "
          f"apexes outside the contact triangle by >= {apex_out:.3g}; "
          f"overlapping hexagon pairs {len(overlaps)}; hexagons meeting the seam {len(seam_hits)}")
    if chord_miss > 1e-7 or overlaps or seam_hits or apex_out <= 0:
        fail = True
sys.exit(1 if fail else 0)
