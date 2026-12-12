"""All P0 (2,1,0) / Y0 (1,2,0) sub-pieces (6 largest components each), exact fits, all pair contacts with gap."""
import sys, numpy as np
from scipy.ndimage import label
from pieces import Field, fit_cells
for W in [int(w) for w in sys.argv[1].split(",")]:
    U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy"); L = W+1; F = Field(U, L)
    comps = {}
    for nm, Hs in (("P", (2, 1, 0)), ("Y", (1, 2, 0))):
        lab, n = label(F.candidates(Hs, 1)); sz = np.bincount(lab.ravel()); sz[0] = 0
        comps[nm] = []
        for i in np.argsort(-sz)[:12]:
            if sz[i] < 50: continue
            ys, xs = np.nonzero(lab == i); gx, gy, per, pr, res = fit_cells(U, ys, xs, Hs, 1, 0)
            if np.abs(res).max() > 1e-3: continue
            comps[nm].append(dict(n=int(sz[i]), A=np.array([[Hs[0], 0], [0, Hs[1]]], float), g=np.array([gx, gy]), r=per[0], bbox=(ys.min(), ys.max(), xs.min(), xs.max())))
    print(f"W={W}: P0 components {[c['n'] for c in comps['P']]}, Y0 {[c['n'] for c in comps['Y']]}")
    for i, p in enumerate(comps["P"]):
        for j, y in enumerate(comps["Y"]):
            A = p["A"]-y["A"]; g = p["g"]-y["g"]; z = np.linalg.solve(A, -g); gap = 0.5*z@A@z + g@z + p["r"]-y["r"]
            if abs(gap) < 0.5 or (i == 0 and j == 0):
                print(f"   P#{i}({p['n']}) Y#{j}({y['n']}): contact (X,Y)=({z[0]:.3f},{z[1]:.3f}) gap {gap:+.3e}  beta={z[1]/L:.6f}  [P rows {p['bbox'][0]}-{p['bbox'][1]}, Y rows {y['bbox'][0]}-{y['bbox'][1]}]")
