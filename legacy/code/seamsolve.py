import sys, json, time, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import least_squares

def farey_nodes(K, Q):
    s = set()
    for q in range(1, Q+1):
        for p in range(-K*q, 1):
            f = Fr(p, q)
            if f.denominator == q: s.add(f)
    return sorted(s)

def parents(t, nodes_set):
    q = t.denominator
    if q == 1: return []
    best = []
    # Farey parents: a/b < t < c/d with b,d < q and |a q - p b| = 1
    p = t.numerator
    out = []
    for b in range(1, q):
        for a in (int(np.floor(p*b/q)), int(np.ceil(p*b/q))):
            f = Fr(a, b)
            if f.denominator == b and abs(a*q - p*b) == 1: out.append(f)
    return sorted(set(out))

class System:
    def __init__(self, K, Q, wstep=None):
        self.K, self.Q = K, Q
        self.nodes = farey_nodes(K, Q); self.N = len(self.nodes)
        self.idx = {t: i for i, t in enumerate(self.nodes)}
        self.t = np.array([float(x) for x in self.nodes]); self.q = np.array([x.denominator for x in self.nodes], float)
        E = []
        for t in self.nodes:
            for par in parents(t, None): E.append((self.idx[par], self.idx[t]))
        for n in range(K):  # integer rails
            E.append((self.idx[Fr(-n-1)], self.idx[Fr(-n)]))
        self.E = np.array(E)
        self.ints = np.array([self.idx[Fr(-n)] for n in range(K+1)])
        self.i0 = self.idx[Fr(0)]
        self.unit = [i for i, x in enumerate(self.nodes) if -K <= x <= -K+1]
        self.unit2 = [i for i, x in enumerate(self.nodes) if -K+1 <= x <= -K+2]
    def unpack(self, z):
        S = z[:2*self.N].reshape(self.N, 2).copy(); lam = z[-1]
        S[self.i0, 0] = 0.5
        return S, lam
    def integrals(self, S, lam):
        t = self.t; dt = np.diff(t)
        f = 0.5*(S[1:] + S[:-1])*dt[:, None]
        g = 0.5*(S[1:, 0]*S[1:, 1] + S[:-1, 0]*S[:-1, 1])*dt
        u = self.unit
        I1 = f[u[0]:u[-1]].sum(0); I2 = g[u[0]:u[-1]].sum()
        tailS = lam/(1-lam)*I1; tailR = lam**2/(1-lam**2)*I2
        cumS = np.vstack([np.zeros(2), np.cumsum(f, 0)]) + tailS
        cumR = np.concatenate([[0], np.cumsum(g)]) + tailR
        w = -cumS[:, ::-1]; rho = cumR
        return w, rho, I1
    def pieces(self, S, w, rho, side):
        N = self.N; t = self.t; q = self.q
        A = np.zeros((N, 2, 2)); A[:, 0, 0] = 1; A[:, 1, 1] = 1; A[:, 0, 1] = A[:, 1, 0] = t
        g = w.copy(); r = rho.copy(); k = 0 if side == "P" else 1
        A[:, k, k] += 1/q**2; g[:, k] -= S[:, k]/q**2; r += 0.5*S[:, k]**2/q**2
        return A, g, r
    def resid(self, z, weights=None):
        S, lam = self.unpack(z); w, rho, I1 = self.integrals(S, lam)
        out = []
        for side in ("P", "Y"):
            A, g, r = self.pieces(S, w, rho, side)
            a, b = self.E[:, 0], self.E[:, 1]
            dA = A[a]-A[b]; dg = g[a]-g[b]; dr = r[a]-r[b]
            x = np.linalg.solve(dA, -dg[..., None])[..., 0]
            out.append(dr + 0.5*np.einsum("ij,ij->i", dg, x))
            I = self.ints; k = 1 if side == "P" else 0
            out.append(r[I] - 0.5*g[I, k]**2/A[I, k, k])
        res = np.concatenate(out)
        if weights is not None: res = res*weights
        # center symmetry w_xi(0) = -1/2 ; self-similar tail: integral over last unit vs previous unit
        u2 = self.unit2; t = self.t; dt = np.diff(t)
        f2 = (0.5*(S[1:] + S[:-1])*dt[:, None])[u2[0]:u2[-1]].sum(0)
        extra = [10*(w[self.i0, 0] + 0.5), 10*(I1[0] - lam*f2[0]), 10*(I1[1] - lam*f2[1])]
        return np.concatenate([res, extra])
    def scale_weights(self, S):
        a, b = self.E[:, 0], self.E[:, 1]
        sw = 1/(np.sum(S[a]**2, 1) + np.sum(S[b]**2, 1))
        sI = 1/np.sum(S[self.ints]**2, 1)
        return np.concatenate([sw, sI, sw, sI])

def guess_from_data(sysm, lam=0.519):
    F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0])
    c = np.array([f[0] for f in F]); S = np.array([f[1] for f in F])
    def S_at(x):
        k = 0
        while x < -2: x += 1; k += 1
        return lam**k*np.array([np.interp(x, c, S[:, 0]), np.interp(x, c, S[:, 1])])
    return np.array([S_at(x) for x in sysm.t])

if __name__ == "__main__":
    K, Q = int(sys.argv[1]), int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else "data"
    m = System(K, Q)
    if mode == "data": S0 = guess_from_data(m)
    else:
        S0 = np.stack([0.5*np.exp(0.65*m.t), 0.25*np.exp(0.65*m.t)], 1)
    z0 = np.concatenate([S0.ravel(), [0.5]])
    W = m.scale_weights(S0)
    t0 = time.time()
    r0 = m.resid(z0, W)
    sol = least_squares(m.resid, z0, args=(W,), method="trf", x_scale="jac", xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=200)
    S, lam = m.unpack(sol.x); w, rho, _ = m.integrals(S, lam)
    print(f"K={K} Q={Q} mode={mode} nodes={m.N} edges={len(m.E)}  start rms {np.sqrt(np.mean(r0**2)):.2e} -> final rms {np.sqrt(np.mean(sol.fun**2)):.2e}  ({time.time()-t0:.0f}s, nfev {sol.nfev})")
    print(f"  beta = S_eta(0) = {S[m.i0,1]:.5f}   lambda = {lam:.4f}   h = -w_eta(0) = {-w[m.i0,1]:.5f}  sqrt(1/2-beta^2) = {np.sqrt(0.5-S[m.i0,1]**2):.5f}  ratio = {2*np.sqrt(0.5-S[m.i0,1]**2):.5f}")
    np.save(f"big/seamsol_K{K}_Q{Q}_{mode}.npy", np.column_stack([m.t, S]))
    F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0])
    for c, Sd, v, u in F:
        i = int(np.argmin(abs(m.t - c)))
        if abs(m.t[i]-c) < 1e-9: print(f"  c={c:+.3f}  solved {S[i].round(4)}  measured {np.round(Sd,4)}")
