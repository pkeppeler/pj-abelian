import numpy as np, sys
from monotone import Scheme
from mono_nb import pack
from howard import policy
N, R = int(sys.argv[1]), int(sys.argv[2]); f = sys.argv[3]
opts = np.array([(1.0 if (j % 2) else 0.0, j, 2 * k) for j in range(-3, 6) for k in range(-7, 8)])
S = Scheme(N, 1.0, opts, floor=-1e9, R=R)
u = np.load(f)
P = pack(S); s, ins, tj, ti, fx, l2 = P
xb = np.arange(1, N) * S.h
typ, dsel, osel = policy(u, s, ins, tj, ti, fx, l2, np.ascontiguousarray(S.lam), S.floor, S.h**2, S.band, xb*(xb-1), True)
lab = {}
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
grid = []
for j in range(0, u.shape[0], max(1, N // 40)):
    row = ""
    for i in range(0, u.shape[1], max(1, N // 40)):
        if typ[j, i] == 0: row += "."; continue
        r, z1, z2 = S.opts[osel[j, i]]
        t = 2 + r
        key = (int((t + z1) / 2), int((t - z1) / 2), int(z2 / 2))
        if key not in lab: lab[key] = chars[len(lab)]
        row += lab[key]
    grid.append(row)
print("\n".join(grid[:32]))
print({v: k for k, v in lab.items()})
