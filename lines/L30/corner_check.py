"""WINDOW.md sec. 4.1: discrete corner renormalisation, exact integer comparison.

For a pair (W, W') with (W+1)/(W'+1) close to lambda = tau^2/(tau^2+tau+1) (tau real root of 2t^3-t^2-3t-2):
    D(x, y) = v_W(x, y) + x (W' - W) - x y - v_W'(x, y)     (v_W = 0 outside columns 1..W)
f = v_W + x(W'-W) - xy has Lap f = Lap v_W on columns 1..W (xy and x are Lap-0 integer functions) and row-0 data
exactly g_W'. Reports s0 = side of the largest top-left corner square with D == 0, and min/max of D on corner squares.
Controls: ratios 1/2 and 2/3. All v certified by L16's hs.c.

usage: python3 corner_check.py [W1,W2,...]   (default 100,150,200; W' = round((W+1)/lambda) - 1 and +-1)
       python3 corner_check.py --chain W0 n    (chain W_{k+1}+1 = round((W_k+1)/lambda), boxes of side rho L')
"""
import os, sys, subprocess, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
tau = 1.714805916733985  # real root of 2t^3 - t^2 - 3t - 2 (checked below)
assert abs(2 * tau**3 - tau**2 - 3 * tau - 2) < 1e-12
lam = tau**2 / (tau**2 + tau + 1)
tmp = tempfile.mkdtemp(prefix='l30c_')
dumps = os.environ.get('L30_DUMPS', tmp)
hs = os.path.join(tmp, 'hs')
subprocess.run(['gcc', '-O2', '-o', hs, os.path.join(HERE, '..', 'L16', 'hs.c'), '-lm'], check=True)


def v_of(W):
    fn = os.path.join(dumps, f'v{W}.bin')
    if not os.path.exists(fn):
        subprocess.run([hs, 'scan', str(W), str(W), '0.75', os.path.join(tmp, 'o.tsv'), dumps], check=True,
                       capture_output=True, env=dict(os.environ, HS_DUMP=str(W)))
    a = np.fromfile(fn, dtype=np.int32); c = a.size // W
    return a.reshape(c, W).astype(np.int64)


def compare(W, Wp):
    v, vp = v_of(W), v_of(Wp); d = Wp - W
    H = vp.shape[0]
    X, Y = np.meshgrid(np.arange(1, Wp + 1), np.arange(1, H + 1))
    vv = np.zeros((H, Wp), dtype=np.int64); r = min(v.shape[0], H); vv[:r, :W] = v[:r]
    D = vv + d * X - X * Y - vp
    s0 = 0
    while s0 < min(H, W) and not D[:s0 + 1, :s0 + 1].any(): s0 += 1
    boxes = [(t, int(D[:t, :t].min()), int(D[:t, :t].max())) for t in (10, 20, 40) if t <= min(H, W)]
    return s0, boxes


if len(sys.argv) > 1 and sys.argv[1] == '--chain':
    W0, n = int(sys.argv[2]), int(sys.argv[3]); chain = [W0]
    for _ in range(n): chain.append(round((chain[-1] + 1) / lam) - 1)
    print('chain', chain)
    for W, Wp in zip(chain, chain[1:]):
        v, vp = v_of(W), v_of(Wp); d = Wp - W; H = vp.shape[0]
        X, Y = np.meshgrid(np.arange(1, Wp + 1), np.arange(1, H + 1))
        vv = np.zeros((H, Wp), dtype=np.int64); r = min(v.shape[0], H); vv[:r, :W] = v[:r]
        D = vv + d * X - X * Y - vp
        s0 = 0
        while s0 < min(H, W) and not D[:s0 + 1, :s0 + 1].any(): s0 += 1
        Lp = Wp + 1
        out = [(rho, int(D[:max(1, int(rho * Lp)), :max(1, int(rho * Lp))].min()),
                int(D[:max(1, int(rho * Lp)), :max(1, int(rho * Lp))].max())) for rho in (0.05, 0.1, 0.2)]
        print(f"{W} -> {Wp}: s0 = {s0}; (rho, min D, max D) on rho L' boxes: {out}; max|D| / L'^2 at rho = 0.2: "
              f"{max(-out[2][1], out[2][2]) / Lp**2:.2e}", flush=True)
    sys.exit(0)
Ws = [int(t) for t in sys.argv[1].split(',')] if len(sys.argv) > 1 else [100, 150, 200]
print(f'lambda = {lam:.12f}')
print("W\tW'\t(W+1)/(W'+1)\tL/lambda-L'\ts0(exact corner square)\t[(side, min D, max D)]")
for W in Ws:
    L = W + 1; Wl = round(L / lam) - 1
    for Wp in sorted({Wl - 1, Wl, Wl + 1, 2 * W + 1, (3 * L) // 2 - 1}):
        s0, boxes = compare(W, Wp)
        print(f'{W}\t{Wp}\t{L / (Wp + 1):.4f}\t{L / lam - (Wp + 1):+.3f}\t{s0}\t{boxes}', flush=True)
