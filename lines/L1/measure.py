"""Measurements on a verified quarter identity + exact quarter potential (line L1).

Coordinates: X = x + 1, Y = y + 1 (1-based, sink at 0 and W+1), xi = X/(W+1), eta = Y/(W+1), u = U/(W+1)^2.

* cap: rows above the central full-width band of 2s (same definition as sandpile.core.cap_rows).
* crease: on the centre column, the last Y0 = (1,2,0) row above the P0 run through row 0.45 W; beta_crease = (y_last + 1.5)/(W+1)
  (midpoint between the last Y0 cell and the next cell, 1-based units).
* pieces P_n = (2,1,-n), Y_n = (1,2,-n) (n = 0, 1, 2), detected as in legacy/code/seam.py (8x8 box average of the
  second differences within 1e-3 of the target Hessian, largest component, eroded), then the linear part and constant
  are least-squares fitted. Seam point S(-n) = critical point of P_n - Y_n (where the gap vanishes).
  beta_fit = S_eta(0); y0_fit = vertex of P0 in eta (-g_eta of P0) = continuum cap height.
"""
import numpy as np
from scipy.ndimage import uniform_filter, label, binary_erosion


def cap_rows_q(eq):
    full = np.all(eq == 2, axis=1)
    t = eq.shape[0] - 1
    if not full[t]:
        return None
    while t > 0 and full[t - 1]:
        t -= 1
    return int(t)


def block_from_quarter(Uq, W, H, N):
    """Top-left (N+2) x (N+2) block of the full symmetric U (N+2 <= H/2 assumed for rows)."""
    Wq = Uq.shape[1]
    n = N + 2
    rows = Uq[:n]
    cols = np.arange(n)
    src = np.where(cols < Wq, cols, W - 1 - cols)
    return rows[:, src]


