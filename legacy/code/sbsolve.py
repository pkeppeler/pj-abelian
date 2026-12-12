import sys, json, time, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix

def sb_tree(K, D):
    """Stern-Brocot nodes in [-K,0] to depth D inside each unit; returns sorted nodes and parent edges"""
    nodes = set(Fr(-n) for n in range(K+1)); edges = set((Fr(-n-1), Fr(-n)) for n in range(K))
    def rec(a, b, d):
        if d == 0: return
        mu = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
        nodes.add(mu); edges.add((a, mu)); edges.add((mu, b))
        rec(a, mu, d-1); rec(mu, b, d-1)
    for n in range(K):
        a, b = Fr(-n-1), Fr(-n)
        # mediant of -n-1 and -n as written: (-n-1)/1 and (-n)/1 -> (-2n-1)/2
        rec(a, b, D)
    return sorted(nodes), sorted(edges)

class SB:
    def __init__(self, K, D):
        self.K, self.D = K, D
        self.nodes, edges = sb_tree(K, D); self.N = len(self.nodes)
        self.idx = {t: i for i, t in enumerate(self.nodes)}
        self.t = np.array([float(x) for x in self.nodes]); self.k = np.array([x.denominator for x in self.nodes], float)
        self.E = np.array([(self.idx[a], self.idx[b]) for a, b in edges])
        self.Delta = self.t[self.E[:, 1]] - self.t[self.E[:, 0]]
        self.ints = np.array([self.idx[Fr(-n)] for n in range(K+1)]); self.i0 = self.idx[Fr(0)]
        self.iK, self.iK1 = self.idx[Fr(-K)], self.idx[Fr(-K+1)]
        self.nv = 5*self.N + 1
    def unpack(self, z):
        N = self.N
        S = z[:2*N].reshape(N, 2).copy(); I = z[2*N:4*N].reshape(N, 2); rho = z[4*N:5*N]; lam = z[-1]
        S[self.i0, 0] = 0.5
        return S, I, rho, lam
    def pack(self, S, I, rho, lam): return np.concatenate([S.ravel(), I.ravel(), rho, [lam]])
    def raw(self, z):
        S, I, rho, lam = self.unpack(z); a, b = self.E[:, 0], self.E[:, 1]; D = self.Delta
        dI = I[b] - I[a]; dR = rho[b] - rho[a]; m = dI/D[:, None]
        lhs = dR - dI[:, 0]*dI[:, 1]/D
        ka, kb = self.k[a], self.k[b]
        lawP = lhs - 0.5*((m[:, 0]-S[a, 0])**2/ka**2 - (m[:, 0]-S[b, 0])**2/kb**2)
        lawY = lhs - 0.5*((m[:, 1]-S[a, 1])**2/ka**2 - (m[:, 1]-S[b, 1])**2/kb**2)
        J = self.ints
        wallP = rho[J] - 0.5*(I[J, 0]**2 - S[J, 0]**2)
        wallY = rho[J] - 0.5*(I[J, 1]**2 - S[J, 1]**2)
        # closure on consecutive nodes (leaf intervals)
        dt = np.diff(self.t)
        cI = (I[1:] - I[:-1]) - 0.5*(S[1:] + S[:-1])*dt[:, None]
        cR = (rho[1:] - rho[:-1]) - 0.5*(S[1:, 0]*S[1:, 1] + S[:-1, 0]*S[:-1, 1])*dt
        # tail: integrals from corner to -K follow the self-similar series
        iK, iK1 = self.iK, self.iK1
        tI = I[iK] - lam/(1-lam)*(I[iK1] - I[iK])
        tR = rho[iK] - lam**2/(1-lam**2)*(rho[iK1] - rho[iK])
        tS = S[iK] - lam*S[iK1]
        cen = np.array([I[self.i0, 1] - 0.5])
        return dict(lawP=lawP, lawY=lawY, wallP=wallP, wallY=wallY, cI=cI.ravel(), cR=cR, tI=tI, tR=np.array([tR]), tS=tS, cen=cen)
    def set_weights(self, z):
        S, I, rho, lam = self.unpack(z); a, b = self.E[:, 0], self.E[:, 1]
        sc = self.Delta*(np.sum((S[b]-S[a])**2, 1) + 1e-4*np.sum(S[a]**2, 1))
        dt = np.diff(self.t); sS = np.sqrt(np.sum(S[1:]**2, 1)) + 1e-12
        self.W = dict(lawP=1/sc, lawY=1/sc, wallP=1/np.sum(S[self.ints]**2, 1), wallY=1/np.sum(S[self.ints]**2, 1),
                      cI=np.repeat(1/(dt*sS), 2), cR=1/(dt*sS**2), tI=np.ones(2)/np.linalg.norm(S[self.iK]), tR=np.ones(1)/np.linalg.norm(S[self.iK])**2,
                      tS=np.ones(2)/np.linalg.norm(S[self.iK]), cen=np.ones(1)*10)
    def resid(self, z):
        r = self.raw(z); return np.concatenate([r[k]*self.W[k] for k in self.W])
    def sparsity(self):
        N = self.N; rows = []
        def cols_node(i, S=True, I=True, R=True):
            c = []
            if S: c += [2*i, 2*i+1]
            if I: c += [2*N+2*i, 2*N+2*i+1]
            if R: c += [4*N+i]
            return c
        for e in self.E: rows.append(cols_node(e[0]) + cols_node(e[1]))
        L = len(self.E); P = rows[:L]; Y = rows[:L]
        wP = [cols_node(i) for i in self.ints]; wY = wP
        cI = []
        for i in range(N-1):
            c = cols_node(i, R=False) + cols_node(i+1, R=False); cI += [c, c]
        cR = [cols_node(i, I=False) + cols_node(i+1, I=False) for i in range(N-1)]
        tI = [cols_node(self.iK, R=False) + cols_node(self.iK1, R=False) + [self.nv-1]]*2
        tR = [cols_node(self.iK, I=False) + cols_node(self.iK1, I=False) + [self.nv-1]]
        tS = [cols_node(self.iK, I=False, R=False) + cols_node(self.iK1, I=False, R=False) + [self.nv-1]]*2
        cen = [cols_node(self.i0)]
        allr = P + Y + wP + wY + cI + cR + tI + tR + tS + cen
        M = lil_matrix((len(allr), self.nv), dtype=int)
        for r, cs in enumerate(allr):
            for c in cs: M[r, c] = 1
        return M.tocsr()

