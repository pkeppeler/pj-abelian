"""Segment a verified identity into patches: maximal regions where U* = quadratic + periodic integer function.

Usage: python segment.py W [--R 12] [--w 9] [--minseed 40]
Output: $L15_SCRATCH/patches_W.pkl (full per-patch data, incl. cell masks) and $L15_SCRATCH/patches_W.json;
summarize.py collects all widths into results/patches.csv.gz.

Method (all exact integer arithmetic except the seed search):
1. d = (dxx, dyy, dxy) of U (forward mixed difference). For each cell, the period lattice of d in a w x w window:
   shortest vector v1 with d(y + v) = d(y) for all y in the window (|v|_inf <= R), then the shortest independent v2.
   In 2D these two successive minima form a basis. Canonical form: HNF [[a, b], [0, d]] in (dy, dx) coordinates.
2. Seeds: connected components of cells with the same HNF and the same d-sums over the a x d fundamental box
   (these sums / det are the Hessian A, exactly).
3. Exact data from one seed cell: Lambda periodicity of d means D_v U is affine for v in Lambda, slope A v;
   beta solves  U(x + v) - U(x) = v.A x + v.A v / 2 + beta.v  (v = basis), p = U - Q on a fundamental domain,
   gamma = mean of U - Q over the domain (so p has mean 0), Q = A x.x/2 + beta.x.
   Coordinates: X = col + 1, Y = row + 1 (1-based, sink at 0), A = [[a, c], [c, b]] with a = U_XX, b = U_YY, c = U_XY.
4. Patch = connected component (4-conn.) of the 'core' {x : U = F at x and its 4 neighbours} containing the seed,
   F = Q + p(x mod Lambda); patch cells = core component plus its 4-neighbours with U = F. Grown until it stops.
Domain: the quarter plus a mirrored margin M past the symmetry axes (patches crossing the axes are whole).
"""
import os, sys, json, time, pickle, argparse
from fractions import Fraction as Fr
from math import lcm
import numpy as np
from scipy.ndimage import minimum_filter, label, binary_dilation, find_objects
from skimage.measure import label as sk_label
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_q, qdims, SCR

CROSS = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)


def extended(Uq, W, H, M):
    """full-grid U on rows 0..Hq-1+M, cols 0..Wq-1+M (mirror), padded with the sink (0) at row/col -1."""
    Hq, Wq = Uq.shape
    rows = np.arange(min(Hq + M, H)); cols = np.arange(min(Wq + M, W))
    rr = np.where(rows < Hq, rows, H - 1 - rows); cc = np.where(cols < Wq, cols, W - 1 - cols)
    return np.asarray(Uq)[rr][:, cc]


def second_diffs(U):
    P = np.pad(U, 1)
    dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]
    dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
    dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
    return dxx, dyy, dxy


def lattice_scan(code, R, w):
    Hn, Wn = code.shape
    vs = [(dy, dx) for dy in range(0, R + 1) for dx in range(-R, R + 1) if (dy > 0 or dx > 0)]
    vs.sort(key=lambda v: (v[0] ** 2 + v[1] ** 2, v))
    b1 = np.zeros((Hn, Wn, 2), np.int8); b2 = np.zeros((Hn, Wn, 2), np.int8)
    has1 = np.zeros((Hn, Wn), bool); has2 = np.zeros((Hn, Wn), bool)
    m = np.zeros((Hn, Wn), np.uint8)
    for dy, dx in vs:
        m[:] = 0
        xs = slice(max(0, -dx), Wn - max(0, dx)); xs2 = slice(max(0, dx), Wn + min(0, dx))
        m[:Hn - dy, xs] = code[:Hn - dy, xs] == code[dy:, xs2]
        ok = minimum_filter(m, w, mode="constant", cval=0).astype(bool)
        new1 = ok & ~has1
        b1[new1] = (dy, dx); has1 |= new1
        cross = b1[..., 0].astype(np.int16) * dx - b1[..., 1].astype(np.int16) * dy
        new2 = ok & has1 & ~has2 & (cross != 0)
        b2[new2] = (dy, dx); has2 |= new2
    return b1, b2, has2


def hnf(b1, b2):
    a = b1[..., 0].astype(np.int32); b = b1[..., 1].astype(np.int32)
    c = b2[..., 0].astype(np.int32); d = b2[..., 1].astype(np.int32)
    while (c != 0).any():
        sw = c != 0
        q = np.where(sw, np.floor_divide(a, np.where(sw, c, 1)), 0)
        a2 = a - q * c; bb2 = b - q * d
        a, b, c, d = np.where(sw, c, a), np.where(sw, d, b), np.where(sw, a2, c), np.where(sw, bb2, d)
    s = np.where(a < 0, -1, 1); a, b = a * s, b * s
    d = np.abs(d)
    b = np.where(d > 0, np.mod(b, np.where(d == 0, 1, d)), b)
    return a, b, d


