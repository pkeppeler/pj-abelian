"""Policy iteration (Howard-type) accelerator for the monotone scheme: at each step pick, per point,
the active branch (band / floor 5-point / option o along direction e), solve the resulting linear
system exactly, repeat; finish with Gauss-Seidel sweeps to certify the fixed point (residual)."""
import numpy as np, numba as nb
import scipy.sparse as sp, scipy.sparse.linalg as spla
from mono_nb import pack, sweep, residual


@nb.njit(cache=True)
def policy(u, s, ins, tj, ti, fx, l2, lam, floor, h2, band, bottom, obstacle):
    Mm, Nn = u.shape
    nd = s.shape[0]
    typ = np.zeros((Mm, Nn), np.int64); dsel = np.zeros((Mm, Nn), np.int64); osel = np.zeros((Mm, Nn), np.int64)
    base = np.empty(nd); coef = np.empty(nd)
    for j in range(Mm):
        for i in range(Nn):
            up = u[j - 1, i] if j > 0 else 0.0
            dn = u[j + 1, i] if j < Mm - 1 else bottom[i]
            lf = u[j, i - 1] if i > 0 else 0.0
            rt = u[j, i + 1] if i < Nn - 1 else 0.0
            best = (up + dn + lf + rt - (2 + floor) * h2) / 4
            bt, bd, bo = 1, 0, 0
            for d in range(nd):
                A = 0.0; Bc = 0.0; ss = 0.0
                for k in range(2):
                    sv = s[d, k, j, i]
                    val = u[tj[d, k, j, i], ti[d, k, j, i]] if ins[d, k, j, i] else fx[d, k, j, i]
                    A += val / sv; Bc += 1.0 / sv; ss += sv
                base[d] = A / Bc; coef[d] = ss / 2 * l2[d] / Bc
            for o in range(lam.shape[0]):
                tc = -1e300; td = 0
                for d in range(nd):
                    t = base[d] - lam[o, d] * coef[d]
                    if t > tc:
                        tc = t; td = d
                if tc < best:
                    best = tc; bt = 2; bd = td; bo = o
            if obstacle and best <= band[j, i]:
                bt = 0
            typ[j, i] = bt; dsel[j, i] = bd; osel[j, i] = bo
    return typ, dsel, osel


def assemble(S, P, typ, dsel, osel, lam):
    s, ins, tj, ti, fx, l2 = P
    Mm, Nn = typ.shape
    n = Mm * Nn
    idx = np.arange(n).reshape(Mm, Nn)
    rows, cols, vals = [], [], []
    rhs = np.zeros((Mm, Nn))
    h2 = S.h ** 2
    J, I = np.mgrid[0:Mm, 0:Nn]
    # band rows
    m0 = typ == 0
    rows.append(idx[m0]); cols.append(idx[m0]); vals.append(np.ones(m0.sum())); rhs[m0] = S.band[m0]
    # floor rows: 4u - nbrs = -(2+floor) h2 (+ boundary)
    m1 = typ == 1
    rows.append(idx[m1]); cols.append(idx[m1]); vals.append(4 * np.ones(m1.sum()))
    rhs[m1] = -(2 + S.floor) * h2
    xb = np.arange(1, Nn + 1) * S.h; bottom = xb * (xb - 1) * (0 if S.full else 1)
    for dj, di in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        jj, ii = J + dj, I + di
        inside = (jj >= 0) & (jj < Mm) & (ii >= 0) & (ii < Nn)
        mm = m1 & inside
        rows.append(idx[mm]); cols.append(idx[jj[mm], ii[mm]]); vals.append(-np.ones(mm.sum()))
        mb = m1 & (jj == Mm)
        rhs[mb] += bottom[ii[mb]]
    # directional rows: u (1/sf + 1/sb) - u_f/sf - u_b/sb = -lam * (sf+sb)/2 * l2
    m2 = typ == 2
    jj0, ii0 = J[m2], I[m2]
    d = dsel[m2]; o = osel[m2]
    Bc = np.zeros(m2.sum()); r2 = -lam[o, d] * l2[d]
    ssum = np.zeros(m2.sum())
    for k in range(2):
        sv = s[d, k, jj0, ii0]
        Bc += 1 / sv; ssum += sv
        inn = ins[d, k, jj0, ii0]
        rows.append(idx[jj0, ii0][inn]); cols.append(idx[tj[d, k, jj0, ii0][inn], ti[d, k, jj0, ii0][inn]])
        vals.append(-1 / sv[inn])
        r2 = r2 + np.where(inn, 0, fx[d, k, jj0, ii0] / sv) * 0  # placeholder (added below)
    rows.append(idx[jj0, ii0]); cols.append(idx[jj0, ii0]); vals.append(Bc)
    rr = -lam[o, d] * l2[d] * ssum / 2
    for k in range(2):
        sv = s[d, k, jj0, ii0]; inn = ins[d, k, jj0, ii0]
        rr = rr + np.where(inn, 0.0, fx[d, k, jj0, ii0] / sv)
    rhs[jj0, ii0] = rr
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    return A, rhs.ravel()


def solve_howard(S, u0, maxpi=300, tol=1e-13, verbose=False, gs_finish=20000):
    P = pack(S)
    s, ins, tj, ti, fx, l2 = P
    lam = np.ascontiguousarray(S.lam) if len(S.opts) else np.zeros((0, len(S.arms)))
    xb = np.arange(1, S.N) * S.h; bottom = xb * (xb - 1) * (0 if S.full else 1)
    args = (s, ins, tj, ti, fx, l2, lam, S.floor, S.h ** 2, S.band, bottom, S.obstacle)
    u = u0.copy()
    it = 0
    best_r = np.inf
    for k in range(maxpi):
        typ, dsel, osel = policy(u, *args)
        A, b = assemble(S, P, typ, dsel, osel, lam)
        try:
            un = spla.spsolve(A.tocsc(), b).reshape(u.shape)
            ok = np.all(np.isfinite(un))
        except Exception:
            ok = False
        if ok:
            rn = residual(un, *args)
            if rn < best_r * 4:      # accept unless it blew up
                u = un
        # a few Gauss-Seidel sweeps to break policy cycles
        for _ in range(30):
            r = sweep(u, *args, 1.0); it += 1
        best_r = min(best_r, r)
        if verbose:
            print("pi", k, r, flush=True)
        if r < tol:
            break
    for _ in range(gs_finish):
        r = sweep(u, *args, 1.0); it += 1
        if r < tol:
            break
    return u, k, it, residual(u, *args)
