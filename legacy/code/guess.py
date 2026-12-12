import numpy as np
from scipy import fft
from scipy.ndimage import gaussian_filter, map_coordinates

def lap_eigs(H, W):
    ky = 2*np.cos(np.pi*np.arange(1, H+1)/(H+1)) - 2
    kx = 2*np.cos(np.pi*np.arange(1, W+1)/(W+1)) - 2
    return ky[:, None] + kx[None, :]

def poisson(rho):
    """Solve discrete Laplacian(U) = rho on the grid, U = 0 on the sink boundary (exact, via DST-I)."""
    H, W = rho.shape
    r = fft.dstn(rho.astype(np.float64), type=1, workers=2)
    r /= lap_eigs(H, W)
    return fft.idstn(r, type=1, workers=2)

def lap(U):
    L = -4*U.astype(np.int64)
    L[1:] += U[:-1]; L[:-1] += U[1:]; L[:, 1:] += U[:, :-1]; L[:, :-1] += U[:, 1:]
    return L

def exact_U(e):
    U = np.rint(poisson(e)).astype(np.int64)
    assert np.array_equal(lap(U), e.astype(np.int64)), "U_e not exact"
    return U

def density_guess(ec, H, W, sigma):
    """Upsample the coarse identity's smoothed density onto an H x W grid, aligning the sink boundaries."""
    Hc, Wc = ec.shape
    sm = gaussian_filter(ec.astype(np.float64), sigma, mode="nearest") if sigma > 0 else ec.astype(np.float64)
    sy, sx = (H+1)/(Hc+1), (W+1)/(Wc+1)
    yy = (np.arange(H)+1)/sy - 1
    xx = (np.arange(W)+1)/sx - 1
    out = np.empty((H, W))
    for r0 in range(0, H, 512):   # in row chunks to bound memory
        Y, X = np.meshgrid(yy[r0:r0+512], xx, indexing="ij")
        out[r0:r0+512] = map_coordinates(sm, [Y, X], order=1, mode="nearest")
    return out
