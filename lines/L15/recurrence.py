"""Test 3 (Bou-Rabee 2110.07556 p.5): is the periodic extension of a patch's Laplacian pattern recurrent on large
boxes? Pattern e (values 0..3) tiled on an N x N box with sink boundary; burning test (Dhar): recurrent iff every
cell burns. Classes: circle / point / other (packing.py). One test per distinct non-circle Hessian (+ 30 circle Hessians as controls), N = 150 and 300."""
import os, sys, collections
import numpy as np
from scipy.ndimage import convolve
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from packing import classify
from common import load_q

def tile(P, eq, W, H, Hq, Wq, N):
    a, b, d = P.lat; y0, x0 = P.seed
    def e(r, c):
        rr = r if r < Hq else H - 1 - r; cc = c if c < Wq else W - 1 - c
        return int(eq[rr, cc])
    pat = {}
    for i in range(a):
        for j in range(d):
            r, c = y0 + i, x0 + j; q = r % a; k = (r - q) // a
            pat[(q, (c - k * b) % d)] = e(r, c)
    r = np.arange(N)[:, None]; c = np.arange(N)[None, :]
    q = r % a; k = (r - q) // a; jj = (c - k * b) % d
    T = np.zeros((a, d), np.int64)
    for (i, j), v in pat.items(): T[i, j] = v
    return T[q, jj]

def burns(cfg):
    N = cfg.shape[0]
    burnt = np.zeros_like(cfg, bool)
    K = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
    while True:
        # unburnt neighbours count (sink counts as burnt)
        unb = convolve((~burnt).astype(np.int64), K, mode="constant", cval=0)
        new = (~burnt) & (cfg >= unb)
        if not new.any(): break
        burnt |= new
    return burnt.all()

def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    seen = set(); res = collections.Counter(); bad = []
    for W in Ws:
        Z = load(W); eq, _, H = load_q(W); Hq, Wq = Z["Hq"], Z["Wq"]
        for P in Z["patches"]:
            if P.A in seen or len(P.ys) < 500: continue
            seen.add(P.A)
            cl = "band" if P.A == (2, 0, 0) else classify(P.A)
            if cl == "circle":
                if res[("circle", True)] + res[("circle", False)] >= 30: continue
            ok = all(burns(tile(P, eq, W, H, Hq, Wq, N)) for N in (150, 300))
            res[(cl, ok)] += 1
            if not ok and len(bad) < 12: bad.append((W, [str(x) for x in P.A], cl, len(P.ys)))
    for k, v in sorted(res.items()): print(k, v)
    for b in bad: print("  non-recurrent:", b)

if __name__ == "__main__":
    main()
