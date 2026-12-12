# e = Lap(R) for integer R with R = 0 on the sink?  Solve the Poisson problem by DST-I, round, recheck in int64.
import sys, time, numpy as np, scipy.fft as F
path, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
t = time.time()
e = np.fromfile(path, np.uint8).reshape(H, W)
x = e.astype(np.float64)
F.dstn(x, type=1, workers=4, overwrite_x=True)
lx = 2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)) - 2
for i in range(H):                                     # divide by eigenvalue row by row (no H x W eigen array)
    x[i] /= lx + (2 * np.cos(np.pi * (i + 1) / (H + 1)) - 2)
F.idstn(x, type=1, workers=4, overwrite_x=True)
print("poisson done %.0fs, U range [%.1f, %.1f]" % (time.time() - t, x.min(), x.max()), flush=True)
R = np.rint(x); dev = np.abs(x - R).max(); del x
R = R.astype(np.int64)
print("max |U - round(U)| = %.2e" % dev, flush=True)
bad = 0
for i0 in range(0, H, 2048):                           # exact int64 Laplacian in row blocks, sink = 0
    i1 = min(H, i0 + 2048)
    up = R[i0 - 1:i1 - 1] if i0 > 0 else np.vstack([np.zeros((1, W), np.int64), R[:i1 - 1]])
    dn = R[i0 + 1:i1 + 1] if i1 < H else np.vstack([R[i0 + 1:H], np.zeros((1, W), np.int64)])
    blk = R[i0:i1]
    lap = up + dn - 4 * blk
    lap[:, 1:] += blk[:, :-1]; lap[:, :-1] += blk[:, 1:]
    bad += int(np.count_nonzero(lap != e[i0:i1]))
print("cells with Lap(R) != e (exact int64):", bad, " max R =", int(R.max()), " total %.0fs" % (time.time() - t))
