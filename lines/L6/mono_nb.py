"""Numba Gauss-Seidel / nonlinear SOR for the scheme in monotone.py (same discretisation)."""
import numpy as np
import numba as nb
from monotone import Scheme


def pack(S):
    nd = len(S.arms)
    sh = S.I.shape
    s = np.empty((nd, 2) + sh); ins = np.empty((nd, 2) + sh, np.bool_)
    tj = np.empty((nd, 2) + sh, np.int64); ti = np.empty((nd, 2) + sh, np.int64)
    fx = np.empty((nd, 2) + sh); l2 = np.empty(nd)
    for d, a in enumerate(S.arms):
        l2[d] = a["len2"]
        for k in range(2):
            s[d, k], ins[d, k], tj[d, k], ti[d, k], fx[d, k] = a["arm"][k]
    return s, ins, tj, ti, fx, l2


@nb.njit(cache=True)
def Tpoint(u, j, i, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle):
    nd = s.shape[0]
    Mm, Nn = u.shape
    # floor option (5-point)
    up = u[j - 1, i] if j > 0 else 0.0
    dn = u[j + 1, i] if j < Mm - 1 else bottom[i]
    lf = u[j, i - 1] if i > 0 else 0.0
    rt = u[j, i + 1] if i < Nn - 1 else 0.0
    best = (up + dn + lf + rt - (2 + floor) * h2) / 4
    base = np.empty(nd); coef = np.empty(nd)
    for d in range(nd):
        A = 0.0; Bc = 0.0; ss = 0.0
        for k in range(2):
            sv = s[d, k, j, i]
            val = u[tj[d, k, j, i], ti[d, k, j, i]] if ins[d, k, j, i] else fx[d, k, j, i]
            A += val / sv; Bc += 1.0 / sv; ss += sv
        base[d] = A / Bc; coef[d] = ss / 2 * l2[d] / Bc
    no = lam.shape[0]
    for o in range(no):
        tc = -1e300
        for d in range(nd):
            t = base[d] - lam[o, d] * coef[d]
            if t > tc:
                tc = t
                if tc >= best:
                    break
        if tc < best:
            best = tc
    if obstacle and best < band[j, i]:
        best = band[j, i]
    return best


@nb.njit(cache=True)
def sweep(u, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle, omega):
    Mm, Nn = u.shape
    res = 0.0
    for j in range(Mm):
        for i in range(Nn):
            t = Tpoint(u, j, i, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle)
            r = abs(t - u[j, i])
            if r > res: res = r
            nv = u[j, i] + omega * (t - u[j, i])
            if obstacle and nv < band[j, i]:
                nv = band[j, i]
            u[j, i] = nv
    return res


@nb.njit(cache=True)
def residual(u, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle):
    Mm, Nn = u.shape
    res = 0.0
    for j in range(Mm):
        for i in range(Nn):
            t = Tpoint(u, j, i, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle)
            r = abs(t - u[j, i])
            if r > res: res = r
    return res


def solve(S, u0, omega=1.0, tol=1e-12, maxit=100000, verbose=False):
    s, ins, tj, ti, fx, l2 = pack(S)
    u = u0.copy()
    lam = np.ascontiguousarray(S.lam) if len(S.opts) else np.zeros((0, len(S.arms)))
    N = S.N
    xb = np.arange(1, N) * S.h
    bottom = xb * (xb - 1) * (0 if S.full else 1)
    args = (s, ins, tj, ti, fx, l2, lam, S.floor, S.h ** 2, S.band, bottom, S.obstacle)
    for it in range(maxit):
        r = sweep(u, *args, omega)
        if verbose and it % 200 == 0:
            print(it, r, flush=True)
        if r < tol:
            break
    return u, it, residual(u, *args)


def interp_up(uc, Nc, N, L):
    """bilinear interpolation of a coarse interior solution onto a finer grid (walls 0)."""
    from scipy.interpolate import RegularGridInterpolator
    Mc = uc.shape[0] + 1
    full = np.zeros((Mc + 1, Nc + 1))
    full[1:Mc, 1:Nc] = uc
    xb = np.arange(Nc + 1) / Nc
    full[Mc] = xb * (xb - 1)
    f = RegularGridInterpolator((np.arange(Mc + 1) / Nc, xb), full)
    M = int(round(L * N))
    J, I = np.meshgrid(np.arange(1, M) / N, np.arange(1, N) / N, indexing="ij")
    return f(np.stack([J, I], -1))
