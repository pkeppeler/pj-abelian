"""Quarter-symmetric identity pipeline (line L1).

Everything lives on the quarter domain: rows 0..Hq-1, cols 0..Wq-1 (Hq = ceil(H/2), Wq = ceil(W/2)),
the restriction of a function symmetric under both reflections of the W x H grid.

* quarter_poisson(rho_q, W, H): exact DST-I Poisson solve of the full symmetric problem, computed axis by
  axis from the quarter (symmetric extension per row/column chunk, only odd sine modes kept), so memory
  is a few quarter-size arrays instead of the full grid.
* full_from_quarter / quarter_of: mirror helpers.
* solve(W, H, guess_q, out_prefix, margin): margin loop around lines/L1/qid (verified result + exact U).
"""
import os
import subprocess
import time
import numpy as np
from scipy import fft
from scipy.ndimage import map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__))
QID = os.path.join(HERE, "qid")


def qdims(W, H):
    return (W + 1) // 2, (H + 1) // 2


def full_from_quarter(q, W, H):
    Wq, Hq = qdims(W, H)
    assert q.shape == (Hq, Wq)
    row = np.concatenate([q, q[:, :W - Wq][:, ::-1]], axis=1)
    return np.concatenate([row, row[:H - Hq][::-1]], axis=0)


def quarter_of(a, W, H):
    Wq, Hq = qdims(W, H)
    return a[:Hq, :Wq]


def _eig_odd(L):
    k = np.arange(1, L + 1, 2)  # odd modes only (symmetric functions)
    return 2 * np.cos(np.pi * k / (L + 1)) - 2


def _fwd_axis1(A, L, workers, chunk=256):
    """rows of A (quarter length Lq) -> odd DST-I coefficients of the symmetric extension (length L)."""
    Lq = A.shape[1]
    out = np.empty_like(A, dtype=np.float64)
    for r0 in range(0, A.shape[0], chunk):
        blk = A[r0:r0 + chunk].astype(np.float64)
        ext = np.concatenate([blk, blk[:, :L - Lq][:, ::-1]], axis=1)
        out[r0:r0 + chunk] = fft.dst(ext, type=1, axis=1, workers=workers)[:, 0::2]
    return out


def _inv_axis1(C, L, workers, chunk=256):
    Lq = C.shape[1]
    out = np.empty_like(C)
    for r0 in range(0, C.shape[0], chunk):
        blk = C[r0:r0 + chunk]
        full = np.zeros((blk.shape[0], L))
        full[:, 0::2] = blk
        out[r0:r0 + chunk] = fft.idst(full, type=1, axis=1, workers=workers)[:, :Lq]
    return out


def quarter_poisson(rho_q, W, H, workers=4):
    """Lap(U) = rho with U = 0 on the sink, rho and U symmetric; quarter in, quarter out."""
    C = _fwd_axis1(rho_q, W, workers)                  # (Hq, Wq) coefficients along x
    C = np.ascontiguousarray(C.T)                       # (Wq, Hq)
    C = _fwd_axis1(C, H, workers)                       # (Wq, Hq) coefficients along y
    C /= (_eig_odd(W)[:, None] + _eig_odd(H)[None, :])
    C = _inv_axis1(C, H, workers)
    C = np.ascontiguousarray(C.T)
    return _inv_axis1(C, W, workers)


def lap_quarter(Uq, W, H):
    """Full-grid Laplacian of the symmetric extension, restricted to the quarter (int64)."""
    Wq, Hq = qdims(W, H)
    P = np.zeros((Hq + 2, Wq + 2), np.int64)
    P[1:-1, 1:-1] = Uq
    # mirror ghost column/row: right neighbour of col Wq-1 is col W-1-Wq... i.e. rep min(x+1, W-2-x)
    if Wq >= 1 and W - 1 >= Wq:  # there is a column to the right of the quarter
        P[1:-1, -1] = Uq[:, W - 1 - Wq]
    if Hq >= 1 and H - 1 >= Hq:
        P[-1, 1:-1] = Uq[H - 1 - Hq, :]
    return P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * P[1:-1, 1:-1]


def coarse_density_quarter(ec_full, W, H, chunk=512):
    """Bilinear upsampling of a coarse identity (full array) to the fine quarter, sink-aligned."""
    Hc, Wc = ec_full.shape
    Wq, Hq = qdims(W, H)
    sy, sx = (H + 1) / (Hc + 1), (W + 1) / (Wc + 1)
    yy = (np.arange(Hq) + 1) / sy - 1
    xx = (np.arange(Wq) + 1) / sx - 1
    out = np.empty((Hq, Wq))
    src = ec_full.astype(np.float32)
    for r0 in range(0, Hq, chunk):
        Y, X = np.meshgrid(yy[r0:r0 + chunk], xx, indexing="ij")
        out[r0:r0 + chunk] = map_coordinates(src, [Y, X], order=1, mode="nearest")
    return out


def solve(W, H, guess_q, out_prefix, margin, grow=1.4, log=print, keep_U=True):
    """Margin loop: U0 = floor(guess - margin). Returns (e_q, U_q, info)."""
    t0 = time.time()
    tmp = out_prefix + ".U0.int64"
    raw = out_prefix + ".raw"
    Uf = out_prefix + ".U.int64"
    tries = 0
    while True:
        np.floor(guess_q.astype(np.float64) - margin).astype(np.int64).tofile(tmp)
        t1 = time.time()
        args = [QID, str(W), str(H), tmp, raw] + ([Uf] if keep_U else [])
        r = subprocess.run(args, capture_output=True, text=True)
        tries += 1
        log(f"[W={W} H={H} margin {margin:.0f}] {r.stdout.strip()} (run {time.time() - t1:.0f}s, total {time.time() - t0:.0f}s)")
        if r.returncode == 0:
            break
        if r.returncode != 2:
            raise RuntimeError(r.stderr)
        margin *= grow
    os.unlink(tmp)
    Wq, Hq = qdims(W, H)
    e = np.fromfile(raw, np.uint8).reshape(Hq, Wq)
    U = np.fromfile(Uf, np.int64).reshape(Hq, Wq) if keep_U else None
    return e, U, dict(margin=margin, tries=tries, seconds=time.time() - t0, last=r.stdout.strip())
