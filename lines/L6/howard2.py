"""Nested policy iteration: outer loop fixes the option o(x) (argmin over options of the directional max,
or the 5-point floor option); inner Howard loop solves the resulting max-type (convex) problem
u = max(band, max_e L_{o(x),e} u) exactly. Finished/certified by Gauss-Seidel residual."""
import numpy as np, numba as nb
import scipy.sparse.linalg as spla
from mono_nb import pack, sweep, residual
from howard import assemble


@nb.njit(cache=True)
def arms_at(u, j, i, s, ins, tj, ti, fx, l2, base, coef):
    nd = s.shape[0]
    for d in range(nd):
        A = 0.0; Bc = 0.0; ss = 0.0
        for k in range(2):
            sv = s[d, k, j, i]
            val = u[tj[d, k, j, i], ti[d, k, j, i]] if ins[d, k, j, i] else fx[d, k, j, i]
            A += val / sv; Bc += 1.0 / sv; ss += sv
        base[d] = A / Bc; coef[d] = ss / 2 * l2[d] / Bc


@nb.njit(cache=True)
def floor_val(u, j, i, floor, h2, bottom):
    Mm, Nn = u.shape
    up = u[j - 1, i] if j > 0 else 0.0
    dn = u[j + 1, i] if j < Mm - 1 else bottom[i]
    lf = u[j, i - 1] if i > 0 else 0.0
    rt = u[j, i + 1] if i < Nn - 1 else 0.0
    return (up + dn + lf + rt - (2 + floor) * h2) / 4


@nb.njit(cache=True)
def choose_options(u, s, ins, tj, ti, fx, l2, lam, floor, h2, bottom):
    Mm, Nn = u.shape
    nd = s.shape[0]
    osel = np.full((Mm, Nn), -1, np.int64)
    base = np.empty(nd); coef = np.empty(nd)
    for j in range(Mm):
        for i in range(Nn):
            best = floor_val(u, j, i, floor, h2, bottom)
            arms_at(u, j, i, s, ins, tj, ti, fx, l2, base, coef)
            for o in range(lam.shape[0]):
                tc = -1e300
                for d in range(nd):
                    t = base[d] - lam[o, d] * coef[d]
                    if t > tc:
                        tc = t
                        if tc >= best: break
                if tc < best:
                    best = tc; osel[j, i] = o
    return osel


@nb.njit(cache=True)
def inner_policy(u, osel, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle):
    Mm, Nn = u.shape
    nd = s.shape[0]
    typ = np.zeros((Mm, Nn), np.int64); dsel = np.zeros((Mm, Nn), np.int64)
    base = np.empty(nd); coef = np.empty(nd)
    for j in range(Mm):
        for i in range(Nn):
            o = osel[j, i]
            if o < 0:
                best = floor_val(u, j, i, floor, h2, bottom); bt = 1; bd = 0
            else:
                arms_at(u, j, i, s, ins, tj, ti, fx, l2, base, coef)
                best = -1e300; bt = 2; bd = 0
                for d in range(nd):
                    t = base[d] - lam[o, d] * coef[d]
                    if t > best:
                        best = t; bd = d
            if obstacle and best <= band[j, i]:
                bt = 0
            typ[j, i] = bt; dsel[j, i] = bd
    return typ, dsel


def solve_nested(S, u0, outer=200, inner=50, tol=1e-13, verbose=False, gs_finish=200000):
    P = pack(S)
    s, ins, tj, ti, fx, l2 = P
    lam = np.ascontiguousarray(S.lam) if len(S.opts) else np.zeros((0, len(S.arms)))
    xb = np.arange(1, S.N) * S.h; bottom = xb * (xb - 1) * (0 if S.full else 1)
    args = (s, ins, tj, ti, fx, l2, lam, S.floor, S.h ** 2, S.band, bottom, S.obstacle)
    u = u0.copy()
    prev_o = None
    for ko in range(outer):
        osel = choose_options(u, s, ins, tj, ti, fx, l2, lam, S.floor, S.h ** 2, bottom)
        last = None
        for ki in range(inner):
            typ, dsel = inner_policy(u, osel, *args)
            key = (typ * 4096 + dsel).tobytes()
            if key == last: break
            last = key
            A, b = assemble(S, P, typ, dsel, np.maximum(osel, 0), lam)
            u = spla.spsolve(A.tocsc(), b).reshape(u.shape)
        r = residual(u, *args)
        if verbose: print("outer", ko, "inner", ki, "res", r, flush=True)
        if r < tol: break
        same = prev_o is not None and np.array_equal(osel, prev_o)
        prev_o = osel
        if same:
            # option assignment stuck: a few GS sweeps to move it
            for _ in range(20): sweep(u, *args, 1.0)
    it = 0
    while residual(u, *args) >= tol and it < gs_finish:
        sweep(u, *args, 1.0); it += 1
    return u, ko, it, residual(u, *args)
