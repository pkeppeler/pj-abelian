"""Chain of left-wall pieces W_{-1/m} accumulating at P_0's wall touch (0, h) = cap corner.
For each: wall touch, contact with P_0, gap with the band b = xi(xi-1) (critical value of W - b), and the minimum
of W - b over the segment from its wall touch to its P_0 contact (sign check of u* - b)."""
import numpy as np, sys
from fractions import Fraction
sys.argv = ["x", "0"]
import leftwall as lw
import wallexact as we
from wallfamily import gapz, wall_contact
Pm1, P0 = lw.Pswapped(-1), lw.Pswapped(0)
band = dict(H=np.array([[0.0, 0.0], [0.0, 2.0]]), g=np.array([0.0, -1.0]), r=0.0, c=Fraction(0), k=1)   # swapped coords: b = eta'(eta'-1)
left = Pm1
h = lw.h
for m in range(2, 9):
    c = Fraction(-1, m); k = left["k"] + 1
    sols, _ = we.children(left, P0, c, k, nx=8001)
    if not sols: print("m=%d no root" % m); break
    f = sols[0]
    zP = gapz(f, P0)[1]
    # gap with band: difference Hessian (1/k^2, 0 ; c) in swapped coords -> det = -c^2 < 0, critical point exists
    gb, zb = gapz(f, band)
    def diff(z): return 0.5 * z @ (f["H"] - band["H"]) @ z + (f["g"] - band["g"]) @ z + f["r"] - band["r"]
    tw = np.array([wall_contact(f), 0.0])
    seg = [diff(tw + s * (zP - tw)) for s in np.linspace(0, 1, 201)]
    print("W_%s: wall touch eta=%.6f  P0-contact (xi,eta)=(%.5f, %.5f)  h-eta=%.2e  gap(W,band)=%+.3e at (xi,eta)=(%.4f,%.4f)  min(W-b) on touch->contact segment %+.3e" %
          (c, wall_contact(f), zP[1], zP[0], h - zP[0], gb, zb[1], zb[0], min(seg)))
    left = f