def _fit_components(U, F, Hs, L, minsize, k, topk=6):
    """Fit the top-k connected components (by size) of cells whose box-averaged Hessian equals Hs."""
    a, b, c = Hs
    m = (np.abs(F[0] - a) < 1e-3) & (np.abs(F[1] - b) < 1e-3) & (np.abs(F[2] - c) < 1e-3)
    lab, n = label(m)
    if n == 0:
        return []
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = [int(i) for i in np.argsort(sizes)[::-1][:topk] if sizes[i] >= minsize]
    out = []
    for i in order:
        comp = lab == i
        for it in (k // 2, 2, 0):
            mm = binary_erosion(comp, iterations=it) if it else comp
            if mm.sum() >= 30:
                break
        ys, xs = np.nonzero(mm)
        X = xs + 1.0; Y = ys + 1.0
        rest = U[ys, xs] - (a / 2 * X ** 2 + c * X * Y + b / 2 * Y ** 2)
        Am = np.c_[X, Y, np.ones(len(X))]
        sol, *_ = np.linalg.lstsq(Am, rest, rcond=None)
        res = rest - Am @ sol
        out.append(dict(A=np.array([[a, c], [c, b]], float), g=sol[:2] / L, r=sol[2] / L ** 2,
                        cells=int(sizes[i]), fit_cells=int(len(X)), periodic_amp_lattice=float(res.max() - res.min()),
                        ymin=int(ys.min()), ymax=int(ys.max()), xmin=int(xs.min()), xmax=int(xs.max())))
    return out


def _runs(dxx, dyy, n):
    """Run-length encoding of (dxx, dyy) down the centre column: list of [dxx, dyy, first_row, length]."""
    out = []
    for y in range(n):
        k = (int(dxx[y]), int(dyy[y]))
        if out and (out[-1][0], out[-1][1]) == k:
            out[-1][3] += 1
        else:
            out.append([k[0], k[1], y, 1])
    return out


def contact(q1, q2):
    A = q1["A"] - q2["A"]; g = q1["g"] - q2["g"]; r0 = q1["r"] - q2["r"]
    z = np.linalg.solve(A, -g)
    return z, float(0.5 * z @ A @ z + g @ z + r0)


def measure(eq, Uq, W, H, nmax=2, k=8, frac=0.62):
    L = W + 1
    out = dict(W=W, H=H)
    out["cap"] = cap_rows_q(eq)
    # crease on the centre column (rep column Wq-1; for even W it equals column Wq by symmetry)
    Wq = Uq.shape[1]
    cx = Wq - 1
    col = Uq[:, cx].astype(np.int64)
    rx = W - 1 - Wq if W - 1 >= Wq else None  # rep of right neighbour of cx: min(cx+1, W-2-cx)
    right = Uq[:, min(cx + 1, W - 2 - cx)] if cx + 1 <= W - 1 else np.zeros_like(col)
    left = Uq[:, cx - 1]
    dxx = left + right - 2 * col
    P = np.concatenate([[0], col])
    dyy = np.empty_like(col); dyy[:-1] = P[:-2] + col[1:] - 2 * col[:-1]
    # P0 run on the centre column containing row 0.45 W, then up to the last Y0 row above it
    y = int(0.45 * W)
    if not (dxx[y] == 2 and dyy[y] == 1):
        out["crease_note"] = f"centre column at row {y} is not P0: ({dxx[y]},{dyy[y]})"
    else:
        while dxx[y - 1] == 2 and dyy[y - 1] == 1:
            y -= 1
        out["crease_first_P0_row"] = y
        yy = y - 1
        while yy > 0 and dyy[yy] != 2:   # Y0 has dyy = 2 (dxx is period-2 at the exact centre when W is odd)
            yy -= 1
        out["crease_last_Y0_row"] = yy   # rows strictly between: dyy = 1 but not P0, e.g. (1,1,0) (finite-size)
        out["beta_crease"] = (yy + 1.5) / L
        out["centre_profile"] = _runs(dxx, dyy, out["cap"] + 2 if out["cap"] else len(col) - 1)
    # piece fits in the top-left N x N block
    N = int(frac * W)
    U = block_from_quarter(Uq, W, H, N).astype(np.float64)
    Pd = np.pad(U, 1)
    D = [(Pd[1:-1, 2:] - 2 * Pd[1:-1, 1:-1] + Pd[1:-1, :-2])[:N, :N].astype(np.float32),
         (Pd[2:, 1:-1] - 2 * Pd[1:-1, 1:-1] + Pd[:-2, 1:-1])[:N, :N].astype(np.float32),
         (Pd[2:, 2:] - Pd[2:, 1:-1] - Pd[1:-1, 2:] + Pd[1:-1, 1:-1])[:N, :N].astype(np.float32)]
    del Pd
    F = [uniform_filter(v, k, mode="nearest") for v in D]
    del D
    pieces = {}
    for n in range(0, nmax + 1):
        Pc = _fit_components(U, F, (2, 1, -n), L, 400, k)
        Yc = _fit_components(U, F, (1, 2, -n), L, 400, k)
        best = None
        for i, p in enumerate(Pc):
            for j, y in enumerate(Yc):
                z, gap = contact(p, y)
                cand = (abs(gap) * L * L, i, j, z, gap)
                if best is None or cand[0] < best[0]:
                    best = cand
        if best is None:
            continue
        gl, i, j, z, gap = best
        for nm, q, idx in ((f"P{n}", Pc[i], i), (f"Y{n}", Yc[j], j)):
            pieces[nm] = dict(g=q["g"].tolist(), r=q["r"], cells=q["cells"], fit_cells=q["fit_cells"], rank=idx,
                              periodic_amp_lattice=q["periodic_amp_lattice"], box=[q["ymin"], q["ymax"], q["xmin"], q["xmax"]])
        out[f"S({-n})"] = [float(z[0]), float(z[1])]
        out[f"gap_lattice({-n})"] = float(gap * L * L)
        out[f"S_lattice({-n})"] = [float(z[0] * L - 1), float(z[1] * L - 1)]  # 0-based cell coordinates
    out["pieces"] = pieces
    if "S(0)" in out:
        out["beta_fit"] = out["S(0)"][1]
    if "P0" in pieces:
        out["y0_fit"] = float(-pieces["P0"]["g"][1])
        if "beta_fit" in out:
            out["y0^2+beta^2"] = out["y0_fit"] ** 2 + out["beta_fit"] ** 2
    if out["cap"] is not None:
        out["ratio_cap"] = 2 * out["cap"] / W
    return out
