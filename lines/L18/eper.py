"""Defect-tolerant presence test and ownership map (complements detect.py's strict single-formula components).

For a piece G with period lattice Lam = <v1, v2>: cell x is G-periodic if e(x) = e(x + v1) = e(x - v1) = e(x + v2)
= e(x - v2) (e = the identity). On a clean patch every cell passes; a one-cell defect (kink) line costs bands of width
about |v . n| on each side; a different Hessian passes only by chance.
* eper(G) = fraction of the predicted patch interior (outline eroded by 1 cell) that is G-periodic;
  control: the same fraction for the three parents' lattices on G's outline.
* ownership: a cell of the fill region R is claimed by G if G-periodic and within max(3, pmax) cells of G's
  predicted outline (parents: within pmax of the region boundary). residue = cells claimed by nobody.
Usage: python3 eper.py W a b side"""
import os, sys, json, time
from fractions import Fraction as Fr
import numpy as np
from matplotlib.path import Path
from scipy.ndimage import label, distance_transform_edt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline, region_outline, poly_area  # noqa
from lattice import period_lattice  # noqa
from detect import Data, box_of  # noqa


def shifted(a, dr, dc, fill=255):
    out = np.full(a.shape, fill, a.dtype); H, W = a.shape
    if abs(dr) >= H or abs(dc) >= W: return out
    out[max(0, -dr):min(H, H - dr), max(0, -dc):min(W, W - dc)] = a[max(0, dr):min(H, H + dr), max(0, dc):min(W, W + dc)]
    return out


def periodic(eb, v1, v2):
    ok = np.ones(eb.shape, bool)
    for v in (v1, v2):
        ok &= shifted(eb, v[1], v[0]) == eb
        ok &= shifted(eb, -v[1], -v[0]) == eb
    return ok


def run(W, a, b, side, work):
    D = Data(os.path.join(work, f"U{W}.npz")); L = D.L; e = D.e.astype(np.uint8)
    pcs, z, _ = build(Fr(a), Fr(b), side, min_size=4 / L)
    Rc = np.array([D.to_cell(p) for p in region_outline(pcs, z)])
    box = box_of(Rc, 4, e.shape); r0, r1, c0, c1 = box
    rr, cc = np.mgrid[r0:r1, c0:c1]; pts = np.c_[rr.ravel(), cc.ravel()]
    inR = Path(Rc).contains_points(pts).reshape(rr.shape)
    claim = np.zeros(rr.shape, np.int16); owner = np.full(rr.shape, -1, np.int32)
    dR = distance_transform_edt(inR)   # distance to the region boundary, inside
    rec = []
    lat = {}
    for p in pcs:
        v1, v2, idx = period_lattice(*p.circ.hess()); lat[p.id] = (v1, v2, idx)
    for p in pcs:
        v1, v2, idx = lat[p.id]; pmax = float(max(np.hypot(*v1), np.hypot(*v2)))
        if p.gen == 0:
            per = periodic(e[r0:r1, c0:c1], v1, v2)
            m = per & inR & (dR <= max(3, pmax))
            owner[m & (owner < 0)] = p.id; claim += m
            continue
        tri = np.array([D.to_cell(q) for q in p.contacts.values()])
        size = max(np.linalg.norm(tri[i] - tri[j]) for i in range(3) for j in range(i + 1, 3))
        if size < 0.5 * pmax: continue
        out = np.array([D.to_cell(q) for q in patch_outline(p, pcs, z)])
        bx = box_of(out, pmax + 4, e.shape)
        eb = e[bx[0]:bx[1], bx[2]:bx[3]]
        brr, bcc = np.mgrid[bx[0]:bx[1], bx[2]:bx[3]]; bpts = np.c_[brr.ravel(), bcc.ravel()]
        path = Path(out)
        inner = path.contains_points(bpts, radius=-1.0).reshape(brr.shape)
        inner2 = path.contains_points(bpts, radius=1.0).reshape(brr.shape)
        if inner2.sum() > inner.sum(): inner = inner2 if False else inner
        # orientation-agnostic erosion: take the smaller of the two
        inner = inner if inner.sum() <= inner2.sum() else inner2
        near = path.contains_points(bpts, radius=max(3, pmax)).reshape(brr.shape) | path.contains_points(bpts, radius=-max(3, pmax)).reshape(brr.shape)
        per = periodic(eb, v1, v2)
        n_in = int(inner.sum())
        ep = float(per[inner].mean()) if n_in else np.nan
        ctrl = []
        for q in p.parents:
            u1, u2, _ = lat[q]; ctrl.append(float(periodic(eb, u1, u2)[inner].mean()) if n_in else np.nan)
        rec.append(dict(id=p.id, gen=p.gen, bend=int(p.circ.k), pmax=pmax, size=float(size), parea=float(poly_area(out)),
                        n_inner=n_in, eper=ep, eper_parents=ctrl))
        # claims inside R
        m = per & near
        sub = (slice(max(bx[0], r0) - r0, min(bx[1], r1) - r0), slice(max(bx[2], c0) - c0, min(bx[3], c1) - c0))
        msub = m[max(bx[0], r0) - bx[0]: min(bx[1], r1) - bx[0], max(bx[2], c0) - bx[2]: min(bx[3], c1) - bx[2]]
        o = owner[sub]; o[msub & (o < 0)] = p.id; claim[sub] += msub
    res = inR & (owner < 0)
    out = dict(W=W, gap=[str(a), str(b)], side=side, region_cells=int(inR.sum()), residue_cells=int(res.sum()), pieces=rec)
    return out, dict(inR=inR, owner=owner, claim=claim, box=np.array(box))


if __name__ == "__main__":
    W = int(sys.argv[1]); a, b, side = sys.argv[2], sys.argv[3], sys.argv[4]
    work = os.environ.get("L18_WORK", ".")
    t = time.time(); r, maps = run(W, a, b, side, work)
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(r, open(os.path.join(work, f"eper_{tag}.json"), "w"))
    np.savez_compressed(os.path.join(work, f"emap_{tag}.npz"), **maps)
    print(tag, "time %.0f" % (time.time() - t), "residue frac %.4f" % (r["residue_cells"] / r["region_cells"]))
