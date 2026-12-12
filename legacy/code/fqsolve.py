import sys, json, time, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import least_squares
sys.path.insert(0, "/home/claude")
import sbsolve
from sbsolve import SB, guess

def fq_tree(K, Q):
    nodes = set()
    for q in range(1, Q+1):
        for p in range(-K*q, 1):
            f = Fr(p, q)
            if f.denominator == q: nodes.add(f)
    nodes = sorted(nodes); edges = set()
    for n in range(K): edges.add((Fr(-n-1), Fr(-n)))
    # Farey parents of p/q: neighbours of p/q in F_q
    for q in range(2, Q+1):
        Fq = sorted(x for x in nodes if x.denominator <= q)
        pos = {x: i for i, x in enumerate(Fq)}
        for x in Fq:
            if x.denominator == q:
                i = pos[x]; edges.add((Fq[i-1], x)); edges.add((x, Fq[i+1]))
    return nodes, sorted(edges)

def run(K, Q, z_prev=None, m_prev=None, nfev=400):
    sbsolve.sb_tree = lambda K_, Q_: fq_tree(K_, Q_)
    m = SB(K, Q)
    if z_prev is None: z0 = guess(m)
    else:
        S, I, R, lam = m_prev.unpack(z_prev)
        Sn = np.stack([np.interp(m.t, m_prev.t, S[:, j]) for j in range(2)], 1)
        In = np.stack([np.interp(m.t, m_prev.t, I[:, j]) for j in range(2)], 1)
        z0 = m.pack(Sn, In, np.interp(m.t, m_prev.t, R), lam)
    m.set_weights(z0); t0 = time.time()
    sol = least_squares(m.resid, z0, jac_sparsity=m.sparsity(), method="trf", tr_solver="lsmr", x_scale="jac",
                        xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=nfev)
    S, I, rho, lam = m.unpack(sol.x); r = m.raw(sol.x); beta = S[m.i0, 1]
    F = sorted(json.load(open("big/ford_seam.json")), key=lambda t: t[0]); errs = []
    for c, Sd, v, u in F:
        i = int(np.argmin(abs(m.t - c)))
        if abs(m.t[i]-c) < 1e-9: errs.append(np.abs(S[i]-np.array(Sd)).max())
    print(f"K={K} Q={Q:3d} nodes={m.N:5d} rms {np.sqrt(np.mean(sol.fun**2)):.2e} nfev {sol.nfev:3d} {time.time()-t0:4.0f}s | beta {beta:.5f} h {I[m.i0,0]:.5f} h2+b2 {I[m.i0,0]**2+beta**2:.5f} lam {lam:.4f} ratio {2*np.sqrt(0.5-beta**2):.5f} | max|S-meas| {max(errs):.4f}", flush=True)
    np.save(f"big/fqsol_K{K}_Q{Q}.npy", np.column_stack([m.t, S, I, rho]))
    return sol.x, m

if __name__ == "__main__":
    K = int(sys.argv[1]); Qs = [int(x) for x in sys.argv[2].split(",")]
    z = mm = None
    for Q in Qs: z, mm = run(K, Q, z, mm)
