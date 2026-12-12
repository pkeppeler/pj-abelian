"""Task 1b: are creases between neighbouring pieces straight? Two quadratic pieces with indefinite Hessian difference meet along
two straight lines iff the difference vanishes at its critical point (gap = 0). Otherwise the crease is a hyperbola whose vertex
is d = sqrt(2|gap|/|lambda|) from the critical point (lambda = eigenvalue of the difference Hessian with the sign of -gap).
We report d in lattice cells (d*L) for P_a-P_b, Y_a-Y_b (same side, Farey neighbours), P_a-Y_b, Y_a-P_b (cross) and P_c-Y_c."""
import json, sys, numpy as np
from fractions import Fraction as Fr
def pieces(W):
    R = json.load(open(f"data/seam_W{W}.json")); L = R["L"]; out = {}
    for r in R["rows"]:
        c = Fr(r["p"], r["q"]); q = c.denominator; cf = float(c)
        out[("P", c)] = (np.array([[1+1/q**2, cf], [cf, 1]]), np.array(r["P"]["g"]), r["P"]["r"])
        out[("Y", c)] = (np.array([[1, cf], [cf, 1+1/q**2]]), np.array(r["Y"]["g"]), r["Y"]["r"])
    return out, L
def contact(p1, p2):
    A = p1[0]-p2[0]; g = p1[1]-p2[1]; r = p1[2]-p2[2]
    z = np.linalg.solve(A, -g); gap = 0.5*z@A@z + g@z + r
    ev = np.linalg.eigvalsh(A); lam = ev[ev*(-gap) > 0]
    d = np.sqrt(2*abs(gap)/abs(lam[0])) if len(lam) else 0.0
    return z, gap, d
res = {}
for W in (2880, 4800, 7200):
    P, L = pieces(W); cs = sorted({c for _, c in P})
    for a in cs:
        for b in cs:
            if not (a < b and b.numerator*a.denominator - a.numerator*b.denominator == 1): continue
            for k1, k2 in (("P", "P"), ("Y", "Y"), ("P", "Y"), ("Y", "P")):
                z, gap, d = contact(P[(k1, a)], P[(k2, b)])
                res.setdefault((k1+k2, a, b), {})[W] = (d*L, z, gap*L*L)
    for c in cs:
        z, gap, d = contact(P[("P", c)], P[("Y", c)]); res.setdefault(("PY=", c, c), {})[W] = (d*L, z, gap*L*L)
print("hyperbola vertex offset d*L (lattice cells) at W = 2880 / 4800 / 7200; straight crease <=> d*L stays O(1) as W grows")
summ = {}
for key in sorted(res, key=lambda k: (k[0], k[1].denominator*k[2].denominator, k[1])):
    v = res[key]
    if len(v) < 3: continue
    ds = [v[W][0] for W in (2880, 4800, 7200)]
    summ.setdefault(key[0], []).append(ds)
    if key[1].denominator*key[2].denominator <= 4 or key[0] == "PY=" and key[1].denominator <= 2:
        print(f"  {key[0]:3s} [{str(key[1]):>5},{str(key[2]):>5}]  " + "  ".join(f"{x:8.1f}" for x in ds) + f"   contact pt (7200) ({v[7200][1][0]:.4f},{v[7200][1][1]:.4f})")
print("\nsummary per type: median and max of d*L at each W, and median ratio d(7200)/d(4800)")
for t, arr in summ.items():
    a = np.array(arr)
    print(f"  {t:3s} n={len(a):3d}  median {np.median(a[:,0]):7.1f} {np.median(a[:,1]):7.1f} {np.median(a[:,2]):7.1f}   max {a[:,0].max():8.1f} {a[:,1].max():8.1f} {a[:,2].max():8.1f}   "
          f"median d/L (7200) {np.median(a[:,2])/7201:.1e}")
