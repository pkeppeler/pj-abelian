"""Stability of the wall recursion going up from the corner (symmetric part).
State at integer level n: X_n, I = int_{-inf}^n X, I2 = int X^2. Wall: I2 = (I^2 - X^2)/2.
Unit interval [n, n+1] with the exact profile (theta = tau/(1+tau), q = A2(1)): adds
  dI = X_n + theta D, dI2 = X_n^2 + 2 X_n theta D + q D^2 with D = X_{n+1} - X_n.
The wall at n+1 is a quadratic in X_{n+1}; take the root continuously connected to the corner mode.
Start at a deep level with I/X != tau (inconsistent with the geometric mode) and watch the ratios."""
import numpy as np
from consts import TAU, LAM
th = TAU / (1 + TAU); q = (TAU**2 - 1) / (2 * (1 + TAU)**2) + th**2
def step(X, I):
    I2 = (I * I - X * X) / 2
    # unknown Z = X_{n+1}: I2 + X^2 + 2 X th (Z-X) + q (Z-X)^2 = ((I + X + th (Z-X))^2 - Z^2)/2
    c2 = q - (th**2 - 1) / 2; c1 = 2 * X * th - 2 * q * X - (I + X - th * X) * th; c0 = I2 + X * X - 2 * X * X * th + q * X * X - (I + X - th * X)**2 / 2
    rts = np.roots([c2, c1, c0]); rts = rts[np.isreal(rts)].real; rts = rts[rts > X]
    Z = rts.min() if len(rts) else np.nan
    return Z, I + X + th * (Z - X)
for r0 in (TAU, 1.0, 1.5, 2.0, 3.0):
    X, I = 1.0, r0; out = []
    for n in range(12):
        Z, I = step(X, I); out.append(X / Z); X = Z
    print(f"start I/X={r0:.4f}: ratios X_n/X_(n+1) going up: " + " ".join(f"{x:.6f}" for x in out) + f"  final I/X={I/X:.6f}")
print("lambda* =", LAM)

# Y (antisymmetric) mode: cross wall (I_X)(I_Y) = X Y at each integer, X on its geometric mode (I_X = tau X).
# Unit interval Y-mean theta_Y = 1/(1+tau). Unknown Y_{n+1}: tau X' (J + Y + thY (Y' - Y)) = X' Y'  ->  linear.
thY = 1 / (1 + TAU)
for j0 in (1 / TAU, 0.2, 1.0, 2.0):
    Y, J = 1.0, j0; out = []
    for n in range(10):
        Yn = TAU * (J + Y - thY * Y) / (1 - TAU * thY)   # tau (J + Y + thY (Yn - Y)) = Yn
        J = J + Y + thY * (Yn - Y); out.append(Y / Yn); Y = Yn
    print(f"Y-mode start I_Y/Y={j0:.4f}: ratios " + " ".join(f"{x:.6f}" for x in out))
