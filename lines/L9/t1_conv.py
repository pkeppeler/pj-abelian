"""Numerical illustration of T1/T3 on the half-strip (NOTES sec. 2.6, 3.3):
v_n(xi, eta) = v_inf(n xi, n eta)/n^2 for n = W + 1 = 150, 300, 600, 1200 (nested lattices).
Reports sup |v_n - v_2n| on the coarse lattice, c/n, and the centre-column profile vs (h - eta)^2/2."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4_check import v_inf

SCR = os.environ.get("L9_SCRATCH", "/tmp")
ns = [int(a) for a in sys.argv[1:]] or [150, 300, 600, 1200]
vs = {}
for n in ns:
    p = os.path.join(SCR, f"vinf_{n - 1}.npy")
    if os.path.exists(p):
        v = np.load(p); c = int(np.nonzero(v.any(axis=1))[0][-1]) + 1
    else:
        v, c = v_inf(n - 1); np.save(p, v.astype(np.int32))
    vs[n] = (v, c)
    print(n, "c =", c, "c/n =", c / n, flush=True)
h = 0.6813970  # model cap (tau-root formula, brief); used only as a reference line
out = {"c_over_n": {n: vs[n][1] / n for n in ns}, "sup_diff": {}, "centre": {}}
for a, b in zip(ns, ns[1:]):
    if b != 2 * a:
        continue
    va, vb = vs[a][0], vs[b][0]
    R = min(va.shape[0], vb.shape[0] // 2)
    A = va[:R].astype(float) / a**2                     # points (x, y), x = 1..a-1, y = 1..R
    Bv = vb[1:2 * R:2, 1::2].astype(float) / b**2       # points (2x, 2y)
    d = np.abs(A - Bv[:, :A.shape[1]]).max()
    out["sup_diff"][f"{a}-{b}"] = float(d)
    print(f"sup|v_{a} - v_{b}| = {d:.3e}", flush=True)
for n in ns:
    v, c = vs[n]
    col = v[:, (n - 1) // 2].astype(float) / n**2
    eta = np.arange(1, v.shape[0] + 1) / n
    sel = (eta > 0.45) & (eta < h)
    out["centre"][n] = float(np.max(np.abs(col[sel] - (h - eta[sel]) ** 2 / 2)))
    print(n, "max |v(1/2, eta) - (h - eta)^2/2| on eta in (0.45, h):", out["centre"][n])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t1_conv.json"), "w"), indent=1)
