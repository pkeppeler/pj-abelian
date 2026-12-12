import numpy as np, sys, time, importlib
from scipy.optimize import least_squares, brentq
U, N = float(sys.argv[1]), int(sys.argv[2])
sys.argv = ["sigma.py", str(U), str(N)]
import sigma as S
z = np.load("sol_sigma0=1_(1+r).npy"); u0 = np.linspace(-10, 10, 201)
sg0 = np.interp(S.u, u0, z[:201])
A1, A2 = S.moments_given_sigma(sg0); z0 = np.concatenate([sg0, A1, A2])
t0 = time.time()
sol = least_squares(S.resid, np.clip(z0, 1e-9, 1-1e-9), bounds=(np.zeros(3*N), np.ones(3*N)), method="trf", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=300)
sg, A1, A2 = S.unpack(sol.x); E = S.resid(sol.x); i1 = np.argmin(abs(S.u))
a1, a2 = A1[i1], A2[i1]
def wall(lam):
    I0 = (lam + (1-lam)*a1)/(1-lam); R0 = (lam**2 + 2*lam*(1-lam)*a1 + (1-lam)**2*a2)/(1-lam**2); return R0 - 0.5*(I0**2 - 1)
lam = brentq(wall, 0.05, 0.95)
print(f"U={U} N={N}: max|E| {np.abs(E).max():.1e}  sigma(1)={sg[i1]:.5f}  A1(1)={a1:.5f} A2(1)={a2:.5f}  lambda={lam:.5f}  ({time.time()-t0:.0f}s)", flush=True)
np.save(f"ref_U{U}_N{N}.npy", sol.x)
