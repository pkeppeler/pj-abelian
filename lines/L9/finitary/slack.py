"""Checks for lower_bound_finitary.md.
(1) Identity m(z) = sup_C (r - |z - c|)_+ = inf_C (r + |z - c|) on the band packing (pure geometry): with circles of
    bend <= K both sides are truncations (sup from below, inf from above); the gap must shrink as K grows.
(2) Slack of the a2-information from a finite certified set Cert (line-tangent bend <= 64^2, i.e. Ford q <= 64; other
    circles bend <= 150; L13): Gamma is inside Gamma^Cert = {t - 2 <= min(1, inf_{C in Cert} (r + |z - c|))}. At an
    uncertified circle C, slack(C) = min(1, inf_Cert(r' + |c - c'|)) - r_C is the height (in t = trace) by which
    Gamma^Cert exceeds cl(P-down) = {t - 2 <= m(z)} at z = centre(C), i.e. how far int Gamma could reach above m(C)
    without contradicting any certified fact.
(3) Global gap sup_z (M_Cert(z) - m(z)) on a grid."""
import math, random, sys
import numpy as np
from packing import generate, is_line_tangent, periodic

K = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
cs = generate(K)
P = periodic(cs)
arr = np.array([(1.0 / k, x, y) for (k, x, y) in P])
print(f"circles with bend <= {K} in one period: {len(cs)}")

def m_sup(z, A):
    d = np.hypot(A[:, 1] - z[0], A[:, 2] - z[1])
    return max(0.0, float(np.max(A[:, 0] - d)))

def m_inf(z, A):
    d = np.hypot(A[:, 1] - z[0], A[:, 2] - z[1])
    return float(np.min(A[:, 0] + d))

# (1) identity
random.seed(1)
pts = [(random.uniform(0.0, 2.0), random.uniform(0.0, 2.0)) for _ in range(400)]
for KK in (50, 300, K):
    A = arr[np.array([1.0 / r <= KK + 1e-9 for r in arr[:, 0]])]
    gaps = [m_inf(z, A) - m_sup(z, A) for z in pts]
    print(f"(1) bend <= {KK:5d}: inf(r+|z-c|) - sup(r-|z-c|)_+ over 400 random z: max {max(gaps):.4f}, median {np.median(gaps):.4f}, min {min(gaps):.2e}")

# (2) slack at uncertified circles
def certified(k, x, y):
    if is_line_tangent((k, x, y)):
        return k <= 64 * 64
    return k <= 150
cert = np.array([(1.0 / k, x, y) for (k, x, y) in P if certified(k, x, y)])
print(f"(2) certified circles (one period): {sum(1 for c in cs if certified(*c))}; cert set with translates: {len(cert)}")
rows = {}
for (k, x, y) in cs:
    if certified(k, x, y):
        continue
    kind = "line-tangent" if is_line_tangent((k, x, y)) else "gasket"
    s = min(1.0, m_inf((x, y), cert)) - 1.0 / k
    rows.setdefault((kind, k), []).append(s)
for kind in ("gasket", "line-tangent"):
    ks = sorted(k for (kd, k) in rows if kd == kind)
    if not ks:
        print(f"    {kind}: none uncertified up to bend {K}")
        continue
    allv = [v for k in ks for v in rows[(kind, k)]]
    print(f"    {kind}: {len(allv)} uncertified circles, bends {ks[0]}..{ks[-1]}; slack min {min(allv):.4f}, median {np.median(allv):.4f}, max {max(allv):.4f}")
    for lo, hi in ((151, 300), (301, 1000), (1001, K)):
        sel = [v for k in ks if lo <= k <= hi for v in rows[(kind, k)]]
        if sel:
            print(f"        bends {lo}-{hi}: n = {len(sel)}, slack min {min(sel):.4f}, max {max(sel):.4f}")

# (3) global gap on a grid (points with m(z) = 0 on the lines and in gaps included)
g = []
for xi in np.linspace(0.0, 2.0, 81):
    for yi in np.linspace(0.0, 2.0, 81):
        z = (xi, yi)
        g.append(min(1.0, m_inf(z, cert)) - m_sup(z, arr))
print(f"(3) sup over 81x81 grid of min(1, M_cert(z)) - m(z): {max(g):.4f}; median {np.median(g):.4f}")
