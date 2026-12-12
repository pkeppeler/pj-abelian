"""Fit XL = x0 * W1 + b on square identities (XL from corner json files). LSQ and minimax."""
import json, sys, numpy as np
rows = []
for f in sys.argv[1:]:
    rows += [r for r in json.load(open(f)) if r['H'] == r['W']]
d = {}
for r in rows: d[r['W']] = r['XL']
Ws = np.array(sorted(d)); X = np.array([d[w] for w in Ws])
def rhostar(x0): return (1 + 4 * x0 - 4 * x0 ** 2) / (1 + 4 * x0 ** 2)
for Wmin in [500, 1000, 2000]:
    m = Ws >= Wmin; W1 = Ws[m] + 1.0; x = X[m]
    A = np.stack([W1, np.ones_like(W1)], 1); sol, *_ = np.linalg.lstsq(A, x, rcond=None)
    r = x - A @ sol; sig = np.sqrt((r ** 2).sum() / max(1, len(x) - 2)); se = sig * np.sqrt(np.linalg.inv(A.T @ A)[0, 0])
    grid = np.linspace(0.2905, 0.2925, 20001)
    spread = np.array([np.ptp(x - a * W1) for a in grid]); i = spread.argmin()
    ok = grid[spread <= spread[i] + 0.25]
    print(f"W>={Wmin} n={m.sum()}  LSQ x0={sol[0]:.6f} +- {se:.6f} (rho*={rhostar(sol[0]):.5f})  "
          f"minimax x0={grid[i]:.6f} halfspread={spread[i]/2:.2f} cells, x0 range(spread+0.25)=[{ok.min():.5f},{ok.max():.5f}]"
          f" -> rho* [{rhostar(ok.max()):.5f},{rhostar(ok.min()):.5f}]")
print("W:", list(Ws)); print("XL - 0.29155 W1:", np.round(X - 0.29155 * (Ws + 1), 2))
