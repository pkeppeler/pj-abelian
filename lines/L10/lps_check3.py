"""Robust version of lps_check2: parametrise the gasket G of (a, m, b) by its contact point z with parent a:
G(x) = pa(x) + (x - z)^T (H_G - H_a) (x - z)/2, then solve gap(G, pm) = gap(G, pb) = 0 for z by Newton from a grid.
For each root report |z - centroid(z_ab, z_am, c_a)| (LPS Lemma 6.1 + Thm 5.5 prediction). Log: lps_check3.log"""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import fsolve
from l10core import Seam, gap, hess
from lps_check import circ, inner, med
from lps_check2 import hess_from_circle, tangent_line_intersect
import wall
s = Seam(12)
def G_from(pa, HG, z):
    A, B, C = HG; D = np.array([[A, C], [C, B]]) - hess(pa)
    z = np.asarray(z)
    # pa + (x-z)^T D (x-z)/2 = pa + x^T D x/2 - (D z).x + z^T D z/2
    lin = -D @ z; const = z @ D @ z / 2
    return (A, B, C, pa[3] + lin[0], pa[4] + lin[1], pa[5] + const)
out = open("lps_check3.log", "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
wfam = wall.build(-1, 8)
fams = {"P": s.P, "Y": s.Yp, "Wtop": lambda c: wall.W_piece(c, *wfam[c])}
worst = 0
for name, F in fams.items():
    for (a, b) in [(Fr(-1), Fr(0)), (Fr(-1), Fr(-1, 2)), (Fr(-2, 3), Fr(-1, 2)), (Fr(-1, 2), Fr(-2, 5)), (Fr(-1, 2), Fr(0)), (Fr(-3, 4), Fr(-2, 3))]:
        m = med(a, b); pa, pm, pb = F(a), F(m), F(b)
        Ca, Cm, Cb = circ(pa), circ(pm), circ(pb)
        zab, zam, zmb = gap(pa, pb)[0], gap(pa, pm)[0], gap(pm, pb)[0]
        th_ab = np.arctan2(*(Cb[0] - Ca[0])[::-1]) / 2; th_am = np.arctan2(*(Cm[0] - Ca[0])[::-1]) / 2
        ca = tangent_line_intersect(zab, th_ab, zam, th_am)
        pred = (zab + zam + ca) / 3
        HG = hess_from_circle(*inner(Ca, Cm, Cb))
        f = lambda z: [gap(G_from(pa, HG, z), pm)[1], gap(G_from(pa, HG, z), pb)[1]]
        L = np.linalg.norm(zab - zam); roots = []
        cen = (zab + zam + zmb) / 3
        for dx in np.linspace(-1, 1, 9):
            for dy in np.linspace(-1, 1, 9):
                z, info, ier, msg = fsolve(f, cen + L * np.array([dx, dy]), full_output=True, xtol=1e-13)
                if ier == 1 and max(abs(np.array(f(z)))) < 1e-13 * max(1, L * L) and all(np.linalg.norm(z - r) > 1e-9 for r in roots):
                    roots.append(z)
        # admissible root: contacts of G with all three parents inside (or on) the hull of contact triangle + outer triangles
        d = sorted(np.linalg.norm(r - pred) / L for r in roots)
        worst = max(worst, d[0] if d else np.inf)
        log(f"{name} ({a},{m},{b}): {len(roots)} roots; distances of roots to LPS prediction / |z_ab - z_am|: {np.round(d, 12).tolist()}")
log("worst nearest-root distance:", worst)
out.close()
