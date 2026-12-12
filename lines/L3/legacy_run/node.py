import sys; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import brentq, least_squares
from recur import split_eqs
def F(r, t, z):
    return np.array([*split_eqs(r, t, z[0], z[2], z[3], +1), *split_eqs(r, t, z[1], z[2], z[3], -1)])
def solve_node(r, t, guess=None):
    if guess is None:
        g0 = brentq(lambda s: split_eqs(r, t, s, t, t, 1)[0], 1e-12, 1-1e-12)
        g1 = brentq(lambda s: split_eqs(r, t, s, t, t, -1)[0], 1e-12, 1-1e-12)
        guess = np.array([g0, g1, t, t])
    sol = least_squares(lambda z: F(r, t, z), guess, bounds=([1e-9, 1e-9, 1+1e-9, 1+1e-9], [1-1e-9, 1-1e-9, 1e6, 1e6]), xtol=1e-15, ftol=1e-15, gtol=1e-15, method="trf")
    z = sol.x; res = np.max(np.abs(F(r, t, z)))
    return z, res
if __name__ == "__main__":
    for t in (1.70, 1.71, 1.72, 1.73205, 1.75):
        z, res = solve_node(1.0, t)
        print(f"r=1 t={t}: sx {z[0]:.6f} sy {z[1]:.6f} tL {z[2]:.6f} tR {z[3]:.6f} res {res:.1e}")
    z, res = solve_node(2.0, 1.7431889199839758); print("r=2 t=1.74319:", z, res)
