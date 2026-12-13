"""Exact patch segmentation of U* (wrapper around lines/L15/segment.py, unchanged algorithm, no disk cache).

A patch is a maximal 4-connected region where U* = F exactly, F = Q_A + beta.x + gamma + p (p Lambda_A-periodic),
learnt at a seed cell in exact rational arithmetic (L15 NOTES sec. 2). Used here only to (a) build the piece catalogue
(Hessians and canonical integer functions) and (b) score results. Returns patches on the quarter extended by a mirrored
margin M.
"""
import os, sys
import numpy as np
from scipy.ndimage import find_objects
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../L15"))
import segment as S


def segment_U(Uq, W, H, R=12, w=9, minseed=40, M=48):
    Hq, Wq = Uq.shape
    U = S.extended(Uq, W, H, M)
    Hn, Wn = U.shape
    P_ = np.pad(U, 1)
    dxx = (P_[1:-1, 2:] - 2 * P_[1:-1, 1:-1] + P_[1:-1, :-2]).astype(np.int16)
    dyy = (P_[2:, 1:-1] - 2 * P_[1:-1, 1:-1] + P_[:-2, 1:-1]).astype(np.int16)
    dxy = (P_[2:, 2:] - P_[2:, 1:-1] - P_[1:-1, 2:] + P_[1:-1, 1:-1]).astype(np.int16)
    code = ((dxx.astype(np.int32) + 8) * 64 + (dyy + 8)) * 64 + (dxy.astype(np.int32) + 32)
    code[-1, :] = -1 - np.arange(Wn); code[:, -1] = -10 ** 6 - np.arange(Hn)
    b1, b2, has2 = S.lattice_scan(code, R, w)
    a, b, d = S.hnf(b1, b2)
    key = ((a * 1024 + b) * 1024 + d).astype(np.int64)
    key[~has2] = 0
    flat = np.flatnonzero(has2)
    kv = key.ravel()[flat]
    order = np.argsort(kv, kind="stable"); kv = kv[order]; flat = flat[order]
    starts = np.flatnonzero(np.r_[True, kv[1:] != kv[:-1]]); ends = np.r_[starts[1:], len(kv)]
    keep = np.zeros(len(kv), bool)
    for s0, s1 in zip(starts, ends):
        if s1 - s0 >= minseed: keep[s0:s1] = True
    flat = flat[keep]; kv = kv[keep]
    ry, rx = np.divmod(flat, Wn)
    y1 = np.minimum(ry + kv // 1048576, Hn); x1 = np.minimum(rx + kv % 1024, Wn)
    bs = []
    for x in (dxx, dyy, dxy):
        Sm = np.zeros((Hn + 1, Wn + 1), np.int64); Sm[1:, 1:] = x.cumsum(0, dtype=np.int64).cumsum(1)
        bs.append(Sm[y1, x1] - Sm[ry, x1] - Sm[y1, rx] + Sm[ry, rx])
    h = ((kv * 1000003 + bs[0]) * 1000003 + bs[1]) * 1000003 + bs[2]
    _, hid = np.unique(h, return_inverse=True)
    hsh = np.zeros((Hn, Wn), np.int64); hsh.ravel()[flat] = hid + 1
    # 4-connected components of equal hash
    from skimage.measure import label as sk_label
    lab = sk_label(hsh, background=0, connectivity=1)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    objs = find_objects(lab)
    seeds = []
    for li in np.nonzero(sizes >= minseed)[0]:
        sl = objs[li - 1]
        ys, xs = np.nonzero(lab[sl] == li)
        j = len(ys) // 2
        y0, x0 = ys[j] + sl[0].start, xs[j] + sl[1].start
        k = key[y0, x0]
        seeds.append((int(sizes[li]), int(y0), int(x0), int(k // 1048576), int((k // 1024) % 1024), int(k % 1024)))
    seeds.sort(reverse=True)
    owner = np.full((Hn, Wn), -1, np.int32)
    patches = []
    for (sz, y0, x0, ka, kb, kd) in seeds:
        if owner[y0, x0] >= 0: continue
        if y0 + ka + 2 >= Hn - 1 or x0 + kd + 2 >= Wn - 1: continue
        try:
            A, beta, gamma, p = S.exact_data(U, y0, x0, ka, kb, kd)
        except (AssertionError, IndexError, ZeroDivisionError):
            continue
        g = S.grow(U, (y0, x0), A, beta, gamma, p, ka, kb, kd)
        if g is None: continue
        (r0, c0), cells, comp = g
        ys, xs = np.nonzero(cells); ys = ys + r0; xs = xs + c0
        free = owner[ys, xs] < 0
        pid = len(patches)
        owner[ys[free], xs[free]] = pid
        Pt = S.Patch()
        Pt.id = pid; Pt.A = A; Pt.beta = beta; Pt.gamma = gamma; Pt.p = p; Pt.lat = (ka, kb, kd)
        Pt.ys = ys.astype(np.int32); Pt.xs = xs.astype(np.int32); Pt.seed = (int(y0), int(x0))
        patches.append(Pt)
    return patches, owner, U
