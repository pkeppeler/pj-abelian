"""Pinch analysis: for each W x H identity near the switch, report the centre structure and
pillar side: corner (XL, YT) in cells;  band side: beta = Y0T/P0 contact height on the centre column and
y0 = int S_xi(0) (P0 centre: u = (xi-1/2)^2 + (eta - y0)^2/2 + k), both via exact piece fits."""
import sys, os, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pieces import *
from sandpile.core import centre_block
for f in sys.argv[1:]:
    W, H = map(int, re.search(r"w(\d+)_h(\d+)", os.path.basename(f)).groups())
    a, U, D = get(W, H, f); s = W + 1
    kind, w, h = centre_block(a)
    cy, cx = H // 2, W // 2
    # Y0T: (1,2,0) component on the centre column, above centre
    col = (D[0][:, cx] == 1) & (D[1][:, cx] == 2) & (D[2][:, cx] == 0)
    ys = np.nonzero(col[:cy])[0]
    mY = component(D, (1, 2, 0), (ys[len(ys) // 2], cx), erode=1)
    sY, _ = fit(U, mY, (1, 2, 0)); cY = to_cont(sY, W, (1, 2, 0))
    out = f"{W}x{H} rho1={(H+1)/s:.5f} {kind:6s} w={w:4d} h={h:4d} "
    if kind == "pillar":
        o = centre_pieces(W, H, f)
        XL = -(o['P0L']['coef'][0] + 0.5) * s; YT = -(o['Y0T']['coef'][1] + (H + 1) / (2 * s)) * s
        out += f"XL={XL:.1f} YT={YT:.1f} etaT={YT/s:.5f} x0={(XL+YT)/(W+H+2):.6f}"
    else:
        # P0 straddling the centre column below Y0T
        mP = component(D, (2, 1, 0), (cy, cx), erode=1) if a[cy, cx] != 2 else component(D, (2, 1, 0), (cy - h // 2 - 4, cx), erode=1)
        sP, _ = fit(U, mP, (2, 1, 0)); cP = to_cont(sP, W, (2, 1, 0))
        y0 = -cP[1]; beta = -(cY[1] + y0)
        out += f"P0 l1={cP[0]:.5f} y0={y0:.5f} beta={beta:.5f} y0^2+beta^2={y0**2+beta**2:.5f} 2y0={2*y0:.5f}"
    print(out, flush=True)
