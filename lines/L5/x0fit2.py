"""Parity-aware fit XL = x0 * W1 + b_parity over all verified squares (corner_sq*.json)."""
import json, glob, numpy as np
d = {}
for f in glob.glob('lines/L5/corner_sq*.json'):
    for r in json.load(open(f)):
        if r['H'] == r['W']: d[r['W']] = r['XL']
W = np.array(sorted(d)); X = np.array([d[w] for w in W]); W1 = W + 1.
rs = lambda x0: (1 + 4 * x0 - 4 * x0 ** 2) / (1 + 4 * x0 ** 2)
print("n squares", len(W), "W range", W.min(), W.max())
for Wmin in [1000, 2000, 2400]:
    m = W >= Wmin
    A = np.stack([W1[m], (W[m] % 2 == 0) * 1., (W[m] % 2 == 1) * 1.], 1)
    sol, *_ = np.linalg.lstsq(A, X[m], rcond=None); r = X[m] - A @ sol
    sig = np.sqrt((r ** 2).sum() / (m.sum() - 3)); se = sig * np.sqrt(np.linalg.inv(A.T @ A)[0, 0])
    print(f"W>={Wmin} n={m.sum()} x0={sol[0]:.6f} +- {se:.6f}  offsets even/odd {sol[1]:+.2f}/{sol[2]:+.2f}  rms {sig:.2f}"
          f"  -> tau=1/(2x0)={1/(2*sol[0]):.5f}  rho*={rs(sol[0]):.5f} +- {1.12*se:.5f}")
print("model: x0 = 0.2915782, rho* = 1.3627941")