def guess(m, lam=0.519, src="data"):
    if src == "data":
        F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0])
        c = np.array([f[0] for f in F]); Sd = np.array([f[1] for f in F])
        def S_at(x):
            k = 0
            while x < -2: x += 1; k += 1
            return lam**k*np.array([np.interp(x, c, Sd[:, 0]), np.interp(x, c, Sd[:, 1])])
        S = np.array([S_at(x) for x in m.t])
    else:
        S = np.stack([0.5*np.exp(0.7*m.t), 0.3*np.exp(0.6*m.t)*(1+0.0*m.t)], 1)
    dt = np.diff(m.t)
    tail = lam/(1-lam)*np.sum(0.5*(S[1:]+S[:-1])*dt[:, None]*((m.t[1:] <= -m.K+1+1e-12)[:, None]), 0)
    tailR = lam**2/(1-lam**2)*np.sum(0.5*(S[1:,0]*S[1:,1]+S[:-1,0]*S[:-1,1])*dt*(m.t[1:] <= -m.K+1+1e-12))
    I = np.vstack([np.zeros(2), np.cumsum(0.5*(S[1:]+S[:-1])*dt[:, None], 0)]) + tail
    R = np.concatenate([[0], np.cumsum(0.5*(S[1:,0]*S[1:,1]+S[:-1,0]*S[:-1,1])*dt)]) + tailR
    return m.pack(S, I, R, lam)

if __name__ == "__main__":
    K, D, src = int(sys.argv[1]), int(sys.argv[2]), (sys.argv[3] if len(sys.argv) > 3 else "data")
    m = SB(K, D); z0 = guess(m, src=src); m.set_weights(z0)
    t0 = time.time()
    sol = least_squares(m.resid, z0, jac_sparsity=m.sparsity(), method="trf", tr_solver="lsmr", x_scale="jac",
                        xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=300)
    S, I, rho, lam = m.unpack(sol.x); r = m.raw(sol.x)
    beta = S[m.i0, 1]
    print(f"K={K} D={D} src={src} nodes={m.N}  rms {np.sqrt(np.mean(sol.fun**2)):.2e}  nfev {sol.nfev}  {time.time()-t0:.0f}s")
    print(f"   beta {beta:.5f}  h {I[m.i0,0]:.5f}  h^2+beta^2 {I[m.i0,0]**2+beta**2:.5f}  lambda {lam:.4f}  ratio 2sqrt(1/2-b^2) {2*np.sqrt(0.5-beta**2):.5f}")
    print("   max |weighted resid| by group:", {k: f"{np.max(np.abs(r[k]*m.W[k])):.1e}" for k in r})
    np.save(f"big/sbsol_K{K}_D{D}_{src}.npy", sol.x)
    F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0])
    errs = []
    for c, Sd, v, u in F:
        i = int(np.argmin(abs(m.t - c)))
        if abs(m.t[i]-c) < 1e-9: errs.append(np.abs(S[i]-np.array(Sd)).max())
    print(f"   max |S - measured| over the {len(errs)} measured seam points: {max(errs):.4f}")
