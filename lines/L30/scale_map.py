"""Local piece scale of v_inf: for each cell, the radius of the largest square window around it on which the
Laplacian pattern s = 2 + Lap v is periodic under two independent lattice vectors (primitive, |t|_inf <= TMAX).
Large periodic pieces (P0, Y0, LPS circle patches) get large scale; seams, defect lines and the fractal residue
get small scale. Used only to choose the perturbation sets R_l = {scale < l} (WINDOW.md sec. 3); nothing proved
depends on it.

usage: python3 scale_map.py W v.bin out_scale.npy [TMAX]
"""
import sys, math
import numpy as np
from scipy.ndimage import distance_transform_cdt


def load_v(W, fn):
    a = np.fromfile(fn, dtype=np.int32)
    c = a.size // W
    v = np.zeros((c + 3, W + 2), dtype=np.int64)
    v[1:c + 1, 1:W + 1] = a.reshape(c, W)
    L = W + 1
    v[0, 1:W + 1] = [x * (L - x) for x in range(1, W + 1)]
    return v, c


def lap_s(v, c, W):
    s = 2 + v[0:c, 1:W + 1] + v[2:c + 2, 1:W + 1] + v[1:c + 1, 0:W] + v[1:c + 1, 2:W + 2] - 4 * v[1:c + 1, 1:W + 1]
    return s  # rows 1..c, cols 1..W


def scale_map(s, tmax=12):
    c, W = s.shape
    best1 = np.zeros(s.shape, dtype=np.int32)
    best2 = np.zeros(s.shape, dtype=np.int32)
    for dy in range(0, tmax + 1):
        for dx in range(-tmax, tmax + 1):
            if dy == 0 and dx <= 0:
                continue
            if math.gcd(abs(dx), dy) != 1:
                continue
            E = np.zeros(s.shape, dtype=bool)
            # E[p] = s(p) == s(p+t), p and p+t inside
            y0, y1 = 0, c - dy
            x0, x1 = max(0, -dx), min(W, W - dx)
            if y1 <= y0 or x1 <= x0:
                continue
            E[y0:y1, x0:x1] = s[y0:y1, x0:x1] == s[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
            d = distance_transform_cdt(E, metric='chessboard').astype(np.int32)  # distance to nearest False
            # keep top-2 per cell
            m = d > best1
            best2 = np.where(m, best1, np.maximum(best2, d))
            best1 = np.where(m, d, best1)
    return best2


if __name__ == '__main__':
    W = int(sys.argv[1]); v, c = load_v(W, sys.argv[2])
    tmax = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    sc = scale_map(lap_s(v, c, W), tmax)
    np.save(sys.argv[3], sc)
    for l in (2, 4, 8, 16, 32):
        print(f'W={W} c={c} l={l}: |R_l| = {(sc < l).sum()} cells = {(sc < l).mean():.4f} of the cap box')
