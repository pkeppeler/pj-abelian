"""Referee 4: the median lemma (Med) as used in K3, in BOTH orientations (S, S') and (S', S), numerically.

For random pairwise externally tangent C, C1, C2 (radii log-uniform 1e-4..1e4) with Soddy circles S (inner) and S'
(the other root of Descartes; a proper externally tangent circle, a line, or an enclosing circle), with
z_K := (o_K - o_C)^(1/2) [for a line K: the direction of the foot of the perpendicular from o_C]:
triangle formed by the lines through 0 along z_C1, z_C2 and a line along z_S not through 0: the line through 0
along z_S' must be the median from 0. Both assignments are tested. Mutation --mutate: use z_C1 in place of z_S'.
"""
import sys, numpy as np
rng = np.random.default_rng(7)
MUT = "--mutate" in sys.argv
def csq(w): z = np.sqrt(complex(*w)); return np.array([z.real, z.imag])
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def inter(p, d, q, e): t = np.linalg.solve(np.array([d, -e]).T, q - p); return p + t[0] * d
def soddy(C):
    k = np.array([1 / r for _, r in C]); z = [complex(*c) for c, _ in C]
    out = []
    for sk in (1, -1):
        k0 = k.sum() + sk * 2 * np.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])
        t = k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]
        best = None
        for sg in (1, -1):
            if abs(k0) < 1e-12 * k.max(): continue
            z0 = (k[0] * z[0] + k[1] * z[1] + k[2] * z[2] + sg * 2 * np.sqrt(t)) / k0
            res = max(abs(abs(z0 - zz) - abs(1 / k0 + 1 / kk)) * kk for zz, kk in zip(z, k))
            if best is None or res < best[0]: best = (res, np.array([z0.real, z0.imag]), 1 / k0)
        if best is not None: out.append(best)
    return out
worst = 0.0; n = 0; skipped = 0
for it in range(20000):
    r = 10 ** rng.uniform(-4, 4, 3)
    c0 = np.zeros(2); c1 = np.array([r[0] + r[1], 0.0])
    d13, d23, d12 = r[0] + r[2], r[1] + r[2], r[0] + r[1]
    xx = (d13 ** 2 - d23 ** 2 + d12 ** 2) / (2 * d12); c2 = np.array([xx, np.sqrt(max(d13 ** 2 - xx * xx, 0))])
    C = [(c0, r[0]), (c1, r[1]), (c2, r[2])]
    so = soddy(C)
    if len(so) < 2 or max(s[0] for s in so) > 1e-6: skipped += 1; continue
    zS = [csq(s[1] - c0) * np.sign(s[2]) ** 0 for s in so]
    # for an enclosing circle (negative radius) the tangency point is on the far side: direction o_C - o_S
    zS = [csq(s[1] - c0) if s[2] > 0 else csq(c0 - s[1]) for s in so]
    z1, z2 = csq(c1 - c0), csq(c2 - c0)
    for (a, b) in ((0, 1), (1, 0)):
        Q = 0.37 * z1 + 0.81 * z2 + np.array([0.3, -0.2])     # a point off the origin
        A = inter(np.zeros(2), z1, Q, zS[a]); Bv = inter(np.zeros(2), z2, Q, zS[a])
        med = (A + Bv) / 2
        tgt = z1 if MUT else zS[b]
        e = abs(cross(med / np.linalg.norm(med), tgt / np.linalg.norm(tgt)))
        worst = max(worst, e); n += 1
print(f"med_check: {n} tests (both S/S' orientations), skipped {skipped}; max |sin(angle(median, z_S'))| = {worst:.2e}; mutate={MUT}")
ok = worst < 1e-6
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
