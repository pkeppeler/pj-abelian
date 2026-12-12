# Orchestrator's independent check of L9's T4 (own code; only solver/brute shared).
# v_inf: least v >= 0 with Lap v <= 1 on the half-strip, top data g, side data 0, computed as the
# least fixed point of v(p) = max(0, ceil((sum of neighbours - 1)/4)) by monotone iteration from 0.
import numpy as np, subprocess, sys, os
from scipy.fft import dstn, idstn
BR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'solver', 'brute')
def vinf(W, D):
    g = np.array([x * (W + 1 - x) for x in range(1, W + 1)], dtype=np.int64)
    v = np.zeros((D, W), dtype=np.int64)
    while True:
        P = np.zeros((D + 2, W + 2), dtype=np.int64); P[1:-1, 1:-1] = v; P[0, 1:-1] = g
        nb = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:]
        new = np.maximum(0, -((-(nb - 1)) // 4))        # least v(p) with nb - 4 v(p) <= 1
        if (new == v).all(): break
        v = new
    assert v[-1].max() == 0 and v[-2].max() == 0
    nz = [y for y in range(D) if v[y].any()]; c = (max(nz) + 1) if nz else 0
    return v, c
def ident(W, H):
    import tempfile; f = os.path.join(tempfile.gettempdir(), 'check_t4_e.raw')
    out = subprocess.run([BR, str(W), str(H), f], capture_output=True, text=True).stdout
    assert 'idempotent PASS' in out and 'burning PASS' in out, out
    return np.fromfile(f, dtype=np.uint8).reshape(H, W).astype(np.int64)
def potential(e):
    H, W = e.shape
    lam = (2 * np.cos(np.pi * np.arange(1, H + 1) / (H + 1)))[:, None] + (2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)))[None, :] - 4
    U = np.rint(idstn(dstn(e.astype(float), type=1) / lam, type=1)).astype(np.int64)
    P = np.zeros((H + 2, W + 2), dtype=np.int64); P[1:-1, 1:-1] = U
    assert ((P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * U) == e).all()
    return U
fails = 0
for W in [int(a) for a in sys.argv[1:]]:
    v, c = vinf(W, W + 10)
    x = np.arange(1, W + 1); B = x * (x - W - 1)
    for H in range(max(1, 2 * c - 2), 2 * c + 5):
        e = ident(W, H); vH = potential(e) - B[None, :]
        zero_rows = [y + 1 for y in range(H) if not vH[y].any()]
        ok = vH.min() >= 0 and ((len(zero_rows) > 0) == (H >= 2 * c + 2))
        if H >= 2 * c + 2:
            pred = np.zeros((H, W), dtype=np.int64)
            for y in range(1, H + 1):
                if y <= W + 10: pred[y - 1] += v[y - 1] if y - 1 < len(v) else 0
                yy = H + 1 - y
                if yy <= W + 10: pred[y - 1] += v[yy - 1] if yy - 1 < len(v) else 0
            ok = ok and (vH == pred).all() and zero_rows == list(range(c + 1, H - c + 1))
        fails += not ok
        print("W=%d c=%d H=%d zero rows %s ok=%s" % (W, c, H, (zero_rows[0], zero_rows[-1]) if zero_rows else None, ok))
print("FAILS", fails)
