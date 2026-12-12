"""(a) Hessians on dGamma-bar; (c) gap = 0 at every tangent contact of the closed-form pieces:
P_c|Y_c, Farey neighbours P_a|P_b and Y_a|Y_b, P_n|left wall, Y_n|top wall, P_0|band (rank one).
gap(f,g) = critical value of f - g (indefinite Hessian difference)."""
import numpy as np, sys, json
from fractions import Fraction
sys.path.append("..")
from pieces import piece_table
from apollo import circles, m_func
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}

def quad(i):
    c, k, a, b, cc, gx, ge, r0 = T[i]
    return np.array([[a, cc], [cc, b]]), np.array([gx, ge]), r0

def gap(i, j):
    A1, g1, r1 = quad(i); A2, g2, r2 = quad(j)
    dA, dg, dr = A1 - A2, g1 - g2, r1 - r2
    z = np.linalg.solve(dA, -dg)
    return 0.5 * z @ dA @ z + dg @ z + dr, z

# (a) Hessians on the boundary of Gamma-bar
m = m_func(circles(1 / 400))
a, b, cc = T[:, 2], T[:, 3], T[:, 4]
sel = (kinds != "q") & (T[:, 1] <= 20)
exc = (a + b - 2 - m(a - b, 2 * cc))[sel]
print("(a) pieces with k <= 20:", sel.sum(), " max |t - 2 - m(z)| =", np.abs(exc).max())
# (c) contacts
pts = sorted(set((Fraction(c).limit_denominator(10**6), int(k)) for c, k in zip(T[:, 0], T[:, 1]) if c >= -12))
res = dict(PY=[], PP=[], YY=[])
for (c, k) in pts:
    i, j = idx[("P", round(float(c), 12))], idx[("Y", round(float(c), 12))]
    res["PY"].append(abs(gap(i, j)[0]))
# Farey neighbours present in the table: consecutive points at the same depth level -> use the criterion |p1 q2 - p2 q1| = 1
cs = [c for c, k in pts]
S = set(cs)
nb = 0
for ii, c1 in enumerate(cs):
    for c2 in cs[ii + 1: ii + 400]:
        if abs(c1.numerator * c2.denominator - c2.numerator * c1.denominator) == 1:
            nb += 1
            for kind, key in (("P", "PP"), ("Y", "YY")):
                g, z = gap(idx[(kind, round(float(c1), 12))], idx[(kind, round(float(c2), 12))])
                res[key].append(abs(g))
for key, v in res.items():
    v = np.array(v); print("(c) %s contacts: %d, max |gap| = %.2e, median %.2e" % (key, len(v), v.max(), np.median(v)))
# P_n | left wall: P_n restricted to xi = 0 has minimum 0;  Y_n | top wall: Y_n on eta = 0 has minimum 0
w = []
for n in range(0, 13):
    for kind, ax in (("P", 0), ("Y", 1)):
        A2, g, r0 = quad(idx[(kind, float(-n))])
        # restrict to the wall: the other coordinate is 0
        o = 1 - ax
        w.append(r0 - g[o] ** 2 / (2 * A2[o, o]))
print("(b) wall contacts n = 0..12: max |min over wall| =", np.abs(w).max())
# P_0 vs xi(xi-1) + (eta-h)^2/2
A0, g0, r0 = quad(idx[("P", 0.0)])
print("(b) P_0 - [xi(xi-1) + (eta-h)^2/2]: Hessian diff", (A0 - np.diag([2, 1])).ravel(), "grad", g0 - np.array([-1, -h]), "const", r0 - h * h / 2)
