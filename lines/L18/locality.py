"""Locality test (task 3).

Region Omega = the fill region of an interstice (i, j, k) of a gap fill: the curvilinear triangle bounded by the arcs of
the three pieces between their mutual contacts (for the root interstice: the whole gap fill region). Boundary layer
= free-cell 4-neighbours outside Omega (the least-action problem only sees this one-cell layer). Modes:
  exact      U* on the layer                                    (must reproduce U*: proof in NOTES sec. 3)
  formula    on each layer cell, the exact integer patch formula (quadratic + linear + periodic, learnt from the data
             deep inside the nearest sub-patch) of the bounding piece the cell is assigned to (nearest arc)
  continuum  round(L^2 q_i(x/L) + c0), q_i the continuum quadratic of the assigned piece, c0 one global constant
             (median of U* - L^2 q on the layer)
Then the least integer V on Omega with Lap V <= 3 (lsolve.c, from the lower bound floor(Poisson_3) - 1) is compared
with U* cell by cell.
Usage: python3 locality.py W a b side path   (path = string of child choices from the root interstice, e.g. "" or "0"
or "12": child t of interstice (i, j, k) with gasket G is (G, i, j), (G, j, k), (G, i, k) for t = 0, 1, 2)."""
import os, sys, json, subprocess, time
from fractions import Fraction as Fr
from math import gcd
import numpy as np
from scipy.ndimage import label, distance_transform_edt, binary_dilation
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build, arc, meet, ang, cvec  # noqa
from detect import Data, seed_mask, shifted  # noqa
from lattice import period_lattice  # noqa

LSOLVE = os.environ.get("L18_LSOLVE", os.path.join(os.environ.get("L18_WORK", "."), "..", "bin", "lsolve"))


def lcm(a, b): return a * b // gcd(a, b)


def interstice(pcs, z, path):
    """walk from the root interstice: returns the three piece ids (i, j, k) of the chosen interstice"""
    P = pcs[:3]; tri = (P[0].id, P[1].id, P[2].id)
    kids = {}
    for p in pcs[3:]: kids[frozenset(p.parents)] = p
    for t in path:
        G = kids[frozenset(tri)]
        i, j, k = G.parents
        tri = [(G.id, i, j), (G.id, j, k), (G.id, i, k)][int(t)]
    return tri


def interstice_outline(pcs, z, tri, depth=7):
    pts, lab = [], []
    for s in range(3):
        i, j, k = tri[s], tri[(s + 1) % 3], tri[(s + 2) % 3]
        # arc of piece j from z_ij to z_jk
        zi, zk = z[(i, j)], z[(j, k)]
        Cj = cvec(pcs[j].circ)
        c = meet(zi, ang(cvec(pcs[i].circ) - Cj) / 2, zk, ang(cvec(pcs[k].circ) - Cj) / 2)
        a = arc(zi, c, zk, depth)[:-1]
        pts += a; lab += [j] * len(a)
    return np.array(pts), np.array(lab)


