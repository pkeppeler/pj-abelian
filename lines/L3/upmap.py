"""Nonlinear upward map of the exact node system: given (r, rho, tL, tR) find all parent t>0 with
sigma_X, sigma_Y in (0,1) such that e1X=e1Y=0 and e2X - rho^2 e2Y = 0. Report root count and the
log-Lipschitz constant |dlog t/dlog tL| + |dlog t/dlog tR| (contraction <1 => uniqueness of bounded trees
in the log-t sup metric, for fixed rho's)."""
import numpy as np
from node_lin import th, TAU
def sig_e2(r, t, tL, tR, s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, Q = th(r, t, s); TL, QL = th(rL, tL, s); TR, QR = th(rR, tR, s)
    sg = (T - wR*TR)/(wL*TL + wR*(1-TR))
    e2 = wL*sg**2*QL + wR*(sg**2 + 2*sg*(1-sg)*TR + (1-sg)**2*QR) - Q
    return sg, e2
def F(r, rho, t, tL, tR):
    sx, ex = sig_e2(r, t, tL, tR, 1); sy, ey = sig_e2(r, t, tL, tR, -1)
    return ex - rho**2*ey, sx, sy
def roots(r, rho, tL, tR, grid=np.exp(np.linspace(np.log(1e-3), np.log(1e3), 4001))):
    f, sx, sy = F(r, rho, grid, tL, tR); out = []
    ok = (sx > 0) & (sx < 1) & (sy > 0) & (sy < 1)
    for i in np.nonzero((np.sign(f[:-1]) != np.sign(f[1:])) & ok[:-1] & ok[1:])[0]:
        a, b = grid[i], grid[i+1]
        for _ in range(60):
            m = np.sqrt(a*b)
            if np.sign(F(r, rho, m, tL, tR)[0]) == np.sign(F(r, rho, a, tL, tR)[0]): a = m
            else: b = m
        out.append(np.sqrt(a*b))
    return out
def loglip(r, rho, tL, tR, h=1e-6):
    R0 = roots(r, rho, tL, tR); res = []
    for t in R0:
        g = lambda lt, lL, lR: F(r, rho, np.exp(lt), np.exp(lL), np.exp(lR))[0]
        lt, lL, lR = np.log(t), np.log(tL), np.log(tR)
        dt = (g(lt+h, lL, lR) - g(lt-h, lL, lR))/(2*h)
        dL = (g(lt, lL+h, lR) - g(lt, lL-h, lR))/(2*h); dR = (g(lt, lL, lR+h) - g(lt, lL, lR-h))/(2*h)
        res.append((t, abs(dL/dt) + abs(dR/dt)))
    return res
if __name__ == "__main__":
    worst = []; nroot = {}
    Ts = np.exp(np.linspace(np.log(0.05), np.log(20), 25))
    for r in (0.1, 0.3, 1.0, 3.0, 10.0):
        for rho in (0.05, 0.3, 0.8, 1.0, 1.3, 3.0, 20.0):
            for tL in Ts:
                for tR in Ts:
                    L = loglip(r, rho, tL, tR); nroot[len(L)] = nroot.get(len(L), 0) + 1
                    for t, k in L: worst.append((k, r, rho, tL, tR, t))
    worst.sort(reverse=True)
    print("root-count histogram:", nroot)
    print("largest log-Lipschitz constants (k, r, rho, tL, tR, t):")
    for w in worst[:15]: print("  " + "  ".join(f"{x:.4g}" for x in w))
    ks = np.array([w[0] for w in worst]); print(f"fraction with k<1: {np.mean(ks<1):.3f}; median k {np.median(ks):.3f}")
    print("near tau: ", loglip(1.0, 0.7, TAU*1.01, TAU*0.99))
