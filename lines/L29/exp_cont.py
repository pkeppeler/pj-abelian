"""Non-oracle domains: the piece-level system with domains from the CONTINUUM piece map (L14 evaluator, cont29.py).

For each continuum piece with >= minpiece cells whose Hessian has a known periodic pattern (catalogue = patterns seen
in the segmentation; patterns are W-independent [L15, certified], so this uses no integer data of the target width):
  domain = the piece's continuum region eroded by delta cells;
  versions = every lattice translate / integer linear part with linear part within K (sup norm, lattice units) of
             the continuum slope L * grad q;
  free cells = everything else.
Exactness is decided by the criterion (psys.criterion, proved equivalent to G(theta*) = U*), then optionally by the
actual least solution from the proved lower bound.
usage: python exp_cont.py W [--K 3] [--deltas 0,1,2,4,8] [--minpiece 200] [--solve DELTA]
"""
import sys, time, argparse, json
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity
from seg29 import segment_U
from catalog import Canon
from psys import System, criterion, real_lower_bound
from cont29 import continuum


def catalogue(pats):
    cat = {}
    for P in sorted(pats, key=lambda P: -len(P.ys)):
        key = tuple(float(x) for x in P.A)
        cat.setdefault(key, P)
    return cat


def match(cat, A, tol=1e-7):
    for k, P in cat.items():
        if max(abs(k[0] - A[0]), abs(k[1] - A[1]), abs(k[2] - A[2])) < tol:
            return P
    return None


