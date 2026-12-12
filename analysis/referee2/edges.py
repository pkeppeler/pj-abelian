# Do wall hexagons near the ends of [-1, 0] cross xi = 1/2 (top wall, axis) or eta = h (left wall, band)?
import sys, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crossfam import wall_fam, hexagon, swap, s, Fr, med
from l10core import TAU
h = (TAU**2 + 2*TAU - 1) / (2 * (1 + TAU**2))  # closed form; a 10-digit literal here was 3e-11 low
Ytop = wall_fam(-1, 2, s.Yp); Lw = wall_fam(-1, 2, lambda c: swap(s.P(c)))
# deep chains toward 0 need deeper families: build along the chain only
def chain(base, depth):
    # top-wall-frame family along the chain (a=-1/(j+1)... toward 0): triples (d_{j+1}, d_j, 0) with d_1 = -1
    from crossfam import sW
    def wd(p):
        a, b, cc, gx, ge, r0 = p; w = -gx / a; return w, ge
    fam = {}
    for c in (Fr(-1), Fr(0)): w, g = wd(base(c)); fam[c] = (1, w, g)
    def add(a, b):
        ka, wa, ga = fam[a]; kb, wb, gb = fam[b]; m = med(a, b); km = ka + kb; r = kb / ka
        wm = wa + sW(r) * (wb - wa); xam = (km * wa + ka * wm) / (ka + km); gm = ga - float(m - a) * xam
        fam[m] = (km, wm, gm); return m
    P = lambda c: (1.0/fam[c][0]**2, 2.0, float(c), -fam[c][1]/fam[c][0]**2, fam[c][2], fam[c][1]**2/(2*fam[c][0]**2))
    res = []; d = Fr(-1)
    for j in range(depth):
        m = add(d, Fr(0)); res.append((d, m, Fr(0), P)); d = m
    return res
for name, base, phys, coord, lim in [("top wall -> axis xi=1/2", s.Yp, lambda p: p, 0, 0.5),
                                      ("left wall -> band eta=h", lambda c: swap(s.P(c)), swap, 1, h)]:
    print(name)
    for (a, m, b, P) in chain(base, 22)[::3]:
        H = np.array(hexagon(phys(P(a)), phys(P(m)), phys(P(b))))
        tri = H[[0, 2, 4]]
        print(f"  triple ({a},{m},{b}): max coord {H[:,coord].max():.12f}  limit {lim:.12f}  "
              f"excess {H[:,coord].max()-lim:+.3e}  (triangle max {tri[:,coord].max()-lim:+.3e})")
