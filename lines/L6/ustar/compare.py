import numpy as np, sys
from pieces import piece_table, evaluate, min_pieces
kinds, T, A, h = piece_table()
q = np.load("/tmp/claude-0/s/341368454067/scratchpad/u4800_q.npy")
L = 4801
st = 8
ys = np.arange(1, q.shape[0] + 1, st); xs = np.arange(1, q.shape[1] + 1, st)
Y, X = np.meshgrid(ys, xs, indexing="ij")
eta, xi = (Y / L).ravel(), (X / L).ravel()
ud = q[Y - 1, X - 1].ravel()
sel = (kinds == "P") | (kinds == "Y")
Vmin, arg = min_pieces(T[sel], xi, eta)
band = xi * (xi - 1)
G = band + 0.5 * np.maximum(h - eta, 0) ** 2
umin = np.minimum(Vmin, G)
err = (umin - ud) * L * L          # in lattice units
print("pieces", sel.sum(), "grid pts", len(ud))
print("err (min-model - data) lattice units: quantiles", np.quantile(err, [0, 0.01, 0.1, 0.5, 0.9, 0.99, 1]).round(2))
# where is it bad
E = err.reshape(Y.shape)
for r in range(0, E.shape[0], E.shape[0] // 24):
    print("%5.3f " % (ys[r] / L) + "".join("%s" % (" " if abs(e) < 2 else ("+" if e > 0 else "-") if abs(e) < 50 else ("P" if e > 0 else "M")) for e in E[r, ::5]))
