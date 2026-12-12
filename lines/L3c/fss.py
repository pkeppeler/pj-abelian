"""Finite-size analysis: per-level lambda with errors; 1/L extrapolations; cap slope test."""
import json, numpy as np
from consts import TAU, LAM, MU, BETA, H0
d = {int(k): v for k, v in json.load(open("measure.json")).items()}
def obs(R):
    G = np.array([r["IX"] + r["X"] for r in R]); IX = np.array([r["IX"] for r in R]); X = np.array([r["X"] for r in R])
    Y = np.array([r["Y"] for r in R])
    return dict(lamG=G[1:] / G[:-1], lamI=IX[1:] / IX[:-1], lamX=X[1:] / X[:-1], tau=IX / X, yx=(Y / X)[1:] / (Y / X)[:-1], X=X)
O = {W: obs(R) for W, R in d.items()}

print("Per-level lambda_n (ratio level n -> n+1), estimator G = I_X + X (= -(p_P + q_Y)/L), W = 7200 and 4800")
print(" n   W=7200      W=4800      |diff|    extrap(1/L)   L_eff*X_n  dev7200 from lambda*")
for n in range(7):
    a, b = O[7200]["lamG"][n], O[4800]["lamG"][n]
    ex = (7201 * a - 4801 * b) / 2400
    print(f" {n}  {a:.6f}   {b:.6f}   {abs(a-b):.1e}   {ex:.6f}     {7201*O[7200]['X'][n]:7.0f}   {a-LAM:+.1e}")
print("\nsame with estimator I_X ratio and X ratio (contact point):")
for n in range(6):
    print(f" {n}  I_X: {O[7200]['lamI'][n]:.6f} / {O[4800]['lamI'][n]:.6f}    X: {O[7200]['lamX'][n]:.6f} / {O[4800]['lamX'][n]:.6f}")

# pooled 1/L fits over W >= 600, level 0 -> 1
Ws = np.array(sorted(w for w in O if w >= 600)); L = Ws + 1.0
for key, pred, n in (("lamG", LAM, 0), ("lamI", LAM, 0), ("lamX", LAM, 0), ("lamG", LAM, 1), ("tau", TAU, 0), ("yx", MU / LAM, 0)):
    y = np.array([O[w][key][n] for w in Ws])
    A = np.c_[np.ones_like(L), 1 / L]
    c, res, *_ = np.linalg.lstsq(A, y, rcond=None)
    s2 = np.sum((y - A @ c)**2) / (len(y) - 2); cov = s2 * np.linalg.inv(A.T @ A)
    print(f"fit {key}[{n}] = a + b/L (W>=600, {len(y)} pts): a = {c[0]:.6f} +/- {np.sqrt(cov[0,0]):.6f}  (prediction {pred:.6f}, pull {(c[0]-pred)/np.sqrt(cov[0,0]):+.2f}),  b = {c[1]:+.2f}")
y = np.array([d[w][0]["Seta"] for w in Ws]); A = np.c_[np.ones_like(L), 1 / L]; c, *_ = np.linalg.lstsq(A, y, rcond=None)
s2 = np.sum((y - A @ c)**2) / (len(y) - 2); cov = s2 * np.linalg.inv(A.T @ A)
print(f"fit beta = a + b/L: a = {c[0]:.6f} +/- {np.sqrt(cov[0,0]):.6f} (prediction {BETA:.6f}, pull {(c[0]-BETA)/np.sqrt(cov[0,0]):+.2f}), b = {c[1]:+.2f}")

# caps from the brief (verified in INDEX.md)
caps = {840: 573, 1000: 682, 1200: 819, 1440: 982, 1680: 1146, 2000: 1364, 2400: 1636, 2880: 1963, 4800: 3272, 7200: 4907}
Wc = np.array(sorted(caps)); cc = np.array([caps[w] for w in Wc], float)
A = np.c_[Wc, np.ones_like(Wc)]; c, *_ = np.linalg.lstsq(A, cc, rcond=None)
sig = 1 / np.sqrt(12)   # integer rounding of a smooth cap: uniform +/- 0.5
se = sig * np.sqrt(np.linalg.inv(A.T @ A)[0, 0])
print(f"\ncap fit W>=840: slope {c[0]:.6f} intercept {c[1]:.3f}; slope s.e. from rounding alone {se:.6f}; ratio {2*c[0]:.5f} +/- {2*se:.5f}")
print(f"  model h = {H0:.6f}: residuals cap - h W = {np.round(cc - H0*Wc, 2)} (spread {np.ptp(cc - H0*Wc):.2f} rows)")
print(f"  model slope differs from fitted slope by {(c[0]-H0)/se:+.2f} rounding-s.e.")
