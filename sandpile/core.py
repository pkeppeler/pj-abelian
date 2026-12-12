"""Core numerics for the sandpile identity on a W x H grid (sink = outer boundary).

Conventions: arrays are (H, W), row 0 = top. e = Lap(U) with Lap(U) = sum of 4 neighbours - 4U,
U = 0 on the sink, U <= 0, U integer and minimal with Lap(U) <= 3.
Continuum: xi = x/(W+1), eta = y/(W+1) (y down from the top wall), u = U/(W+1)^2.
"""
import lzma
import os
import numpy as np
from scipy import fft
from scipy.ndimage import map_coordinates

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOLVER = os.path.join(REPO, "solver")


def lap_eigs(H, W):
    ky = 2 * np.cos(np.pi * np.arange(1, H + 1) / (H + 1)) - 2
    kx = 2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)) - 2
    return ky[:, None] + kx[None, :]


def poisson(rho, workers=4):
    """Exact solve of Lap(U) = rho with U = 0 on the sink (DST-I)."""
    H, W = rho.shape
    r = fft.dstn(rho.astype(np.float64), type=1, workers=workers)
    r /= lap_eigs(H, W)
    return fft.idstn(r, type=1, workers=workers)


def lap(U):
    L = -4 * U.astype(np.int64)
    L[1:] += U[:-1]; L[:-1] += U[1:]; L[:, 1:] += U[:, :-1]; L[:, :-1] += U[:, 1:]
    return L


def exact_U(e):
    """Integer potential of e. Raises if e is not Lap of an integer function (then e is not ~ 0)."""
    U = np.rint(poisson(e)).astype(np.int64)
    if not np.array_equal(lap(U), e.astype(np.int64)):
        raise ValueError("e is not the Laplacian of an integer function")
    return U


def second_diffs(U):
    """(dxx, dyy, dxy) of U with zero padding (sink). dxy is the forward mixed difference."""
    P = np.pad(U, 1)
    dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]
    dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
    dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
    return dxx, dyy, dxy


def density_guess(ec, H, W):
    """Bilinear upsampling of a coarse identity's values onto H x W, sink boundaries aligned."""
    Hc, Wc = ec.shape
    sm = ec.astype(np.float64)
    sy, sx = (H + 1) / (Hc + 1), (W + 1) / (Wc + 1)
    yy = (np.arange(H) + 1) / sy - 1
    xx = (np.arange(W) + 1) / sx - 1
    out = np.empty((H, W))
    for r0 in range(0, H, 512):
        Y, X = np.meshgrid(yy[r0:r0 + 512], xx, indexing="ij")
        out[r0:r0 + 512] = map_coordinates(sm, [Y, X], order=1, mode="nearest")
    return out


def load(path, W, H):
    """Load an identity stored as raw uint8 (.raw), 2-bit packed (.2bit) or either xz-compressed."""
    opener = lzma.open if path.endswith(".xz") else open
    with opener(path, "rb") as f:
        buf = f.read()
    a = np.frombuffer(buf, np.uint8)
    base = path[:-3] if path.endswith(".xz") else path
    if base.endswith(".2bit"):
        a = np.stack([a & 3, (a >> 2) & 3, (a >> 4) & 3, a >> 6], 1).ravel()
    return a[:W * H].reshape(H, W).copy()


def save_2bit_xz(a, path):
    v = a.ravel().astype(np.uint8)
    v = np.concatenate([v, np.zeros((-len(v)) % 4, np.uint8)]).reshape(-1, 4)
    packed = (v[:, 0] | (v[:, 1] << 2) | (v[:, 2] << 4) | (v[:, 3] << 6)).astype(np.uint8)
    with lzma.open(path, "wb") as f:
        f.write(packed.tobytes())


def cap_rows(a):
    """Number of rows above the central full-width band of 2s (None if the centre row is not all 2)."""
    full = np.all(a == 2, axis=1)
    cy = a.shape[0] // 2
    if not full[cy]:
        return None
    t = cy
    while t > 0 and full[t - 1]:
        t -= 1
    return t


def centre_block(a):
    """Kind and size of the central block of 2s: ('band'|'pillar'|'none', width, height)."""
    H, W = a.shape
    cy, cx = H // 2, W // 2
    if a[cy, cx] != 2:
        return "none", 0, 0
    r, c = a[cy], a[:, cx]
    lo = hi = cx
    while lo > 0 and r[lo - 1] == 2: lo -= 1
    while hi < W - 1 and r[hi + 1] == 2: hi += 1
    t = b = cy
    while t > 0 and c[t - 1] == 2: t -= 1
    while b < H - 1 and c[b + 1] == 2: b += 1
    if hi - lo + 1 == W:
        return "band", W, b - t + 1
    solid = bool((a[t:b + 1, lo:hi + 1] == 2).all())
    return ("pillar" if solid else "none"), hi - lo + 1, b - t + 1