def box_sum(arr, a, d):
    """sum of arr over rows y..y+a-1, cols x..x+d-1 (zero outside)."""
    S = np.zeros((arr.shape[0] + 1, arr.shape[1] + 1), np.int64)
    S[1:, 1:] = arr.cumsum(0).cumsum(1)
    Hn, Wn = arr.shape
    y1 = np.minimum(np.arange(Hn) + a, Hn); x1 = np.minimum(np.arange(Wn) + d, Wn)
    return S[y1][:, x1] - S[:Hn][:, x1] - S[y1][:, :Wn] + S[:Hn, :Wn]


class Patch:
    pass


def exact_data(U, y0, x0, a, b, d):
    """A, beta, gamma, p (dict residue -> Fraction) from the seed cell (row y0, col x0) with lattice HNF (a, b, d)."""
    def u(r, c): return int(U[r, c])
    v1, v2 = reduced_basis(a, b, d)    # short basis (dy, dx)
    # slopes of g_v(x) = U(x + v) - U(x): s = (g(x + ex) - g(x), g(x + ey) - g(x)) = A v (v in (dx, dy))
    def slope(v):
        dy, dx = v
        g = lambda r, c: u(r + dy, c + dx) - u(r, c)
        return (g(y0, x0 + 1) - g(y0, x0), g(y0 + 1, x0) - g(y0, x0))
    s1, s2 = slope(v1), slope(v2)
    V = [[Fr(v1[1]), Fr(v2[1])], [Fr(v1[0]), Fr(v2[0])]]    # columns v1, v2 in (dx, dy)
    det = V[0][0] * V[1][1] - V[0][1] * V[1][0]
    Vi = [[V[1][1] / det, -V[0][1] / det], [-V[1][0] / det, V[0][0] / det]]
    S = [[Fr(s1[0]), Fr(s2[0])], [Fr(s1[1]), Fr(s2[1])]]
    A = [[sum(S[i][k] * Vi[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert A[0][1] == A[1][0], (A, s1, s2)
    aa, bb, cc = A[0][0], A[1][1], A[0][1]
    X0, Y0 = x0 + 1, y0 + 1
    def Ax(X, Y): return (aa * X + cc * Y, cc * X + bb * Y)
    rhs = []
    for (dy, dx) in (v1, v2):
        g = u(y0 + dy, x0 + dx) - u(y0, x0)
        AX = Ax(X0, Y0)
        vAv = aa * dx * dx + 2 * cc * dx * dy + bb * dy * dy
        rhs.append(g - (dx * AX[0] + dy * AX[1]) - vAv / 2)
    # beta . (dx, dy) = rhs  for v1, v2
    (p1y, p1x), (p2y, p2x) = v1, v2
    dm = Fr(p1x * p2y - p1y * p2x)
    bx = (rhs[0] * p2y - p1y * rhs[1]) / dm
    by = (p1x * rhs[1] - p2x * rhs[0]) / dm
    def Q(X, Y): return aa * X * X / 2 + cc * X * Y + bb * Y * Y / 2 + bx * X + by * Y
    # p on the fundamental box rows y0..y0+a-1, cols x0..x0+d-1
    vals = {}
    for i in range(a):
        for j in range(d):
            r, c = y0 + i, x0 + j
            vals[(r, c)] = u(r, c) - Q(c + 1, r + 1)
    gamma = sum(vals.values(), Fr(0)) / (a * d)
    p = {}
    for (r, c), v in vals.items():
        p[residue(r, c, a, b, d)] = v - gamma
    return (aa, bb, cc), (bx, by), gamma, p


def reduced_basis(a, b, d):
    """Lagrange-Gauss reduction of the lattice with HNF rows (a, b), (0, d) in (dy, dx)."""
    u, v = (a, b), (0, d)
    n = lambda w: w[0] * w[0] + w[1] * w[1]
    if n(u) < n(v): u, v = v, u
    while True:
        # make v the shorter, reduce u by v
        dot = u[0] * v[0] + u[1] * v[1]
        q = round(Fr(dot, n(v)))
        u = (u[0] - q * v[0], u[1] - q * v[1])
        if n(u) >= n(v):
            return v, u
        u, v = v, u


def residue(r, c, a, b, d):
    i = r % a; k = (r - i) // a
    return (i, (c - k * b) % d)


def eval_F(shape_rows, shape_cols, A, beta, gamma, p, a, b, d):
    """Dn * F on the given row/col ranges, exact int64; returns (DnF, Dn)."""
    aa, bb, cc = A; bx, by = beta
    dens = [x.denominator for x in (aa / 2, bb / 2, cc, bx, by, gamma)] + [v.denominator for v in p.values()]
    Dn = 1
    for q in dens: Dn = lcm(Dn, q)
    r = np.arange(shape_rows.start, shape_rows.stop)[:, None]; c = np.arange(shape_cols.start, shape_cols.stop)[None, :]
    X = (c + 1).astype(np.int64); Y = (r + 1).astype(np.int64)
    I = lambda f: int(f * Dn)
    F = I(aa / 2) * X * X + I(cc) * X * Y + I(bb / 2) * Y * Y + I(bx) * X + I(by) * Y + I(gamma)
    i = r % a; k = (r - i) // a; j = (c - k * b) % d
    P = np.zeros((a, d), np.int64)
    for (ii, jj), v in p.items(): P[ii, jj] = I(v)
    return F + P[i, j], Dn


def grow(U, seed, A, beta, gamma, p, a, b, d, maxit=40):
    Hn, Wn = U.shape
    y0, x0 = seed
    r0, r1, c0, c1 = max(0, y0 - 64), min(Hn, y0 + 65), max(0, x0 - 64), min(Wn, x0 + 65)
    for _ in range(maxit):
        rs, cs = slice(r0, r1), slice(c0, c1)
        F, Dn = eval_F(rs, cs, A, beta, gamma, p, a, b, d)
        eqm = (U[rs, cs].astype(np.int64) * Dn == F)
        P = np.pad(eqm, 1, constant_values=False)
        core = eqm & P[:-2, 1:-1] & P[2:, 1:-1] & P[1:-1, :-2] & P[1:-1, 2:]
        lab, n = label(core)
        k = lab[y0 - r0, x0 - c0]
        if k == 0:
            return None
        comp = lab == k
        cells = binary_dilation(comp, CROSS) & eqm
        ys, xs = np.nonzero(cells)
        touch = []
        if ys.min() <= 1 and r0 > 0: r0 = max(0, r0 - (r1 - r0))
        elif xs.min() <= 1 and c0 > 0: c0 = max(0, c0 - (c1 - c0))
        elif ys.max() >= r1 - r0 - 2 and r1 < Hn: r1 = min(Hn, r1 + (r1 - r0))
        elif xs.max() >= c1 - c0 - 2 and c1 < Wn: c1 = min(Wn, c1 + (c1 - c0))
        else:
            return (r0, c0), cells, comp
    raise RuntimeError("grow did not converge")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("--R", type=int, default=12); ap.add_argument("--w", type=int, default=9)
    ap.add_argument("--minseed", type=int, default=40); ap.add_argument("--M", type=int, default=48)
    o = ap.parse_args()
    t0 = time.time()
    eq, Uq, H = load_q(o.W)
    W = o.W; Wq, Hq = qdims(W, H)
    U = extended(Uq, W, H, o.M)
    Hn, Wn = U.shape
    P_ = np.pad(U, 1)
    dxx = (P_[1:-1, 2:] - 2 * P_[1:-1, 1:-1] + P_[1:-1, :-2]).astype(np.int16)
    dyy = (P_[2:, 1:-1] - 2 * P_[1:-1, 1:-1] + P_[:-2, 1:-1]).astype(np.int16)
    dxy = (P_[2:, 2:] - P_[2:, 1:-1] - P_[1:-1, 2:] + P_[1:-1, 1:-1]).astype(np.int16)
    del P_
    # the extended block's last row/col have a fake zero neighbour: mark invalid
    code = ((dxx.astype(np.int32) + 8) * 64 + (dyy + 8)) * 64 + (dxy.astype(np.int32) + 32)
    code[-1, :] = -1 - np.arange(Wn); code[:, -1] = -10 ** 6 - np.arange(Hn)
    cache = os.path.join(SCR, f"lat_{W}_{o.R}_{o.w}_{o.M}.npz")
    if os.path.exists(cache):
        z = np.load(cache); b1, b2, has2 = z["b1"], z["b2"], z["has2"]
    else:
        b1, b2, has2 = lattice_scan(code, o.R, o.w)
        np.savez(cache, b1=b1, b2=b2, has2=has2)
    print(f"lattice scan {time.time() - t0:.0f}s, frac 2-periodic {has2.mean():.4f}", flush=True)
    a, b, d = hnf(b1, b2); del b1, b2
    del code
    key = ((a * 1024 + b) * 1024 + d).astype(np.int32)      # a < 2048 always (|v| <= R)
    del a, b, d
    key[~has2] = 0
    flat = np.flatnonzero(has2).astype(np.int64); del has2
    kv = key.ravel()[flat]
    order = np.argsort(kv, kind="stable"); kv = kv[order]; flat = flat[order]; del order
    starts = np.flatnonzero(np.r_[True, kv[1:] != kv[:-1]]); ends = np.r_[starts[1:], len(kv)]
    keep = np.zeros(len(kv), bool)
    for s0, s1 in zip(starts, ends):
        if s1 - s0 >= o.minseed: keep[s0:s1] = True
    flat = flat[keep]; kv = kv[keep]; del keep
    ry, rx = np.divmod(flat, Wn)
    ka_ = (kv // 1048576).astype(np.int64); kd_ = (kv % 1024).astype(np.int64)
    y1 = np.minimum(ry + ka_, Hn); x1 = np.minimum(rx + kd_, Wn); del ka_, kd_
    # box sums of the three second differences over the HNF box, one integral image at a time (|sum| < 2^15)
    bs = []
    for x in (dxx, dyy, dxy):
        S = np.zeros((Hn + 1, Wn + 1), np.int64); S[1:, 1:] = x.cumsum(0, dtype=np.int64).cumsum(1)
        bs.append((S[y1, x1] - S[ry, x1] - S[y1, rx] + S[ry, rx]).astype(np.int32)); del S
    del ry, rx, y1, x1
    h = ((kv.astype(np.int64) * 1000003 + bs[0]) * 1000003 + bs[1]) * 1000003 + bs[2]; del bs
    _, hid = np.unique(h, return_inverse=True); del h
    hsh = np.zeros((Hn, Wn), np.int32)
    hsh.ravel()[flat] = (hid + 1).astype(np.int32); del hid, flat, kv
    lab = sk_label(hsh, background=0, connectivity=1)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    big = np.nonzero(sizes >= o.minseed)[0]
    objs = find_objects(lab)
    seeds = []
    for li in big:
        sl = objs[li - 1]
        ys, xs = np.nonzero(lab[sl] == li)
        j = len(ys) // 2
        y0, x0 = ys[j] + sl[0].start, xs[j] + sl[1].start
        k = key[y0, x0]
        seeds.append((int(sizes[li]), int(y0), int(x0), int(k // 1048576), int((k // 1024) % 1024), int(k % 1024)))
    del lab, hsh
    seeds.sort(reverse=True)
    print(f"{len(seeds)} seeds, {time.time() - t0:.0f}s", flush=True)
    owner = np.full((Hn, Wn), -1, np.int32)
    patches = []; nbad = 0
    for (sz, y0, x0, ka, kb, kd) in seeds:
        if owner[y0, x0] >= 0: continue
        if y0 + ka + 2 >= Hn - 1 or x0 + kd + 2 >= Wn - 1: continue
        try:
            A, beta, gamma, p = exact_data(U, y0, x0, ka, kb, kd)
        except (AssertionError, IndexError, ZeroDivisionError):
            nbad += 1; continue
        g = grow(U, (y0, x0), A, beta, gamma, p, ka, kb, kd)
        if g is None: continue
        (r0, c0), cells, comp = g
        ys, xs = np.nonzero(cells)
        ys = ys + r0; xs = xs + c0
        free = owner[ys, xs] < 0
        pid = len(patches)
        owner[ys[free], xs[free]] = pid
        P = Patch()
        P.id = pid; P.A = A; P.beta = beta; P.gamma = gamma; P.p = p; P.lat = (ka, kb, kd)
        P.ys = ys.astype(np.int32); P.xs = xs.astype(np.int32); P.ncore = int(comp.sum())
        P.overlap = int((~free).sum()); P.seed = (int(y0), int(x0))
        patches.append(P)
    inq = lambda P: (P.ys < Hq) & (P.xs < Wq)
    covered = (owner[:Hq, :Wq] >= 0).mean()
    print(f"{nbad} seeds rejected; {len(patches)} patches, quarter coverage {covered:.4f}, {time.time() - t0:.0f}s", flush=True)
    with open(os.path.join(SCR, f"patches_{W}.pkl"), "wb") as f:
        pickle.dump(dict(W=W, H=H, Hq=Hq, Wq=Wq, M=o.M, patches=patches, owner=owner), f)
    summ = []
    for P in patches:
        n = int(inq(P).sum())
        summ.append(dict(id=P.id, cells_quarter=n, cells=len(P.ys), A=[str(x) for x in P.A], lat=P.lat,
                         beta=[str(x) for x in P.beta], gamma=str(P.gamma), box=[int(P.ys.min()), int(P.ys.max()), int(P.xs.min()), int(P.xs.max())]))
    with open(os.path.join(SCR, f"patches_{W}.json"), "w") as f:
        json.dump(dict(W=W, H=H, coverage=covered, patches=summ[:2000]), f)


if __name__ == "__main__":
    main()
