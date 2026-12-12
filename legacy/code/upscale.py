import sys, subprocess, time, numpy as np
sys.path.insert(0, "/home/claude")
from guess import poisson, density_guess
Wc, Hc = int(sys.argv[1]), int(sys.argv[2]); Wf, Hf = 2*Wc, 2*Hc
ec = np.fromfile(f"big/w{Wc}_h{Hc}.raw", dtype=np.uint8).reshape(Hc, Wc)
t0 = time.time()
Ug = poisson(density_guess(ec, Hf, Wf, 0)); del ec
t1 = time.time()
margin = 125
while True:
    np.floor(Ug - margin).astype(np.int64).tofile("big/U0.bin")
    r = subprocess.run(["./fastid", str(Wf), str(Hf), "big/U0.bin", f"big/w{Wf}_h{Hf}.raw"], capture_output=True, text=True)
    print(f"[margin {margin}] {r.stdout.strip()}  (guess {t1-t0:.0f}s, total {time.time()-t0:.0f}s)", flush=True)
    if r.returncode == 0: break
    margin *= 2
a = np.fromfile(f"big/w{Wf}_h{Hf}.raw", dtype=np.uint8).reshape(Hf, Wf)
full = np.all(a == 2, axis=1); cy = Hf//2; t = b = cy
while full[t-1]: t -= 1
while full[b+1]: b += 1
print(f"CAP W={Wf}: top {t}, bottom {Hf-1-b}, cap/W = {t/Wf:.6f}", flush=True)
