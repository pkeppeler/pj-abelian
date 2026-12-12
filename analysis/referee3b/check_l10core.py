"""Referee 3b: the model's closed-form objects (L10 2.1 contacts, L10 3.1 / 11 wall touches) against L10's other code
path (l10core.py: pieces P_c, Y_c from the exact interval integrals; contacts = critical points of P_a - P_b,
Y_a - Y_b; touches = minimisers of Y_n on eta = 0, P_n on xi = 0). float64 on that side. Log: check_l10core.log"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(1, os.path.join(HERE, "..", "..", "lines", "L10"))
import numpy as np
from fractions import Fraction as Fr
import l10core
from model import *
LOG = open(os.path.join(HERE, "check_l10core.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n")
sm = l10core.Seam(8)
wP = wY = 0; cnt = 0
for n in (-1, -2, -3):
    for nd in tree(unit_root(n), 6):
        zP = l10core.gap(sm.P(nd.a), sm.P(nd.b))[0]; zY = l10core.gap(sm.Yp(nd.a), sm.Yp(nd.b))[0]
        sc = float(nd.dX + nd.dY)
        wP = max(wP, np.abs(zP - np.array([float(x) for x in nd.zP()])).max() / sc)
        wY = max(wY, np.abs(zY - np.array([float(x) for x in nd.zY()])).max() / sc); cnt += 1
log(f"contacts, {cnt} nodes on [-3,0] to depth 6: max |l10core critical point - L10 2.1 closed form|/(dX+dY): P {wP:.2e}, Y {wY:.2e}")
for n in range(-6, 1):
    a, b, cc_, gx, ge, r0 = sm.Yp(Fr(n)); w = -gx / a
    a2, b2, cc2, gx2, ge2, r02 = sm.P(Fr(n)); v = -ge2 / b2
    log(f"n = {n:3d}: top touch argmin Y_n(., 0) = {w:.15f}, closed form w_n = {float(wtop(n)):.15f} (diff {abs(w - float(wtop(n))):.1e}); "
        f"left touch argmin P_n(0, .) = {v:.15f}, v_n = {float(wleft(n)):.15f} (diff {abs(v - float(wleft(n))):.1e}); "
        f"min values {r0 - a * w * w / 2:.1e}, {r02 - b2 * v * v / 2:.1e}")
