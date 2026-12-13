"""L17: numerical checks of the pillar-regime construction (float64).  Log: construct_check.log

A. l17core at the band amplitudes == L10's l10core (read-only import).
B. For rho in [1, rho*]: Farey gaps (P, Y, both walls) to depth D on [-1,0] and [-2,-1]; wall seeds touch; centre.
C. Pillar-specific geometry (new conditions, not in the band proof):
   (Pi-Y) every seam-Y and top-wall hexagon vertex lies in {xi < xiL} or {eta < etaT} (off the pillar quadrant);
   (Pi-P) every seam-P and left-wall hexagon vertex has xi < xiL and eta < rho/2;
   (E3')  seam inside 0 < xi < xiL, 0 < eta < rho/2 for c < 0.
D. The Y-side invariant: Lam_Y / Lam_P, and the special aspect ratios rho_m = (tau^m + 1)/(tau^m - 1).
"""
import sys, os
from fractions import Fraction as Fr
import numpy as np
from shapely.geometry import Polygon, box as shp_box
HERE = os.path.dirname(os.path.abspath(__file__))
from l17core import *
out = open(os.path.join(HERE, 'construct_check.log'), 'w')
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n'); out.flush()

D = 9
# ---- A ----
sys.path.insert(0, os.path.join(HERE, '..', 'L10'))
import l10core
X0b, Y0b = band_amps()
sb = Seam(X0b, Y0b, D); sl = l10core.Seam(D)
dmax = 0
for c in [Fr(0), Fr(-1), Fr(-1, 2), Fr(-2, 3), Fr(-5, 7), Fr(-3, 2), Fr(-7, 3)]:
    for F, G in [(sb.P, sl.P), (sb.Yp, sl.Yp), (sb.q, sl.q)]:
        dmax = max(dmax, max(abs(x - y) for x, y in zip(F(c), G(c))))
log(f'A. band amplitudes: max |l17core - l10core| over pieces = {dmax:.1e}')

def tree(a, b, d, f):
    if d == 0: return
    m = med(a, b); f(a, m, b)
    tree(a, m, d - 1, f); tree(m, b, d - 1, f)

def check_rho(rho, D=D, verbose=True):
    X0, Y0 = pillar_amps(rho); s = Seam(X0, Y0, D)
    xiL, etaT = s.S(0)
    res = {}
    # B: gaps
    g = {'P': 0, 'Y': 0, 'Wtop': 0, 'Wleft': 0}
    lam_ratio = [np.inf, -np.inf]
    wallres = 0
    hexY, hexP = [], []
    for n in (-1, -2):
        a0, b0 = Fr(n), Fr(n + 1)
        wt = build_wall(s, n, D - 1); wl = build_wall(s, n, D - 1, swap=True)
        for c in (a0, b0):
            wallres = max(wallres, abs(wall_data_of(s.Yp(c))[2]), abs(wall_data_of(s.P(c), True)[2]))
        def f(a, m, b):
            for (u, v) in ((a, m), (m, b), (a, b)):
                g['P'] = max(g['P'], abs(gap(s.P(u), s.P(v))[1]))
                g['Y'] = max(g['Y'], abs(gap(s.Yp(u), s.Yp(v))[1]))
                g['Wtop'] = max(g['Wtop'], abs(gap(W_piece(u, *wt[u]), W_piece(v, *wt[v]))[1]))
                g['Wleft'] = max(g['Wleft'], abs(gap(W_piece(u, *wl[u], swap=True), W_piece(v, *wl[v], swap=True))[1]))
            ka, Xa, Ya = s.raw(a)[:3]; kb, Xb, Yb = s.raw(b)[:3]
            r = kb / ka; dX, dY = Xb - Xa, Yb - Ya
            lp, ly = dX * (r * TAU + 1) + dY * (r + TAU), dX * (r * TAU + 1) - dY * (r + TAU)
            lam_ratio[0] = min(lam_ratio[0], abs(ly) / lp)
            hexY.append(seam_hexagon(s, a, b, 'Y')); hexP.append(seam_hexagon(s, a, b, 'P'))
            # wall hexagons: Z = z_ab + Dw/(3(1+r)) H(r)  (top);  swapped coordinates (left)
            for fam, sw, lst in ((wt, False, hexY), (wl, True, hexP)):
                kA, wA, _ = fam[a]; kB, wB, _ = fam[b]; rr = kB / kA
                z = np.array([(kB * wA + kA * wB) / (kA + kB), wB - wA])
                H = Hr(rr)
                hx = z + (wB - wA) / (3 * (1 + rr)) * H
                lst.append(hx[:, ::-1] if sw else hx)
        tree(a0, b0, D - 1, f)
    res['gaps'] = g; res['wallres'] = wallres; res['minLamY'] = lam_ratio[0]
    VY = np.concatenate(hexY); VP = np.concatenate(hexP)
    res['PiY'] = np.min(np.maximum(xiL - VY[:, 0], etaT - VY[:, 1]))     # > 0 required (vertex test)
    box = shp_box(xiL, etaT, 0.5, rho / 2)                                  # the closed pillar quadrant
    res['PiYpoly'] = min(Polygon(h).distance(box) for h in hexY)             # > 0: hexagon (as a convex set) misses it
    res['nYright'] = int(np.sum(VY[:, 0] > xiL))
    res['PiP_xi'] = np.min(xiL - VP[:, 0]); res['PiP_eta'] = np.min(rho / 2 - VP[:, 1])
    res['Ytop'] = np.min(VY[:, 1]); res['Pleft'] = np.min(VP[:, 0])          # > 0 (inside Q)
    cs = [c for c in s.pts if c < 0]
    Ss = np.array([s.S(c - n) for c in cs for n in range(0, 4)])
    res['E3'] = (np.min(xiL - Ss[:, 0]), np.min(rho / 2 - Ss[:, 1]), np.min(Ss[:, 1]))
    # centre
    k, sx, se, ix, ie, R = s.at(0)
    res['centre'] = (ix - rho / 2, ie - 0.5, xiL, etaT)
    return res

