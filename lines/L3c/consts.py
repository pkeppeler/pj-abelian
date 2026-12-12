"""Closed-form constants of the corner solution (derived in NOTES.md)."""
import numpy as np
def real_root(c):
    r = np.roots(c); r = r[np.abs(r.imag) < 1e-12].real; return float(r[0])
TAU = real_root([2, -1, -3, -2])          # 2 t^3 - t^2 - 3 t - 2 = 0
LAM = real_root([7, -10, 11, -4])         # 7 l^3 - 10 l^2 + 11 l - 4 = 0
MU = [x for x in np.roots([7, -26, 27, -4]) if abs(x.imag) < 1e-12][0].real
X0 = (TAU + 1) / (TAU**2 + 1); Y0 = (TAU**2 - TAU) / (TAU**2 + 1)
BETA = (1 + 2 * TAU - TAU**2) / (2 * (1 + TAU**2)); H0 = np.sqrt(0.5 - BETA**2); RATIO = 2 * H0
if __name__ == "__main__":
    print(f"tau={TAU:.15f} lambda={LAM:.15f} mu={MU:.15f} mu/lambda={MU/LAM:.15f}")
    print(f"X0={X0:.12f} Y0={Y0:.12f} beta={BETA:.12f} h=cap/W={H0:.12f} ratio={RATIO:.12f}")
