"""Referee 3a: numerical tests of the geometric facts behind Lemma G / Lemma T (L10 NOTES 7.4, 9.2, 11.3, 11.4).
Float64, using lines/L10/l10core.py (SeamPath, gap) and the closed-form hexagons of L10 Thm 5 (formula copied from
lines/L11/yside_hex_proof.py hex_num; every hexagon's z_am, z_mb is cross-checked against l10core.gap).
Tests:
 A  angular position of the seam chains Gamma^S_{Y_a}, Gamma^S_{P_a} near S(a): do the chain hexagons approach S(a)
    inside a cone that shrinks to the claimed tangent (horizontal for Y, vertical for P)?  [Lemma G 'inside' step]
 B  at an integer S(n): angular separation of Y_n's chain toward n-1 (cut (c)) from its chain toward n+1 (cut (a)).
 C  corner localisation: distances of level-n hexagons (seam Y, seam P) from the corner, divided by lam^k.
 D  (G3) ratio max |p - S(a)| / (dX + dY) over all subtree hexagon vertices, both sides (claimed <= 6.51).
 E  9.1 / 11.4 local picture at z_am for every node: sides of l_a, l_m occupied by fill(a,m,b)'s hexagon and by the chain
    hexagon fill(a, a(+)m, m); classify child-cusp / parent-cusp and compare with sign(Lam_Y) of the two gaps.
Log: chain_geometry.log"""
import sys, os
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lines", "L10"))
from l10core import SeamPath, gap, TAU, LAM, MU
out = open(os.path.join(HERE, "chain_geometry.log"), "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n"); out.flush()
s = SeamPath()
tf = TAU
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
Hs = lambda rr: [(0, 0), (-1, -rr), (-2, -(2 * rr + 1)), (rr - 1, -2 * (rr + 1)), (2 * rr, -(rr + 2)), (rr, -1)]
def D2(rr): return (6 * tf**2 + 10 * tf + 4) * rr**2 + (17 * tf**2 + 17 * tf + 10) * rr + (6 * tf**2 + 10 * tf + 4)
def node(a, b):
    ka, kb = s.at(a)[0], s.at(b)[0]; Sa, Sb = s.S(a), s.S(b); d = Sb - Sa
    return kb / ka, d.sum(), d[0] - d[1], Sa, Sb     # r, dX, dY
CHK = [0.0]
def hexagon(a, b, side):
    """[z_ab, c_a, z_am, c_m, z_mb, c_b] of node [a, b], side 'Y' or 'P' (L10 Thm 5)."""
    rr, dX, dY, Sa, Sb = node(a, b); m = med(a, b)
    F = s.Yp if side == "Y" else s.P
    z = gap(F(a), F(b))[0]
    if side == "Y":
        sc = tf * (tf + 1) / D2(rr) * (dX * (rr * tf + 1) - dY * (rr + tf))
        H = [z + sc * np.array([h[1], h[0]]) for h in Hs(rr)]
    else:
        sc = tf * (tf + 1) / D2(rr) * (dX * (rr * tf + 1) + dY * (rr + tf))
        H = [z + sc * np.array(h) for h in Hs(rr)]
    e = max(np.abs(H[2] - gap(F(a), F(m))[0]).max(), np.abs(H[4] - gap(F(m), F(b))[0]).max()) / (dX + dY)
    CHK[0] = max(CHK[0], e)
    return np.array(H), dX + dY

# ---------------------------------------------------------------- A, B
def chain(x, y, J):
    """nodes of the chain of x toward y: triples (x, d_{j+1}, d_j), d_1 = y."""
    d = y; res = []
    for _ in range(J):
        res.append((min(x, d), max(x, d))); d = med(x, d)
    return res
def ang_profile(x, y, side, J=30):
    Sx = s.S(x); rows = []
    for (a, b) in chain(x, y, J):
        H, _ = hexagon(a, b, side)
        v = H - Sx; ang = np.degrees(np.arctan2(v[:, 1], v[:, 0])); dist = np.linalg.norm(v, axis=1)
        rows.append((dist.min(), dist.max(), ang.min(), ang.max()))
    return rows
log("A. Seam chains near S(x): hexagon vertices of chain triple j, as seen from S(x): (min dist, max dist, angle range in deg).")
log("   Angles atan2(d eta, d xi), eta pointing down (toward the band). Horizontal = 0 / +-180, vertical = +-90.")
for side in ("Y", "P"):
    for (x, y) in ((Fr(-1, 2), Fr(0)), (Fr(-1, 2), Fr(-1)), (Fr(-1), Fr(0)), (Fr(-1), Fr(-2)), (Fr(-2, 3), Fr(-1, 2))):
        rows = ang_profile(x, y, side)
        log(f" {side} chain of {x} toward {y}:")
        for j in (0, 1, 3, 7, 15, 29):
            dm, dM, a0, a1 = rows[j]
            log(f"    j={j+1:2d}: dist [{dm:.2e}, {dM:.2e}] ratio {dM/max(dm,1e-300):8.2f}; angle [{a0:8.3f}, {a1:8.3f}]")
log(" (check: max relative error of closed-form z_am, z_mb vs l10core.gap so far: %.1e)" % CHK[0])

