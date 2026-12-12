"""Local structure (H-L) at a parent-child contact z = z_am (parent a, child m = mediant of a, b):
the two fill hexagons with a corner at z, Z1 = fill(a, m, b) and Z2 = fill(a, a+m, m), should lie on the SAME side of the
parent's tangent line l_a (angle arg(C_m - C_a)/2) -- the child's side -- and on opposite sides of the child's tangent
line l_m (perpendicular). Same at z_mb (parent b). Checked over depth 7, families P, Y, Wtop. Log: local_check.log"""
import numpy as np
from fractions import Fraction as Fr
from l10core import Seam, gap
from lps_check import circ, med
from lps_regions import hexagon
import wall
s = Seam(12); wfam = wall.build(-1, 9)
out = open("local_check.log", "w")
def side(P, z, th):
    n = np.array([-np.sin(th), np.cos(th)])
    v = (np.array(P) - z) @ n
    v = v[np.abs(v) > 1e-12 * max(1e-300, np.abs(v).max())]
    return np.sign(v).min(), np.sign(v).max()
for name, F in (("P", s.P), ("Y", s.Yp), ("Wtop", lambda c: wall.W_piece(c, *wfam[c]))):
    bad = 0; n = 0; flips = [0]; other = [0]
    def rec(a, b, d):
        global bad, n
        if d == 0: return
        m = med(a, b)
        for (par, oth, z_pair) in ((a, b, (a, m)), (b, a, (m, b))):
            z = gap(F(z_pair[0]), F(z_pair[1]))[0]
            Cp, Cm = circ(F(par))[0], circ(F(m))[0]
            thp = np.arctan2(*(Cm - Cp)[::-1]) / 2
            Z1 = hexagon(F(a), F(m), F(b))[0]
            Z2 = hexagon(F(a), F(med(a, m)), F(m))[0] if par == a else hexagon(F(m), F(med(m, b)), F(b))[0]
            s1, s2 = side(Z1, z, thp), side(Z2, z, thp)
            same = s1[0] == s1[1] and s2[0] == s2[1] and s1[0] == s2[0]
            t1, t2 = side(Z1, z, thp + np.pi / 2), side(Z2, z, thp + np.pi / 2)
            opp = t1[0] == t1[1] and t2[0] == t2[1] and t1[0] == -t2[0]
            adj_same_parent = same and opp                     # child cusp (LPS Remark 5.9 pattern)
            adj_same_child = (s1[0] == s1[1] and s2[0] == s2[1] and s1[0] == -s2[0]
                              and t1[0] == t1[1] and t2[0] == t2[1] and t1[0] == t2[0])   # parent cusp
            n += 1; bad += not adj_same_parent; flips[0] += adj_same_child; other[0] += not (adj_same_parent or adj_same_child)
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(-1), Fr(0), 7)
    msg = f"{name}: {n} parent-child contacts; child-cusp pattern {n - bad}, parent-cusp pattern {flips[0]}, neither (fills not in adjacent sectors) {other[0]}"
    print(msg); out.write(msg + "\n")
out.close()

# Y side: is the parent-cusp pattern exactly the contacts whose two gaps have Q on opposite sides of 1?
from l10core import TAU
def Qof(a, b):
    Sa, Sb = s.S(a), s.S(b); dX = (Sb - Sa).sum(); dY = (Sb - Sa)[0] - (Sb - Sa)[1]; r = s.at(b)[0] / s.at(a)[0]
    return dY / dX * (r + TAU) / (r * TAU + 1)
F = s.Yp; agree = [0, 0]
def rec2(a, b, d):
    if d == 0: return
    m = med(a, b)
    for par in (a, b):
        z = gap(F(a), F(m))[0] if par == a else gap(F(m), F(b))[0]
        thp = np.arctan2(*(circ(F(m))[0] - circ(F(par))[0])[::-1]) / 2
        Z1 = hexagon(F(a), F(m), F(b))[0]
        Z2 = hexagon(F(a), F(med(a, m)), F(m))[0] if par == a else hexagon(F(m), F(med(m, b)), F(b))[0]
        s1, s2 = side(Z1, z, thp), side(Z2, z, thp)
        parent_cusp = s1[0] == -s2[0]
        q1 = Qof(a, b); q2 = Qof(a, m) if par == a else Qof(m, b)
        agree[0] += parent_cusp == ((q1 - 1) * (q2 - 1) < 0); agree[1] += 1
    rec2(a, m, d - 1); rec2(m, b, d - 1)
rec2(Fr(-1), Fr(0), 7)
msg = f"Y: parent-cusp <=> Q of the two gaps on opposite sides of 1: agrees at {agree[0]} of {agree[1]} contacts"
print(msg); open("local_check.log", "a").write(msg + "\n")
