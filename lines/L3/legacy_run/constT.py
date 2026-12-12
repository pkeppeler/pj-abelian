import sys; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import brentq
from recur import split_eqs
def resid(r, tau, s):
    sig = brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
    return split_eqs(r, tau, sig, tau, tau, s)[1], sig
print(" r       tau*(X)        tau*(Y)       sigma_X  sigma_Y")
for r in (0.05, 0.1, 0.25, 0.5, 1, 2, 3, 4, 10, 20):
    tx = brentq(lambda T: resid(r, T, 1)[0], 1.01, 1.72)
    ty = brentq(lambda T: resid(r, T, -1)[0], 1.01, 1.72)
    print(f"{r:6.2f}  {tx:.10f}  {ty:.10f}  {resid(r, tx, 1)[1]:.5f}  {resid(r, ty, -1)[1]:.5f}")
for T in (1.2, 1.4, 1.6, 1.65, 1.7, 1.72):
    print("tau", T, "X resid at r=1:", f"{resid(1, T, 1)[0]:+.3e}")
