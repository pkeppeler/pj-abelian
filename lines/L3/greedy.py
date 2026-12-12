"""Nonlinear test of whether the exact Farey system admits bounded trees with root t != tau.
At each node choose the free parameter so that the children's t are as close to tau as possible
(minimise max |log(t_child/tau)|); descend breadth-first. If deviations still grow and the node equations
lose real admissible solutions, the root value is not viable (heuristic: greedy is not exhaustive)."""
import numpy as np, sys
from upmap import F
from node_lin import TAU
LG = np.exp(np.linspace(np.log(1e-3), np.log(1e3), 1201))
def children(r, rho, t):
    best = None
    for tL in LG[::8]:
        f, sx, sy = F(r, rho, t, tL, LG)
        ok = (sx > 0) & (sx < 1) & (sy > 0) & (sy < 1)
        idx = np.nonzero((np.sign(f[:-1]) != np.sign(f[1:])) & ok[:-1] & ok[1:])[0]
        for i in idx:
            a, b = LG[i], LG[i+1]
            for _ in range(50):
                m = np.sqrt(a*b)
                if np.sign(F(r, rho, t, tL, m)[0]) == np.sign(F(r, rho, t, tL, a)[0]): a = m
                else: b = m
            tR = np.sqrt(a*b); _, sx_, sy_ = F(r, rho, t, tL, tR)
            cost = max(abs(np.log(tL/TAU)), abs(np.log(tR/TAU)))
            if best is None or cost < best[0]: best = (cost, tL, tR, sx_, sy_)
    if best is None: return None
    # refine tL locally
    c0, tL0, tR0, sx0, sy0 = best
    for tL in tL0*np.exp(np.linspace(-0.05, 0.05, 41)):
        f, sx, sy = F(r, rho, t, tL, LG); ok = (sx > 0) & (sx < 1) & (sy > 0) & (sy < 1)
        for i in np.nonzero((np.sign(f[:-1]) != np.sign(f[1:])) & ok[:-1] & ok[1:])[0]:
            a, b = LG[i], LG[i+1]
            for _ in range(50):
                m = np.sqrt(a*b)
                if np.sign(F(r, rho, t, tL, m)[0]) == np.sign(F(r, rho, t, tL, a)[0]): a = m
                else: b = m
            tR = np.sqrt(a*b); _, sx_, sy_ = F(r, rho, t, tL, tR)
            cost = max(abs(np.log(tL/TAU)), abs(np.log(tR/TAU)))
            if cost < best[0]: best = (cost, tL, tR, sx_, sy_)
    return best
def run(t0, rho0=0.7744, depth=7):
    level = [(1.0, rho0, t0)]
    print(f"root t0 = {t0:.6f}  (log dev {np.log(t0/TAU):+.2e})")
    for d in range(depth):
        nxt = []; fail = 0
        for r, rho, t in level:
            b = children(r, rho, t)
            if b is None: fail += 1; continue
            c, tL, tR, sx, sy = b
            nxt += [(1+r, rho*sy/sx, tL), (r/(1+r), rho*(1-sy)/(1-sx), tR)]
        if not nxt: print(f"  depth {d+1}: all {len(level)} nodes infeasible"); return
        devs = np.array([abs(np.log(t/TAU)) for _, _, t in nxt])
        print(f"  depth {d+1}: nodes {len(nxt)}, infeasible parents {fail}, max|log dev| {devs.max():.3e}, median {np.median(devs):.3e}", flush=True)
        level = nxt
if __name__ == "__main__":
    for t0 in [float(x) for x in sys.argv[1].split(",")]: run(t0, depth=int(sys.argv[2]) if len(sys.argv) > 2 else 6)
