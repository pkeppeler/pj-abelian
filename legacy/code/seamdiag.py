import sys, numpy as np, time
sys.path.insert(0, "/home/claude")
from seamsolve import System, guess_from_data
from scipy.optimize import least_squares
K, Q = int(sys.argv[1]), int(sys.argv[2])
m = System(K, Q); S0 = guess_from_data(m); z0 = np.concatenate([S0.ravel(), [0.5]]); W = m.scale_weights(S0)
t0 = time.time()
sol = least_squares(m.resid, z0, args=(W,), method="trf", x_scale="jac", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
S, lam = m.unpack(sol.x)
Jm = sol.jac.copy(); Jm = np.delete(Jm, 2*m.i0, axis=1)   # S_xi(0) is fixed
sv = np.linalg.svd(Jm, compute_uv=False)
print(f"K={K} Q={Q} nodes={m.N} eqs={len(sol.fun)} unknowns={Jm.shape[1]}  rms {np.sqrt(np.mean(sol.fun**2)):.2e}  beta {S[m.i0,1]:.5f} lam {lam:.4f}  ({time.time()-t0:.0f}s)")
print("  smallest singular values (relative to largest):", np.round(sv[-12:]/sv[0], 8))
