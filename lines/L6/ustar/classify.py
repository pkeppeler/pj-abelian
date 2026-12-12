"""Assign each data point (W=4800, top-left quadrant) the closed-form piece closest to U_id/L^2.
Reports coverage: fraction of cap points whose best piece is within tol/L of the data."""
import numpy as np, json, sys
from pieces import piece_table, evaluate
kinds, T, A, h = piece_table(N=30, depth=8)
q = np.load("/tmp/claude-0/s/341368454067/scratchpad/u4800_q.npy"); L = 4801
st = 6
ys = np.arange(1, q.shape[0] + 1, st); xs = np.arange(1, q.shape[1] + 1, st)
Y, X = np.meshgrid(ys, xs, indexing="ij"); eta, xi = (Y / L).ravel(), (X / L).ravel(); ud = q[Y - 1, X - 1].ravel()
selp = ((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -12)
Tp = T[selp]; kp = kinds[selp]
band = xi * (xi - 1); G = band + 0.5 * np.maximum(h - eta, 0) ** 2
best = np.abs(G - ud); arg = np.full(len(ud), -1)
for i in range(0, len(Tp), 100):
    V = np.abs(evaluate(Tp[i:i + 100], xi, eta) - ud)
    j = V.argmin(0); v = V[j, np.arange(len(ud))]
    upd = v < best; best[upd] = v[upd]; arg[upd] = i + j[upd]
err = best * L          # in units of 1/L (i.e. 'rows')
cap = eta < h
print("cap pts", cap.sum())
for tol in (0.5, 1, 2, 5, 20):
    print("frac of cap within %g/L of some piece: %.4f" % (tol, (err[cap] < tol).mean()))
E = err.reshape(Y.shape)
print("map: ' ' <1/L, '.' <3/L, 'o' <20/L, '#' worse   (rows eta 0..h, cols xi 0..0.5)")
for r in range(0, int(h * L / st), max(1, int(h * L / st) // 40)):
    print("%5.3f " % (ys[r] / L) + "".join(" " if e < 1 else "." if e < 3 else "o" if e < 20 else "#" for e in E[r, ::7]))
np.save("/tmp/claude-0/s/341368454067/scratchpad/classify_arg.npy", arg.reshape(Y.shape))
np.save("/tmp/claude-0/s/341368454067/scratchpad/classify_err.npy", E)