class Formula:
    """exact patch formula learnt at a seed cell (crop coords); predict(rows, cols) -> int64 U (or None)."""
    def __init__(self, D, Hs, v1, v2, sr, sc):
        A, B, C = Hs; d = 1
        for x in (A, B, C): d = lcm(d, x.denominator)
        self.d, self.a2, self.b2, self.c2 = d, int(A * d), int(B * d), int(C * d)
        self.v1, self.v2 = v1, v2; self.D = D
        self.sr, self.sc = sr, sc
        self.SY, self.SX = sr + D.y0 + 1, sc + D.x0 + 1; self.Us = int(D.U[sr, sc])
        det = v1[0] * v2[1] - v1[1] * v2[0]; self.sgn = 1 if det > 0 else -1; self.dd = abs(det)
        rad = int(abs(v1[0]) + abs(v1[1]) + abs(v2[0]) + abs(v2[1])) + 1
        r0, r1, c0, c1 = sr - rad, sr + rad + 1, sc - rad, sc + rad + 1
        rr, cc = np.mgrid[r0:r1, c0:c1]
        DR = self._DR(rr, cc, D.U[r0:r1, c0:c1])
        f1, f2, cid = self._coords(rr, cc)
        g1 = self._DR(np.array([[sr + v1[1]]]), np.array([[sc + v1[0]]]), D.U[sr + v1[1], sc + v1[0]][None, None])[0, 0]
        g2 = self._DR(np.array([[sr + v2[1]]]), np.array([[sc + v2[0]]]), D.U[sr + v2[1], sc + v2[0]][None, None])[0, 0]
        self.g1, self.g2 = int(g1), int(g2)
        base = DR - f1 * self.g1 - f2 * self.g2
        T = {}
        for c_, b_ in zip(cid.ravel().tolist(), base.ravel().tolist()):
            T.setdefault(c_, {}); T[c_][b_] = T[c_].get(b_, 0) + 1
        self.T = {k: max(v.items(), key=lambda kv: kv[1])[0] for k, v in T.items()}
        self.complete = len(self.T) == self.dd
    def _DR(self, rr, cc, U):
        Y = rr + self.D.y0 + 1; X = cc + self.D.x0 + 1; dX = X - self.SX; dY = Y - self.SY
        quad = self.a2 * dX * (X + self.SX) + self.b2 * dY * (Y + self.SY) + self.c2 * (dX * (Y + self.SY) + dY * (X + self.SX))
        return 2 * self.d * (U - self.Us) - quad, quad
    def _coords(self, rr, cc):
        dX = cc - self.sc; dY = rr - self.sr; v1, v2 = self.v1, self.v2
        N1 = self.sgn * (v2[1] * dX - v2[0] * dY); N2 = self.sgn * (-v1[1] * dX + v1[0] * dY)
        return np.floor_divide(N1, self.dd), np.floor_divide(N2, self.dd), np.mod(N1, self.dd) * self.dd + np.mod(N2, self.dd)
    def predict(self, rr, cc):
        f1, f2, cid = self._coords(rr, cc)
        base = np.array([self.T.get(c, np.nan) for c in cid.ravel().tolist()], dtype=object).reshape(cid.shape)
        Y = rr + self.D.y0 + 1; X = cc + self.D.x0 + 1; dX = X - self.SX; dY = Y - self.SY
        quad = self.a2 * dX * (X + self.SX) + self.b2 * dY * (Y + self.SY) + self.c2 * (dX * (Y + self.SY) + dY * (X + self.SX))
        out = np.zeros(cid.shape, np.int64); ok = np.ones(cid.shape, bool)
        for idx in np.ndindex(cid.shape):
            b_ = base[idx]
            if b_ is None or (isinstance(b_, float) and np.isnan(b_)): ok[idx] = False; continue
            num = int(b_) + int(f1[idx]) * self.g1 + int(f2[idx]) * self.g2 + int(quad[idx])
            if num % (2 * self.d): ok[idx] = False; continue
            out[idx] = num // (2 * self.d) + self.Us
        return out, ok


# patch the _DR helper used in __init__ (returns DR only there)
_orig = Formula._DR
def _DR_only(self, rr, cc, U): return _orig(self, rr, cc, U)[0]
Formula._DR = _DR_only


def lower_bound(mask, Bfix):
    """floor(phi) - 1, Lap phi = 3 on mask cells, phi = Bfix elsewhere (only neighbours used)."""
    H, W = mask.shape; idx = -np.ones(mask.shape, np.int64); fr = np.argwhere(mask); n = len(fr)
    idx[mask] = np.arange(n)
    rows, cols, vals = [], [], []; rhs = np.full(n, 3.0)
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb = fr + [dr, dc]; j = idx[nb[:, 0], nb[:, 1]]; inside = j >= 0
        rows.append(np.arange(n)[inside]); cols.append(j[inside]); vals.append(np.ones(inside.sum()))
        rhs[~inside] -= Bfix[nb[~inside, 0], nb[~inside, 1]]
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(-4 * np.ones(n))
    A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsr()
    phi = spsolve(A, rhs)
    V0 = Bfix.copy(); V0[mask] = np.floor(phi).astype(np.int64) - 1
    return V0


