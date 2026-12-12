import sys, subprocess, time, numpy as np
sys.path.insert(0, "/home/claude")
from guess import poisson, density_guess
from scipy.ndimage import map_coordinates
Wc, Hc, Wf, Hf = map(int, sys.argv[1:5]); dprev, lam, margin = sys.argv[5], float(sys.argv[6]), float(sys.argv[7])
t0 = time.time()
ec = np.fromfile(f"big/w{Wc}_h{Hc}.raw", dtype=np.uint8).reshape(Hc, Wc)
Ug = poisson(density_guess(ec, Hf, Wf, 0)).astype(np.float32); del ec
d = np.load(dprev).astype(np.float32); sy, sx = (Hf+1)/(d.shape[0]+1), (Wf+1)/(d.shape[1]+1)
xx = (np.arange(Wf)+1)/sx - 1
for r0 in range(0, Hf, 256):
    yy = (np.arange(r0, min(r0+256, Hf))+1)/sy - 1
    Y, X = np.meshgrid(yy, xx, indexing="ij")
    Ug[r0:r0+256] -= lam*map_coordinates(d, [Y, X], order=1, mode="nearest")
del d
np.save("big/Ug_any.npy", Ug); del Ug
print(f"guess ready in {time.time()-t0:.0f}s", flush=True)
while True:
    Ug = np.load("big/Ug_any.npy")
    np.floor(Ug.astype(np.float64) - margin).astype(np.int64).tofile("big/U0.bin"); del Ug
    r = subprocess.run(["./fastid", str(Wf), str(Hf), "big/U0.bin", f"big/w{Wf}_h{Hf}.raw"], capture_output=True, text=True)
    print(f"[margin {margin:.0f}] {r.stdout.strip()}  (elapsed {time.time()-t0:.0f}s)", flush=True)
    if r.returncode == 0: break
    margin *= 1.6
a = np.fromfile(f"big/w{Wf}_h{Hf}.raw", dtype=np.uint8).reshape(Hf, Wf)
full = np.all(a == 2, axis=1); cy = Hf//2; t = b = cy
while full[t-1]: t -= 1
while full[b+1]: b += 1
print(f"CAP W={Wf}: top {t}, bottom {Hf-1-b}, cap/W = {t/Wf:.6f}; total {time.time()-t0:.0f}s", flush=True)
