"""Emit the piece data of the least solution at width W (default 600, brute-force verified), for L30.

Runs the non-oracle system (continuum domains eroded by delta, window K around the continuum slope), solves it from the
proved lower bound, checks the result cell for cell against the verified identity, and writes
  data/w{W}_pieces.json  one record per version that attains the least solution on >= 1 cell (see data/README.md)
  data/w{W}_owner.npz    quarter map: index into the record list of the version attaining G (-1: only a free cell
                         attains it, i.e. the cell is not reproduced by any piece formula)
usage: python emit.py [W] [--delta 3] [--K 2]
"""
import os, sys, json, argparse
from fractions import Fraction as Fr
import numpy as np
from common29 import load_identity
from prep import segmentation
from cont29 import continuum
from exp_cont import build, catalogue
from psys import real_lower_bound
from catalog import Canon
import segment as S

HERE = os.path.dirname(os.path.abspath(__file__))


def exact_form(C, tx, ty, mx, my, k):
    """exact (A, beta, gamma, p) of F(X, Y) = F0(X - tx, Y - ty) + mx X + my Y + k, in absolute coordinates."""
    a, b, d = C.lat
    R = 6 * max(a, d) + 40
    rows, cols = np.mgrid[0:R, 0:R]
    X = cols + 1; Y = rows + 1     # array index = true (row, col): the data come out in absolute coordinates
    box = C.eval_version(X.ravel(), Y.ravel(), tx, ty, mx, my).reshape(R, R) + k
    A, beta, gamma, p = S.exact_data(box, R // 2, R // 2, a, b, d)
    return A, beta, gamma, p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int, nargs="?", default=600); ap.add_argument("--delta", type=int, default=3)
    ap.add_argument("--K", type=float, default=2); ap.add_argument("--minpiece", type=int, default=200)
    o = ap.parse_args()
    W = o.W
    eq, U, H, src = load_identity(W)
    Hq, Wq = U.shape
    sg = segmentation(W); cat = catalogue(sg["pats"])
    cont = continuum(W, H)
    Sy, dom, st = build(W, U, H, cont, cat, o.delta, o.K, o.minpiece)
    lb = real_lower_bound(W, H, Hq, Wq)
    k, g, it = Sy.solve_c(Sy.kmax(lb), lb)
    G = Sy.G(k, g)
    wrong = int((G != U.ravel()).sum())
    VG = Sy.versions_min(k)
    owner = np.full(Sy.n, -1, np.int64)
    att_cells = {}
    for gi, (cl, F) in enumerate(Sy.groups):
        v0 = Sy.gfirst[gi]
        for j in range(len(F)):
            a = ((k[v0 + j] + F[j]) == VG[cl]) & (VG[cl] == G[cl])
            if a.any():
                att_cells[v0 + j] = cl[a]
    # each cell goes to the attaining version with the largest attained set; keep versions owning >= 1 cell
    vs_sorted = sorted(att_cells, key=lambda v: -len(att_cells[v]))
    for v in vs_sorted:
        cl = att_cells[v]
        owner[cl] = np.where(owner[cl] < 0, v, owner[cl])
    owners = [v for v in vs_sorted if (owner == v).any()]
    remap = {v: i for i, v in enumerate(owners)}
    recs = []
    for v in owners:
        pid, bxy, A = Sy.ver_tag[v]
        P = cat[tuple(float(x) for x in A)]
        C = Canon(P)
        sel = [t for t in C.versions([bxy], 0) if (t[4], t[5]) == tuple(bxy)]
        tx, ty, mx, my, bx, by = sel[0]
        A_, beta, gamma, p = exact_form(C, tx, ty, mx, my, int(k[v]))
        cl = np.nonzero(owner == v)[0]
        ys, xs = np.divmod(cl, Wq)
        aa, bb, cc = A_
        recs.append(dict(id=len(recs), A=[str(aa), str(bb), str(cc)], circle_radius=str(aa + bb - 2),
                         circle_centre=[str(aa - bb), str(2 * cc)], lattice_hnf=list(C.lat),
                         beta=[str(beta[0]), str(beta[1])], gamma=str(gamma),
                         p={f"{i},{j}": str(val) for (i, j), val in sorted(p.items())},
                         cells_attained=int(len(att_cells[v])), cells_owned=int(len(cl)),
                         bbox_rowcol=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
                         continuum_piece=[float(x) for x in cont["plist"][pid]]))
    owner = np.array([remap.get(int(v), -1) if v >= 0 else -1 for v in owner], np.int64)
    # check: the records alone reproduce U* on every owned cell
    chk = 0
    for r in recs:
        pass
    Xg = np.arange(Wq) + 1; Yg = np.arange(Hq) + 1
    ok_cells = 0
    for r in recs:
        cells = np.nonzero(owner == r["id"])[0]
        ys, xs = np.divmod(cells, Wq)
        A = [Fr(x) for x in r["A"]]; be = [Fr(x) for x in r["beta"]]; ga = Fr(r["gamma"])
        a_, b_, d_ = r["lattice_hnf"]
        pp = {tuple(map(int, kk.split(","))): Fr(vv) for kk, vv in r["p"].items()}
        for y, x in zip(ys, xs):
            X, Y = int(x) + 1, int(y) + 1
            val = A[0] * X * X / 2 + A[2] * X * Y + A[1] * Y * Y / 2 + be[0] * X + be[1] * Y + ga + pp[S.residue(int(y), int(x), a_, b_, d_)]
            assert val == U[y, x], (r["id"], y, x, val, U[y, x])
            ok_cells += 1
    # switch row: last row where U* differs from the band X(X - L)
    L_ = W + 1
    B = (np.arange(Wq) + 1) * (np.arange(Wq) + 1 - L_)
    c = int(np.nonzero((U != B[None, :]).any(1))[0].max()) + 1   # 1-based Y of the last non-band row
    meta = dict(W=W, H=H, source=src, delta=o.delta, K=o.K, iterations=int(it), solved_wrong_cells=wrong,
                quarter_shape=[Hq, Wq], c_last_nonband_row_Y=c, versions_in_system=int(Sy.nv), records=len(recs),
                cells_owned_by_records=int((owner >= 0).sum()), cells_free_only=int((owner < 0).sum()),
                spot_checked_cells=ok_cells)
    json.dump(dict(meta=meta, pieces=recs), open(os.path.join(HERE, "data", f"w{W}_pieces.json"), "w"), indent=0)
    np.savez_compressed(os.path.join(HERE, "data", f"w{W}_owner.npz"), owner=owner.reshape(Hq, Wq).astype(np.int16))
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
