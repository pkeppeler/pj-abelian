"""Residue structure (task 2) from det_/map_ outputs: splits the fill region R into
  resolved-continuum area (inside predicted outlines of pieces with rho = size/pmax >= 3, or of found pieces),
  the rest (continuum area of unresolvable pieces + unfilled set), and inside each part: covered by an exact formula
  (any piece's kept component, parents included) vs residue; residue thickness classes (chessboard distance).
Writes data/residue_summary.json."""
import os, sys, json, glob
from fractions import Fraction as Fr
import numpy as np
from matplotlib.path import Path
from scipy.ndimage import label, distance_transform_cdt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline  # noqa
work = os.environ.get("L18_WORK", ".")


def one(fdet):
    r = json.load(open(fdet)); m = np.load(fdet.replace("det_", "map_").replace(".json", ".npz"))
    W = r["W"]; L = W + 1; a, b = Fr(r["gap"][0]), Fr(r["gap"][1]); side = r["side"]
    x0y0 = np.load(os.path.join(work, f"U{W}.npz"))
    x0, y0 = int(x0y0["x0"]), int(x0y0["y0"])
    inR, own = m["inR"], m["owner"]; r0, r1, c0, c1 = m["box"]
    pcs, z, _ = build(a, b, side, min_size=20 / L)
    info = {p["id"]: p for p in r["pieces"]}
    resolved = np.zeros(inR.shape, bool)
    rr, cc = np.mgrid[r0:r1, c0:c1]; pts = np.c_[rr.ravel(), cc.ravel()]
    # ids differ between builds (DFS order depends on min_size): match pieces by bend + parents' bends
    key = lambda p, P: (int(p.circ.k), tuple(sorted(int(P[q].circ.k) for q in p.parents)))
    pd = {}
    for p in pcs[3:]: pd.setdefault(key(p, pcs), []).append(p)
    for p in pcs[3:]:
        q = None
        tri = np.array([(pt[1] * L - 1 - y0, pt[0] * L - 1 - x0) for pt in p.contacts.values()])
        size = max(np.linalg.norm(tri[i] - tri[j]) for i in range(3) for j in range(i + 1, 3))
        from lattice import period_lattice
        v1, v2, _ = period_lattice(*p.circ.hess()); pmax = max(np.hypot(*v1), np.hypot(*v2))
        if size / pmax < 3: continue
        out = np.array([(pt[1] * L - 1 - y0, pt[0] * L - 1 - x0) for pt in patch_outline(p, pcs, z, depth=4)])
        lo, hi = out.min(0).astype(int), out.max(0).astype(int) + 1
        sl = (slice(max(lo[0] - r0, 0), max(hi[0] - r0, 0)), slice(max(lo[1] - c0, 0), max(hi[1] - c0, 0)))
        sub = np.c_[rr[sl].ravel(), cc[sl].ravel()]
        if len(sub) == 0: continue
        resolved[sl] |= Path(out).contains_points(sub).reshape(rr[sl].shape)
    cov = own >= 0
    res = inR & ~cov
    thick = distance_transform_cdt(res, metric="chessboard")
    lab, n = label(res); sizes = np.bincount(lab.ravel())[1:]
    # a residue component is a 'line' if its max thickness <= 2 cells
    mx = np.zeros(n + 1); np.maximum.at(mx, lab.ravel(), thick.ravel())
    line_cells = int(sizes[mx[1:] <= 2].sum()) if n else 0
    R = inR.sum()
    out = dict(W=W, gap=r["gap"], side=side, region_cells=int(R),
               cont_resolved_frac=float((resolved & inR).sum() / R),
               covered_in_resolved=float((cov & resolved & inR).sum() / max((resolved & inR).sum(), 1)),
               covered_in_unresolved=float((cov & ~resolved & inR).sum() / max((~resolved & inR).sum(), 1)),
               residue_frac=float(res.sum() / R),
               residue_in_resolved_frac=float((res & resolved).sum() / max(res.sum(), 1)),
               residue_line_frac=float(line_cells / max(res.sum(), 1)),
               residue_thick_ge5_frac=float((res & (thick >= 5)).sum() / max(res.sum(), 1)) if n else 0.0,
               residue_components=int(n), residue_max_comp=int(sizes.max()) if n else 0)
    return out


if __name__ == "__main__":
    outs = []
    for f in sorted(glob.glob(os.path.join(work, "det_*.json"))):
        o = one(f); outs.append(o)
        print(o["side"], o["gap"], o["W"], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items() if k not in ("W", "gap", "side")}, flush=True)
    outs.sort(key=lambda o: (o["side"], o["gap"], o["W"]))
    json.dump(outs, open(os.path.join(HERE, "data", "residue_summary.json"), "w"), indent=0)
