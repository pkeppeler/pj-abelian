"""Cusp test at S(-1/2) (L10's prediction): width of the P_{-1/2} patch at distance delta below S and of the Y_{-1/2}
patch at distance delta above S, from exact-period Hessian labels (window 4 = 2 x pattern period), W = 7200.
Fit width ~ delta^p:  cusp tangent to the vertical => p > 1;  smooth horizontal boundary => p ~ 1/2."""
import numpy as np, sys, json
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from seam import seam_data
W, H = int(sys.argv[1]), int(sys.argv[1]) * 3 // 2; L = W + 1
Ad, _ = seam_data(30, 8); S = Ad[np.abs(Ad[:, 0] + 0.5) < 1e-12][0][2:4]
cx, cy = int(round(S[0] * L)) - 1, int(round(S[1] * L)) - 1
R = 400
U = exact_U(load({4800: "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", 7200: "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz"}[W], W, H))[cy - R: cy + R, cx - R: cx + R].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
out = {}
for w in (4, 8):
    A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
    lab = {"P": (np.abs(A - 1.25) + np.abs(B - 1) + np.abs(C + 0.5)) < 0.02, "Y": (np.abs(A - 1) + np.abs(B - 1.25) + np.abs(C + 0.5)) < 0.02}
    for kind, sgn in (("P", +1), ("Y", -1)):
        rows = []
        for dlt in range(2, R - 10):
            r = R + sgn * dlt
            m = lab[kind][r]
            # width of the labelled run nearest to the column of S
            idx = np.where(m)[0]
            if len(idx) == 0: rows.append((dlt, 0)); continue
            j = idx[np.argmin(np.abs(idx - R))]
            if abs(j - R) > dlt + 20: rows.append((dlt, 0)); continue
            lo = hi = j
            while lo > 0 and m[lo - 1]: lo -= 1
            while hi < len(m) - 1 and m[hi + 1]: hi += 1
            rows.append((dlt, hi - lo + 1))
        rows = np.array(rows, float)
        first = rows[rows[:, 1] > 0][:, 0].min() if (rows[:, 1] > 0).any() else None
        sel = (rows[:, 1] > 2 * w) & (rows[:, 0] > 2 * w) & (rows[:, 0] < 300)
        p = np.polyfit(np.log(rows[sel, 0]), np.log(rows[sel, 1]), 1)[0] if sel.sum() > 5 else None
        out["%s_w%d" % (kind, w)] = dict(first_labelled_delta=first, fit_exponent=p, samples=[(int(a), int(b)) for a, b in rows[::25]])
        if kind == "P":
            sl = rows[(rows[:, 1] > 0) & (rows[:, 0] < 0.02 * L)]
            if len(sl) > 5:
                pp = np.polyfit(sl[:, 0] / L, sl[:, 1] / L, 1); print("   P linear fit on delta < 0.02 L (continuum units): width = %.4f * delta %+.5f" % tuple(pp))
                pq = np.polyfit(np.log(sl[:, 0] / L), np.log(np.maximum(sl[:, 1] + w, 1) / L), 1)
                print("   P log-log exponent with erosion added back (width + w): %.3f" % pq[0])
        print(kind, "window", w, "first labelled at delta =", first, " width ~ delta^p, p =", None if p is None else round(p, 3))
        print("   (delta, width) samples:", [(int(a), int(b)) for a, b in rows[::30]])
json.dump(out, open("cusp_%d.json" % W, "w"), indent=1)
