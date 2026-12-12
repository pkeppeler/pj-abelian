import sys, numpy as np, time
from scipy.optimize import least_squares
sys.path.insert(0, "/home/claude")
from pclosure import SBp
from sbsolve import guess
for lam0, src in ((0.40, "exp"), (0.65, "exp")):
    m = SBp(5, 5, 1.0); z0 = guess(m, lam=lam0, src=src); m.set_weights(z0); t0 = time.time()
    sol = least_squares(m.resid, z0, jac_sparsity=m.sparsity(), method="trf", tr_solver="lsmr", x_scale="jac", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=3000)
    S, I, rho, lam = m.unpack(sol.x)
    ratios = [np.linalg.norm(S[m.idx[__import__('fractions').Fraction(-n-1)]])/np.linalg.norm(S[m.idx[__import__('fractions').Fraction(-n)]]) for n in range(5)]
    print(f"start lambda {lam0} ({src} guess): final lambda {lam:.4f}, |S(-n-1)|/|S(-n)| = {np.round(ratios,4)}, beta {S[m.i0,1]:.4f}, rms {np.sqrt(np.mean(sol.fun**2)):.1e}, {time.time()-t0:.0f}s", flush=True)
