import sys, json, numpy as np
from scipy.ndimage import uniform_filter
from PIL import Image
W = int(sys.argv[1]); L = W + 1
U = np.load(f"U_top_{W}.npy").astype(np.float64)
P = np.pad(U, ((1,1),(1,1)))
dxx = (P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2]).astype(np.float32)
dyy = (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1]).astype(np.float32)
dxy = (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]).astype(np.float32)
np.savez_compressed(f"d2_{W}.npz", dxx=dxx.astype(np.int8), dyy=dyy.astype(np.int8), dxy=dxy.astype(np.int8))
for k in (12, 24):
    ab = uniform_filter(dxx - dyy, k, mode="nearest")
    np.save(f"ab_k{k}_{W}.npy", ab.astype(np.float32))
F = json.load(open("/home/claude/big/ford_seam.json"))
ab = np.load(f"ab_k12_{W}.npy")
def img(r0, r1, c0, c1, name, step=1):
    a = ab[r0:r1:step, c0:c1:step]
    rgb = np.zeros(a.shape + (3,), np.uint8)
    t = np.clip(np.abs(a)/0.3, 0, 1)
    rgb[..., 0] = np.where(a > 0, 255*t, 0); rgb[..., 2] = np.where(a < 0, 255*t, 0); rgb[..., 1] = (np.abs(a) < 0.02)*90
    for c, S, v, u in F:
        y, x = int(round(S[1]*L)) - 1, int(round(S[0]*L)) - 1
        if r0 <= y < r1 and c0 <= x < c1:
            yy, xx = (y - r0)//step, (x - c0)//step
            rgb[max(yy-2,0):yy+3, max(xx-2,0):xx+3] = (255, 255, 0)
    Image.fromarray(rgb).save(name)
img(0, int(0.4*L), 0, int(0.56*L), f"terr_{W}_overview.png", step=max(1, W//1200))
for c, S, v, u in F:
    if c in (-0.5, -1.0, -0.25, -1.5):
        y, x = int(S[1]*L), int(S[0]*L); h = int(0.04*L)
        img(max(y-h,0), y+h, max(x-h,0), x+h, f"terr_{W}_c{c}.png")
print("ok")
