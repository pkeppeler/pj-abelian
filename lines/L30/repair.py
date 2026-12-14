"""WINDOW.md sec. 11: least-action repair of the piece barrier. Exact, certified by hsk.c.

Input: the quarter barrier w_r saved by piece_barrier.py (U convention, U* <= w on every cell when r = 0).
Two obstacles, both in v = U - X(X - L) on the half-strip (mirror the quarter to full width; rows 1..Hq):
  (A) phi = w_r - band on every cell (residue cells carry the fallback U = 0, i.e. v = g(X));
  (B) phi = w_r - band on cells owned by a record, 0 on unowned cells (residue unconstrained).
w' = least admissible v >= phi = legal topplings from phi (least action principle; hsk.c in HSK_OBSTACLE mode,
admissibility checked). Since U* is the least admissible function, w' >= v_inf in both cases. In case (B), phi <= v_inf (the
records are exact on their owned cells), so w' = v_inf exactly [proved].
Reports the raise w' - phi and the error w' - v_inf at the axis points (xc, b/2) and (xc, 0.45L), the support of
the raise, and the readout bound on c.
usage: python3 repair.py W w_quarter.npy owner.npz v<W>.bin hsk_binary tmpdir
"""
import sys, os, subprocess
import numpy as np
W = int(sys.argv[1]); wq = np.load(sys.argv[2]); own = np.load(sys.argv[3])['owner']; L = W + 1
a = np.fromfile(sys.argv[4], dtype=np.int32); c = a.size // W; v = a.reshape(c, W).astype(np.int64)
hsk, tmp = sys.argv[5], sys.argv[6]
Hq, Wq = wq.shape
X = np.arange(1, W + 1)[None, :]
def full(Q):  # quarter (Hq x Wq) -> Hq x W by mirror in x
    F = np.zeros((Hq, W), dtype=Q.dtype); F[:, :Wq] = Q
    F[:, Wq:] = Q[:, W - Wq - 1::-1] if W % 2 == 0 else Q[:, W - Wq - 1::-1]
    return F
wf = full(wq); of = full(own)
band = X * (X - L)
xc = W // 2 + 1
col = [xc * (L - xc)] + [int(v[y - 1, xc - 1]) for y in range(1, c + 1)] + [0]
n = {j: col[j - 1] + col[j + 1] - 2 * col[j] for j in range(1, c + 1)}; b = max(j for j in n if n[j] == 2)
pts = {'Y0 b/2': max(1, b // 2), 'P0 0.45L': (45 * L) // 100}
vt = np.zeros((Hq, W), dtype=np.int64); vt[:c] = v
for case in os.environ.get('REPAIR_CASES', 'AB'):
    phi = wf - band
    if case == 'B': phi = np.where(of >= 0, phi, 0)
    phi = np.maximum(phi, 0)
    assert case == 'A' or (phi <= vt).all()
    rows = int(np.nonzero(phi.any(1))[0].max()) + 1
    g0 = os.path.join(tmp, 'phi.bin'); phi[:rows].astype(np.int32).tofile(g0)
    m0 = os.path.join(tmp, 'mask0.bin'); np.zeros((rows, W), np.int8).tofile(m0)
    out = os.path.join(tmp, 'rep')
    r = subprocess.run([hsk, str(W), g0, m0, str(rows + 8), out], capture_output=True, text=True, env=dict(os.environ, HSK_OBSTACLE='1'))
    kv = dict(t.split('=') for t in r.stdout.split())
    a2 = np.fromfile(out + '.bin', dtype=np.int32); c2 = int(kv['c']); wp = np.zeros((max(c2, Hq), W), np.int64)
    wp[:c2] = a2.reshape(c2, W)
    R = wp[:Hq] - phi; E = wp[:Hq] - vt
    sup = R > 0
    viol = (phi != wp[:Hq])
    msg = ', '.join(f'{k}: raise {int(R[y - 1, xc - 1])}, w\'-v = {int(E[y - 1, xc - 1])} ({E[y - 1, xc - 1] / L:.2f} L)' for k, y in pts.items())
    yy = pts['P0 0.45L']; val = int(wp[yy - 1, xc - 1]); k = 0
    while k * (k + 1) // 2 < val: k += 1
    print(f'W={W} case {case}: certified={kv["certified"]} c(w\')={c2} (true {c}); raise support {int(sup.sum())} cells '
          f'({sup.sum() / (Hq * W):.3f} of the box), max raise {int(R.max())}; {msg}; readout c <= {yy - 1 + k}', flush=True)
