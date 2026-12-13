"""Memory-lean copy of L1's measure.measure (same outputs, about half the peak memory).

L1's version holds U as float64, a padded float64 copy, three float32 second differences and their three box filters at
once, which is about 14 GB at W = 28800 (it was OOM-killed there). This one keeps U as int64 (exact; the fit only reads
U[ys, xs], and int64 - float64 gives the same float64 values since |U| < 2^53), builds each second difference in row
blocks straight into float32 (exact small integers, same values as L1's), and filters one at a time.
The piece fits use the same cells and the same least-squares problem as L1's _fit_components, but solve it by a
chunked QR (TSQR on [X, Y, 1 | rest]) instead of one np.linalg.lstsq on a 1e8 x 3 matrix, and the six masks are built
before the box filters are freed. So fits agree with L1's to rounding, not bit for bit.
Checked against L1's measure at 9600 and 16800: cap/crease identical, fitted values agree to the tolerance in
results/measure_lean_check.txt.
usage: python measure_lean.py W H Uq.int64 eq.raw  (prints JSON)"""
import os, sys, json
import numpy as np
from scipy.ndimage import uniform_filter, label, binary_erosion
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L1"))
import measure as M


def _d2(U, N, which, blk=2048):
    out = np.empty((N, N), np.float32)
    for r0 in range(0, N, blk):
        r1 = min(N, r0 + blk)
        lo = max(r0 - 1, 0)
        S = U[lo:r1 + 1, :N + 1]          # rows lo..r1, cols 0..N
        Z = np.zeros((S.shape[0] + (1 if r0 == 0 else 0), N + 2), np.int64)   # pad: zero row above row 0, zero col left
        Z[(1 if r0 == 0 else 0):, 1:] = S
        o = 1                              # Z row index of U row r0 is (r0 - lo) + pad = 1 in both cases
        C = Z[o:o + (r1 - r0), 1:N + 1]
        if which == 0:
            d = Z[o:o + (r1 - r0), 2:N + 2] - 2 * C + Z[o:o + (r1 - r0), 0:N]
        elif which == 1:
            d = Z[o + 1:o + 1 + (r1 - r0), 1:N + 1] - 2 * C + Z[o - 1:o - 1 + (r1 - r0), 1:N + 1]
        else:
            d = Z[o + 1:o + 1 + (r1 - r0), 2:N + 2] - Z[o + 1:o + 1 + (r1 - r0), 1:N + 1] - Z[o:o + (r1 - r0), 2:N + 2] + C
        out[r0:r1] = d
    return out


def _fit_lean(U, m, Hs, L, minsize, k, topk=6, chunk=1 << 22):
    """Same as L1's _fit_components given the mask m, with a chunked QR least-squares solve."""
    a, b, c = Hs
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
        del comp
        ys, xs = np.nonzero(mm); del mm
        R = np.zeros((0, 4))
        for s0 in range(0, len(ys), chunk):
            X = xs[s0:s0 + chunk] + 1.0; Y = ys[s0:s0 + chunk] + 1.0
            rest = U[ys[s0:s0 + chunk], xs[s0:s0 + chunk]] - (a / 2 * X ** 2 + c * X * Y + b / 2 * Y ** 2)
            R = np.linalg.qr(np.vstack([R, np.c_[X, Y, np.ones(len(X)), rest]]), mode="r")
        sol = np.linalg.solve(R[:3, :3], R[:3, 3])
        lo, hi = np.inf, -np.inf
        for s0 in range(0, len(ys), chunk):
            X = xs[s0:s0 + chunk] + 1.0; Y = ys[s0:s0 + chunk] + 1.0
            rest = U[ys[s0:s0 + chunk], xs[s0:s0 + chunk]] - (a / 2 * X ** 2 + c * X * Y + b / 2 * Y ** 2)
            res = rest - (sol[0] * X + sol[1] * Y + sol[2])
            lo, hi = min(lo, res.min()), max(hi, res.max())
        out.append(dict(A=np.array([[a, c], [c, b]], float), g=sol[:2] / L, r=sol[2] / L ** 2,
                        cells=int(sizes[i]), fit_cells=int(len(xs)), periodic_amp_lattice=float(hi - lo),
                        ymin=int(ys.min()), ymax=int(ys.max()), xmin=int(xs.min()), xmax=int(xs.max())))
    return out


def _mask(F, Hs, blk=2048):
    m = np.empty(F[0].shape, bool)
    for r0 in range(0, m.shape[0], blk):
        sl = slice(r0, r0 + blk)
        m[sl] = (np.abs(F[0][sl] - Hs[0]) < 1e-3) & (np.abs(F[1][sl] - Hs[1]) < 1e-3) & (np.abs(F[2][sl] - Hs[2]) < 1e-3)
    return m


def measure(eq, Uq, W, H, nmax=2, k=8, frac=0.62):
    L = W + 1
    # cap + crease: L1's own code (column-only, cheap), called with no piece fits and a tiny block
    head = M.measure(eq, Uq, W, H, nmax=-1, k=k, frac=4.0 / W)   # nmax=-1: no piece fits; N tiny
    out = {kk: v for kk, v in head.items() if kk not in ("pieces", "ratio_cap")}
    N = int(frac * W)
    U = np.ascontiguousarray(M.block_from_quarter(Uq, W, H, N))   # int64, (N+2) x (N+2)
    F = []
    for w in range(3):
        D = _d2(U, N, w)
        F.append(uniform_filter(D, k, mode="nearest")); del D
    masks = {(n, t): _mask(F, ((2, 1, -n), (1, 2, -n))[t]) for n in range(0, nmax + 1) for t in (0, 1)}
    del F
    pieces = {}
    for n in range(0, nmax + 1):
        Pc = _fit_lean(U, masks.pop((n, 0)), (2, 1, -n), L, 400, k)
        Yc = _fit_lean(U, masks.pop((n, 1)), (1, 2, -n), L, 400, k)
        best = None
        for i, p in enumerate(Pc):
            for j, y in enumerate(Yc):
                z, gap = M.contact(p, y)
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
        out[f"S_lattice({-n})"] = [float(z[0] * L - 1), float(z[1] * L - 1)]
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


if __name__ == "__main__":
    W, H = int(sys.argv[1]), int(sys.argv[2]); Wq, Hq = (W + 1) // 2, (H + 1) // 2
    Uq = np.memmap(sys.argv[3], np.int64, mode="r", shape=(Hq, Wq))
    eq = np.fromfile(sys.argv[4], np.uint8).reshape(Hq, Wq)
    m = measure(eq, Uq, W, H)
    print(json.dumps({k: v for k, v in m.items() if k not in ("centre_profile",)}))
