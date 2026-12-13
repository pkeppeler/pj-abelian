"""Continuum piece map (L14's evaluator, read-only): for every quarter cell, V = L^2 u*(X/L, Y/L) and the continuum
piece attaining it (Hessian (a, b, c) and affine part, continuum units). Piece regions from this map are the domains of
the non-oracle system. Cached per W in the scratch dir.
"""
import os, sys, time, pickle
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "lines/L14")); sys.path.insert(0, os.path.join(ROOT, "lines/L6/ustar"))
from common29 import SCR

BASE = dict(d=6, D=4, WD=4, NL=12, wall_min=1e-3)


def rasterize_ids(dom, W, H, log=print):
    import ueval
    from ueval import poly_mask, L as LC
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    V = np.full((Hq, Wq), np.inf); PID = np.full((Hq, Wq), -1, np.int64)
    plist = []; pidx = {}
    def pid(p):
        key = tuple(round(float(x), 12) for x in p)
        if key not in pidx: pidx[key] = len(plist); plist.append(tuple(float(x) for x in p))
        return pidx[key]
    def vals(ps, j0, i0, shape):
        eta = (np.arange(j0, j0 + shape[0]) + 1.0) / L_; xi = (np.arange(i0, i0 + shape[1]) + 1.0) / L_
        XI, ETA = np.meshgrid(xi, eta)
        vs = np.array([LC.ev(p, XI, ETA) for p in ps]) * (L_ * L_)
        am = vs.argmin(0)
        ids = np.array([pid(p) for p in ps])[am]
        return vs.min(0), ids
    def put(j0, i0, m, val, ids):
        sv = V[j0:j0 + m.shape[0], i0:i0 + m.shape[1]]; sp = PID[j0:j0 + m.shape[0], i0:i0 + m.shape[1]]
        b = m & (val < sv)
        sv[b] = val[b]; sp[b] = ids[b]
    for nm, kind, poly, ps in dom.polys:
        r = poly_mask(poly, L_, Wq, Hq)
        if r is None: continue
        j0, i0, m = r
        if not m.any(): continue
        v, ids = vals(ps, j0, i0, m.shape)
        put(j0, i0, m, v, ids)
    for nm, kind, tree in dom.gaps:
        r = poly_mask(tree[0].Z, L_, Wq, Hq)
        if r is None: continue
        j0, i0, m0 = r
        loc = np.full(m0.shape, np.inf); lid = np.full(m0.shape, -1, np.int64)
        for g in tree:
            Z = g.Z
            regions = [(np.array([Z[0], Z[1], Z[2]]), [g.ps[1]]), (np.array([Z[2], Z[3], Z[4]]), [g.ps[2]]),
                       (np.array([Z[4], Z[5], Z[0]]), [g.ps[0]]),
                       (np.array([Z[0], Z[2], Z[4]]), [g.child] if g.child is not None else list(g.ps))]
            for poly, ps in regions:
                rr = poly_mask(poly, L_, Wq, Hq)
                if rr is None: continue
                jj, ii, m = rr
                a0, b0 = jj - j0, ii - i0
                ja, jb = max(0, -a0), min(m.shape[0], m0.shape[0] - a0); ia, ib = max(0, -b0), min(m.shape[1], m0.shape[1] - b0)
                if jb <= ja or ib <= ia: continue
                mm = m[ja:jb, ia:ib]
                if not mm.any(): continue
                v, ids = vals(ps, jj + ja, ii + ia, mm.shape)
                sub = loc[a0 + ja:a0 + jb, b0 + ia:b0 + ib]; sid = lid[a0 + ja:a0 + jb, b0 + ia:b0 + ib]
                sub[mm] = v[mm]; sid[mm] = ids[mm]
        put(j0, i0, m0 & np.isfinite(loc), loc, lid)
    jh = int(np.ceil(dom.h * L_ - 1))
    x = np.arange(Wq) + 1.0
    bandrow = x * (x - L_)
    bp = pid((2.0, 0.0, 0.0, -1.0, 0.0, 0.0))   # band: u = xi^2 - xi  (U = X(X - L))
    sv = V[jh:]; sp = PID[jh:]
    b = bandrow[None, :] < sv
    sv[b] = np.broadcast_to(bandrow, sv.shape)[b]; sp[b] = bp
    return V, PID, plist


def continuum(W, H, log=print):
    f = os.path.join(SCR, f"cont_{W}_{H}.pkl")
    if os.path.exists(f):
        return pickle.load(open(f, "rb"))
    import ueval
    os.environ.setdefault("L14_SCRATCH", SCR)
    t0 = time.time()
    dom = ueval.base_cached(**BASE, cache_dir=SCR, log=log)
    ueval.add_fills(dom, W + 1, max(4.0, W / 1200), log=log)
    V, PID, plist = rasterize_ids(dom, W, H, log=log)
    log(f"continuum map {W}: {time.time() - t0:.0f}s, {len(plist)} pieces, uncovered {int((PID < 0).sum())}")
    out = dict(V=V, PID=PID, plist=plist)
    pickle.dump(out, open(f, "wb"))
    return out


if __name__ == "__main__":
    W = int(sys.argv[1]); H = int(sys.argv[2]) if len(sys.argv) > 2 else 3 * W // 2
    c = continuum(W, H)
    print(c["V"].shape, len(c["plist"]))
