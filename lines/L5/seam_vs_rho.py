"""Seam data at c = 0, -1, -2, -3 from the P_n / Y_n fits, vs rho, for one W; linear fit residuals in cells."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import quadrant
W = int(sys.argv[1]); Hs = [int(h) for h in sys.argv[2].split(",")]; d = sys.argv[3]
rows = []
for H in Hs:
    o = quadrant.quadrant(W, H, f"{d}/w{W}_h{H}.raw")
    s = W + 1
    r = dict(H=H, rho=(H + 1) / (W + 1))
    for n in [1, 2, 3]:
        P = o.get(str((2, 1, -n))); Y = o.get(str((1, 2, -n)))
        if P is None or Y is None: continue
        IX = -P['coef'][1]; IE = -Y['coef'][0]
        r[n] = [-P['coef'][0] - IE, -Y['coef'][1] - IX, IX, IE]   # S_xi, S_eta, intS_xi, intS_eta
    rows.append(r)
json.dump(rows, open(f"lines/L5/seam_vs_rho_{W}.json", "w"), indent=1)
rho = np.array([r['rho'] for r in rows])
for n in [1, 2, 3]:
    M = np.array([r[n] for r in rows])
    A = np.stack([rho, np.ones_like(rho)], 1)
    for j, name in enumerate(["S_xi", "S_eta", "intS_xi", "intS_eta"]):
        sol, *_ = np.linalg.lstsq(A, M[:, j], rcond=None)
        res = (M[:, j] - A @ sol) * (W + 1)
        print(f"c=-{n} {name:9s} slope {sol[0]:+.5f} at rho=1 {sol.sum():.5f}  resid(cells) {np.round(res, 2)}")
