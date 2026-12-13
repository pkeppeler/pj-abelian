"""Referee 6: independent check of Kaiser's discrete statements and of r_m, L_m on identities made by ident.c.
No repo code is imported. Input dir holds e{W}.bin (uint8) and U{W}.bin (int64), W = 2m, row-major [y, x].
Kaiser's (i, j) <-> array index (i + m, j + m) (first axis i). By the D4 symmetry the axis order does not matter,
and symmetry is checked. Lap U = e and recurrence were already checked by ident.c; re-check Lap U = e here.
usage: python3 -I analyse.py DIR [KAISER_LOG]
"""
import sys, os, re, glob
import numpy as np

TAU = 1.714805916733985
assert abs(2 * TAU**3 - TAU**2 - 3 * TAU - 2) < 1e-12
KAPPA = 1 - 1 / TAU

def lap0(U):
    P = np.pad(U, 1)
    return P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * U

def analyse(e, U):
    W = e.shape[0]; m = W // 2
    assert np.array_equal(lap0(U), e.astype(np.int64)), 'Lap U != e'
    assert e.min() >= 0 and e.max() <= 3
    idx = np.arange(-m - 1, m + 1)
    I, J = np.meshgrid(idx, idx, indexing='ij')
    P = np.pad(U, 1)                                  # P[i + m + 1, j + m + 1] = u(i, j), 0 off Q_m
    hh = P - (I * (I + 1) // 2 + J * (J + 1) // 2)
    h = lambda i, j: int(hh[i + m + 1, j + m + 1])
    f = []
    if not (np.array_equal(hh, hh[::-1]) and np.array_equal(hh, hh[:, ::-1]) and np.array_equal(hh, hh.T)):
        f.append('sym')
    if h(1, 0) != h(0, 0) or e[m, m] != 2: f.append('L3.1')
    if any(-int(P[m - 1 + m + 1, j + m + 1]) < m - j for j in range(m)): f.append('L3.2')
    if any(h(i + 1, j - 1) < h(i, j) for i in range(m) for j in range(i + 1)): f.append('P3.3')
    seq = []
    for i in range(m): seq += [h(i, i), h(i + 1, i)]
    d = np.diff(seq)
    if np.any(d > 0) or np.any(np.diff(d) > 0): f.append('P3.4')
    if any(h(i, j - 1) < h(i, j) for i in range(1, m) for j in range(1, i + 1)): f.append('P3.5')
    A = np.array([h(i, 0) for i in range(m)]); B = np.array([h(i, i) for i in range(m)]); G = A - B
    r = next((i for i in range(m) if G[i] > 0), m)
    sl = slice(m - r + 1, m + r + 1)
    if np.any(hh[sl, sl] != h(0, 0)): f.append('C3.6h')
    E = e.astype(int)
    if r >= 2 and np.any(E[m - r + 1: m + r - 1, m - r + 1: m + r - 1] != 2): f.append('C3.6e')
    a = np.diff(A)
    if any(a[i - 1] > a[i] for i in range(r, m - 1)): f.append('L4.1')
    if any(not a[i - 1] < a[i + 1] for i in range(r, m - 2)): f.append('L4.2')
    if any(A[j] - A[0] < (j - r) ** 2 // 4 for j in range(r, m)): f.append('P4.3')
    L = 0
    for s in range(1, m + 1):
        if np.all(E[m - s: m + s, m - s: m + s] == 2): L = 2 * s
        else: break
    # where does the first non-2 outside Q_{L/2} sit (axis-adjacent or not)?
    s = L // 2 + 1
    ring = [(i, j) for i in range(m - s, m + s) for j in range(m - s, m + s)
            if max(abs(i - m + 0.5), abs(j - m + 0.5)) > s - 1 and E[i, j] != 2] if L < W else []
    return dict(m=m, r=r, L=L, fails=f, ring=ring[:4], nring=len(ring))

if __name__ == '__main__':
    D = sys.argv[1]
    logv = {}
    if len(sys.argv) > 2:
        for line in open(sys.argv[2]):
            g = re.match(r'2m =\s*(\d+): r_m =\s*(\d+)\s+L_m =\s*(\d+)', line)
            if g: logv[int(g.group(1))] = (int(g.group(2)), int(g.group(3)))
    Ws = sorted(int(re.search(r'e(\d+)\.bin', p).group(1)) for p in glob.glob(os.path.join(D, 'e*.bin')))
    nf = 0; neq = 0; nmis = 0
    for W in Ws:
        e = np.fromfile(os.path.join(D, f'e{W}.bin'), np.uint8).reshape(W, W)
        U = np.fromfile(os.path.join(D, f'U{W}.bin'), np.int64).reshape(W, W)
        R = analyse(e, U)
        lv = logv.get(W)
        match = '' if lv is None else ('log=same' if lv == (R['r'], R['L']) else f'LOG DIFFERS {lv}')
        if lv is not None and lv != (R['r'], R['L']): nmis += 1
        eq = R['L'] == 2 * R['r'] - 2; neq += eq
        nf += bool(R['fails'])
        print(f"2m={W:4d} r={R['r']:4d} L={R['L']:4d} 2r-2={2*R['r']-2:4d} {'L=2r-2' if eq else 'L!=2r-2'} "
              f"r/m={R['r']/R['m']:.4f} L/2m={L/W if (L:=R['L']) else 0:.4f} (2m+1)k={(W+1)*KAPPA:8.2f} "
              f"L-(2m+1)k={R['L']-(W+1)*KAPPA:+.2f} non2 on next ring={R['nring']} "
              f"{'OK' if not R['fails'] else 'FAIL ' + ','.join(R['fails'])} {match}", flush=True)
    print(f"{len(Ws)} identities; {nf} with a failed Kaiser statement; L=2r-2 on {neq}; "
          f"{nmis} disagreements with the L19 log ({len([W for W in Ws if W in logv])} compared)")
