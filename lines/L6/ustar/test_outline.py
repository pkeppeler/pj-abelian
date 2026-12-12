"""Test L10's candidate patch outlines (lines/L10/patch_outlines_-1_0.json, commit 6adc4ae) against W = 7200.
Labels: exact-ish Hessian match with a small window (w = 8, L1 < 0.03) for P_{-1/2} = (5/4, 1, -1/2) and Y_{-1/2} = (1, 5/4, -1/2),
and the curvature-12 gasket (4/3, 3/4, -1/2) for the fill region.  Reports: fraction of labelled cells inside the outline,
distance (cells) of labelled cells outside it, fraction of the outline's interior that is labelled, and value check of
piece_m against U/L^2 inside the outline."""
import numpy as np, sys, json
from matplotlib.path import Path
from scipy.ndimage import uniform_filter, distance_transform_edt
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
o = json.load(open("/tmp/claude-0/s/341368454067/scratchpad/outl.json"))
W, H = 7200, 10800; L = W + 1
x0, x1, y0, y1 = int(0.22 * L), int(0.50 * L), int(0.18 * L), int(0.47 * L)
U = exact_U(load("/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz", W, H))[: y1 + 10, : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
w = 8
A_, B_, C_ = (uniform_filter(d.astype(float), w, mode="nearest")[y0:y1, x0:x1] for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
ud = U[y0:y1, x0:x1] / L ** 2
ETA = (np.arange(y0, y1) + 1)[:, None] / L + np.zeros(A_.shape); XI = (np.arange(x0, x1) + 1)[None, :] / L + np.zeros(A_.shape)
pts = np.c_[XI.ravel(), ETA.ravel()]
out = {}
for side, hes in (("P", (1.25, 1.0, -0.5)), ("Y", (1.0, 1.25, -0.5))):
    poly = np.array(o[side]["patch_m"])
    inside = Path(poly).contains_points(pts).reshape(A_.shape)
    lab = (np.abs(A_ - hes[0]) + np.abs(B_ - hes[1]) + np.abs(C_ - hes[2])) < 0.03
    # keep the connected component near the outline (other patches of the same Hessian are far away)
    dist_out = distance_transform_edt(~inside)
    labn = lab & (dist_out < 0.03 * L)
    frac_in = (labn & inside).sum() / max(labn.sum(), 1)
    outside_d = dist_out[labn & ~inside]
    cover = (labn & inside).sum() / inside.sum()
    pm = o[side]["piece_m"]
    if isinstance(pm, dict): a, b, c, gx, ge, r0 = (pm[k] for k in ("a", "b", "c", "gx", "ge", "r0"))
    else: a, b, c, gx, ge, r0 = pm
    q = a * XI ** 2 / 2 + b * ETA ** 2 / 2 + c * XI * ETA + gx * XI + ge * ETA + r0
    dv = (q - ud)[inside & labn] * L
    res = dict(outline_xi=[float(poly[:, 0].min()), float(poly[:, 0].max())], outline_eta=[float(poly[:, 1].min()), float(poly[:, 1].max())],
               labelled_cells=int(labn.sum()), frac_labelled_inside_outline=float(frac_in),
               outside_dist_cells_q50_q99_max=[float(np.quantile(outside_d, q)) for q in (0.5, 0.99)] + [float(outside_d.max())] if outside_d.size else None,
               frac_outline_interior_labelled=float(cover), piece_minus_u_on_patch_per_L=[float(dv.min()), float(np.median(dv)), float(dv.max())] if dv.size else None,
               data_patch_xi=[float(XI[labn].min()), float(XI[labn].max())], data_patch_eta=[float(ETA[labn].min()), float(ETA[labn].max())])
    out[side] = res
    print(side, json.dumps(res))
# fill region: curvature-12 gasket cells inside L10's fill_abm (P side)
fr = o["P"]["fill_abm"]
arcs = fr if isinstance(fr, list) else list(fr.values())
poly = np.vstack([np.array(a_) for a_ in arcs])
insideF = Path(poly).contains_points(pts).reshape(A_.shape)
g = (np.abs(A_ - 4 / 3) + np.abs(B_ - 0.75) + np.abs(C_ + 0.5)) < 0.03
gn = g & (distance_transform_edt(~insideF) < 0.03 * L)
print("fill_abm: curvature-12 gasket cells near it %d, fraction inside fill region %.4f" % (gn.sum(), (gn & insideF).sum() / max(gn.sum(), 1)))
out["fill_gasket_inside_frac"] = float((gn & insideF).sum() / max(gn.sum(), 1))
json.dump(out, open("test_outline.json", "w"), indent=1)
