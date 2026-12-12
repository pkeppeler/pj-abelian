import sys, numpy as np, time
sys.path.insert(0, "/home/claude")
from guess import exact_U
W, H = int(sys.argv[1]), int(sys.argv[2]); N = int(0.62*W)
t0 = time.time()
e = np.fromfile(f"/home/claude/big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
U = exact_U(e)
np.save(f"U_cap_{W}.npy", U[:N+2, :N+2].copy())
# also save the top-row-wide cap (full width) for the center column checks
np.save(f"U_top_{W}.npy", U[:N+2, :].copy())
print("done", time.time()-t0, U[:N+2,:N+2].shape)