def lsolve(V0, mask):
    H, W = V0.shape
    inp = np.array([H, W], np.int32).tobytes() + V0.astype(np.int64).tobytes() + mask.astype(np.uint8).tobytes()
    r = subprocess.run([LSOLVE], input=inp, capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int64).reshape(H, W).copy(), r.stderr.decode().strip()


def run(W, a, b, side, path, work, modes=("exact", "formula", "continuum", "contaffine"), cusp_idx=None, sib=None):
    D = Data(os.path.join(work, f"U{W}.npz")); L = D.L
    pcs, z, _ = build(Fr(a), Fr(b), side, min_size=max(40, 1) / L)
    tri = interstice(pcs, z, path)
    out, lab = interstice_outline(pcs, z, tri)
    oc = np.array([D.to_cell(p) for p in out])
    pad_ = 6 + max(0, -int(os.environ.get('L18_ERODE', '0')))
    r0, r1 = int(oc[:, 0].min()) - pad_, int(oc[:, 0].max()) + pad_ + 1; c0, c1 = int(oc[:, 1].min()) - pad_, int(oc[:, 1].max()) + pad_ + 1
    rr, cc = np.mgrid[r0:r1, c0:c1]
    mask = Path(oc).contains_points(np.c_[rr.ravel(), cc.ravel()]).reshape(rr.shape)
    mask[[0, -1], :] = False; mask[:, [0, -1]] = False
    ERODE = int(os.environ.get("L18_ERODE", "0"))
    if ERODE < 0:   # grow the region outward into the bounding patches (layer moves away from the arcs)
        mask = binary_dilation(mask, iterations=-ERODE); mask[[0, -1], :] = False; mask[:, [0, -1]] = False
    elif ERODE:
        from scipy.ndimage import binary_erosion
        mask = binary_erosion(mask, iterations=ERODE)
        lab_, n_ = label(mask)                       # keep the largest piece (erosion can cut the cusps off)
        if n_ > 1: mask = lab_ == (np.bincount(lab_.ravel())[1:].argmax() + 1)
    layer = binary_dilation(mask) & ~mask
    Uex = D.U[r0:r1, c0:c1].astype(np.int64)
    # assign layer cells to the nearest arc's piece
    lc = np.argwhere(layer)
    dd = ((lc[:, None, :] - (oc[None, :, :] - [r0, c0])) ** 2).sum(-1)
    owner = lab[dd.argmin(1)]
    res = dict(W=W, gap=[str(a), str(b)], side=side, path=path, erode=int(os.environ.get("L18_ERODE", "0")), pieces=[int(t) for t in tri],
               hess=[[str(x) for x in pcs[t].circ.hess()] for t in tri], cells=int(mask.sum()), layer=int(layer.sum()),
               size_cells=float(np.ptp(oc, 0).max()))
    maps = {}
    corners = np.array([D.to_cell(z[(tri[s_], tri[(s_ + 1) % 3])]) for s_ in range(3)]) - [r0, c0]
    lcd = np.sqrt(((lc[:, None, :] - corners[None]) ** 2).sum(-1)).min(1)   # layer cell -> nearest corner contact
    Bform = None
    for mode in modes:
        B = Uex.copy()
        if mode.startswith("fexact") or mode.startswith("fsib"):
            # formula data, but layer cells within rc of corner cusp_idx from U* (fexact) or from a sibling solve (fsib)
            rc = float(mode.split("_")[1]); B = Bform.copy()
            dcu = np.sqrt(((lc - corners[cusp_idx]) ** 2).sum(1))
            near = lc[dcu <= rc]
            if mode.startswith("fexact"):
                B[near[:, 0], near[:, 1]] = Uex[near[:, 0], near[:, 1]]
            else:
                Vs, sr0, sc0, cov = sib
                gr, gc = near[:, 0] + r0 - sr0, near[:, 1] + c0 - sc0
                inside = (gr >= 0) & (gr < Vs.shape[0]) & (gc >= 0) & (gc < Vs.shape[1])
                inside[inside] &= cov[gr[inside], gc[inside]]
                B[near[inside, 0], near[inside, 1]] = Vs[gr[inside], gc[inside]]
                res[f"{mode}_cells_from_sibling"] = int(inside.sum()); res[f"{mode}_cells_near"] = int(len(near))
            res[f"{mode}_layer_mismatch"] = int((B[layer] != Uex[layer]).sum())
        if mode.startswith("fcusp"):
            rc = float(mode[5:]); B = Bform.copy()
            near = lc[lcd <= rc]; B[near[:, 0], near[:, 1]] = Uex[near[:, 0], near[:, 1]]
            res[f"{mode}_layer_mismatch"] = int((B[layer] != Uex[layer]).sum())
        if mode in ("formula", "continuum", "contaffine"):
            B[layer] = 0
            for t in tri:
                sel = owner == t
                if not sel.any(): continue
                p = pcs[t]; Hs = p.circ.hess(); v1, v2, idx = period_lattice(*Hs)
                cells = lc[sel]
                if mode in ("continuum", "contaffine"):
                    Y = cells[:, 0] + r0 + D.y0 + 1.0; X = cells[:, 1] + c0 + D.x0 + 1.0
                    A_, B_, C_, gx, ge, q0 = p.q; xi, et = X / L, Y / L
                    Q = L * L * (A_ * xi * xi / 2 + B_ * et * et / 2 + C_ * xi * et + gx * xi + ge * et + q0)
                    if mode == "contaffine":
                        # best affine correction per piece, fitted to U* on this piece's layer cells (3 parameters)
                        M = np.c_[np.ones(len(X)), X - X.mean(), Y - Y.mean()]
                        co = np.linalg.lstsq(M, Uex[cells[:, 0], cells[:, 1]] - Q, rcond=None)[0]
                        B[cells[:, 0], cells[:, 1]] = np.round(Q + M @ co).astype(np.int64)
                    else:
                        B[cells[:, 0], cells[:, 1]] = np.floor(Q).astype(np.int64)  # constant fixed below
                    continue
                # formula: seeds = deep cells of this piece's exact seed mask in a box around the layer cells
                pad = int(4 * max(np.hypot(*v1), np.hypot(*v2))) + 8
                gr0, gr1 = max(cells[:, 0].min() + r0 - pad, 0), min(cells[:, 0].max() + r0 + pad, D.U.shape[0])
                gc0, gc1 = max(cells[:, 1].min() + c0 - pad, 0), min(cells[:, 1].max() + c0 + pad, D.U.shape[1])
                cand = seed_mask(D.U[gr0:gr1, gc0:gc1], Hs, v1, v2)
                from scipy.ndimage import distance_transform_cdt
                dist = distance_transform_cdt(cand, metric="chessboard")
                comp, n = label(dist >= 2)
                if n == 0:
                    res.setdefault("formula_missing", []).append(int(t)); continue
                # nearest deep component for each layer cell, seed = deepest cell of that component
                _, (ir, ic) = distance_transform_edt(comp == 0, return_indices=True)
                cg = cells + [r0 - gr0, c0 - gc0]
                inbox = (cg[:, 0] >= 0) & (cg[:, 0] < comp.shape[0]) & (cg[:, 1] >= 0) & (cg[:, 1] < comp.shape[1])
                cgc = np.clip(cg, 0, np.array(comp.shape) - 1)
                which = comp[ir[cgc[:, 0], cgc[:, 1]], ic[cgc[:, 0], cgc[:, 1]]]
                for cid_ in np.unique(which):
                    m_ = np.argwhere((comp == cid_) & (dist == dist[comp == cid_].max()))[0]
                    F = Formula(D, Hs, v1, v2, m_[0] + gr0, m_[1] + gc0)
                    s2 = which == cid_
                    vals, ok = F.predict(cells[s2, 0] + r0, cells[s2, 1] + c0)
                    if not ok.all(): res.setdefault("formula_incomplete", 0); res["formula_incomplete"] += int((~ok).sum())
                    vals[~ok] = Uex[cells[s2, 0][~ok], cells[s2, 1][~ok]]
                    B[cells[s2, 0], cells[s2, 1]] = vals
            if mode == "continuum":
                c0f = np.median(Uex[layer] - B[layer]); B[layer] += int(np.round(c0f)); res["continuum_c0"] = float(c0f)
            res[f"{mode}_layer_mismatch"] = int((B[layer] != Uex[layer]).sum())
            maps[mode + "_layer_bad"] = layer & (B != Uex)
            mm = B[lc[:, 0], lc[:, 1]] != Uex[lc[:, 0], lc[:, 1]]
            res[f"{mode}_layer_mismatch_corner_dist_q50_max"] = [float(np.median(lcd[mm])), float(lcd[mm].max())] if mm.any() else None
            if mode == "formula": Bform = B.copy()
            res[f"{mode}_layer_maxdev"] = int(np.abs(B[layer] - Uex[layer]).max())
        V0 = lower_bound(mask, B)
        t = time.time(); V, log = lsolve(V0, mask)
        maps[mode + "_V"] = V
        diff = (V != Uex) & mask
        res[f"{mode}_wrong"] = int(diff.sum()); res[f"{mode}_wrong_frac"] = float(diff.sum() / mask.sum())
        res[f"{mode}_maxdev"] = int(np.abs(V - Uex)[mask].max()); res[f"{mode}_time"] = time.time() - t
        # where: distance of wrong cells from the layer
        dl = distance_transform_edt(~layer)
        if diff.any():
            res[f"{mode}_wrong_dist_q50_q90_max"] = [float(np.quantile(dl[diff], q)) for q in (0.5, 0.9)] + [float(dl[diff].max())]
        # sandpile comparison: e_V = Lap V vs e on interior cells (all 4 neighbours free)
        P_ = np.pad(np.where(mask | layer, V - Uex, 0), 1)
        lapd = P_[:-2, 1:-1] + P_[2:, 1:-1] + P_[1:-1, :-2] + P_[1:-1, 2:] - 4 * P_[1:-1, 1:-1]
        ewrong = (lapd != 0) & mask
        res[f"{mode}_e_wrong"] = int(ewrong.sum()); res[f"{mode}_e_wrong_frac"] = float(ewrong.sum() / mask.sum())
        if ewrong.any():
            res[f"{mode}_e_wrong_dist_q50_q90_max"] = [float(np.quantile(dl[ewrong], q)) for q in (0.5, 0.9)] + [float(dl[ewrong].max())]
            for dcut in (2, 5, 10):
                res[f"{mode}_e_wrong_within{dcut}"] = float((ewrong & (dl <= dcut)).sum() / ewrong.sum())
        vals, cnt = np.unique((V - Uex)[mask], return_counts=True)
        res[f"{mode}_dV_values"] = [[int(v), int(c)] for v, c in sorted(zip(vals, cnt), key=lambda t: -t[1])[:6]]
        maps[mode] = diff; maps[mode + "_ewrong"] = ewrong
        maps[mode + "_dV"] = np.where(mask, V - Uex, 0).astype(np.int32)
    maps["mask"] = mask; maps["layer"] = layer
    res["r0"], res["c0"] = int(r0), int(c0)
    maps["corners"] = corners
    return res, maps


if __name__ == "__main__":
    W = int(sys.argv[1]); a, b, side = sys.argv[2], sys.argv[3], sys.argv[4]; path = sys.argv[5] if len(sys.argv) > 5 else ""
    work = os.environ.get("L18_WORK", ".")
    res, maps = run(W, a, b, side, path, work)
    print(json.dumps(res))
    tag = f"loc_{side}{a}_{b}_{path or 'root'}_W{W}".replace("/", "o") + (f"_e{os.environ['L18_ERODE']}" if os.environ.get("L18_ERODE", "0") != "0" else "")
    json.dump(res, open(os.path.join(work, tag + ".json"), "w"))
    np.savez_compressed(os.path.join(work, tag + ".npz"), **maps)