def build(W, U, H, cont, cat, delta, K, minpiece, maxpairs=3 * 10 ** 7, block=0, disk=None, log=print):
    Hq, Wq = U.shape
    L_ = W + 1
    PID = cont["PID"]; plist = cont["plist"]
    cnt = np.bincount(PID[PID >= 0].ravel(), minlength=len(plist))
    Sy = System(W, H, Hq, Wq, disk=disk)
    dom = np.zeros((Hq, Wq), bool)
    stats = dict(pieces_big=0, pieces_matched=0, cells_big=0, cells_matched=0, pieces_too_many_pairs=0,
                 max_piece_pairs=0, pieces_over_1e9_pairs=0)
    for pid in np.nonzero(cnt >= minpiece)[0]:
        p = plist[pid]
        A = (p[0], p[1], p[2])
        stats["pieces_big"] += 1; stats["cells_big"] += int(cnt[pid])
        P = match(cat, A)
        if P is None: continue
        stats["pieces_matched"] += 1; stats["cells_matched"] += int(cnt[pid])
        m = PID == pid
        if delta > 0: m = binary_erosion(m, iterations=delta)
        if not m.any(): continue
        ys, xs = np.nonzero(m); cells = ys * Wq + xs
        C = Canon(P)
        bc = (Fr(L_ * p[3]).limit_denominator(10 ** 6), Fr(L_ * p[4]).limit_denominator(10 ** 6))
        vl = C.versions([bc], K)
        stats["max_piece_pairs"] = max(stats["max_piece_pairs"], len(vl) * len(cells))
        stats["pieces_over_1e9_pairs"] += len(vl) * len(cells) > 10 ** 9
        if len(vl) * len(cells) > maxpairs:
            stats["pieces_too_many_pairs"] += 1; continue
        if block:
            bid = (ys // block) * 100000 + (xs // block)
            groups = [np.nonzero(bid == b)[0] for b in np.unique(bid)]
        else:
            groups = [np.arange(len(cells))]
        Fall = np.stack([C.eval_version(xs + 1, ys + 1, tx, ty, mx, my) for (tx, ty, mx, my, bx, by) in vl])
        tags = [(int(pid), (bx, by), tuple(P.A)) for (tx, ty, mx, my, bx, by) in vl]
        for gi in groups:
            Sy.add_group(cells[gi], Fall[:, gi], tags)
        dom |= m
    Sy.R = ~dom.ravel()
    Sy.finalize()
    return Sy, dom, stats


def score(Sy, k, G, U, pats, mincells=20):
    """piece integers determined by the system: a true sub-patch (segmentation of U*, >= mincells quarter cells) is
    determined if at some domain cell of it the least solution's value is attained by a version with the sub-patch's
    Hessian and linear part (then the version IS the sub-patch's function, constant included)."""
    Hq, Wq = U.shape
    Uf = U.ravel()
    nv = Sy.nv
    VG = Sy.G(k, np.full(Sy.n, np.int64(1) << 60))
    # attaining version per covered cell (one of them)
    cell_ver = {}
    for gi, cl, F in Sy.iter_groups():
        v0 = Sy.gfirst[gi]
        for j in range(len(F)):
            att = (k[v0 + j] + F[j]) == VG[cl]
            for c in cl[att]:
                cell_ver.setdefault(int(c), set()).add(int(v0 + j))
    tot = det = tc = dc = 0
    for P in pats:
        q = (P.ys < Hq) & (P.xs < Wq)
        if q.sum() < mincells: continue
        cells = P.ys[q] * Wq + P.xs[q]
        tot += 1; tc += len(cells)
        ok = False
        for c in cells:
            for v in cell_ver.get(int(c), ()):
                tag = Sy.ver_tag[v]
                if tag is not None and tuple(tag[1]) == tuple(P.beta) and tuple(tag[2]) == tuple(P.A) and VG[c] == Uf[c]:
                    ok = True; break
            if ok: break
        if ok: det += 1; dc += len(cells)
    return dict(subpatches=tot, subpatches_determined=det, subpatch_cells=tc, subpatch_cells_determined=dc,
                cells_from_versions=int(((VG == Uf) & (VG <= G)).sum()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("--K", type=float, default=3)
    ap.add_argument("--deltas", default="0,1,2,3,4,6,8"); ap.add_argument("--minpiece", type=int, default=200)
    ap.add_argument("--solve", type=int, default=None)
    ap.add_argument("--maxpairs", type=int, default=3 * 10 ** 7)
    ap.add_argument("--kernel", default="lsys")
    ap.add_argument("--gencat", default=None, help="pickle from gencat.py: catalogue from LPS's construction")
    ap.add_argument("--disk", action="store_true", help="stream version values to a scratch file (large W)")
    ap.add_argument("--skipcrit", action="store_true")
    ap.add_argument("--block", type=int, default=0, help="split each domain into block x block squares, own constants")
    ap.add_argument("--catW", type=int, default=None, help="width whose segmentation supplies the pattern catalogue")
    ap.add_argument("--start", default="uR", help="uR (proved lower bound) or V (continuum, measured lower bound)")
    o = ap.parse_args()
    eq, U, H, src = load_identity(o.W)
    from prep import segmentation
    sg = segmentation(o.W)
    pats = sg["pats"]
    cat = catalogue(segmentation(o.catW)["pats"] if o.catW else pats)
    gen_used = None
    if o.gencat:   # catalogue generated from LPS's construction (gencat.py); data entries only where not generated
        import pickle
        gen = pickle.load(open(o.gencat, "rb"))
        data_cat = cat
        from types import SimpleNamespace
        cat = {tuple(float(x) for x in A): SimpleNamespace(**P) for A, P in gen.items()}
        gen_used = dict(generated=len(cat), from_data=0)
        for k_, P in data_cat.items():
            if k_ not in cat: cat[k_] = P; gen_used["from_data"] += 1
    cont = continuum(o.W, H)
    for delta in [int(x) for x in o.deltas.split(",")]:
        t0 = time.time()
        import os
        from common29 import SCR
        Sy, dom, st = build(o.W, U, H, cont, cat, delta, o.K, o.minpiece, o.maxpairs, o.block,
                            disk=os.path.join(SCR, f"F_{o.W}.i32") if o.disk else None)
        c, E = criterion(Sy, U) if not o.skipcrit else (None, None)
        res = dict(W=o.W, K=o.K, delta=delta, block=o.block, start=o.start, minpiece=o.minpiece, maxpairs=o.maxpairs,
                   catW=o.catW, gencat=gen_used, kernel=o.kernel, pairs=Sy.npairs, versions=int(Sy.nv), dom_cells=int(dom.sum()), cells=int(Sy.n),
                   free_frac=round(float(Sy.R.mean()), 4), criterion_fail_cells=(int((E > 0).sum()) if E is not None else None), **st)
        if o.solve is not None and o.solve == delta:
            if o.start == "V":
                lb = np.floor(cont["V"]).astype(np.int64).ravel()
                bad = ~np.isfinite(cont["V"].ravel())
                lb[bad] = real_lower_bound(o.W, H, *U.shape)[bad]
            else:
                lb = real_lower_bound(o.W, H, *U.shape)
            # start check (referee_24 sec. 5.2): theta0 <= theta* holds if lb <= U* cellwise; U* is available in every
            # [cert] run, so log it. A positive value means the pre-peel output need not be theta*.
            res["start_max_lb_minus_Ustar"] = int((lb - U.ravel()).max())
            k0 = Sy.kmax(lb)
            k, g, it = Sy.solve_c(k0, lb, kernel=o.kernel)
            G = Sy.G(k, g)
            G2, rounds, lowered = Sy.peel(G)
            res.update(peel_rounds=rounds, peel_cells_lowered=lowered, after_peel_wrong_cells=int((G2 != U.ravel()).sum()))
            res.update(iterations=int(it), solved_wrong_cells=int((G != U.ravel()).sum()),
                       solved_max_excess=int((G - U.ravel()).max()), solved_min_excess=int((G - U.ravel()).min()),
                       free_raise_total=int((g - lb)[Sy.R].sum()), **score(Sy, k, G, U, pats))
        res["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(res), flush=True)
        if o.solve is not None and o.solve == delta:
            import os
            os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"), exist_ok=True)
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "cont_runs_new.jsonl"), "a").write(json.dumps(res) + "\n")


if __name__ == "__main__":
    main()
