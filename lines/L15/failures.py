"""Where are the cells that no patch (>= s cells) describes? Breakdown of the quarter's uncovered cells by distance
to the nearest covered cell (Chebyshev): 1 (patch boundary / crease), 2-3, 4-10, > 10 (gap regions: fractal residue,
patterns with periods > 12, pieces below s). Also the largest uncovered connected regions (bounding boxes)."""
import os, sys
import numpy as np
from scipy.ndimage import distance_transform_cdt, label, find_objects
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load

def main():
    W = int(sys.argv[1]); s = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    Z = load(W); Hq, Wq = Z["Hq"], Z["Wq"]
    cov = np.zeros(Z["owner"].shape, bool)
    for P in Z["patches"]:
        if ((P.ys < Hq) & (P.xs < Wq)).sum() >= s: cov[P.ys, P.xs] = True
    d = distance_transform_cdt(~cov, metric="chessboard")[:Hq, :Wq]
    unc = d > 0; tot = Hq * Wq
    print(f"W={W} s={s}: uncovered {unc.mean():.4f} of the quarter; by distance to covered cells:")
    for lo, hi in ((1, 1), (2, 3), (4, 10), (11, 10 ** 9)):
        m = (d >= lo) & (d <= hi)
        print(f"   d in [{lo}, {hi if hi < 10**9 else 'inf'}]: {m.sum() / tot:.4f}")
    lab, n = label(d > 3)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    objs = find_objects(lab)
    L = W + 1
    print("   largest gap regions (d > 3): cells, eta range, xi range")
    for i in np.argsort(sizes)[::-1][:8]:
        sl = objs[i - 1]
        print("     %7d  eta %.3f-%.3f  xi %.3f-%.3f" % (sizes[i], (sl[0].start + 1) / L, sl[0].stop / L, (sl[1].start + 1) / L, sl[1].stop / L))

if __name__ == "__main__":
    main()