log(f'\nB/C. tau = {TAU:.15f}, lam = {LAM:.15f}, mu = {MU:.15f}, rho* = {RHOSTAR:.15f}, depth {D}')
special = {m: (TAU ** m + 1) / (TAU ** m - 1) for m in range(4, 9)}
log('special aspect ratios rho_m = (tau^m+1)/(tau^m-1) (Q hits 1 for odd m, the S3 corner Q = tau^(+-5) for even m):')
log('   ' + ', '.join(f'm={m}: {v:.6f}' for m, v in special.items()))
rhos = [1.0, 1.02, 1.05, 1.1, special[5], 1.2, special[4], 1.3, 1.34, RHOSTAR - 1e-12]
worst = {}
log(f'{"rho":>9s} {"xiL":>8s} {"etaT":>8s} {"gapP":>8s} {"gapY":>8s} {"gapWt":>8s} {"gapWl":>8s} {"wallres":>8s} '
    f'{"min|LY|/LP":>10s} {"Pi-Y":>8s} {"PiYdist":>8s} {"#Yxi>xiL":>8s} {"Pi-Pxi":>8s} {"Pi-Peta":>8s} {"Ytop":>8s} {"Pleft":>8s} E3(xi,eta,etamin)')
for rho in rhos:
    r = check_rho(rho)
    g = r['gaps']
    log(f'{rho:9.6f} {r["centre"][2]:8.5f} {r["centre"][3]:8.5f} {g["P"]:8.1e} {g["Y"]:8.1e} {g["Wtop"]:8.1e} {g["Wleft"]:8.1e} '
        f'{r["wallres"]:8.1e} {r["minLamY"]:10.3e} {r["PiY"]:8.1e} {r["PiYpoly"]:8.1e} {r["nYright"]:8d} {r["PiP_xi"]:8.1e} {r["PiP_eta"]:8.5f} {r["Ytop"]:8.1e} '
        f'{r["Pleft"]:8.1e} ({r["E3"][0]:.1e}, {r["E3"][1]:.4f}, {r["E3"][2]:.1e})  centre res {max(abs(r["centre"][0]), abs(r["centre"][1])):.0e}')
    for kk in ('PiY', 'PiP_eta'):
        worst[kk] = min(worst.get(kk, 9), r[kk])
    worst['PiYpoly'] = min(worst.get('PiYpoly', 9), r['PiYpoly'])
log(f'min margins over the grid: Pi-Y vertex {worst["PiY"]:.2e}, Pi-Y hexagon distance {worst["PiYpoly"]:.2e}, Pi-P(eta) {worst["PiP_eta"]:.2e}')
log('   (Pi-P eta, Ytop, Pleft -> 0 with depth because wall hexagons accumulate at the touches (0, rho/2), (xi, 0): B1 covers them)')

# fine scan of the Pi-Y margin (the only new condition with a small margin), depth 7
log('\nfine scan of the Pi-Y margin, depth 7, 41 values of rho in [1, rho*]:')
ms = []
for rho in np.linspace(1, RHOSTAR, 41):
    rr = check_rho(rho, D=7); ms.append((rr['PiYpoly'], rho, rr['PiY']))
log('   min hexagon-to-pillar-quadrant distance %.2e at rho = %.4f (vertex margin there %.2e); at rho = 1: %.2e; at rho*: %.2e'
    % (min(ms)[0], min(ms)[1], min(ms)[2], ms[0][0], ms[-1][0]))
log('   (the margin is attained on the chain [-1/k, 0] accumulating at S(0) and tends to 0 with depth; see NOTES 3.3)')

# ---- D: Q invariant at a special ratio ----
log('\nD. Q-invariant: rho_0(rho) = tau^3 (rho-1)/(rho+1); node j has Q = rho_0 tau^(2j)')
for m in (5, 7):
    rho = special[m]; X0, Y0 = pillar_amps(rho); s = Seam(X0, Y0, 8)
    r0 = rho0_of(X0, Y0)
    worstQ1 = []
    def f(a, m_, b):
        ka, Xa, Ya = s.raw(a)[:3]; kb, Xb, Yb = s.raw(b)[:3]
        r = kb / ka; dX, dY = Xb - Xa, Yb - Ya
        Q = dY / dX * (r + TAU) / (r * TAU + 1)
        zab = gap(s.Yp(a), s.Yp(b))[0]; zam = gap(s.Yp(a), s.Yp(m_))[0]; zmb = gap(s.Yp(m_), s.Yp(b))[0]
        worstQ1.append((abs(Q - 1), np.abs(zab - zam).max() + np.abs(zab - zmb).max(), str(a), str(b)))
    tree(Fr(-1), Fr(0), 8, f)
    worstQ1.sort()
    j = (m - 3) // 2
    log(f'   rho_{m} = {rho:.10f}: rho_0 = {r0:.10f} = tau^-{m - 3} ({TAU ** (3 - m):.10f}); nodes with Q = 1 (j = {j}): '
        f'{sum(1 for w in worstQ1 if w[0] < 1e-9)}, e.g. [{worstQ1[0][2]}, {worstQ1[0][3]}] |Q-1| = {worstQ1[0][0]:.1e}, '
        f'|z_ab - z_am| + |z_ab - z_mb| = {worstQ1[0][1]:.1e} (three Y contacts coincide)')
out.close()
