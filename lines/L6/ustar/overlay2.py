"""Overlay, outer-span version: within the model cut of P.patch_m (+-12 cells), take the outermost P-labelled cells
(window 4) as the data patch, and record the interior unlabelled runs (defect strips) separately."""
import numpy as np, sys, json
src = open("/home/user/pj-abelian/lines/L6/ustar/overlay.py").read().split("out = {}")[0]
exec(src)
w = 4
A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
lab = (np.abs(A - 1.25) + np.abs(B - 1) + np.abs(C + 0.5)) < 0.02
rows = []
for dl in range(3, R - 2):
    r = 20 + dl; eta = (cy + dl + 1) / L; ml, mr = cut(eta)
    if not np.isfinite(ml): continue
    a, b = int(round(ml * L)) - 1 - (cx - R), int(round(mr * L)) - 1 - (cx - R)
    idx = np.where(lab[r, a - 12: b + 13])[0] + a - 12
    if len(idx) == 0: rows.append((dl, b - a + 1, np.nan, np.nan, 0, np.nan, np.nan)); continue
    lo, hi = idx.min(), idx.max()
    gaps = [(idx[k], idx[k + 1]) for k in range(len(idx) - 1) if idx[k + 1] - idx[k] > 1]
    gw = sum(g[1] - g[0] - 1 for g in gaps)
    gx = np.mean([(0.5 * (g[0] + g[1]) + cx - R + 1) / L for g in gaps]) if gaps else np.nan
    rows.append((dl, b - a + 1, lo - a, b - hi, len(gaps), gw, gx))
rows = np.array(rows, float)
out = dict(W=W, w=w, rows=rows.tolist())
print("W", W)
print("  delta  delta_cells  model_cut  offL  offR (cells, + = data inside)  #gaps  gap_width  gap_xi")
for d0 in (2e-3, 3e-3, 5e-3, 7e-3, 1e-2, 1.5e-2, 2e-2, 3e-2):
    sel = np.abs(rows[:, 0] - d0 * L) <= max(2, 0.05 * d0 * L)
    q = np.nanmedian(rows[sel], 0)
    print("  %.3f  %6.1f  %6.1f  %+5.1f  %+5.1f  %4.1f  %5.1f  %.4f" % (d0, d0 * L, q[1], q[2], q[3], q[4], q[5], q[6]))
ok = np.isfinite(rows[:, 2])
print("  all rows delta in [3 cells, 0.03]: offL median %.1f (5%%,95%%: %.1f, %.1f), offR median %.1f (%.1f, %.1f)" % (
    np.median(rows[ok, 2]), *np.percentile(rows[ok, 2], [5, 95]), np.median(rows[ok, 3]), *np.percentile(rows[ok, 3], [5, 95])))
g = rows[rows[:, 4] > 0]
if len(g):
    print("  rows with an interior gap: %d of %d; gap width median %.1f cells; gap xi range %.4f-%.4f (S_xi %.4f); first at delta %d cells" % (
        len(g), len(rows), np.median(g[:, 5]), np.nanmin(g[:, 6]), np.nanmax(g[:, 6]), S[0], g[:, 0].min()))
json.dump(out, open("overlay2_%d.json" % W, "w"))
