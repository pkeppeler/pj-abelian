"""Corner covariance (L9 sec. 6, (C2)): the rescaled level-n picture lam^-2n F(lam^n y) + n y1 y2 of every Ford piece
(P, Y, q) and wall piece at level n equals the level-0 piece of the same construction with Y-mode amplitude
eps_n = Y0 (mu/lam)^n = Y0 tau^(-2n) (orchestrator: lam = tau^2 mu). Log: corner_cov.log"""
import numpy as np
from fractions import Fraction as Fr
import l10core
from l10core import Seam, LAM, MU, TAU
import wall
def rescale(p, n):
    a, b, cc, gx, ge, r0 = p
    # F(x) = a x^2/2 + ... ; G(y) = lam^-2n F(lam^n y) + n y1 y2
    L = LAM ** n
    return (a, b, cc + n, gx / L, ge / L, r0 / L ** 2)
out = open("corner_cov.log", "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
log(f"mu/lam = {MU/LAM:.15f}, 1/tau^2 = {1/TAU**2:.15f}")
s0 = Seam(8)
for n in [1, 3, 6]:
    Y0save = l10core.Y0
    l10core.Y0 = Y0save * (MU / LAM) ** n
    se = Seam(8)
    l10core.Y0 = Y0save
    err = 0.0; scale = 0.0
    for c in [Fr(-1), Fr(-2, 3), Fr(-1, 2), Fr(-3, 7), Fr(0)]:
        for f in ("q", "P", "Yp"):
            A = np.array(rescale(getattr(s0, f)(c - n), n)); B = np.array(getattr(se, f)(c))
            err = max(err, np.abs(A - B).max()); scale = max(scale, np.abs(B).max())
    # wall family: seeds from Y_n, recursion linear
    wall.s = s0; fam = wall.build(-1 - n, 6)
    wall.s = se; fame = wall.build(-1, 6); wall.s = s0
    werr = 0.0
    for c in [Fr(-1), Fr(-2, 3), Fr(-1, 2), Fr(-2, 5), Fr(0)]:
        A = np.array(rescale(wall.W_piece(c - n, *fam[c - n]), n)); B = np.array(wall.W_piece(c, *fame[c]))
        werr = max(werr, np.abs(A - B).max())
    log(f"n = {n}: max coefficient difference, Ford pieces {err:.2e} (coefficient scale {scale:.2f}); wall pieces {werr:.2e}")
out.close()
