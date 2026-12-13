"""E1/E2/E3: piece-level system with domains from the exact patch geometry (union of each piece's sub-patches,
eroded or dilated by e cells), integer data UNKNOWN: every version (lattice translate t, integer linear part m) whose
linear part lies within K of a sub-patch's, constant k_v free; all other cells free. Least solution from the proved
lower bound ceil(u_R); compare with U* cell for cell and version by version.
usage: python exp_oracle.py W [--K 2] [--e 0] [--minpiece 200]
"""
import sys, time, argparse, json
import numpy as np
from scipy.ndimage import binary_erosion, binary_dilation, binary_closing, binary_fill_holes
from common29 import load_identity
from seg29 import segment_U
from catalog import Canon, group_pieces
from pieces import System, real_lower_bound


def run(W, K=2, e=0, minpiece=200, H=None, close=0, log=print):
    t0 = time.time()
    eq, U, H, src = load_identity(W, H)
    Hq, Wq = U.shape
    pats, owner, Ue = segment_U(U, W, H, M=24)
    shapeE = Ue.shape
    pcs = group_pieces(pats, shapeE)
    Sy = System(W, H, Hq, Wq)
    dom_union = np.zeros((Hq, Wq), bool)
    info = []
    Uf = U.ravel()
    for pi, pc in enumerate(pcs):
        m = np.zeros(shapeE, bool)
        for P in pc["patches"]: m[P.ys, P.xs] = True
        if close: m = binary_fill_holes(binary_closing(m, iterations=close))
        if e > 0: m = binary_erosion(m, iterations=e)
        elif e < 0: m = binary_dilation(m, iterations=-e)
        m = m[:Hq, :Wq]
        if m.sum() < minpiece: continue
        ys, xs = np.nonzero(m)
        cells = ys * Wq + xs
        X, Y = xs + 1, ys + 1
        C = Canon(pc["patches"][0])
        refs = [P.beta for P in pc["patches"]]
        vers = C.versions(refs, K)
        truth = {tuple(P.beta): P for P in pc["patches"]}
        for (tx, ty, mx, my, bx, by) in vers:
            F = C.eval_version(X, Y, tx, ty, mx, my)
            Sy.add_version(cells, F, tag=(pi, (bx, by)))
        dom_union |= m
        info.append(dict(piece=pi, A=[str(a) for a in pc["A"]], cells=int(m.sum()), nsub=len(pc["patches"]),
                         nver=len(vers)))
    Sy.R = ~dom_union.ravel()
    Sy.finalize()
    lb = real_lower_bound(W, H, Hq, Wq)
    k0 = np.array([np.max(lb[c] - F) for c, F in zip(Sy.ver_cells, Sy.ver_F)], np.int64)
    t1 = time.time()
    k, g, it = Sy.solve_c(k0, lb)
    G = Sy.G(k, g)
    diff = G != Uf
    # which versions attain the min somewhere (on a cell where no free cell is lower)
    att = np.zeros(Sy.nv, bool); natt = np.zeros(Sy.nv, np.int64)
    for v in range(Sy.nv):
        a = (k[v] + Sy.ver_F[v]) == G[Sy.ver_cells[v]]
        natt[v] = a.sum(); att[v] = a.any()
    # compare attained versions with the truth: on every attained cell, is U* equal? (exactness on those cells)
    vexact = np.array([np.array_equal((k[v] + Sy.ver_F[v])[(k[v] + Sy.ver_F[v]) == G[Sy.ver_cells[v]]],
                                      Uf[Sy.ver_cells[v]][(k[v] + Sy.ver_F[v]) == G[Sy.ver_cells[v]]]) for v in range(Sy.nv)])
    # truth versions: true sub-patch betas; did the least solution produce them with the true constant?
    # piece integers: every true sub-patch (in the quarter, >= minpiece cells) must be reproduced on its cells by a
    # version with the same linear part (then also the same constant, since the values agree)
    rec = 0; tot = 0; reccells = 0; totcells = 0
    for pc in pcs:
        for P in pc["patches"]:
            q = (P.ys < Hq) & (P.xs < Wq)
            if q.sum() < 20: continue
            cells = P.ys[q] * Wq + P.xs[q]
            tot += 1; totcells += len(cells)
            if np.array_equal(G[cells], Uf[cells]): rec += 1; reccells += len(cells)
    crease = np.zeros(Sy.n, bool)
    res0 = dict(subpatches=tot, subpatches_exact=rec, subpatch_cells=totcells, subpatch_cells_exact=reccells,
                wrong_in_domains=int((diff & ~Sy.R).sum()), wrong_free=int((diff & Sy.R).sum()))
    res = dict(W=W, H=H, src=src, K=K, erosion=e, pieces=len(info), versions=int(Sy.nv),
               dom_cells=int(dom_union.sum()), free_cells=int(Sy.R.sum()), cells=int(Sy.n),
               iterations=int(it), seconds=round(time.time() - t1, 1),
               cells_wrong=int(diff.sum()), max_over=int((G - Uf).max()), min_over=int((G - Uf).min()),
               versions_attaining=int(att.sum()), close=close, **res0)
    log(json.dumps(res))
    return res, Sy, k, g, G, U, info


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("--K", type=float, default=2); ap.add_argument("--e", type=int, default=0)
    ap.add_argument("--minpiece", type=int, default=200); ap.add_argument("--close", type=int, default=0)
    o = ap.parse_args()
    run(o.W, o.K, o.e, o.minpiece, close=o.close)
