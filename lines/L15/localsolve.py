"""Least admissible function on a region (exact, integer).

Principle [proved, from the definition of U*]: U* is the least integer function with Lap U <= 3 (U = 0 off the grid).
For any finite region R, U*|R is therefore the least integer w on R with Lap w <= 3 on R and w = U* outside R
(the patched function min(U*, w) is admissible: lowering values only lowers neighbours' Laplacians).
least_fill(m, R): the least admissible w with w = m outside R, computed as m - v with v the LARGEST integer function,
v = 0 off R, with 4 v(x) <= sum_{y~x} v(y) + 3 - Lap m(x) on R; found by monotone iteration from an upper bound v0.
Requires Lap m <= 3 on R (true for min of patch functions).
"""
import numpy as np


def lap(f):
    P = np.pad(f, 1, mode="edge")  # only used on interior cells
    return P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * f


def least_fill(m, R, v0=64, maxit=100000):
    """m: int64 array (values on a box containing R and a 1-cell margin), R: bool mask (False on the box border)."""
    assert not (R[0].any() or R[-1].any() or R[:, 0].any() or R[:, -1].any())
    t = lap(m)
    slack = 3 - t
    if (slack[R] < 0).any():
        raise ValueError("Lap m > 3 inside R")
    v = np.where(R, v0, 0).astype(np.int64)
    for it in range(maxit):
        P = np.pad(v, 1)
        s = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:]
        nv = np.where(R, np.minimum(v, np.floor_divide(s + slack, 4)), 0)
        if np.array_equal(nv, v):
            break
        v = nv
    else:
        raise RuntimeError("no convergence")
    if (v[R] >= v0).any():
        raise RuntimeError("upper bound v0 too small")
    return m - v, v
