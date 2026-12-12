"""Overlay of the data P_{-1/2} patch on L10's regenerated outline (commit 3e45dee, 30 chain steps per side).
Per row at depth delta below S(-1/2): data run [lo, hi] (Hessian label, window w, nearest run to S's column)
vs model horizontal cut [ml, mr] of P.patch_m. Reports left/right offsets in cells and width/delta."""
import numpy as np, sys, json
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
W = int(sys.argv[1]); H = 3 * W // 2; L = W + 1
O = json.load(open("l10/patch_outlines_-1_0_3e45dee.json"))
poly = np.array(O["P"]["patch_m"]); S = np.array(O["P"]["contacts"]["S_m"])
path = {4800: "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", 7200: "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz"}[W]
cx, cy = int(round(S[0] * L)) - 1, int(round(S[1] * L)) - 1     # lattice index of S (x = xi L - 1)
R = int(0.035 * L) + 20
U = exact_U(load(path, W, H))[cy - 20: cy + R, cx - R: cx + R].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
def cut(eta):
    a, b = poly, np.roll(poly, -1, 0)
    s = (a[:, 1] - eta) * (b[:, 1] - eta) < 0
    x = a[s, 0] + (eta - a[s, 1]) * (b[s, 0] - a[s, 0]) / (b[s, 1] - a[s, 1])
    l, r = x[x <= S[0] + 1e-12], x[x > S[0] - 1e-12]
    return (l.max() if len(l) else np.nan), (r.min() if len(r) else np.nan)
out = {}
for w in (4, 8):
    A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
    lab = (np.abs(A - 1.25) + np.abs(B - 1) + np.abs(C + 0.5)) < 0.02
    rows = []
    for dl in range(1, R - 2):
        r = 20 + dl; eta = (cy + dl + 1) / L; delta = eta - S[1]
        ml, mr = cut(eta)
        m = lab[r]; idx = np.where(m)[0]
        if len(idx) == 0 or not np.isfinite(ml): rows.append((delta, ml, mr, np.nan, np.nan)); continue
        c0 = int(round((0.5 * (ml + mr)) * L)) - 1 - (cx - R)
        j = idx[np.argmin(np.abs(idx - c0))]
        lo = hi = j
        while lo > 0 and m[lo - 1]: lo -= 1
        while hi < len(m) - 1 and m[hi + 1]: hi += 1
        xlo, xhi = (lo + cx - R + 1) / L, (hi + cx - R + 1) / L      # cell centres, continuum
        rows.append((delta, ml, mr, xlo, xhi))
    rows = np.array(rows)
    res = []
    for d0 in (1e-3, 2e-3, 3e-3, 5e-3, 7e-3, 1e-2, 1.5e-2, 2e-2, 3e-2):
        k = np.argmin(np.abs(rows[:, 0] - d0)); dd, ml, mr, xl, xh = rows[k]
        if abs(dd - d0) > 2 / L: continue
        sel = np.abs(rows[:, 0] - d0) <= max(2, 0.05 * d0 * L) / L     # small band of rows for averaging
        rr = rows[sel]; ok = np.isfinite(rr[:, 3])
        offL = np.nanmedian((rr[ok, 3] - rr[ok, 1]) * L) if ok.any() else np.nan     # data left - model left (cells, + = data inside)
        offR = np.nanmedian((rr[ok, 2] - rr[ok, 4]) * L) if ok.any() else np.nan     # model right - data right
        wm = np.median(rr[:, 2] - rr[:, 1]); wd = np.median(rr[ok, 4] - rr[ok, 3] + w / L) if ok.any() else np.nan
        res.append(dict(delta=d0, delta_cells=round(d0 * L, 1), model_w_over_d=wm / d0, data_w_over_d=wd / d0,
                        off_left_cells=offL, off_right_cells=offR, labelled_frac=float(ok.mean())))
    out["w%d" % w] = res
    print("W", W, "window", w)
    print("  delta    cells  model w/d  data (w+win)/d  off_left  off_right  [cells; + = data inside model]")
    for x in res: print("  %.4f %7.1f   %.3f      %.3f          %+6.1f    %+6.1f" % (x["delta"], x["delta_cells"], x["model_w_over_d"], x["data_w_over_d"], x["off_left_cells"], x["off_right_cells"]))
json.dump(out, open("overlay_%d.json" % W, "w"), indent=1, default=float)
