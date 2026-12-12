import sys, json, time, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, "/home/claude")
from sbsolve import SB, guess
u = np.linspace(-40, 40, 4001)
def tables(p, iters=3000):
    r = np.exp(u); A1 = np.full_like(u, 0.5); A2 = np.full_like(u, 1/3)
    for _ in range(iters):
        I = lambda x, A: np.interp(np.log(x), u, A)
        rl, rr = 1 + r, r/(1 + r); w1, w2 = r/(1 + r), 1/(1 + r); sg = r**p/(r**p + 1)
        a1l, a1r, a2l, a2r = I(rl, A1), I(rr, A1), I(rl, A2), I(rr, A2)
        n1 = w1*sg*a1l + w2*(sg + (1-sg)*a1r)
        n2 = w1*sg**2*a2l + w2*(sg**2 + 2*sg*(1-sg)*a1r + (1-sg)**2*a2r)
        if max(abs(n1-A1).max(), abs(n2-A2).max()) < 1e-14: A1, A2 = n1, n2; break
        A1, A2 = n1, n2
    return A1, A2
class SBp(SB):
    def __init__(self, K, D, p):
        super().__init__(K, D); A1, A2 = tables(p)
        r = self.k[1:]/self.k[:-1]            # consecutive nodes a<b, r = k_b/k_a
        self.a1 = np.interp(np.log(r), u, A1); self.a2 = np.interp(np.log(r), u, A2)
    def raw(self, z):
        out = super().raw(z)
        S, I, rho, lam = self.unpack(z); dt = np.diff(self.t); Sa, d = S[:-1], S[1:] - S[:-1]
        mI = Sa + d*self.a1[:, None]
        mR = Sa[:, 0]*Sa[:, 1] + (Sa[:, 0]*d[:, 1] + Sa[:, 1]*d[:, 0])*self.a1 + d[:, 0]*d[:, 1]*self.a2
        out["cI"] = ((I[1:] - I[:-1]) - mI*dt[:, None]).ravel()
        out["cR"] = (rho[1:] - rho[:-1]) - mR*dt
        # tail moments use the same closure automatically through I, rho unknowns
        return out
def run(K, D, p, nfev=4000):
    m = SBp(K, D, p); z0 = guess(m); m.set_weights(z0); t0 = time.time()
    sol = least_squares(m.resid, z0, jac_sparsity=m.sparsity(), method="trf", tr_solver="lsmr", x_scale="jac",
                        xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=nfev)
    S, I, rho, lam = m.unpack(sol.x); r = m.raw(sol.x); beta = S[m.i0, 1]
    F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0]); errs = []
    for c, Sd, v, uu in F:
        i = int(np.argmin(abs(m.t - c)))
        if abs(m.t[i]-c) < 1e-9: errs.append(np.abs(S[i]-np.array(Sd)).max())
    grp = {k: np.sqrt(np.mean((r[k]*m.W[k])**2)) for k in ("lawP", "wallP", "cI", "cen")}
    print(f"p={p} D={D:2d} nodes={m.N:5d} nfev={sol.nfev:4d} st={sol.status} {time.time()-t0:5.0f}s rms {np.sqrt(np.mean(sol.fun**2)):.2e} "
          f"[law {grp['lawP']:.1e} wall {grp['wallP']:.1e} clos {grp['cI']:.1e} cen {grp['cen']:.1e}] | beta {beta:.5f} h2+b2 {I[m.i0,0]**2+beta**2:.5f} lam {lam:.4f} ratio {2*np.sqrt(max(0.5-beta**2,0)):.5f} max|S-meas| {max(errs):.4f}", flush=True)
    np.save(f"big/pcl_p{p}_D{D}.npy", sol.x)
if __name__ == "__main__":
    p = float(sys.argv[1])
    for D in [int(x) for x in sys.argv[2].split(",")]: run(4, D, p)
