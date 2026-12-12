import sys, numpy as np, json, time
sys.path.insert(0, "/home/claude")
from guess import exact_U
from scipy.ndimage import label, binary_erosion, find_objects
t0 = time.time()
W, H = int(sys.argv[1]), int(sys.argv[2]); minsize = int(sys.argv[3])
e = np.fromfile(f"big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
full = np.all(e == 2, axis=1); cy = H//2; cap = cy
while full[cap-1]: cap -= 1
U = exact_U(e)[:cap+8]; del e
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2]
dyy = P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
del P
key = ((dxx+8)*400 + (dyy+8)*20 + (dxy+8)).astype(np.int32); del dxx, dyy, dxy
vals, counts = np.unique(key, return_counts=True)
patches = []
for k in vals[counts >= minsize]:
    a, b, c = int(k//400 - 8), int((k//20) % 20 - 8), int(k % 20 - 8)
    lab, n = label(key == k)
    sizes = np.bincount(lab.ravel())
    objs = find_objects(lab)
    for i in np.nonzero(sizes >= minsize)[0]:
        if i == 0: continue
        sl = objs[i-1]; m = lab[sl] == i
        mi = binary_erosion(m, iterations=2)
        if mi.sum() < 50: continue
        ys, xs = np.nonzero(mi); Ys = ys + sl[0].start + 1.0; Xs = xs + sl[1].start + 1.0
        Uv = U[sl][mi].astype(np.float64)
        rest = Uv - (a/2*Xs**2 + c*Xs*Ys + b/2*Ys**2)
        Am = np.c_[Xs, Ys, np.ones(len(Xs))]
        sol, *_ = np.linalg.lstsq(Am, rest, rcond=None)
        patches.append(dict(H=[a, b, c], p=float(sol[0]), q=float(sol[1]), r=float(sol[2]), resid=float(np.abs(Am@sol-rest).max()),
                            cells=int(m.sum()), x0=int(sl[1].start)+1, x1=int(sl[1].stop), y0=int(sl[0].start)+1, y1=int(sl[0].stop)))
patches.sort(key=lambda d: -d["cells"])
json.dump(dict(W=W, H=H, cap=int(cap), patches=patches), open(f"big/patches_cap_{W}.json", "w"))
print(f"W={W}: cap {cap}; {len(patches)} patches >= {minsize} cells; max residual {max(p['resid'] for p in patches):.1e}; {time.time()-t0:.0f}s")
