"""L7: test of the envelope identity w(b) - w(a) = -J int_a^b S on the W = 7200 Ford fits (legacy/agentA/ford_all_7200.json).
w(c) is read from the fitted pieces (grad P(S) - H(c) S); the integral is bracketed by Farey-partition Riemann sums
with tags at the left / right endpoints (trapezoid in the middle). Exactly: J(w_a - w_b) = sum_i D_i m_i (telescoping),
so the test is whether the sum lies inside the Riemann bracket, i.e. whether every m_i is localised near the seam."""
import json, os
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "..", "..", "legacy", "agentA", "ford_all_7200.json")))
pts = {Fr(x["p"], x["q"]): x for x in R}
def w_of(t):
    x = pts[t]; q = x["q"]; c = float(t); S = np.array(x["S"])
    A = np.array([[1 + 1 / q**2, c], [c, 1.]]); g = np.array(x["P"]["g"])
    return A @ S + g - np.array([[1, c], [c, 1.]]) @ S, S
def farey(a, b, N):
    out = sorted({Fr(p, q) for q in range(1, N + 1) for p in range(int(np.floor(a * q)) - 1, int(np.ceil(b * q)) + 2) if a <= Fr(p, q) <= b})
    return out
J = np.array([[0, 1], [1, 0]])
for (a, b) in ((Fr(-1), Fr(0)), (Fr(-2), Fr(-1)), (Fr(-1), Fr(-1, 2)), (Fr(-1, 2), Fr(0))):
    for N in range(12, 0, -1):
        F = farey(a, b, N)
        if all(t in pts for t in F): break
    wa, _ = w_of(a); wb, _ = w_of(b)
    lhs = J @ (wa - wb)                              # = int_a^b S if the envelope holds
    left = sum(float(F[i + 1] - F[i]) * w_of(F[i])[1] for i in range(len(F) - 1))
    right = sum(float(F[i + 1] - F[i]) * w_of(F[i + 1])[1] for i in range(len(F) - 1))
    trap = (left + right) / 2
    print(f"[{a},{b}] complete Farey order N={N} ({len(F)} points): J(w_a - w_b) = ({lhs[0]:.6f}, {lhs[1]:.6f})"
          f"  trapezoid ({trap[0]:.6f}, {trap[1]:.6f})  bracket xi [{min(left[0],right[0]):.6f},{max(left[0],right[0]):.6f}]"
          f" eta [{min(left[1],right[1]):.6f},{max(left[1],right[1]):.6f}]  diff-trap ({lhs[0]-trap[0]:+.1e}, {lhs[1]-trap[1]:+.1e})")

# Betweenness (H3b'): in X = xi + eta and Y = xi - eta, the interval means m_X, m_Y (from the fitted w) lie between
# the endpoint values. Per coordinate (xi, eta) this is false even in the model: S_eta is not monotone
# (model theta_eta on [-1, 0] = 1.53), so localisation must be stated in X and Y.
print("\nBetweenness in X and Y, all Farey-neighbour pairs among fits with >= 300 cells (W = 7200):")
big = {t: x for t, x in pts.items() if min(x["cells"]) >= 300}
ts = sorted(big); n = 0; bad = []; tau = 1.714805916733986
for i, a in enumerate(ts):
    for b in ts[i + 1:]:
        if b.numerator * a.denominator - a.numerator * b.denominator != 1: continue
        wa, Sa = w_of(a); wb, Sb = w_of(b); D = float(b - a); m = J @ (wa - wb) / D
        r = big[b]["q"] / big[a]["q"]
        for f, nm, mod in ((lambda v: v[0] + v[1], "X", tau / (tau + r)), (lambda v: v[0] - v[1], "Y", 1 / (1 + r * tau))):
            d = f(Sb) - f(Sa); th = (f(m) - f(Sa)) / d
            n += 1
            if not (0 <= th <= 1): bad.append((str(a), str(b), nm, th, mod, abs(d) * 7201))
print(f"  {n - len(bad)}/{n} inside [0,1]; outside (interval, coord, theta, model theta, |dZ| in cells):")
for x in bad: print(f"    [{x[0]},{x[1]}] {x[2]} theta {x[3]:+.3f} (model {x[4]:.3f})  |dZ| = {x[5]:.1f} cells")
