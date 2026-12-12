# Cross-family hexagon check (seam-Y vs top wall, seam-P vs left wall), not done in L10's lps_regions.py.
import sys, numpy as np
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L10"))
from fractions import Fraction as Fr
from shapely.geometry import Polygon, LineString, Point
from l10core import Seam, gap
D = int(sys.argv[1]) if len(sys.argv) > 1 else 7
s = Seam(D + 6)
def circ(p): a, b, c = p[0], p[1], p[2]; return np.array([a - b, 2 * c]), a + b - 2
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
def tli(p1, th1, p2, th2):
    d1 = np.array([np.cos(th1), np.sin(th1)]); d2 = np.array([np.cos(th2), np.sin(th2)])
    t = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1); return p1 + t[0] * d1
def ang(v): return np.arctan2(v[1], v[0])
def hexagon(pa, pm, pb):
    Ca, Cm, Cb = (circ(p)[0] for p in (pa, pm, pb))
    zab, zam, zmb = gap(pa, pb)[0], gap(pa, pm)[0], gap(pm, pb)[0]
    ca = tli(zab, ang(Cb - Ca) / 2, zam, ang(Cm - Ca) / 2)
    cm = tli(zam, ang(Ca - Cm) / 2, zmb, ang(Cb - Cm) / 2)
    cb = tli(zmb, ang(Cm - Cb) / 2, zab, ang(Ca - Cb) / 2)
    return [zab, ca, zam, cm, zmb, cb]
def sW(r): return (2 + r) / (3 * (1 + r))
def swap(p): a, b, cc, gx, ge, r0 = p; return (b, a, cc, ge, gx, r0)
def wall_fam(n, D, base):  # base: c -> piece of form eta(eta + c xi + g) + (xi - w)^2/2k^2 (top-wall frame)
    def wd(p):
        a, b, cc, gx, ge, r0 = p; w = -gx / a; assert abs(r0 - a*w*w/2) < 1e-12; return w, ge
    fam = {}
    for c in (Fr(n), Fr(n + 1)): w, g = wd(base(c)); fam[c] = (1, w, g)
    def rec(a, b, d):
        if d == 0: return
        ka, wa, ga = fam[a]; kb, wb, gb = fam[b]; m = med(a, b); km = ka + kb; r = kb / ka
        wm = wa + sW(r) * (wb - wa); xam = (km * wa + ka * wm) / (ka + km); gm = ga - float(m - a) * xam
        fam[m] = (km, wm, gm); rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(n), Fr(n + 1), D)
    return lambda c: (1.0/fam[c][0]**2, 2.0, float(c), -fam[c][1]/fam[c][0]**2, fam[c][2], fam[c][1]**2/(2*fam[c][0]**2))
def hexes(F, n, D):
    out = []
    def rec(a, b, d):
        if d == 0: return
        m = med(a, b); out.append(((a, m, b), Polygon(hexagon(F(a), F(m), F(b))))); rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(n), Fr(n + 1), D); return out
def cross(H1, H2, label):
    bad = 0; touch = 0; worst = 0
    for t1, p in H1:
        for t2, q in H2:
            if p.intersects(q):
                ar = p.intersection(q).area
                if ar > 1e-12 * min(p.area, q.area): bad += 1; worst = max(worst, ar / min(p.area, q.area))
                else: touch += 1
    print(f"{label}: {len(H1)} x {len(H2)} hexagons, overlapping pairs {bad} (worst rel area {worst:.3e}), touching-only pairs {touch}")
h = s.S(Fr(0))  # just to have S
for n in (-1, -2):
    Ytop = wall_fam(n, D, s.Yp)
    Lw = wall_fam(n, D, lambda c: swap(s.P(c)))
    Lphys = lambda c: swap(Lw(c))
    HY = hexes(s.Yp, n, D); HW = hexes(Ytop, n, D)
    HP = hexes(s.P, n, D); HL = hexes(Lphys, n, D)
    cross(HY, HW, f"[{n},{n+1}] seam-Y vs top wall")
    cross(HP, HL, f"[{n},{n+1}] seam-P vs left wall")
    seam_line = LineString([tuple(s.S(c)) for c in s.cs])
    print("  left-wall hexagons meeting the seam:", sum(1 for _, p in HL if p.buffer(-1e-9*np.sqrt(p.area)).intersects(seam_line)),
          " top-wall hexagons meeting the seam:", sum(1 for _, p in HW if p.buffer(-1e-9*np.sqrt(p.area)).intersects(seam_line)))
    print("  max eta over seam-P hexagons:", max(max(y for _, y in p.exterior.coords) for _, p in HP),
          " max eta over left-wall hexagons:", max(max(y for _, y in p.exterior.coords) for _, p in HL))
