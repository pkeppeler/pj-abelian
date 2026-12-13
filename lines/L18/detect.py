"""Window-free exact patch detection in one gap fill, for one verified identity.

For a piece G (rational Hessian A, period lattice Lam = <v1, v2>, index = bend of its circle):
* seed test (exact): U(x+v) - 2U(x) + U(x-v) == v^T A v for v in {v1, v2, v1+v2}; these three values determine A.
* patch formula (exact, integer arithmetic): R(x) = U(x) - x^T A x/2 = l(x) + phi(x mod Lam) on a patch. From a seed s
  we read l on Lam (R(s+vi) - R(s)) and phi on all cosets (cells near s), predict R everywhere in the search box, and
  take the 4-connected component of {R == prediction} containing s. That component is the maximal patch (sub-patch)
  carrying exactly this formula. Further seeds in the box give further sub-patches (defect lines split a patch into
  sub-patches whose linear parts differ by a lattice unit).
Cells of the fill region R covered by no component = residue.
"""
import os, sys, json, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.ndimage import label, binary_dilation, distance_transform_cdt
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, patch_outline, region_outline, poly_area, med  # noqa
from lattice import period_lattice  # noqa


def lcm(a, b): return a * b // gcd(a, b)


class Data:
    def __init__(self, path):
        z = np.load(path)
        self.U = z["U"]; self.e = z["e"]; self.x0 = int(z["x0"]); self.y0 = int(z["y0"]); self.W = int(z["W"])
        self.L = self.W + 1
    def to_cell(self, p):
        """(xi, eta) -> (row, col) in the crop (float)"""
        return p[1] * self.L - 1 - self.y0, p[0] * self.L - 1 - self.x0


def box_of(poly_cells, pad, shape):
    r0 = max(int(np.floor(poly_cells[:, 0].min() - pad)), 0); r1 = min(int(np.ceil(poly_cells[:, 0].max() + pad)) + 1, shape[0])
    c0 = max(int(np.floor(poly_cells[:, 1].min() - pad)), 0); c1 = min(int(np.ceil(poly_cells[:, 1].max() + pad)) + 1, shape[1])
    return r0, r1, c0, c1


