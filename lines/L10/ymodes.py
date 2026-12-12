"""Y side: reduce the (r, rho) cover to one-parameter families using the invariant Q = rho (r + tau)/(r tau + 1).
With rho_1(r) = (r tau + 1)/(r + tau) (the Lam_Y = 0 mode 'B'), (dX, dY) = dX [(1 - Q) (1, 0) + Q (1, rho_1)] for
Q in [0, 1], and (dX, dY) = dX rho_1/... = (dY/rho_1)[(1 - 1/Q)(0, rho_1) ... ] for Q > 1, i.e. nonnegative combinations of
mode A = pure X (Q = 0) and mode B (Q = 1), resp. of B and C = pure Y (Q = inf). Positions are linear in (dX, dY), so the
common-normal criterion of NOTES sec. 5 applies to the pairs (A, B) and (B, C). Test it."""
import numpy as np
from seam_modes import subtree, contact, normals_cone, sep_sets, S
from l10core import TAU, sX, sY
def rho1(r): return (r * TAU + 1) / (r + TAU)
def masks(r, mode, side="Y"):
    dX, dY = mode
    sx, sy = sX(r), sY(r)
    zam = contact(1 + r, 0, 0, sx * dX, sy * dY, side); zmb = contact(r / (1 + r), sx * dX, sy * dY, (1 - sx) * dX, (1 - sy) * dY, side)
    zab = contact(r, 0, 0, dX, dY, side); T = [zam, zmb, zab]
    HL = subtree(1 + r, 0, 0, sx * dX, sy * dY, 11, side, [])
    HR = subtree(r / (1 + r), sx * dX, sy * dY, (1 - sx) * dX, (1 - sy) * dY, 11, side, [])
    return normals_cone(T, HL, zam), normals_cone(T, HR, zmb), sep_sets(HL, HR, S(sx * dX, sy * dY))
for r in [0.02, 0.1, 0.3, 0.7, 1.0, 1.5, 3, 8, 40]:
    A = masks(r, (1.0, 0.0)); B = masks(r, (1.0, rho1(r))); C = masks(r, (0.0, 1.0))
    ab = [bool((A[i] & B[i]).any()) for i in range(3)]; bc = [bool((B[i] & C[i]).any()) for i in range(3)]
    print(f"r={r}: common normal (T|left, T|right, left|right)  A&B {ab}   B&C {bc}")
