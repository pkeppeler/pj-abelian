"""Write the L14 continuum seed U0 for width W (H = 3W/2) in row bands, with memory bounded by the band height.

Same seed as mkseed.py (and lines/L14/seed.make_seed), cell for cell: every value is computed by the same L14
functions on the same absolute cell coordinates, in the same order. Only the arrays are cut into bands of rows.
mkseed.py holds about 18 bytes per quarter cell at its peak (L14 NOTES: 7.5 GB at 33600), which is about 60 GB at
W = 94,200; this version holds a few GB at any width.

usage: python mkseed_strips.py W out.int64 [--band ROWS] [--margin M] [--corr FILE:SCALE | --no-corr]
Needs L14_SCRATCH as mkseed.py does. Check: cmp against mkseed.py output (regress table in NOTES.md).
"""
import os, sys, time, argparse, resource
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
L14 = os.path.join(HERE, "..", "L14")
sys.path.insert(0, L14)


def crossings(poly, L_, Wq, Hq):
    """The row/column crossings of lines/L14/ueval.poly_mask, up to the point where it allocates the bbox mask.
    Same arithmetic and same None decisions as the original, made on the whole quarter."""
    P = np.asarray(poly, float) * L_ - 1.0
    x, y = P[:, 0], P[:, 1]
    j0 = max(0, int(np.ceil(y.min()))); j1 = min(Hq - 1, int(np.floor(y.max())))
    i0 = max(0, int(np.ceil(x.min()))); i1 = min(Wq - 1, int(np.floor(x.max())))
    if j1 < j0 or i1 < i0: return None
    x1, y1 = x, y; x2, y2 = np.roll(x, -1), np.roll(y, -1)
    rows, xs = [], []
    for e in range(len(P)):
        ya, yb = y1[e], y2[e]
        if ya == yb: continue
        lo, hi = min(ya, yb), max(ya, yb)
        r = np.arange(max(j0, int(np.ceil(lo))), min(j1, int(np.ceil(hi)) - 1) + 1)
        if len(r) == 0: continue
        t = (r - ya) / (yb - ya)
        rows.append(r); xs.append(x1[e] + t * (x2[e] - x1[e]))
    if not rows: return None
    rows = np.concatenate(rows); xs = np.concatenate(xs)
    o = np.lexsort((xs, rows)); rows, xs = rows[o], xs[o]
    if len(rows) % 2: return None
    ra, xa, xb = rows[0::2], xs[0::2], xs[1::2]
    assert np.all(rows[1::2] == ra)
    ca = np.clip(np.ceil(xa).astype(np.int64), i0, i1 + 1); cb = np.clip(np.floor(xb).astype(np.int64) + 1, i0, i1 + 1)
    ok = cb > ca
    return j0, j1, i0, i1, ra[ok], ca[ok], cb[ok]


def band_mask(cr, r0, r1):
    """(ja, i0, mask) = the rows [r0, r1) of the mask ueval.poly_mask would return, or None if it has none there."""
    j0, j1, i0, i1, ra, ca, cb = cr
    ja, jb = max(j0, r0), min(j1, r1 - 1)
    if jb < ja: return None
    nr, nc = jb - ja + 1, i1 - i0 + 1
    acc = np.zeros((nr, nc + 1), np.int32)
    s = (ra >= ja) & (ra <= jb)
    np.add.at(acc, (ra[s] - ja, ca[s] - i0), 1); np.add.at(acc, (ra[s] - ja, cb[s] - i0), -1)
    np.cumsum(acc, 1, out=acc)
    return ja, i0, acc[:, :nc] > 0


def prepare(dom, W, H):
    """Crossing lists for every polygon and fill tree, computed once (small: proportional to perimeters)."""
    import ueval
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    polys = []
    for nm, kind, poly, ps in dom.polys:
        cr = crossings(poly, L_, Wq, Hq)
        if cr is not None: polys.append((ueval.KINDS.index(kind), cr, ps))
    trees = []
    for nm, kind, tree in dom.gaps:
        cr0 = crossings(tree[0].Z, L_, Wq, Hq)
        if cr0 is None: continue
        trees.append((ueval.KINDS.index(kind), cr0, tree))
    return polys, trees


