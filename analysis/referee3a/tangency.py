"""Referee 3a, test A2: is the chain Gamma_x^{(y)} tangent at S(x)?  For chain triple j (node [x, d_j] or [d_j, x]) print
the angle (seen from S(x)) of the two contacts on x's arc (z_{x d_j}, z_{x d_{j+1}}) and of the apex c_x of x's outer
triangle, which bounds x's arc (the arc lies in the triangle (z_{x d_j}, c_x, z_{x d_{j+1}}), LPS Thm 5.5 / L10 10.2).
If the apex angle does not tend to the claimed tangent direction, the arc is only known to lie in a cone, not tangent.
Float64: beyond j ~ 45 the chain nodes have dX + dY ~ 1e-15 and the angles are noise, so j <= 40.
Log: tangency.log"""
import numpy as np
from fractions import Fraction as Fr
import chain_geometry as cg   # reuses hexagon(); its own tests rerun on import (log rewritten)
out = open("tangency.log", "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
def deg(v): return np.degrees(np.arctan2(v[1], v[0]))
for side, ref in (("Y", "0 / 180 (horizontal)"), ("P", "90 (vertical)")):
    for (x, y) in ((Fr(-1, 2), Fr(0)), (Fr(-1, 2), Fr(-1)), (Fr(-1), Fr(-2))):
        Sx = cg.s.S(x); log(f"{side} chain of {x} toward {y} (claimed tangent: {ref})")
        d = y
        for j in range(1, 41):
            a, b = min(x, d), max(x, d)
            H, _ = cg.hexagon(a, b, side)
            # x is the 'a' piece if x == a: its arc runs z_ab -> c_a -> z_am ; else the 'b' piece: z_mb -> c_b -> z_ab
            if x == a: zz1, cx, zz2 = H[0], H[1], H[2]
            else: zz1, cx, zz2 = H[4], H[5], H[0]
            if j in (1, 2, 4, 8, 16, 32, 40):
                log(f"   j={j:2d}: contacts {deg(zz1 - Sx):8.3f} {deg(zz2 - Sx):8.3f}   apex c_x {deg(cx - Sx):8.3f}   "
                    f"|c_x - S|/|z - S| = {np.linalg.norm(cx - Sx)/np.linalg.norm(zz1 - Sx):.3f}")
            d = cg.med(x, d)
out.close()
