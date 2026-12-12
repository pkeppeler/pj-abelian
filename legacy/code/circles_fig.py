import sys, numpy as np, colorsys
sys.path.insert(0, "/home/claude")
from guess import exact_U
from scipy.ndimage import uniform_filter, maximum_filter, minimum_filter
from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
# --- band packing (canonical band 0<=x<=2), then copies in bands [-2,0] and [2,4] by reflection
import cmath
circ = set()
def add(x, y, r): circ.add((round(x, 9), round(y, 9), round(r, 9)))
def fourth(a, b, c):
    (k1, z1), (k2, z2), (k3, z3) = a, b, c
    out = []
    for k4 in [k1+k2+k3 + s*2*np.sqrt(abs(k1*k2+k2*k3+k3*k1)) for s in (1, -1)]:
        if k4 <= 0: continue
        for s in (1, -1):
            z4 = (k1*z1 + k2*z2 + k3*z3 + s*2*cmath.sqrt(k1*k2*z1*z2 + k2*k3*z2*z3 + k1*k3*z1*z3))/k4
            if all(abs(abs(z4-zi) - (1/k4 + 1/ki)) < 1e-7 for ki, zi in ((k1, z1), (k2, z2), (k3, z3))): out.append((k4, z4))
    return out
def rec(a, b, c):
    for d in fourth(a, b, c):
        if d[0] > 300: continue
        key = (round(d[1].real, 9), round(d[1].imag, 9), round(1/d[0], 9))
        if key in circ: continue
        add(*key); rec(a, b, d); rec(a, c, d); rec(b, c, d)
for k in range(-5, 5):
    A, B = (1.0, complex(1, 2*k)), (1.0, complex(1, 2*k+2)); add(1, 2*k, 1); add(1, 2*k+2, 1)
    for Lx in (0.0, 2.0):
        side = 0.25 if Lx == 0 else 1.75; Cq = (4.0, complex(side, 2*k+1)); add(side, 2*k+1, .25); rec(A, B, Cq)
        stack = [(A, Cq), (B, Cq)]
        while stack:
            P, Q = stack.pop(); kn = P[0] + Q[0] + 2*np.sqrt(P[0]*Q[0])
            if kn > 300: continue
            rn = 1/kn; xn = Lx + rn if Lx == 0 else Lx - rn
            rP = 1/P[0]; dx = xn - P[1].real; dy = np.sqrt(max((rn+rP)**2 - dx**2, 0))
            for yn in (P[1].imag + dy, P[1].imag - dy):
                if abs(np.hypot(xn - Q[1].real, yn - Q[1].imag) - (rn + 1/Q[0])) < 1e-7:
                    N = (kn, complex(xn, yn)); add(xn, yn, rn); rec(P, Q, N); stack += [(P, N), (Q, N)]
base = np.array(sorted(circ))
allc = np.vstack([base, np.c_[-base[:, 0], base[:, 1], base[:, 2]], np.c_[4-base[:, 0], base[:, 1], base[:, 2]]])
pts = [(x, y, 0.0) for x in (-2, 0, 2) for y in range(-10, 11, 2)]   # tangency points on band lines (degenerate circles)
allc = np.vstack([allc, np.array(pts)])
tree = cKDTree(allc)
# --- identity patches at 4800
W, H = 4800, 7200
e = np.fromfile(f"big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
U = exact_U(e); P = np.pad(U, 1); del U
D = {"dxx": P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2], "dyy": P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1],
     "dxy": P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]}; del P
k = 120; F = {}; flat = np.ones((H, W), bool)
for n in D:
    F[n] = uniform_filter(D[n].astype(np.int8).astype(np.float32), k, mode="constant")
    flat &= (maximum_filter(F[n], 5) - minimum_filter(F[n], 5)) < 2e-3
del D
flat[:k] = flat[-k:] = False; flat[:, :k] = flat[:, -k:] = False
q = np.stack([F["dxx"][flat] - F["dyy"][flat], 2*F["dxy"][flat], F["dxx"][flat] + F["dyy"][flat] - 2], axis=1)
dist, idx = tree.query(q)
exact = dist < 1e-3; seam = (dist >= 1e-3) & (dist < 0.035)
print(f"flat-patch cells: {flat.sum():,}; exact match {100*exact.mean():.2f}%, within one-seam offset {100*seam.mean():.2f}%, unexplained {100*(1-exact.mean()-seam.mean()):.3f}%")
lab = np.full((H, W), -1, np.int32); lab[flat] = np.where(dist < 1e-3, idx, -1)
ids, cnt = np.unique(lab[lab >= 0], return_counts=True); used = ids[cnt >= 400]; lab[~np.isin(lab, used)] = -1
print(f"distinct circles realized: {len(used)}; curvatures: {sorted(set(int(round(1/r)) for r in allc[used, 2] if r > 0))}")
def colour(i):
    x, y, r = allc[i]
    h = ((y/2.0) * 0.137 + (x+2)/6.0) % 1.0
    return colorsys.hsv_to_rgb(h, 0.75 if r > 0 else 0.0, 0.92 if r > 0 else 0.35)
cmap = {i: colour(i) for i in used}
pal = np.array([[0x26, 0x21, 0x5C], [0xD8, 0x5A, 0x30], [0x1D, 0x9E, 0x75], [0xFA, 0xEE, 0xDA]], np.float32)/255
s = 6; Hs, Ws = H//s, W//s
base_img = pal[e].reshape(Hs, s, Ws, s, 3).mean(axis=(1, 3))*0.35 + 0.65
lab_s = lab[s//2::s, s//2::s]
img = base_img.copy()
for i in used:
    m = lab_s == i
    img[m] = cmap[i]
fig = plt.figure(figsize=(14, 9.6), dpi=110)
ax1 = fig.add_axes([0.01, 0.02, 0.42, 0.94]); ax1.imshow(img, interpolation="nearest"); ax1.set_axis_off()
ax1.set_title("Identity on 4800 x 7200, patches colored by their circle", fontsize=12)
ax2 = fig.add_axes([0.47, 0.06, 0.52, 0.88]); ax2.set_aspect("equal")
for (x, y, r) in allc:
    if r > 0 and -2.05 < x < 4.05 and -5.2 < y < 5.2 and r > 0.008:
        ax2.add_patch(Circle((x, y), r, fill=False, lw=0.4, color="0.6"))
for i in used:
    x, y, r = allc[i]
    if r > 0: ax2.add_patch(Circle((x, y), r, color=cmap[i], alpha=0.9))
    else: ax2.plot([x], [y], "o", color="0.2", ms=5)
for x in (-2, 0, 2, 4): ax2.axvline(x, color="0.4", lw=0.8)
ax2.set_xlim(-2.2, 4.2); ax2.set_ylim(-5.2, 5.2)
ax2.set_xlabel("dxx - dyy"); ax2.set_ylabel("2 dxy")
ax2.set_title("Apollonian band packing; filled = realized in the identity (radius = dxx + dyy - 2)", fontsize=11)
fig.savefig("out/Sandpile identity patches as Apollonian circles.png"); print("saved")
