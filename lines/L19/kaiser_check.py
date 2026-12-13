"""L19: test every discrete statement of Kaiser (arXiv 2612.11003) secs. 2-4 on verified even-square identities,
and measure r_m, L_m against 1 - 1/tau.

Convention map. Our grid {1..W}^2, W = 2m, array index a = 0..W-1 (cell a+1). Kaiser's Q_m = {-m..m-1}^2, so
Kaiser i = a - m. His u_m = our exact integer potential U (U <= 0, Lap U = e, 0 off the grid); h = U - q with
q(i, j) = i(i+1)/2 + j(j+1)/2. A_i = h(i, 0), B_i = h(i, i), C_i = h(i+1, i), a_i = A_{i+1} - A_i,
r_m = min{i : A_i > B_i} (or m). L_m = side of the largest concentric all-2 square (always even here).

usage: python3 kaiser_check.py DIR [DIR2 ...]   (files w{W}_h{W}.raw, W even, outside the repo). Prints one line
per identity and a final PASS/FAIL; exits 1 on any failure.
"""
import sys, os, glob, re
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from sandpile.core import exact_U  # noqa: E402

TAU = 1.714805916733985  # real root of 2t^3 - t^2 - 3t - 2 (checked below)
assert abs(2 * TAU**3 - TAU**2 - 3 * TAU - 2) < 1e-12
KAPPA = 1 - 1 / TAU


def check(e):
    W = e.shape[0]; m = W // 2
    U = exact_U(e)                                   # raises unless e = Lap U, U integer, 0 off the grid
    P = np.zeros((W + 2, W + 2), np.int64); P[1:-1, 1:-1] = U   # padded: P[a+1] = U at Kaiser index a - m
    idx = np.arange(-m - 1, m + 1)                   # Kaiser coordinate of padded index
    I, J = np.meshgrid(idx, idx, indexing='ij')      # first axis = i (columns of Kaiser), second = j
    # our arrays are e[y, x]; Kaiser's (i, j) = (x, y) up to the symmetric roles; use h[i, j] = P[x, y] transposed
    Hh = (P.T - (I * (I + 1) // 2 + J * (J + 1) // 2))
    h = lambda i, j: Hh[i + m + 1, j + m + 1]
    fails = []
    # symmetries
    if not (np.array_equal(Hh, Hh[::-1, :]) and np.array_equal(Hh, Hh[:, ::-1]) and np.array_equal(Hh, Hh.T)):
        fails.append('symmetry')
    eK = e.T.astype(np.int64)
    # Lemma 3.1 and e(0,0) = 2
    if h(1, 0) != h(0, 0): fails.append('L3.1')
    # Lemma 3.2: -u(m-1, j) >= m - j
    for j in range(0, m):
        if -P[(m - 1) + m + 1, j + m + 1] < m - j: fails.append(f'L3.2 j={j}'); break
    # Prop 3.3: k(i,j) = h(i+1, j-1) - h(i, j) >= 0 on 0 <= j <= i <= m-1
    k_min = min((h(i + 1, j - 1) - h(i, j) for i in range(m) for j in range(i + 1)), default=0)
    if k_min < 0: fails.append('P3.3')
    # Prop 3.4: B0, C0, B1, C1, ... concave and nonincreasing
    seq = []
    for i in range(m):
        seq += [h(i, i), h(i + 1, i)]
    seq = np.array(seq)
    d = np.diff(seq)
    if np.any(d > 0) or np.any(np.diff(d) > 0): fails.append('P3.4')
    # Prop 3.5: h(i, j-1) >= h(i, j) for 1 <= j <= i <= m-1
    l_min = min((h(i, j - 1) - h(i, j) for i in range(1, m) for j in range(1, i + 1)), default=0)
    if l_min < 0: fails.append('P3.5')
    A = np.array([h(i, 0) for i in range(m)]); B = np.array([h(i, i) for i in range(m)])
    G = A - B
    if np.any(np.diff(A) < 0) or np.any(np.diff(B) > 0) or np.any(np.diff(G) < 0): fails.append('A/B/G monotone')
    r = int(np.argmax(G > 0)) if np.any(G > 0) else m
    # Cor 3.6: h constant on Q_r, e = 2 on Q_{r-1}
    blk = Hh[-r + m + 1: r + m + 1, -r + m + 1: r + m + 1]
    if np.any(blk != h(0, 0)): fails.append('C3.6 h')
    if r >= 2 and np.any(eK[m - (r - 1): m + (r - 1), m - (r - 1): m + (r - 1)] != 2): fails.append('C3.6 e')
    # Lemmas 4.1, 4.2, Prop 4.3
    a = np.diff(A)                                   # a_i, i = 0..m-2
    for i in range(r, m - 1):
        if a[i - 1] > a[i]: fails.append(f'L4.1 i={i}'); break
    for i in range(r, m - 2):
        if not a[i - 1] < a[i + 1]: fails.append(f'L4.2 i={i}'); break
    for j in range(r, m):
        if A[j] - A[0] < (j - r) ** 2 // 4: fails.append(f'P4.3 j={j}'); break
    # L_m: largest concentric all-2 square
    L = 0
    for s in range(1, m + 1):
        if np.all(e[m - s: m + s, m - s: m + s] == 2): L = 2 * s
        else: break
    # axis growth vs the continuum (t - kappa)^2/2 beyond the pillar, t = (j + 1/2)/m
    js = np.arange(m)
    cont = np.where((js + 0.5) / m > KAPPA, ((js + 0.5) - KAPPA * m) ** 2 / 2, 0.0)
    dev = float(np.max(np.abs((A - A[0]) - cont)) / m**2)
    return dict(m=m, r=r, L=L, fails=fails, kmin=int(k_min), lmin=int(l_min), dev=dev,
                h_eq_2_on_Qr=bool(r < m and np.all(eK[m - r: m + r, m - r: m + r] == 2)))


if __name__ == '__main__':
    files = []
    for D in sys.argv[1:]:
        files += glob.glob(os.path.join(D, 'w*_h*.raw'))
    files = sorted(set(files), key=lambda f: int(re.search(r'w(\d+)_', f).group(1)))
    nfail = 0; n = 0
    for f in files:
        W, H = map(int, re.search(r'w(\d+)_h(\d+)\.raw', f).groups())
        if W != H or W % 2: continue
        e = np.fromfile(f, np.uint8).reshape(H, W)
        R = check(e); n += 1
        nfail += bool(R['fails'])
        print(f"2m = {W:5d}: r_m = {R['r']:4d}  L_m = {R['L']:4d}  2r-2 = {2 * R['r'] - 2:4d}  "
              f"e=2 on Q_r: {R['h_eq_2_on_Qr']!s:5}  r/m = {R['r'] / R['m']:.4f}  L/2m = {R['L'] / W:.4f}  "
              f"(2m+1)kappa = {(W + 1) * KAPPA:8.2f}  max|A-A0-cont|/m^2 = {R['dev']:.4f}  "
              f"{'OK' if not R['fails'] else 'FAIL ' + ','.join(R['fails'])}", flush=True)
    print(f"{n} identities, {nfail} with a failed Kaiser statement: {'PASS' if nfail == 0 else 'FAIL'}")
    sys.exit(1 if nfail else 0)
