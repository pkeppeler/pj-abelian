import sys, subprocess, time, numpy as np
sys.path.insert(0, "/home/claude")
from guess import poisson, density_guess, exact_U
from scipy.ndimage import map_coordinates
def up(F, H, W):
    Hc, Wc = F.shape; sy, sx = (H+1)/(Hc+1), (W+1)/(Wc+1)
    yy = (np.arange(H)+1)/sy - 1; xx = (np.arange(W)+1)/sx - 1
    out = np.empty((H, W), dtype=np.float32)
    for r0 in range(0, H, 256):
        Y, X = np.meshgrid(yy[r0:r0+256], xx, indexing="ij")
        out[r0:r0+256] = map_coordinates(F, [Y, X], order=1, mode="nearest")
    return out
Wc, Hc, dprev, lam, margin = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
Wf, Hf = 2*Wc, 2*Hc
t0 = time.time()
ec = np.fromfile(f"big/w{Wc}_h{Hc}.raw", dtype=np.uint8).reshape(Hc, Wc)
Ug_raw = poisson(density_guess(ec, Hf, Wf, 0)); del ec
corr = lam*up(np.load(dprev).astype(np.float64), Hf, Wf) if dprev != "none" else 0
print(f"guess ready in {time.time()-t0:.0f}s", flush=True)
while True:
    np.floor(Ug_raw - corr - margin).astype(np.int64).tofile("big/U0.bin")
    r = subprocess.run(["./fastid", str(Wf), str(Hf), "big/U0.bin", f"big/w{Wf}_h{Hf}.raw"], capture_output=True, text=True)
    print(f"[margin {margin:.0f}] {r.stdout.strip()}  (elapsed {time.time()-t0:.0f}s)", flush=True)
    if r.returncode == 0: break
    margin *= 1.6
del corr
a = np.fromfile(f"big/w{Wf}_h{Hf}.raw", dtype=np.uint8).reshape(Hf, Wf)
full = np.all(a == 2, axis=1); cy = Hf//2; t = b = cy
while full[t-1]: t -= 1
while full[b+1]: b += 1
print(f"CAP W={Wf}: top {t}, bottom {Hf-1-b}, cap/W = {t/Wf:.6f}", flush=True)
d = (Ug_raw - exact_U(a)).astype(np.float32); np.save(f"big/d{Wf}.npy", d)
print(f"raw guess error at {Wf}: max {d.max():.0f}, mean {d.mean():.0f}; done in {time.time()-t0:.0f}s", flush=True)
