import sys, json, numpy as np
sys.path.insert(0, "/home/claude")
import fqsolve, sbsolve
from sbsolve import SB, guess
from scipy.optimize import least_squares
K, Q, nfev = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
sbsolve.sb_tree = lambda K_, Q_: fqsolve.fq_tree(K_, Q_)
m = SB(K, Q); z0 = guess(m); m.set_weights(z0)
sol = least_squares(m.resid, z0, jac_sparsity=m.sparsity(), method="trf", tr_solver="lsmr", x_scale="jac", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=nfev)
S, I, rho, lam = m.unpack(sol.x); r = m.raw(sol.x)
print(f"Q={Q} nfev={sol.nfev} status={sol.status} rms={np.sqrt(np.mean(sol.fun**2)):.3e} beta={S[m.i0,1]:.5f} lam={lam:.4f}")
for k in r: 
    v = r[k]*m.W[k]; print(f"  {k:6s} n={len(v):4d} rms {np.sqrt(np.mean(v**2)):.2e} max {np.max(np.abs(v)):.2e}")
F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0])
for c, Sd, v, u in F:
    i = int(np.argmin(abs(m.t - c)))
    if abs(m.t[i]-c) < 1e-9: print(f"  c={c:+.3f} solved {S[i].round(4)} meas {np.round(Sd,4)}")
np.save(f"big/fqcheck_K{K}_Q{Q}.npy", sol.x)