def band(dom, prep, W, H, r0, r1):
    """V (float64) and kind (uint8) on rows [r0, r1): the same values as ueval.rasterize(dom, W, H)[r0:r1]."""
    import ueval
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    polys, trees = prep
    V = np.full((r1 - r0, Wq), np.inf); K = np.zeros((r1 - r0, Wq), np.uint8)
    def put(j0, i0, m, val, k):
        sv = V[j0 - r0:j0 - r0 + m.shape[0], i0:i0 + m.shape[1]]; sk = K[j0 - r0:j0 - r0 + m.shape[0], i0:i0 + m.shape[1]]
        b = m & (val < sv)
        sv[b] = val[b]; sk[b] = k
    for k, cr, ps in polys:
        if cr[1] < r0 or cr[0] >= r1: continue
        r = band_mask(cr, r0, r1)
        if r is None: continue
        ja, i0, m = r
        if not m.any(): continue
        for s0 in range(0, m.shape[0], ueval.STRIP):
            ms = m[s0:s0 + ueval.STRIP]
            if ms.any(): put(ja + s0, i0, ms, ueval.piece_vals(ps, ja + s0, i0, ms.shape, L_), k)
    for k, cr0, tree in trees:
        if cr0[1] < r0 or cr0[0] >= r1: continue
        r = band_mask(cr0, r0, r1)
        if r is None: continue
        j0, i0, m0 = r
        loc = np.full(m0.shape, np.inf)
        for g in tree:
            Z = g.Z
            regions = [(np.array([Z[0], Z[1], Z[2]]), [g.ps[1]]), (np.array([Z[2], Z[3], Z[4]]), [g.ps[2]]),
                       (np.array([Z[4], Z[5], Z[0]]), [g.ps[0]]),
                       (np.array([Z[0], Z[2], Z[4]]), [g.child] if g.child is not None else list(g.ps))]
            for poly, ps in regions:
                cr = crossings(poly, L_, Wq, Hq)
                if cr is None or cr[1] < r0 or cr[0] >= r1: continue
                rr = band_mask(cr, r0, r1)
                if rr is None: continue
                jj, ii, m = rr
                a0, b0 = jj - j0, ii - i0
                ja, jb = max(0, -a0), min(m.shape[0], m0.shape[0] - a0); ia, ib = max(0, -b0), min(m.shape[1], m0.shape[1] - b0)
                if jb <= ja or ib <= ia: continue
                mm = m[ja:jb, ia:ib]
                if not mm.any(): continue
                val = ueval.piece_vals(ps, jj + ja, ii + ia, mm.shape, L_)
                sub = loc[a0 + ja:a0 + jb, b0 + ia:b0 + ib]
                sub[mm] = val[mm]
        put(j0, i0, m0 & np.isfinite(loc), loc, k)
    jh = int(np.ceil(dom.h * L_ - 1))
    if r1 > jh:
        x = np.arange(Wq) + 1.0
        bandrow = x * (x - L_)
        a = max(jh, r0) - r0
        sv = V[a:]; sk = K[a:]
        b = bandrow[None, :] < sv
        sv[b] = np.broadcast_to(bandrow, sv.shape)[b]; sk[b] = ueval.KINDS.index("band")
    return V, K


def corr_band(R, scale, W, H, r0, r1):
    """rows [r0, r1) of lines/L14/seed.corr_field (same 1024-row chunking origin is irrelevant: values are per point)."""
    from scipy.ndimage import map_coordinates
    n = 2 * R.shape[1]; L_ = W + 1; Wq = (W + 1) // 2
    xi = (np.arange(Wq) + 1.0) / L_; eta = (np.arange(r0, r1) + 1.0) / L_
    jj = np.clip(eta * n - 0.5, 0, R.shape[0] - 1); ii = np.clip(xi * n - 0.5, 0, R.shape[1] - 1)
    J, I = np.meshgrid(jj, ii, indexing="ij")
    out = map_coordinates(R, [J, I], order=1, mode="nearest").astype(np.float32)
    return out * (scale * L_)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("out")
    ap.add_argument("--band", type=int, default=1024)
    ap.add_argument("--margin", type=float); ap.add_argument("--corr"); ap.add_argument("--no-corr", action="store_true")
    a = ap.parse_args()
    if "L14_SCRATCH" not in os.environ:
        sys.exit("set L14_SCRATCH to a scratch directory outside the repository")
    os.makedirs(os.environ["L14_SCRATCH"], exist_ok=True)
    import seed, ueval
    W, H = a.W, 3 * a.W // 2
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    margin = float(round(0.02 * W)) if a.margin is None else a.margin
    corr = None if a.no_corr else (a.corr or os.path.join(L14, "results", "env5.npy") + ":0.6")
    R = scale = None
    if corr is not None:
        path, sc = corr.split(":") if ":" in corr else (corr, "1")
        R = np.load(path); scale = float(sc)
    t0 = time.time()
    dom = ueval.base_cached(**seed.BASE, log=print)
    ueval.add_fills(dom, L_, max(4.0, W / 1200), log=print)
    prep = prepare(dom, W, H)
    print("crossings ready %.0fs: %d polygons, %d fill trees" % (time.time() - t0, len(prep[0]), len(prep[1])), flush=True)
    unc_total = 0
    kband = ueval.KINDS.index("band")
    with open(a.out + ".part", "wb") as fo:
        for r0 in range(0, Hq, a.band):
            r1 = min(Hq, r0 + a.band)
            V, K = band(dom, prep, W, H, r0, r1)
            unc = ~np.isfinite(V)
            if unc.any():
                x = np.arange(Wq) + 1.0
                V[unc] = np.broadcast_to(x * (x - L_), V.shape)[unc]
                unc_total += int(unc.sum())
            bm = K == kband
            Vb = V[bm].copy()
            if R is not None:
                V += corr_band(R, scale, W, H, r0, r1)
            U0 = np.floor(V, out=V); U0 -= margin
            U0[bm] = Vb
            U0.astype(np.int64).tofile(fo)
    os.replace(a.out + ".part", a.out)
    print("uncovered cells set to the band bound: %d" % unc_total)
    print("W %d H %d margin %g corr %s quarter (%d, %d) band %d seed %.0fs peak RSS %.1f GB -> %s" % (
        W, H, margin, corr, Hq, Wq, a.band, time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20, a.out), flush=True)

if __name__ == "__main__":
    main()
