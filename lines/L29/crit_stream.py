"""Streaming exactness criterion (Theorem 3) for the continuum-domain system at large W, without holding the system in
memory: each piece's version group is built, its constants c_v = max_D (U* - F_v) and its contribution to
min_v (F_v + c_v) are taken, and it is discarded. By Theorem 3, "criterion_fail_cells == 0" certifies that the least
solution of the system IS the identity, and then every version constant equals c_v.
Also scores the piece integers: a true sub-patch (segmentation of U*) counts as determined if a version with its Hessian
and linear part reproduces U* (at its least constant c_v) on at least one of its cells.
usage: python crit_stream.py W [--K 2.5] [--delta 0] [--block 0] [--minpiece 500]
"""
import sys, json, time, argparse
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity
from prep import segmentation
from cont29 import continuum
from exp_cont import catalogue, match
from catalog import Canon

INF = np.int64(1) << 60


def run(W, K, delta, block, minpiece, catW=None, gencat=None, log=print):
    t0 = time.time()
    eq, U, H, src = load_identity(W)
    Hq, Wq = U.shape
    Uf = U.ravel()
    sg = segmentation(W); pats = sg["pats"]; cat = catalogue(segmentation(catW)["pats"] if catW else pats)
    gen_used = None
    if gencat:
        import pickle
        from types import SimpleNamespace
        data_cat = cat
        cat = {tuple(float(x) for x in A): SimpleNamespace(**P) for A, P in pickle.load(open(gencat, "rb")).items()}
        gen_used = dict(generated=len(cat), from_data=0, from_data_hessians=[])
        for k_, P in data_cat.items():
            if k_ not in cat:
                cat[k_] = P; gen_used["from_data"] += 1
    cont = continuum(W, H); PID = cont["PID"]; plist = cont["plist"]
    L_ = W + 1
    # true sub-patches by (A, beta) -> quarter cells
    truth = {}
    for P in pats:
        q = (P.ys < Hq) & (P.xs < Wq)
        if q.sum() < 20: continue
        truth.setdefault((tuple(P.A), tuple(P.beta)), []).append(P.ys[q].astype(np.int64) * Wq + P.xs[q])
    det = set()
    Emin = np.full(Hq * Wq, INF, np.int64)
    dom = np.zeros(Hq * Wq, bool)
    flat = PID.ravel()
    order = np.argsort(flat, kind="stable"); fs = flat[order]
    starts = np.searchsorted(fs, np.arange(len(plist))); ends = np.searchsorted(fs, np.arange(len(plist)), "right")
    npairs = 0; nver = 0; npieces = 0
    for pid in range(len(plist)):
        n = ends[pid] - starts[pid]
        if n < minpiece: continue
        p = plist[pid]
        P = match(cat, (p[0], p[1], p[2]))
        if P is None: continue
        cells = np.sort(order[starts[pid]:ends[pid]])
        if delta > 0:
            ys, xs = np.divmod(cells, Wq)
            y0, x0 = ys.min(), xs.min()
            m = np.zeros((ys.max() - y0 + 1 + 2, xs.max() - x0 + 1 + 2), bool)
            m[ys - y0 + 1, xs - x0 + 1] = True
            m = binary_erosion(m, iterations=delta)
            yy, xx = np.nonzero(m)
            cells = (yy - 1 + y0) * Wq + (xx - 1 + x0)
            if not len(cells): continue
        npieces += 1
        ys, xs = np.divmod(cells, Wq)
        C = Canon(P)
        bc = (Fr(L_ * p[3]).limit_denominator(10 ** 6), Fr(L_ * p[4]).limit_denominator(10 ** 6))
        vl = C.versions([bc], K)
        groups = [np.arange(len(cells))]
        if block:
            bid = (ys // block) * 100000 + (xs // block)
            o2 = np.argsort(bid, kind="stable"); b2 = bid[o2]
            cut = np.flatnonzero(np.r_[True, b2[1:] != b2[:-1], True])
            groups = [o2[cut[i]:cut[i + 1]] for i in range(len(cut) - 1)]
        dom[cells] = True
        Ud = Uf[cells]
        for (tx, ty, mx, my, bx, by) in vl:
            F = C.eval_version(xs + 1, ys + 1, tx, ty, mx, my)
            nver += len(groups); npairs += len(cells)
            key = (tuple(P.A), (bx, by))
            for gi in groups:
                c = np.max(Ud[gi] - F[gi])
                val = F[gi] + c
                cg = cells[gi]
                Emin[cg] = np.minimum(Emin[cg], val)
                if key in truth and key not in det:
                    touch = set(cg[val == Ud[gi]].tolist())
                    if any(touch.intersection(tc.tolist()) for tc in truth[key]):
                        det.add(key)
    fail = dom & (Emin != Uf)
    tot = sum(len(v) for v in truth.values())
    detc = sum(sum(len(c) for c in truth[k]) for k in det)
    allc = sum(sum(len(c) for c in v) for v in truth.values())
    res = dict(W=W, catW=catW, gencat=gen_used, K=K, delta=delta, block=block, minpiece=minpiece, pieces=npieces, versions=nver, pairs=npairs,
               dom_cells=int(dom.sum()), cells=Hq * Wq, criterion_fail_cells=int(fail.sum()),
               subpatches=tot, subpatch_keys=len(truth), subpatch_keys_determined=len(det),
               subpatch_cells=allc, subpatch_cells_determined=detc, seconds=round(time.time() - t0, 1))
    log(json.dumps(res))
    return res, fail.reshape(Hq, Wq), dom.reshape(Hq, Wq)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("--K", type=float, default=2.5); ap.add_argument("--delta", type=int, default=0)
    ap.add_argument("--block", type=int, default=0); ap.add_argument("--minpiece", type=int, default=500)
    ap.add_argument("--catW", type=int, default=None, help="take the pattern catalogue from this width's identity")
    ap.add_argument("--gencat", default=None, help="pickle from gencat.py (catalogue from LPS's construction)")
    o = ap.parse_args()
    run(o.W, o.K, o.delta, o.block, o.minpiece, o.catW, o.gencat)
