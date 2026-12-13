"""L14 evaluator of the continuum potential u* on the lattice: V(x, y) ~ L^2 u*((x+1)/L, (y+1)/L), L = W + 1,
quarter domain (rows y = 0..Hq-1 from the top wall, cols x = 0..Wq-1 from the left wall), band regime.

Domain construction follows L6's vdfull.py (lines/L6/ustar/vdfull.py, L6 NOTES sec. 15): Ford pieces with Farey
contact-chain polygons, seam-gap polygons, left/top wall Ford families with their wall gaps, integer pieces closed
through wall contacts, band on eta >= h; every piece from l10core (L10) or L6's exact-branch wall solver.
New here: every acute gap (P side, Y side, both wall families) is filled by LPS's recursive Apollonian fill (fill.py)
down to hexagons of diameter < fill_cells lattice cells, instead of min(parents).
Value on a cell = min over the domains containing it (a filled gap contributes its finest-level value there).
"""
import os, sys, time
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "L6", "ustar"))
import l10core as L
import fill

def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)

def parents(c):
    p, k = c.numerator, c.denominator
    for b in range(1, k):
        if (p * b - 1) % k == 0:
            a = Fr((p * b - 1) // k, b); return a, Fr(p - a.numerator, k - b)

def chain(a, start, n):
    out = [start]; c = start
    for _ in range(n): c = med(a, c); out.append(c)
    return out

def contact(p, q): return L.gap(p, q)[0]


class Domains:
    """polys: list of (name, kind, vertices (n,2), pieces); gaps: list of (name, kind, [Gap,...] flattened tree)."""
    def __init__(self):
        self.polys = []; self.gaps = []; self.stats = {}


def build(Lcells, d=3, D=4, WD=4, NL=10, wall_min=None, log=print):
    """base domains (no fills yet; see add_fills)."""
    t0 = time.time()
    import leftwall as LW, wallexact as WE
    from wallfamily import Yq
    SD = 16; seam = L.Seam(D=SD); h = seam.at(0)[3]
    Pc, Yc = seam.P, seam.Yp
    dom = Domains(); dom.h = h
    def tup(f): return (f["H"][0, 0], f["H"][1, 1], f["H"][0, 1], f["g"][0], f["g"][1], f["r"])
    def unsw(f): return tup(LW.unswap(f))
    acute = []    # (name, kind, p0, p1, p2)
    # ---- wall families
    leftwall_P_contacts, topwall_Y_contacts = {}, {}
    def wgap_diam(fa, fb, conv, swap):
        z = contact(conv(fa), conv(fb)); t1, t2 = WE.wall_contact(fa), WE.wall_contact(fb)
        T1 = np.array([0.0, t1]) if swap else np.array([t1, 0.0]); T2 = np.array([0.0, t2]) if swap else np.array([t2, 0.0])
        P = np.array([T1, z, T2]); return float(np.ptp(P, 0).max())
    def wtree(fa, fb, acc, conv, swap, dd=0):
        # depth >= WD always; deeper while the wall gap (touch, contact, touch) has diameter > wall_min (adaptive)
        if dd >= WD and (wall_min is None or wgap_diam(fa, fb, conv, swap) < wall_min): return
        if dd >= 40: return
        c = med(fa["c"], fb["c"]); k = fa["k"] + fb["k"]
        sols, _ = WE.children(fa, fb, c, k, nx=201)
        if not sols: dom.stats.setdefault("wall_nosol", []).append(str(c)); return
        f = sols[0]; acc.append((f, fa, fb)); wtree(fa, f, acc, conv, swap, dd + 1); wtree(f, fb, acc, conv, swap, dd + 1)
    for n in range(NL):
        for swap in (True, False):
            fa0 = LW.Pswapped(-n - 1) if swap else dict(Yq(-n - 1)); fb0 = LW.Pswapped(-n) if swap else dict(Yq(-n))
            conv = unsw if swap else tup
            acc = []; wtree(fa0, fb0, acc, conv, swap)
            seq = sorted([fa0] + [f for f, _, _ in acc] + [fb0], key=lambda f: float(f["c"]))
            for f1, f2 in zip(seq[:-1], seq[1:]):
                p1, p2 = conv(f1), conv(f2)
                z = contact(p1, p2)
                t1, t2 = WE.wall_contact(f1), WE.wall_contact(f2)
                T1 = np.array([0.0, t1]) if swap else np.array([t1, 0.0]); T2 = np.array([0.0, t2]) if swap else np.array([t2, 0.0])
                dom.polys.append(("WG%s(%s,%s)" % ("L" if swap else "T", f1["c"], f2["c"]), "wallgap", np.array([T1, z, T2]), [p1, p2]))
            for f, fa, fb in acc:
                pf, pa, pb = conv(f), conv(fa), conv(fb)
                za, zb = contact(pf, pa), contact(pf, pb)
                t = WE.wall_contact(f); touch = np.array([0.0, t]) if swap else np.array([t, 0.0])
                dom.polys.append(("W%s%s" % ("L" if swap else "T", f["c"]), "wall", np.array([touch, za, zb]), [pf]))
                acute.append(("DW%s(%s)" % ("L" if swap else "T", f["c"]), "wallfill", pf, pa, pb))
                store = leftwall_P_contacts if swap else topwall_Y_contacts
                if fa["c"] == fa0["c"]: store.setdefault(-n - 1, []).append((float(f["c"]), za, "right"))
                if fb["c"] == fb0["c"]: store.setdefault(-n, []).append((float(f["c"]), zb, "left"))
            tp = {-n - 1: WE.wall_contact(fa0), -n: WE.wall_contact(fb0)}
            store = leftwall_P_contacts if swap else topwall_Y_contacts
            store.setdefault("touch", {}).update({k: (np.array([0.0, v]) if swap else np.array([v, 0.0])) for k, v in tp.items()})
    log("walls done %.0fs, %d wall polygons" % (time.time() - t0, len(dom.polys)))
    # ---- Ford pieces at Farey depth <= d (non-integer)
    for n in range(NL):
        pts = []
        def rec(a, b, dd):
            if dd > d: return
            m = med(a, b); pts.append(m); rec(a, m, dd + 1); rec(m, b, dd + 1)
        rec(Fr(-n - 1), Fr(-n), 1)
        for a in pts:
            pl, pr = parents(a)
            for kind, F in (("P", Pc), ("Y", Yc)):
                fa = F(a)
                right = [contact(fa, F(c)) for c in chain(a, pr, D)][::-1]
                left = [contact(fa, F(c)) for c in chain(a, pl, D)]
                dom.polys.append(("%s%s" % (kind, a), "ford" + kind, np.array([seam.S(a)] + right + left), [fa]))
    # ---- integer pieces
    for n in range(NL + 1):
        a = Fr(-n)
        for kind, F, store in (("P", Pc, leftwall_P_contacts), ("Y", Yc, topwall_Y_contacts)):
            fa = F(a); S = seam.S(a)
            right = [contact(fa, F(c)) for c in chain(a, a + 1, D)][::-1] if n > 0 else []
            left = [contact(fa, F(c)) for c in chain(a, a - 1, D)]
            wr = [z for (cw, z, side) in store.get(-n, []) if side == "right"]
            wl = [z for (cw, z, side) in store.get(-n, []) if side == "left"]
            touch = store["touch"].get(-n)
            if touch is not None:
                wr = sorted(wr, key=lambda z: -np.linalg.norm(z - touch)); wl = sorted(wl, key=lambda z: np.linalg.norm(z - touch))
            if n == 0:
                if kind == "P":
                    poly = [S] + left[::-1] + sorted(wl, key=lambda z: -z[0]) + [np.array([0.0, h]), np.array([0.5, h])]
                else:
                    poly = [S] + left[::-1] + sorted(wl, key=lambda z: -z[1]) + ([touch] if touch is not None else []) + [np.array([0.5, 0.0])]
            else:
                mid = ([right[-1]] if right else []) + wr + ([touch] if touch is not None else []) + wl
                poly = [S] + right[:-1] + mid + left
            dom.polys.append(("%s%s" % (kind, a), "int" + kind, np.array(poly), [fa]))
    # ---- seam acute gaps (Farey triples down to depth d + D)
    def gaps(a, b, dd, maxd):
        if dd > maxd: return
        m = med(a, b)
        for kind, F in (("P", Pc), ("Y", Yc)):
            acute.append(("D%s(%s,%s,%s)" % (kind, a, m, b), "fill" + kind, F(a), F(m), F(b)))
        gaps(a, m, dd + 1, maxd); gaps(m, b, dd + 1, maxd)
    for n in range(NL): gaps(Fr(-n - 1), Fr(-n), 1, d + D)
    # ---- seam gaps at depth d
    def seam_arc(a, b, depth=None):
        depth = min(9, SD - d) if depth is None else depth
        out = []
        def r(x, y, dd):
            if dd >= depth: return
            mm = med(x, y); r(x, mm, dd + 1); out.append(mm); r(mm, y, dd + 1)
        r(a, b, 0); return [seam.S(c) for c in out]
    for n in range(NL):
        leaves = []
        def lrec(a, b, dd):
            if dd >= d: leaves.append((a, b)); return
            m = med(a, b); lrec(a, m, dd + 1); lrec(m, b, dd + 1)
        lrec(Fr(-n - 1), Fr(-n), 0)
        for a, b in leaves:
            for kind, F in (("P", Pc), ("Y", Yc)):
                fa, fb = F(a), F(b)
                ca = [contact(fa, F(c)) for c in chain(a, b, D)][::-1]
                cb = [contact(fb, F(c)) for c in chain(b, a, D)][1:]
                poly = np.array([seam.S(a)] + ca + cb + [seam.S(b)] + seam_arc(a, b)[::-1])
                dom.polys.append(("G%s(%s,%s)" % (kind, a, b), "seamgap", poly, [Pc(a), Pc(b), Yc(a), Yc(b)]))
    log("polygons: %d, acute gaps to fill: %d (%.0fs)" % (len(dom.polys), len(acute), time.time() - t0))
    dom.acute = acute
    log("base built (%.0fs)" % (time.time() - t0))
    return dom


def _fill_one(args):
    nm, kind, p0, p1, p2, min_diam, skip = args
    g = fill.gap_from_pieces(p0, p1, p2)
    if g.diam() < skip: return None
    st = {}
    tree = fill.build_fill(g, min_diam, stats=st)
    return (nm, kind, tree, [(nm,) + f for f in st.get("fail", [])])

def add_fills(dom, Lcells, fill_cells, procs=4, log=print):
    """recursive LPS fills of all acute gaps down to hexagon diameter fill_cells (lattice cells)."""
    t0 = time.time()
    min_diam = fill_cells / Lcells
    jobs = [a + (min_diam, 0.5 / Lcells) for a in dom.acute]
    jobs.sort(key=lambda a: -fill.gap_from_pieces(*a[2:5]).diam())
    if procs > 1:
        import multiprocessing as mp
        with mp.Pool(procs) as pool: res = pool.map(_fill_one, jobs, chunksize=1)
    else:
        res = [_fill_one(j) for j in jobs]
    dom.gaps = []; dom.stats["fill_fail"] = []; nfill = 0
    for r in res:
        if r is None: continue
        dom.gaps.append(r[:3]); dom.stats["fill_fail"].extend(r[3]); nfill += len(r[2])
    log("fills: %d trees, %d gaps (%.0fs); fill failures %d" % (len(dom.gaps), nfill, time.time() - t0, len(dom.stats["fill_fail"])))
    return dom


def base_cached(d=3, D=4, WD=4, NL=12, wall_min=None, cache_dir=None, log=print):
    import pickle
    cache_dir = cache_dir or os.environ.get("L14_SCRATCH", "/tmp/claude-0/s/550345135559/scratchpad")
    f = os.path.join(cache_dir, "ubase_%d_%d_%d_%d_%s.pkl" % (d, D, WD, NL, wall_min))
    if os.path.exists(f):
        return pickle.load(open(f, "rb"))
    dom = build(1, d, D, WD, NL, wall_min=wall_min, log=log)
    pickle.dump(dom, open(f, "wb"))
    return dom


# ------------------------------------------------------------------ rasterisation
def poly_mask(poly, L_, Wq, Hq):
    """cells (row j, col i) with centre ((i+1)/L, (j+1)/L) inside the polygon (even-odd rule).
    Returns (j0, i0, mask) for the bbox, or None."""
    P = np.asarray(poly, float) * L_ - 1.0        # cell-index coordinates (x = col index, y = row index)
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
        r = np.arange(max(j0, int(np.ceil(lo))), min(j1, int(np.ceil(hi)) - 1) + 1)   # rows with lo <= r < hi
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
    nr, nc = j1 - j0 + 1, i1 - i0 + 1
    acc = np.zeros((nr, nc + 1), np.int32)
    ok = cb > ca
    np.add.at(acc, (ra[ok] - j0, ca[ok] - i0), 1); np.add.at(acc, (ra[ok] - j0, cb[ok] - i0), -1)
    m = np.cumsum(acc, 1)[:, :nc] > 0
    return j0, i0, m

def piece_vals(ps, j0, i0, shape, L_):
    """L^2 * min over pieces, on the bbox (lattice units)."""
    eta = (np.arange(j0, j0 + shape[0]) + 1.0) / L_; xi = (np.arange(i0, i0 + shape[1]) + 1.0) / L_
    XI, ETA = np.meshgrid(xi, eta)
    v = np.min([L.ev(p, XI, ETA) for p in ps], axis=0)
    return v * (L_ * L_)

STRIP = 512
KINDS = ["none", "band", "fordP", "fordY", "intP", "intY", "seamgap", "wall", "wallgap", "fillP", "fillY", "wallfill"]

def rasterize(dom, W, H, log=print):
    """returns V (float64, quarter, lattice units, +inf where uncovered) and kind index per cell (uint8, KINDS)."""
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    V = np.full((Hq, Wq), np.inf); K = np.zeros((Hq, Wq), np.uint8)
    t0 = time.time()
    def put(j0, i0, m, val, kind):
        sv = V[j0:j0 + m.shape[0], i0:i0 + m.shape[1]]; sk = K[j0:j0 + m.shape[0], i0:i0 + m.shape[1]]
        b = m & (val < sv)
        sv[b] = val[b]; sk[b] = KINDS.index(kind)
    for nm, kind, poly, ps in dom.polys:
        r = poly_mask(poly, L_, Wq, Hq)
        if r is None: continue
        j0, i0, m = r
        if not m.any(): continue
        for s0 in range(0, m.shape[0], STRIP):   # row strips: same values, bounded temporaries (big pieces span the quarter)
            ms = m[s0:s0 + STRIP]
            if ms.any(): put(j0 + s0, i0, ms, piece_vals(ps, j0 + s0, i0, ms.shape, L_), kind)
    log("polys rasterised %.0fs" % (time.time() - t0))
    for nm, kind, tree in dom.gaps:
        r = poly_mask(tree[0].Z, L_, Wq, Hq)
        if r is None: continue
        j0, i0, m0 = r
        loc = np.full(m0.shape, np.inf)
        for g in tree:
            # parents before children (children override inside their hexagons). Within a hexagon
            # Z = (x01, apex1, x12, apex2, x20, apex0): outer triangle (x_ij, apex_i, x_ik) is piece i's patch,
            # contact triangle (x01, x12, x20) is the child's (or min of the three pieces at an unrefined leaf).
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
                val = piece_vals(ps, jj + ja, ii + ia, mm.shape, L_)
                sub = loc[a0 + ja:a0 + jb, b0 + ia:b0 + ib]
                sub[mm] = val[mm]
        put(j0, i0, m0 & np.isfinite(loc), loc, kind)
    log("fills rasterised %.0fs" % (time.time() - t0))
    # band on eta >= h: U = x (x - L) exactly in lattice units
    jh = int(np.ceil(dom.h * L_ - 1))
    x = np.arange(Wq) + 1.0
    bandrow = x * (x - L_)
    sv = V[jh:]; sk = K[jh:]
    b = bandrow[None, :] < sv
    sv[b] = np.broadcast_to(bandrow, sv.shape)[b]; sk[b] = KINDS.index("band")
    return V, K