def shifted(Ub, dr, dc):
    """Ub shifted so out[r, c] = Ub[r + dr, c + dc] (invalid -> sentinel)"""
    out = np.full(Ub.shape, np.iinfo(np.int64).min // 4, np.int64)
    H, W = Ub.shape
    if abs(dr) >= H or abs(dc) >= W: return out
    rs = slice(max(0, -dr), min(H, H - dr)); cs = slice(max(0, -dc), min(W, W - dc))
    rd = slice(max(0, dr), min(H, H + dr)); cd = slice(max(0, dc), min(W, W + dc))
    out[rs, cs] = Ub[rd, cd]
    return out


def seed_mask(Ub, Hs, v1, v2):
    A, B, C = Hs; ok = np.ones(Ub.shape, bool)
    for v in (v1, v2, (v1[0] + v2[0], v1[1] + v2[1])):
        q = A * v[0] * v[0] + B * v[1] * v[1] + 2 * C * v[0] * v[1]
        assert q.denominator == 1
        # v = (vX, vY) = (col, row)
        s = shifted(Ub, v[1], v[0]) - 2 * Ub + shifted(Ub, -v[1], -v[0])
        ok &= (s == int(q))
    return ok


def patch_components(D, Hs, v1, v2, box, cand, max_comp=40, min_cells=1, min_dist=2):
    """components of exact formula agreement for Hessian Hs inside box; cand = seed mask in the box."""
    r0, r1, c0, c1 = box
    A, B, C = Hs
    d = 1
    for x in (A, B, C): d = lcm(d, x.denominator)
    Ub = D.U[r0:r1, c0:c1]
    rows = np.arange(r0, r1)[:, None] + D.y0 + 1; cols = np.arange(c0, c1)[None, :] + D.x0 + 1  # Y, X
    comps = []; covered = np.zeros(Ub.shape, bool)
    det = v1[0] * v2[1] - v1[1] * v2[0]
    # interior seeds: seed cell with all 4-neighbours seeds too
    dist = distance_transform_cdt(cand, metric="chessboard")
    pts = np.argwhere(dist >= min_dist)
    if len(pts) == 0: return comps, covered
    order = np.argsort(-dist[pts[:, 0], pts[:, 1]], kind="stable")
    attempts = 0
    for idx in order:
        sr, sc = pts[idx]
        if covered[sr, sc]: continue
        if len(comps) >= max_comp or attempts >= 4 * max_comp: break
        attempts += 1
        covered[max(sr - 2, 0):sr + 3, max(sc - 2, 0):sc + 3] = True   # never retry this neighbourhood
        SY, SX = rows[sr, 0], cols[0, sc]
        dX = cols - SX; dY = rows - SY
        # D*R(x) - D*R(s), D = 2d: 2d(U - U_s) - [x^T(dA... )x - s^T(.)s] with A2 = 2dA/2 = dA
        a2, b2, cc2 = int(A * d), int(B * d), int(C * d)
        # x^T (dA) x - s^T (dA) s = (x - s)^T dA (x + s)
        quad = a2 * dX * (cols + SX) + b2 * dY * (rows + SY) + cc2 * (dX * (rows + SY) + dY * (cols + SX))
        DR = 2 * d * (Ub - Ub[sr, sc]) - quad
        # lattice coordinates: n = Bm^{-1} (x - s), Bm = [v1 v2] (columns, (X, Y))
        N1 = v2[1] * dX - v2[0] * dY; N2 = -v1[1] * dX + v1[0] * dY
        if det < 0: N1, N2, dd = -N1, -N2, -det
        else: dd = det
        f1 = np.floor_divide(N1, dd); f2 = np.floor_divide(N2, dd)
        cid = np.mod(N1, dd) * dd + np.mod(N2, dd)
        # linear part on the lattice from the seed
        def at(vx, vy):
            rr, cc_ = sr + vy, sc + vx
            if not (0 <= rr < Ub.shape[0] and 0 <= cc_ < Ub.shape[1]): return None
            return DR[rr, cc_]
        g1, g2 = at(*v1), at(*v2)
        if g1 is None or g2 is None: continue
        base = DR - f1 * g1 - f2 * g2   # = T[cid] on the patch
        # coset table from cells near the seed (within the fundamental parallelogram neighbourhood)
        rad = int(abs(v1[0]) + abs(v1[1]) + abs(v2[0]) + abs(v2[1])) + 1
        win = (slice(max(sr - rad, 0), sr + rad + 1), slice(max(sc - rad, 0), sc + rad + 1))
        cw, bw = cid[win].ravel(), base[win].ravel()
        T = {}
        for c_, b_ in zip(cw.tolist(), bw.tolist()):
            T.setdefault(c_, {}); T[c_][b_] = T[c_].get(b_, 0) + 1
        if len(T) < dd: continue
        keys = np.array(list(T.keys())); vals = np.array([max(v.items(), key=lambda kv: kv[1])[0] for v in T.values()])
        lut = dict(zip(keys.tolist(), vals.tolist()))
        pred = np.vectorize(lut.get, otypes=[object])(cid) if False else None
        # vectorised lookup
        srt = np.argsort(keys); ks, vs = keys[srt], vals[srt]
        pos = np.searchsorted(ks, cid); pos = np.clip(pos, 0, len(ks) - 1)
        match = (ks[pos] == cid) & (vs[pos] == base)
        lab, n = label(match)
        l0 = lab[sr, sc]
        if l0 == 0: continue
        comp = lab == l0
        ncell = int(comp.sum())
        if ncell >= min_cells:
            comps.append(comp)
        covered |= comp
    return comps, covered


def analyse(D, a, b, side, min_size_cells=4.0, max_pieces=None, verbose=False, fill_cache=None):
    L = D.L
    pcs, z, worst = fill_cache if fill_cache else build(Fr(a), Fr(b), side, min_size=min_size_cells / L)
    Rpoly = region_outline(pcs, z)
    Rcells = np.array([D.to_cell(p) for p in Rpoly])
    shape = D.U.shape
    box = box_of(Rcells, 4, shape)
    r0, r1, c0, c1 = box
    rr, cc = np.mgrid[r0:r1, c0:c1]
    inR = Path(Rcells).contains_points(np.c_[rr.ravel(), cc.ravel()]).reshape(rr.shape)
    owner = np.full(rr.shape, -1, np.int32)        # piece id owning the cell (largest kept component wins)
    osize = np.zeros(rr.shape, np.int64)
    nown = np.zeros(rr.shape, np.int16)
    rec = []; masks = {}
    for p in (pcs[:max_pieces] if max_pieces else pcs):
        Hs = p.circ.hess()
        v1, v2, idx = period_lattice(*Hs)
        pmax = float(max(np.hypot(*v1), np.hypot(*v2)))
        if p.gen == 0:
            out = Rcells; pad = 40; ppath = None; size = np.inf; parea = np.nan
        else:
            out = np.array([D.to_cell(q) for q in patch_outline(p, pcs, z)])
            pad = 3 + pmax + 0.15 * np.ptp(out, 0).max()
            tri = np.array([D.to_cell(q) for q in p.contacts.values()])
            size = max(np.linalg.norm(tri[i] - tri[j]) for i in range(3) for j in range(i + 1, 3))
            parea = poly_area(out); ppath = Path(out)
        bx = box_of(out, pad, shape)
        if bx[1] <= bx[0] + 2 or bx[3] <= bx[2] + 2: continue
        if size < 0.5 * pmax:
            rec.append(dict(id=p.id, gen=p.gen, bend=int(p.circ.k), index=idx, pmax=pmax, size=float(size), parea=float(parea),
                            tested=False, cells=0, frac_pred=0.0, parents=list(p.parents)))
            continue
        Ub = D.U[bx[0]:bx[1], bx[2]:bx[3]]
        cand = seed_mask(Ub, Hs, v1, v2)
        comps, _ = patch_components(D, Hs, v1, v2, bx, cand)
        kept = []; rej_cells = 0
        allpts = None
        for comp in comps:
            pr = np.argwhere(comp) + [bx[0], bx[2]]
            if ppath is not None:
                fin = ppath.contains_points(pr, radius=2 + pmax).mean()
                fin = max(fin, ppath.contains_points(pr, radius=-(2 + pmax)).mean())   # orientation-agnostic
                if fin < 0.5: rej_cells += len(pr); continue
            kept.append(comp)
        if p.gen == 0 and kept:
            big = max(c.sum() for c in kept); kept = [c for c in kept if c.sum() >= 0.05 * big]
        cov = np.zeros(Ub.shape, bool)
        for c in kept: cov |= c
        cells = int(cov.sum())
        inside = frac_pred = off = val = np.nan
        if cells and ppath is not None:
            pr = np.argwhere(cov) + [bx[0], bx[2]]
            inside = float(max(ppath.contains_points(pr, radius=1.5).mean(), ppath.contains_points(pr, radius=-1.5).mean()))
            pin = ppath.contains_points(np.argwhere(np.ones(cov.shape, bool)) + [bx[0], bx[2]]).reshape(cov.shape)
            frac_pred = float((cov & pin).sum() / max(pin.sum(), 1))
            # continuum comparison: U - L^2 q(X/L, Y/L) on the patch, affine fit -> position offset in cells
            Y = pr[:, 0] + D.y0 + 1.0; X = pr[:, 1] + D.x0 + 1.0
            A_, B_, C_, gx, ge, r0_ = p.q
            xi, et = X / L, Y / L
            Qc = L * L * (A_ * xi * xi / 2 + B_ * et * et / 2 + C_ * xi * et + gx * xi + ge * et + r0_)
            dU = D.U[pr[:, 0], pr[:, 1]] - Qc
            if len(pr) >= 6:
                M = np.c_[np.ones(len(pr)), X - X.mean(), Y - Y.mean()]
                co = np.linalg.lstsq(M, dU, rcond=None)[0]
                Hm = np.array([[A_, C_], [C_, B_]])
                d = np.linalg.solve(Hm, co[1:])            # U ~ Q(x + d): grad mismatch = H d
                off = float(np.hypot(*d)); val = float(co[0] / L)
        sub = (slice(max(bx[0], r0) - r0, min(bx[1], r1) - r0), slice(max(bx[2], c0) - c0, min(bx[3], c1) - c0))
        csl = (slice(max(bx[0], r0) - bx[0], min(bx[1], r1) - bx[0]), slice(max(bx[2], c0) - bx[2], min(bx[3], c1) - bx[2]))
        flat = []
        for c in kept:
            cs = c[csl]; n = int(c.sum())
            rr_, cc_ = np.nonzero(cs); flat.append(((rr_ + sub[0].start) * (c1 - c0) + cc_ + sub[1].start).astype(np.int32))
            o = owner[sub]; s_ = osize[sub]
            upd = cs & (n > s_)
            o[upd] = p.id; s_[upd] = n
            nown[sub] += cs
        rec.append(dict(id=p.id, gen=p.gen, bend=int(p.circ.k), hess=[str(x) for x in Hs], period=[v1, v2], index=idx,
                        pmax=pmax, size=float(size), parea=float(parea), ncomp=len(kept), cells=cells,
                        comp_sizes=sorted([int(c.sum()) for c in kept], reverse=True)[:8], rejected_cells=rej_cells,
                        inside=inside, frac_pred=frac_pred, offset_cells=off, value_offset_overL=val,
                        parents=list(p.parents), tested=True))
        masks[p.id] = np.concatenate(flat) if flat else np.zeros(0, np.int32)
        if verbose and p.gen <= 2:
            r = rec[-1]
            print(r["id"], p.gen, r["bend"], f"size {size:.1f} parea {parea:.0f} cells {cells} ncomp {len(kept)} rej {rej_cells} "
                  f"inside {inside:.3f} fracpred {frac_pred:.3f} off {off:.2f} val {val:.3f}", flush=True)
    regcells = int(inR.sum())
    res = inR & (owner < 0)
    nf = nown.ravel(); inRf = inR.ravel()
    for r in rec:
        mk = masks.get(r["id"])
        if mk is None or len(mk) == 0: r["unique_cells"] = 0; r["cells_inR"] = 0; continue
        r["unique_cells"] = int((nf[mk] == 1).sum()); r["cells_inR"] = int(inRf[mk].sum())
    return dict(W=D.W, gap=[str(a), str(b)], side=side, region_cells=regcells, residue_cells=int(res.sum()),
                pieces=rec, worst_check=worst), dict(inR=inR, owner=owner, nown=nown, box=np.array(box))


if __name__ == "__main__":
    W = int(sys.argv[1]); a, b, side = Fr(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4]
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    t = time.time()
    res, maps = analyse(D, a, b, side, verbose=True)
    print("time", time.time() - t, "region", res["region_cells"], "residue", res["residue_cells"], res["residue_cells"] / res["region_cells"])
    tag = f"{side}{a}_{b}_W{W}".replace("/", "o")
    json.dump(res, open(os.path.join(work, f"det_{tag}.json"), "w"))
    np.savez_compressed(os.path.join(work, f"map_{tag}.npz"), **{k: v for k, v in maps.items()})
