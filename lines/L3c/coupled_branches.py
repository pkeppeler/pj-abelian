"""Does the actual corner tree (all t = tau, separated, rho0 = 0.774 on [-1,0]) contain nodes where the coupled
node equation has a second admissible root? If yes, a non-separated solution exists (branch switch at that node)."""
import numpy as np
from scipy.optimize import brentq
from consts import TAU, LAM, MU, X0, Y0
from coupled_roots import G, parent, sx
sX = lambda r: TAU**2 * (r + TAU + 1) / ((r + TAU) * (TAU**2 + TAU + 1)); sY = lambda r: 1 - sX(1 / r)
rho0 = (1 - MU) * Y0 / ((1 - LAM) * X0)
nodes = [(1.0, rho0, 0)]; found = []; total = 0
while nodes:
    r, rho, d = nodes.pop(); total += 1
    g, sy = G(r, rho, sx, TAU, TAU); ok = (sy >= 0) & (sy <= 1)
    gg = np.where(ok, g, np.nan); ch = np.nonzero(np.sign(gg[1:]) * np.sign(gg[:-1]) < 0)[0]
    for i in ch:
        try: s = brentq(lambda z: G(r, rho, z, TAU, TAU)[0], sx[i], sx[i + 1], xtol=1e-15)
        except ValueError: continue
        if abs(s - sX(r)) < 1e-7: continue
        P = parent(r, rho, s, TAU, TAU)
        adm = P["t"] >= 1 and 0 <= P["VA"] <= P["VAmax"] and 0 <= P["VB"] <= P["VBmax"]
        found.append((d, r, rho, s, sX(r), P["t"], adm))
    if d < 12:
        a, b = sX(r), sY(r)
        nodes += [(1 + r, rho * b / a, d + 1), (r / (1 + r), rho * (1 - b) / (1 - a), d + 1)]
adm = [f for f in found if f[6]]
print(f"nodes checked {total}; nodes with a second root {len(found)}, admissible {len(adm)}")
for f in sorted(adm)[:12]: print("  depth %d r=%.4g rho=%.4g sigma_alt=%.4f sigma_sep=%.4f t_alt=%.4f" % f[:6])
# scan of the two-root region at t_L = t_R = tau
print("rho-interval with an admissible second root, children at tau:")
for r in (1/8, 1/3, 1, 3, 8):
    rs = []
    for rho in np.exp(np.linspace(-4, 4, 161)):
        g, sy = G(r, rho, sx, TAU, TAU); ok = (sy >= 0) & (sy <= 1)
        gg = np.where(ok, g, np.nan); ch = np.nonzero(np.sign(gg[1:]) * np.sign(gg[:-1]) < 0)[0]
        for i in ch:
            try: s = brentq(lambda z: G(r, rho, z, TAU, TAU)[0], sx[i], sx[i + 1], xtol=1e-15)
            except ValueError: continue
            if abs(s - sX(r)) > 1e-7:
                P = parent(r, rho, s, TAU, TAU)
                if P["t"] >= 1 and 0 <= P["VA"] <= P["VAmax"] and 0 <= P["VB"] <= P["VBmax"]: rs.append(rho)
    print(f"  r={r:.4g}: " + (f"rho in [{min(rs):.3f}, {max(rs):.3f}] ({len(rs)} of 161 grid pts)" if rs else "none"))

# effect on the root (and lambda) of switching every eligible admissible node (depth <= 12) to the alternative branch.
# ancestors stay on the separated branch: t_parent = F(t_L, t_R) (children's deviations cancel). rho feedback ignored.
from tree_solve import lam_from
Fm = lambda a, b: (5*a*b + 2*a + 2*b + 2) / (2*a*b + 2*a + 2*b + 1)
alt = {}
def walk(path, r, rho, d):
    g, sy = G(r, rho, sx, TAU, TAU); ok = (sy >= 0) & (sy <= 1)
    gg = np.where(ok, g, np.nan); ch = np.nonzero(np.sign(gg[1:]) * np.sign(gg[:-1]) < 0)[0]
    for i in ch:
        try: s = brentq(lambda z: G(r, rho, z, TAU, TAU)[0], sx[i], sx[i + 1], xtol=1e-15)
        except ValueError: continue
        if abs(s - sX(r)) > 1e-7:
            P = parent(r, rho, s, TAU, TAU)
            if P["t"] >= 1 and 0 <= P["VA"] <= P["VAmax"] and 0 <= P["VB"] <= P["VBmax"]: alt[path] = P["t"]
    if d < 12:
        a, b = sX(r), sY(r)
        walk(path + "L", 1 + r, rho * b / a, d + 1); walk(path + "R", r / (1 + r), rho * (1 - b) / (1 - a), d + 1)
walk("", 1.0, rho0, 0)
def troot(path=""):
    if path in alt: return alt[path]        # switched node (its children stay at tau)
    if len(path) >= 12: return TAU
    return Fm(troot(path + "L"), troot(path + "R"))
tr = troot(); print(f"switched {len(alt)} nodes: root t - tau = {tr - TAU:+.3e}")
th = tr / (1 + tr); A2 = (tr**2 - 1) / (2 * (1 + tr)**2) + th**2
print(f"lambda with all switches = {lam_from(th, A2):.12f} vs {LAM:.12f} (diff {lam_from(th, A2) - LAM:+.2e})")
