"""Pieces of the closed-form candidate u* (top-left quadrant, c <= 0; xi from the left wall, eta down)."""
import numpy as np
from seam import seam_data


def piece_table(N=30, depth=8):
    A, res = seam_data(N, depth)
    h = res["h"]
    rows = []   # (kind, c, k, a, b, cc, gx, ge, r0): u = a xi^2/2 + b eta^2/2 + cc xi eta + gx xi + ge eta + r0
    for (c, k, sx, se, ix, ie, R) in A:
        base = dict(a=1.0, b=1.0, cc=c, gx=-ie, ge=-ix, r0=R)
        k2 = float(k) ** 2
        # P_c = q_c + (xi - sx)^2/2k^2
        rows.append(("P", c, k, 1 + 1 / k2, 1.0, c, -ie - sx / k2, -ix, R + sx * sx / (2 * k2)))
        rows.append(("Y", c, k, 1.0, 1 + 1 / k2, c, -ie, -ix - se / k2, R + se * se / (2 * k2)))
        rows.append(("q", c, k, 1.0, 1.0, c, -ie, -ix, R))
    T = np.array([r[1:] for r in rows], float)
    kinds = np.array([r[0] for r in rows])
    return kinds, T, A, h


def evaluate(T, xi, eta):
    """values of all pieces on points (xi, eta): shape (npieces, npoints)"""
    c, k, a, b, cc, gx, ge, r0 = T.T
    return (a[:, None] * xi ** 2 / 2 + b[:, None] * eta ** 2 / 2 + cc[:, None] * xi * eta
            + gx[:, None] * xi + ge[:, None] * eta + r0[:, None])


def min_pieces(T, xi, eta, chunk=200):
    best = np.full(xi.shape, np.inf); arg = np.zeros(xi.shape, int)
    for i in range(0, len(T), chunk):
        V = evaluate(T[i:i + chunk], xi, eta)
        j = V.argmin(0); v = V[j, np.arange(len(xi))]
        upd = v < best; best[upd] = v[upd]; arg[upd] = i + j[upd]
    return best, arg
