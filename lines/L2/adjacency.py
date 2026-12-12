"""Which pieces are adjacent (within 3 cells)? Contact length per pair; for cross P_a/Y_b pairs these are the curved creases."""
import json, sys, numpy as np
from scipy.ndimage import grey_dilation
W = int(sys.argv[1]); lab = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/lab{W}.npy"); names = json.load(open(f"data/labnames_W{W}.json"))
cnt = {}
for dy, dx in [(0, k) for k in (1, 2, 3)] + [(k, 0) for k in (1, 2, 3)]:
    a = lab[:lab.shape[0]-dy, :lab.shape[1]-dx]; b = lab[dy:, dx:]
    m = (a > 0) & (b > 0) & (a != b)
    pa, pb = np.minimum(a[m], b[m]), np.maximum(a[m], b[m])
    u, c = np.unique(pa.astype(np.int64)*1000 + pb, return_counts=True)
    for k, v in zip(u, c): cnt[k] = cnt.get(k, 0) + v
pairs = sorted(((names[k//1000], names[k % 1000], int(v)) for k, v in cnt.items()), key=lambda t: -t[2])
same = [p for p in pairs if p[0][0] == p[1][0]]; cross = [p for p in pairs if p[0][0] != p[1][0]]
print(f"W={W}: {len(pairs)} adjacent pairs; same-side {len(same)}, cross P/Y {len(cross)}")
print("cross pairs (contact count):", ", ".join(f"{a}|{b}:{v}" for a, b, v in cross[:60]))
print("same-side, top:", ", ".join(f"{a}|{b}:{v}" for a, b, v in same[:40]))
json.dump(pairs, open(f"data/adjacency_W{W}.json", "w"))
# small territory picture
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
L = W+1; n0 = int(0.26*L); n1 = int(0.52*L)
img = np.zeros(lab[:n0, :n1].shape + (3,))
side = np.array([0] + [1 if s[0] == "P" else 2 for s in names[1:]])[lab[:n0, :n1]]
img[side == 1] = (0.85, 0.35, 0.3); img[side == 2] = (0.3, 0.45, 0.85)
plt.figure(figsize=(8, 4.2)); plt.imshow(img[::2, ::2], extent=(0, n1/L, n0/L, 0)); plt.xlabel("xi"); plt.ylabel("eta")
pts = json.load(open("seam_points.json"))["points"]; S = np.array([p["S4800"] for p in pts if "S4800" in p])
plt.plot(S[:, 0], S[:, 1], "k.", ms=2); plt.title(f"W={W}: P pieces (red), Y pieces (blue), q<=8; dots = seam points"); plt.tight_layout()
plt.savefig(f"territory_W{W}.png", dpi=110)
