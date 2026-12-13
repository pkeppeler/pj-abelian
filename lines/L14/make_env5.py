"""Build results/env5.npy, the correction field used by seed.py --corr results/env5.npy:s.

env5 = pointwise min over W in {4800, 9600, 12000, 14400, 16800} of R_W, where R_W is E_W / L resampled to a fixed
300 x 450 grid (cell centres xi = (i + 0.5)/600, eta = (j + 0.5)/600, nearest lattice cell), and E_W = U_exact - V is the
error field written by errdist.py (E{W}.npy, NaN where V is undefined). NaN -> 0, then stored as float32.
seed.py reads it by bilinear interpolation and multiplies by s * L.

Provenance of the committed results/env5.npy (sha256 04dc1ba0...8a79247a), exactly as it was built:
  * 12000, 14400, 16800: final evaluator,          errdist.py W U W.int64 6 4 4 12 W/1200 1e-3
  * 4800, 9600:          earlier evaluator run,    errdist.py W U W.int64 6 4 4 12 W/1200      (no wall_min: fixed
    depth-4 wall trees). Those fields undershoot in some wall gaps (E/L min -0.011 at 4800, -0.022 at 9600), so env5 is
    LOWER there than with the final evaluator: a more conservative (safer) correction, not a different rule.
  Rebuilding with this recipe reproduces the committed file to 1e-9 (53 of 135000 entries differ; fill order changes E by about 1e-9 in a few
  cells); results/env5.npy, not a rebuild, is what the 24000 and 28800 runs read.
usage: python make_env5.py OUT.npy E4800.npy E9600.npy E12000.npy E14400.npy E16800.npy"""
import sys, numpy as np

def resample(E, W, n=600):
    L = W + 1
    xi = (np.arange(n // 2) + 0.5) / n; eta = (np.arange(3 * n // 4) + 0.5) / n
    i = np.clip(np.rint(xi * L - 1).astype(int), 0, E.shape[1] - 1); j = np.clip(np.rint(eta * L - 1).astype(int), 0, E.shape[0] - 1)
    return E[np.ix_(j, i)] / L

if __name__ == "__main__":
    out, files = sys.argv[1], sys.argv[2:]
    R = [resample(np.load(f).astype(float), W) for f, W in zip(files, (4800, 9600, 12000, 14400, 16800))]
    np.save(out, np.nan_to_num(np.nanmin(R, 0)).astype(np.float32))
