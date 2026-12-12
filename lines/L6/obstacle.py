"""Discrete obstacle relaxation of the cap problem.

v = U - B (B = band x(x-W-1)), relaxed class: real v, v >= 0, Lap v <= 1 at every interior site,
v = x(W+1-x) on the top sink row, 0 on side sinks.  Minimal element v* (half-strip, truncated at depth Hh
with v = 0 below; exact if supp v* does not reach the truncation).  Solved by primal-dual active set
(finite termination for M-matrices).  Returns v* and the support depth (rows with v* > 0).
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def lap_matrix(Hh, W):
    ex = np.ones(W); ey = np.ones(Hh)
    Dx = sp.diags([ex[:-1], -2 * ex, ex[:-1]], [-1, 0, 1])
    Dy = sp.diags([ey[:-1], -2 * ey, ey[:-1]], [-1, 0, 1])
    return (sp.kron(sp.eye(Hh), Dx) + sp.kron(Dy, sp.eye(W))).tocsr()


def obstacle(W, Hh, f=1.0, maxit=200, verbose=False):
    """min v: v>=0, Lap v <= f, v=g on top sink. Arrays (Hh, W), row 0 = first interior row."""
    L = lap_matrix(Hh, W)
    x = np.arange(1, W + 1)
    g = (x * (W + 1 - x)).astype(float)
    # Lap v = L v + bnd, bnd = g on row 0
    bnd = np.zeros((Hh, W)); bnd[0] = g
    bnd = bnd.ravel()
    n = Hh * W
    rhs_full = f - bnd                      # L v <= f - bnd
    # initial inactive set: rows < 0.8*W
    inactive = (np.repeat(np.arange(Hh), W) < 0.8 * W)
    for it in range(maxit):
        I = np.where(inactive)[0]
        v = np.zeros(n)
        LII = L[I][:, I]
        v[I] = spla.spsolve(LII.tocsc(), rhs_full[I])
        lam = rhs_full - L @ v               # slack in Lap v <= f; must be >= 0 on active set
        new = (v > 1e-12) | (lam < -1e-12)
        new = new | (inactive & (v > 0))
        new_inactive = np.where(inactive, v > 1e-12, lam < -1e-12)
        if verbose:
            print(it, inactive.sum(), new_inactive.sum())
        if np.array_equal(new_inactive, inactive):
            break
        inactive = new_inactive
    v = v.reshape(Hh, W)
    return v, it


def support_depth(v, tol=1e-9):
    rows = np.where((v > tol).any(axis=1))[0]
    return rows.max() + 1 if len(rows) else 0   # number of rows (from top) touched


if __name__ == "__main__":
    import sys, time
    for W in map(int, sys.argv[1:]):
        t = time.time()
        Hh = int(0.9 * W) + 4
        v, it = obstacle(W, Hh)
        d = support_depth(v)
        lam_ok = True
        print(W, d, d / (W + 1), it, round(time.time() - t, 1), "min v", v.min())


def obstacle_ws(W, Hh, init_inactive, f=1.0, maxit=500):
    L = lap_matrix(Hh, W)
    x = np.arange(1, W + 1)
    g = (x * (W + 1 - x)).astype(float)
    bnd = np.zeros((Hh, W)); bnd[0] = g
    rhs_full = f - bnd.ravel()
    inactive = init_inactive.ravel().copy()
    n = Hh * W
    for it in range(maxit):
        I = np.where(inactive)[0]
        v = np.zeros(n)
        v[I] = spla.spsolve(L[I][:, I].tocsc(), rhs_full[I])
        lam = rhs_full - L @ v
        new_inactive = np.where(inactive, v > 1e-12, lam < -1e-12)
        if np.array_equal(new_inactive, inactive):
            break
        inactive = new_inactive
    v = v.reshape(Hh, W)
    lam = lam.reshape(Hh, W)
    return v, lam, it


def kkt(v, lam):
    """max violations: v<0, Lap v > 1 (lam<0), complementarity v*lam."""
    return float(-min(v.min(), 0)), float(-min(lam.min(), 0)), float(np.abs(v * lam).max())


def depth_profile(v, tol=1e-9):
    """for each column, number of rows from the top with v > tol (support is y-convex here)."""
    return (v > tol).sum(axis=0)


def solve_chain(Ws, Hfac=0.8):
    out = {}
    prev = None
    for W in Ws:
        Hh = int(Hfac * W) + 4
        if prev is None:
            init = np.repeat(np.arange(Hh)[:, None], W, 1) < 0.65 * W
        else:
            pW, pprof = prev
            xs = (np.arange(1, W + 1)) / (W + 1) * (pW + 1) - 1
            prof = np.interp(xs, np.arange(pW), pprof) * (W + 1) / (pW + 1)
            init = np.arange(Hh)[:, None] < prof[None, :]
        v, lam, it = obstacle_ws(W, Hh, init)
        prof = depth_profile(v)
        assert prof.max() < Hh - 2
        out[W] = (v, lam, it)
        prev = (W, prof)
    return out
