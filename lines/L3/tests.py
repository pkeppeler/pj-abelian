"""Known-answer tests for the L3 solver.
T1: synthetic tree built top-down by an independent code path (brentq on t_R for chosen t_L, off-tau);
    the bottom-up Subtree solver, given only its leaves and the root aspect ratio, must recover every node.
T2: build the actual seam function from the constant-tau split rule (closed-form sigma) on [-1, 0] to depth 20,
    integrate it numerically, and check that the exact Farey laws (P and Y side) hold for many Farey pairs,
    and that the interval means equal t/(t+r), 1/(1+rt).
T3: the whole pipeline with leaves = tau reproduces legacy shoot.py (beta 0.1889392312).
"""
import numpy as np, warnings; warnings.filterwarnings("ignore")
from fractions import Fraction as Fr
from scipy.optimize import brentq
from seam_solver import Subtree, node_F, sigma, TAU, solve

def T1(depth=5, seed=1):
    rng = np.random.default_rng(seed)
    t_root = TAU*(1+3e-4); rho_root = 0.77
    T = [np.array([t_root])]; R = [np.array([1.0])]; RHO = [np.array([rho_root])]
    for d in range(depth):
        tn, rn, rhon = [], [], []
        for j in range(len(T[d])):
            r, rho, t = R[d][j], RHO[d][j], T[d][j]
            for attempt in range(200):
                tL = TAU*np.exp(np.log(t/TAU)/0.1838817 + rng.normal(0, 0.004*(1+attempt)))
                g = lambda x: node_F(r, rho, t, tL, x)[0]
                grid = np.exp(np.linspace(np.log(0.05), np.log(50), 2000)); f = g(grid)
                idx = np.nonzero(np.sign(f[:-1]) != np.sign(f[1:]))[0]
                sols = [brentq(g, grid[i], grid[i+1], xtol=1e-15) for i in idx]
                sols = [s for s in sols if 0 < sigma(r, t, tL, s, 1) < 1 and 0 < sigma(r, t, tL, s, -1) < 1]
                if sols: tR = min(sols, key=lambda s: abs(np.log(s/t))); break
            else: raise RuntimeError("no admissible synthetic split")
            sx, sy = sigma(r, t, tL, tR, 1), sigma(r, t, tL, tR, -1)
            tn += [tL, tR]; rn += [1+r, r/(1+r)]; rhon += [rho*sy/sx, rho*(1-sy)/(1-sx)]
        T.append(np.array(tn)); R.append(np.array(rn)); RHO.append(np.array(rhon))
    st = Subtree(depth, T[depth])
    for d in range(depth): st.t[d][:] = TAU          # start far from the answer
    st.solve(rho_root)
    err = max(np.max(np.abs(np.log(st.t[d]/T[d]))) for d in range(depth))
    erho = max(np.max(np.abs(st.rho[d]/RHO[d]-1)) for d in range(depth+1))
    spread = max(np.max(np.abs(np.log(T[d]/TAU))) for d in range(depth+1))
    print(f"T1 synthetic tree depth {depth}: max |log t/tau| in tree {spread:.2f}; recovered all t to {err:.1e} (log), rho to {erho:.1e}")
    return err

def T2(depth=20):
    # values at Stern-Brocot points of [-1, 0] by the closed-form split rule; X(-1)=0, X(0)=1 (normalised), same for Y
    sx = lambda r: TAU**2*(r+TAU+1)/((r+TAU)*(TAU**2+TAU+1)); sy = lambda r: (r*TAU+TAU+1)/((r*TAU+1)*(TAU**2+TAU+1))
    pts = {Fr(-1): (0.0, 0.0), Fr(0): (1.0, 1.0)}
    level = [(Fr(-1), Fr(0))]
    for d in range(depth):
        nxt = []
        for a, b in level:
            m = Fr(a.numerator+b.numerator, a.denominator+b.denominator); r = b.denominator/a.denominator
            (xa, ya), (xb, yb) = pts[a], pts[b]
            pts[m] = (xa + sx(r)*(xb-xa), ya + sy(r)*(yb-ya)); nxt += [(a, m), (m, b)]
        level = nxt
    cs = np.array(sorted(pts)); c = cs.astype(float); XY = np.array([pts[k] for k in cs])
    # piecewise-linear integration (leaf intervals are tiny), X and Y normalised independently
    def mean_on(a, b):
        i, j = np.searchsorted(c, float(a)), np.searchsorted(c, float(b))
        cc, vv = c[i:j+1], XY[i:j+1]; w = np.diff(cc)
        mid = 0.5*(vv[1:]+vv[:-1]); L = cc[-1]-cc[0]
        m = (w[:, None]*mid).sum(0)/L
        # second moments of X and Y on the linear pieces (exact for linear interpolation)
        q = (w[:, None]*(vv[1:]**2 + vv[1:]*vv[:-1] + vv[:-1]**2)/3).sum(0)/L
        return m, q - m**2
    worst_t, worst_law = 0, 0
    # Farey pairs in the tree to moderate depth
    pairs = [(Fr(-1), Fr(0))]; allp = []
    for d in range(8):
        nxt = []
        for a, b in pairs:
            allp.append((a, b)); m = Fr(a.numerator+b.numerator, a.denominator+b.denominator); nxt += [(a, m), (m, b)]
        pairs = nxt
    for a, b in allp:
        ka, kb = a.denominator, b.denominator; r = kb/ka
        (xa, ya), (xb, yb) = pts[a], pts[b]; mvec, var = mean_on(a, b)
        thX = (mvec[0]-xa)/(xb-xa); thY = (mvec[1]-ya)/(yb-ya)
        tX = r*thX/(1-thX); tY = (1-thY)/(r*thY)
        worst_t = max(worst_t, abs(tX/TAU-1), abs(tY/TAU-1))
        # separated laws (which imply the exact ones) in normalised form
        lawX = r*thX**2 - (1-thX)**2/r - 2*var[0]/(xb-xa)**2
        lawY = r*thY**2 - (1-thY)**2/r + 2*var[1]/(yb-ya)**2
        worst_law = max(worst_law, abs(lawX), abs(lawY))
    print(f"T2 constructed constant-tau function (depth {depth}): {len(allp)} Farey pairs, max |t/tau - 1| = {worst_t:.1e}, "
          f"max law residual = {worst_law:.1e}")
    return worst_t, worst_law

def T3():
    r = solve(N=40, depth=4, leaf=TAU)
    print(f"T3 pipeline with tau leaves: beta {r['beta']:.10f} (legacy 0.1889392312), ratio {r['ratio']:.10f} (legacy 1.3627941399), "
          f"h^2+beta^2-1/2 = {r['wall_chk']:.1e}")
    return r["beta"]

if __name__ == "__main__":
    T1(4, 1); T1(4, 2); T1(3, 3); T2(20); T3()
