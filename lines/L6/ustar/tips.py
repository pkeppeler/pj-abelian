"""Patch tips at the seam: for c in [-1, 0], distance from the model seam point S(c) to the nearest P_c cell and Y_c cell
(W = 7200, window-24 labels as in gapmap), and the tip direction (mean unit vector from S(c) to the patch cells within
3 x that distance), as an angle from the +xi axis (eta down)."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from seam import seam_data
W, H = 7200, 10800; L = W + 1
x0, x1, y0, y1 = int(0.14 * L), int(0.5 * L), int(0.08 * L), int(0.40 * L)
U = exact_U(load("/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz", W, H))[: y1 + 20, : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
win = 12
A_, B_, C_ = (uniform_filter(d.astype(float), win, mode="nearest")[y0:y1, x0:x1] for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
ETA = (np.arange(y0, y1) + 1)[:, None] / L + 0 * A_; XI = (np.arange(x0, x1) + 1)[None, :] / L + 0 * A_
Ad, _ = seam_data(30, 8)
out = []
for c in [Fraction(-1), Fraction(-3, 4), Fraction(-2, 3), Fraction(-1, 2), Fraction(-1, 3), Fraction(-1, 4), Fraction(-3, 5), Fraction(-2, 5)]:
    k = c.denominator; S = Ad[np.abs(Ad[:, 0] - float(c)) < 1e-12][0][2:4]
    row = dict(c=str(c), S=[round(float(S[0]), 5), round(float(S[1]), 5)])
    for kind, (a, b) in (("P", (1 + 1 / k ** 2, 1.0)), ("Y", (1.0, 1 + 1 / k ** 2))):
        m = (np.abs(A_ - a) + np.abs(B_ - b) + np.abs(C_ - float(c))) < 0.02
        if m.sum() == 0: row[kind] = None; continue
        dx, dy = XI[m] - S[0], ETA[m] - S[1]; d = np.hypot(dx, dy); dmin = d.min()
        sel = d < 3 * dmin + 3 / L
        v = np.array([dx[sel].mean(), dy[sel].mean()]); ang = np.degrees(np.arctan2(v[1], v[0]))
        row[kind] = dict(dist=round(float(dmin), 5), dist_rows=round(float(dmin * L), 1), tip_dir_deg=round(float(ang), 1))
    print(row, flush=True); out.append(row)
json.dump(out, open("tips_7200.json", "w"), indent=1)