log("")
log("B. At integer S(n): angular ranges of Y_n's chain toward n-1 (cut (c)) and toward n+1 (cut (a)), all j <= 30.")
for n in (-1, -2, -3):
    x = Fr(n)
    L = ang_profile(x, Fr(n - 1), "Y"); R = ang_profile(x, Fr(n + 1), "Y")
    # use angles in (-180,180]; chain toward n-1 is near 180 deg: map to [0,360)
    Lang = [(a0 % 360, a1 % 360) for (_, _, a0, a1) in L]
    log(f" n={n}: toward n+1: angle in [{min(r[2] for r in R):.2f}, {max(r[3] for r in R):.2f}];"
        f" toward n-1 (raw atan2, may wrap): mins {min(r[2] for r in L):.2f}, maxs {max(r[3] for r in L):.2f};"
        f" deep tail j>=15 toward n-1: [{min(r[2] for r in L[14:]):.3f}, {max(r[3] for r in L[14:]):.3f}],"
        f" toward n+1: [{min(r[2] for r in R[14:]):.3f}, {max(r[3] for r in R[14:]):.3f}]")

# ---------------------------------------------------------------- C, D, E on the tree
def tree(a, b, d, acc):
    if d == 0: return acc
    m = med(a, b); acc.append((a, b)); tree(a, m, d - 1, acc); tree(m, b, d - 1, acc); return acc
log("")
log("C. Corner localisation: level n = unit interval [n, n+1]; all hexagons of depth <= 8, both seam sides.")
for n in range(-1, -11, -1):
    k = -n - 1
    dmin, dmax = 1e9, 0
    for side in ("Y", "P"):
        for (a, b) in tree(Fr(n), Fr(n + 1), 8, []):
            H, _ = hexagon(a, b, side); dd = np.linalg.norm(H, axis=1); dmin = min(dmin, dd.min()); dmax = max(dmax, dd.max())
    log(f" n={n:3d}: dist from corner in [{dmin:.3e}, {dmax:.3e}];  /lam^k: [{dmin/LAM**k:.4f}, {dmax/LAM**k:.4f}]")

log("")
log("D. (G3): max over nodes [a,b] (depth <= 7 in [-1,0] and [-2,-1]) and all subtree hexagon vertices of |p - S(a)|/(dX+dY).")
for side in ("Y", "P"):
    worst = 0; arg = None
    for n in (-1, -2):
        nodes = tree(Fr(n), Fr(n + 1), 7, [])
        H = {nd: hexagon(*nd, side)[0] for nd in nodes}
        for (a, b) in nodes:
            rr, dX, dY, Sa, Sb = node(a, b)
            for (c, e) in nodes:
                if a <= c and e <= b:
                    v = np.linalg.norm(H[(c, e)] - Sa, axis=1).max() / (dX + dY)
                    if v > worst: worst, arg = v, (a, b, c, e)
    log(f" {side}: max ratio {worst:.4f} at node {arg[:2]}, sub-node {arg[2:]}  (claimed bound 6.51)")

log("")
log("E. Local picture at z_am (9.1, 11.4): for every node of depth <= 7 in [-1,0] and [-2,-1], Y and P sides.")
log("   'same side of l_a' = fill(a,m,b)'s hexagon and the chain hexagon fill(a,a(+)m,m) on the same closed side of the")
log("   tangent line l_a = line(z_am, c_a); child-cusp expected iff sign Lam_Y equal in the two gaps.")
def side_of(p, q, X):
    return np.sign(np.round(((q - p)[0] * (X - p)[:, 1] - (q - p)[1] * (X - p)[:, 0]) / np.linalg.norm(q - p), 12))
for sidef in ("Y", "P"):
    agree = tot = 0; pc = 0; bad = []
    for n in (-1, -2):
        for (a, b) in tree(Fr(n), Fr(n + 1), 7, []):
            m = med(a, b)
            H, _ = hexagon(a, b, sidef)               # fill(a,m,b): z_am = H[2], c_a = H[1]
            Hc, _ = hexagon(a, m, sidef)              # chain fill (a, a(+)m, m), node [a, m]: its z_ab = z_am
            z, ca = H[2], H[1]
            s1 = side_of(z, ca, np.delete(H, 2, 0)); s2 = side_of(z, ca, np.delete(Hc, 0, 0))
            o1 = set(s1[s1 != 0]); o2 = set(s2[s2 != 0])
            same = (o1 == o2)
            rr, dX, dY, _, _ = node(a, b); rr2, dX2, dY2, _, _ = node(a, m)
            l1 = np.sign(dX * (rr * tf + 1) - dY * (rr + tf)) if sidef == "Y" else 1
            l2 = np.sign(dX2 * (rr2 * tf + 1) - dY2 * (rr2 + tf)) if sidef == "Y" else 1
            expect_child = (l1 == l2)
            tot += 1; pc += (not same)
            if len(o1) == 1 and len(o2) == 1 and same == expect_child: agree += 1
            else: bad.append((a, b, o1, o2, l1, l2))
    log(f" {sidef}: {tot} nodes; parent-cusp (hexagons on opposite sides of l_a) at {pc}; "
        f"each hexagon strictly on one side and pattern = sign rule at {agree}/{tot}; exceptions {bad[:3]}")
log(" (final check: max relative error of closed-form z_am, z_mb vs l10core.gap: %.1e)" % CHK[0])
out.close()
