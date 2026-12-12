"""Interior LPS gap of the mutually tangent triple (P_a, P_m, P_b) (m = mediant): the gasket circle D tangent to
the three circles on the side away from the seam line.  Its piece: Hessian from the circle (centre z, radius r:
a-b = z1, 2c = z2, a+b = 2 + r), linear part + constant from gap = 0 with all three pieces (3 equations).
Check: are D's three contact points on the edges of the gap triangle (z_am, z_mb, z_ab)?  (LPS Apollonian triangulation.)"""
import numpy as np
from fractions import Fraction
from scipy.optimize import fsolve
from pieces import piece_table
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
def Q(kind, c):
    t = T[idx[(kind, round(float(c), 12))]]
    return dict(H=np.array([[t[2], t[4]], [t[4], t[3]]]), g=np.array(t[5:7]), r=t[7])
def gapz(f1, f2):
    dA = f1["H"] - f2["H"]; dg = f1["g"] - f2["g"]; z = np.linalg.solve(dA, -dg)
    return 0.5 * z @ dA @ z + dg @ z + f1["r"] - f2["r"], z
def circle(f):
    a, b, c = f["H"][0, 0], f["H"][1, 1], f["H"][0, 1]
    return complex(a - b, 2 * c), a + b - 2
def descartes(c1, c2, c3):
    (z1, r1), (z2, r2), (z3, r3) = c1, c2, c3
    k1, k2, k3 = 1 / r1, 1 / r2, 1 / r3
    out = []
    for s in (1, -1):
        k4 = k1 + k2 + k3 + s * 2 * np.sqrt(k1 * k2 + k2 * k3 + k3 * k1)
        for s2 in (1, -1):
            w = k1 * z1 + k2 * z2 + k3 * z3 + s2 * 2 * np.sqrt(k1 * k2 * z1 * z2 + k2 * k3 * z2 * z3 + k3 * k1 * z3 * z1)
            z4 = w / k4; r4 = 1 / k4
            if all(abs(abs(z4 - zi) - (r4 + ri)) < 1e-9 for zi, ri in ((z1, r1), (z2, r2), (z3, r3))):
                out.append((z4, r4))
    return out
def onseg(p, a, b):
    d = b - a; t = (p - a) @ d / (d @ d); perp = abs(d[0] * (p - a)[1] - d[1] * (p - a)[0]) / (d @ d)
    return t, perp
for kind in ("P",):
    for (a, b) in ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0)), (Fraction(-2, 3), Fraction(-1, 2)), (Fraction(-2), Fraction(-1))):
        m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
        fa, fm, fb = Q(kind, a), Q(kind, m), Q(kind, b)
        cands = descartes(circle(fa), circle(fm), circle(fb))
        # exclude the Ford circles (tangent to the seam line x=0: |Re z| == r)
        cands = [(z, r) for z, r in cands if abs(abs(z.real) - r) > 1e-9 and r > 0]
        zab = gapz(fa, fb)[1]; zam = gapz(fa, fm)[1]; zmb = gapz(fm, fb)[1]
        for (z4, r4) in cands:
            t2 = 2 + r4; aa = (t2 + z4.real) / 2; bb = (t2 - z4.real) / 2; cc = z4.imag / 2
            H4 = np.array([[aa, cc], [cc, bb]])
            def eqs(v):
                f = dict(H=H4, g=np.array(v[:2]), r=v[2])
                return [gapz(f, fa)[0], gapz(f, fm)[0], gapz(f, fb)[0]]
            best = None
            g0 = (fa["g"] + fm["g"] + fb["g"]) / 3; r0 = (fa["r"] + fm["r"] + fb["r"]) / 3
            for tr in range(40):
                v0 = np.r_[g0 + np.random.default_rng(tr).normal(0, 0.05, 2), r0 + np.random.default_rng(100 + tr).normal(0, 0.01)]
                v, info, ier, msg = fsolve(eqs, v0, full_output=True, xtol=1e-14)
                if ier == 1 and max(abs(np.array(eqs(v)))) < 1e-12:
                    f = dict(H=H4, g=v[:2], r=v[2])
                    zs = [gapz(f, x)[1] for x in (fa, fm, fb)]
                    ins = all(np.cross(np.r_[zmb - zam, 0], np.r_[p - zam, 0])[2] * np.cross(np.r_[zmb - zam, 0], np.r_[zab - zam, 0])[2] >= -1e-15 for p in zs)
                    t_am = onseg(zs[0], zam, zab); t_mb = onseg(zs[2], zmb, zab); t_m = onseg(zs[1], zam, zmb)
                    best = (zs, t_am, t_m, t_mb); break
            print("triple (%s, %s, %s): gasket circle r=%.4f (curvature %.2f)" % (a, m, b, r4, 1 / r4))
            if best is None: print("   no solution for the linear part"); continue
            zs, t_am, t_m, t_mb = best
            print("   contact with a on edge [z_am, z_ab]: t=%.4f perp=%.1e | with m on [z_am, z_mb]: t=%.4f perp=%.1e | with b on [z_mb, z_ab]: t=%.4f perp=%.1e" % (t_am[0], t_am[1], t_m[0], t_m[1], t_mb[0], t_mb[1]))
