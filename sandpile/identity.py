"""Compute verified identities.

python -m sandpile.identity brute W H out.raw
python -m sandpile.identity from-coarse coarse_file Wc Hc W H out.raw [--margin M] [--corr d.npy --lam 1.0]

from-coarse: guess U0 = floor(poisson(upsampled coarse density) - correction - margin), run solver/fastid,
grow the margin x1.6 on rejection. A pass is the identity whatever the guess (see solver/fastid.c).
Writes, next to out.raw, out.d.npy = (raw guess - exact U): the correction to reuse at the next scale.
"""
import os
import subprocess
import sys
import tempfile
import time
import numpy as np
from .core import SOLVER, poisson, density_guess, load, exact_U


def brute(W, H, out):
    r = subprocess.run([os.path.join(SOLVER, "brute"), str(W), str(H), out], capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        raise RuntimeError("brute force failed verification")
    return np.fromfile(out, np.uint8).reshape(H, W)


def upsample(d, H, W):
    from scipy.ndimage import map_coordinates
    sy, sx = (H + 1) / (d.shape[0] + 1), (W + 1) / (d.shape[1] + 1)
    xx = (np.arange(W) + 1) / sx - 1
    out = np.empty((H, W), np.float64)
    for r0 in range(0, H, 256):
        yy = (np.arange(r0, min(r0 + 256, H)) + 1) / sy - 1
        Y, X = np.meshgrid(yy, xx, indexing="ij")
        out[r0:r0 + 256] = map_coordinates(d, [Y, X], order=1, mode="nearest")
    return out


def from_coarse(ec, W, H, out, margin=None, corr=None, lam=1.0, verbose=True):
    t0 = time.time()
    Ug = poisson(density_guess(ec, H, W))
    raw = Ug.copy()
    if corr is not None:
        Ug -= lam * upsample(corr, H, W)
    if margin is None:
        margin = max(20.0, 0.02 * W)
    tmp = tempfile.NamedTemporaryFile(suffix=".int64", delete=False).name
    tries = 0
    while True:
        np.floor(Ug - margin).astype(np.int64).tofile(tmp)
        r = subprocess.run([os.path.join(SOLVER, "fastid"), str(W), str(H), tmp, out], capture_output=True, text=True)
        tries += 1
        if verbose:
            print(f"[margin {margin:.0f}] {r.stdout.strip()} ({time.time() - t0:.0f}s)", flush=True)
        if r.returncode == 0:
            break
        margin *= 1.6
    os.unlink(tmp)
    a = np.fromfile(out, np.uint8).reshape(H, W)
    d = raw - exact_U(a)
    np.save(out[:-4] + ".d.npy" if out.endswith(".raw") else out + ".d.npy", d.astype(np.float32))
    return a, dict(margin=margin, tries=tries, seconds=time.time() - t0)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "brute":
        W, H = int(sys.argv[2]), int(sys.argv[3]); brute(W, H, sys.argv[4])
    elif mode == "from-coarse":
        f, Wc, Hc, W, H, out = sys.argv[2], *map(int, sys.argv[3:7]), sys.argv[7]
        args = sys.argv[8:]
        margin = float(args[args.index("--margin") + 1]) if "--margin" in args else None
        corr = np.load(args[args.index("--corr") + 1]) if "--corr" in args else None
        lam = float(args[args.index("--lam") + 1]) if "--lam" in args else 1.0
        from_coarse(load(f, Wc, Hc), W, H, out, margin, corr, lam)
