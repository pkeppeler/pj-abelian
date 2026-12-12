"""L3 self-consistent seam solver for the exact Farey seam system (no constant-t ansatz).

Unknowns
  * integer seam values X_n = X(-n), Y_n = Y(-n) (X = xi + eta, Y = xi - eta), n = 0..N, plus the corner tail;
  * a shape parameter t on every node of a full Farey (Stern-Brocot) subtree of depth `depth` under each unit
    interval [-(n+1), -n].  t encodes the interval mean through the exact cross law:
        theta_X = t/(t+r),  theta_Y = 1/(1+rt)        (r = k_b/k_a),
    and the exact sum law fixes Var X - Var Y = r(t^2-1)/2 [dX^2/(t+r)^2 - dY^2/(1+rt)^2].
Equations
  * per node: additivity of mean X, mean Y, E[X^2 - Y^2] (3 equations; the 4 unknowns sigma_X, sigma_Y, t_L, t_R
    leave one free parameter per split which is closed only at the leaves -> leaf closure is arbitrary input);
  * walls at each integer (2 equations), centre S_xi(0) = 1/2 and int S_eta = 1/2, corner tail = linear corner modes.
Algorithm
  bottom-up: parent t from children t's and the node's aspect ratio rho = dY/dX (contracting direction);
  top-down: sigma from the mean equations, children rho; outer loop: walls/centre shooting given unit-interval t's.
Leaf closure (t at the deepest nodes) is a free input; the claim to test is that the result does not depend on it.
"""
import numpy as np
from scipy.optimize import brentq

TAU = float(np.real([z for z in np.roots([2, -1, -3, -2]) if abs(z.imag) < 1e-12][0]))

# ---------------------------------------------------------------- node algebra (vectorised)
def theta(r, t, s):
    return t/(t+r) if s > 0 else 1/(1+r*t)

def vnorm(r, t, s):
    return r*(t*t-1)/(2*(t+r)**2) if s > 0 else r*(t*t-1)/(2*(1+r*t)**2)

def sigma(r, t, tL, tR, s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, TL, TR = theta(r, t, s), theta(rL, tL, s), theta(rR, tR, s)
    return (T - wR*TR)/(wL*TL + wR*(1-TR))

def e2(r, t, tL, tR, s, sg):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, TL, TR = theta(r, t, s), theta(rL, tL, s), theta(rR, tR, s)
    Q, QL, QR = vnorm(r, t, s)+T**2, vnorm(rL, tL, s)+TL**2, vnorm(rR, tR, s)+TR**2
    return wL*sg**2*QL + wR*(sg**2 + 2*sg*(1-sg)*TR + (1-sg)**2*QR) - Q

def node_F(r, rho, t, tL, tR):
    sx = sigma(r, t, tL, tR, 1); sy = sigma(r, t, tL, tR, -1)
    return e2(r, t, tL, tR, 1, sx) - rho**2*e2(r, t, tL, tR, -1, sy), sx, sy

def solve_parent(r, rho, tL, tR, t0, iters=60):
    """Newton in log t, vectorised; falls back to a bracket scan for non-converged entries.
    Returns t and a boolean 'ok' (converged with sigma in (0,1))."""
    lt = np.log(t0).copy(); h = 1e-7
    for _ in range(iters):
        f = node_F(r, rho, np.exp(lt), tL, tR)[0]
        d = (node_F(r, rho, np.exp(lt+h), tL, tR)[0] - node_F(r, rho, np.exp(lt-h), tL, tR)[0])/(2*h)
        step = np.where(np.abs(d) > 1e-300, f/d, 0.0)
        step = np.clip(step, -0.5, 0.5); lt = lt - step
        if np.max(np.abs(step)) < 1e-15: break
    t = np.exp(lt); f, sx, sy = node_F(r, rho, t, tL, tR)
    scale = np.abs(node_F(r, rho, t*1.01, tL, tR)[0] - f) + 1e-300
    ok = (np.abs(f) < 1e-11*np.maximum(1, scale*100)) & (sx > 0) & (sx < 1) & (sy > 0) & (sy < 1) & np.isfinite(t)
    bad = np.nonzero(~ok)[0]
    if len(bad):
        grid = np.exp(np.linspace(np.log(1e-3), np.log(1e3), 3001))
        for i in bad:
            ri, pi, a_, b_ = (np.atleast_1d(x)[i] if np.ndim(x) else x for x in (r, rho, tL, tR))
            ff, sxx, syy = node_F(ri, pi, grid, a_, b_)
            adm = (sxx > 0) & (sxx < 1) & (syy > 0) & (syy < 1)
            idx = np.nonzero((np.sign(ff[:-1]) != np.sign(ff[1:])) & adm[:-1] & adm[1:])[0]
            if len(idx) == 0: continue
            cands = []
            for j in idx:
                g = lambda x: node_F(ri, pi, x, a_, b_)[0]
                cands.append(brentq(g, grid[j], grid[j+1], xtol=1e-15))
            cands = np.array(cands); k = np.argmin(np.abs(np.log(cands/t0[i])))
            t[i] = cands[k]; ok[i] = True
    return t, ok

# ---------------------------------------------------------------- one unit-interval Farey subtree
class Subtree:
    """Full Stern-Brocot subtree of depth D under [a, b] with k_a = k_b = 1 (r = 1 at the root).
    level d has 2^d nodes, node j has children 2j (left) and 2j+1 (right)."""
    def __init__(self, depth, leaf_t):
        self.D = depth
        self.r = [np.ones(1)]
        for d in range(depth):
            rp = self.r[-1]; rc = np.empty(2*len(rp)); rc[0::2] = 1+rp; rc[1::2] = rp/(1+rp); self.r.append(rc)
        self.t = [np.full(2**d, TAU) for d in range(depth+1)]
        self.t[depth] = np.broadcast_to(np.asarray(leaf_t, float), (2**depth,)).copy()
        self.rho = [np.ones(2**d) for d in range(depth+1)]

    def solve(self, rho_root, t_init=None, tol=1e-14, maxit=200):
        if t_init is not None:
            for d in range(self.D): self.t[d][:] = t_init
        self.rho[0][:] = rho_root
        for it in range(maxit):
            # top-down: sigma and children aspect ratios
            for d in range(self.D):
                r, t = self.r[d], self.t[d]; tL, tR = self.t[d+1][0::2], self.t[d+1][1::2]
                sx = sigma(r, t, tL, tR, 1); sy = sigma(r, t, tL, tR, -1)
                rc = np.empty(2*len(r)); rp = self.rho[d]
                rc[0::2] = rp*sy/sx; rc[1::2] = rp*(1-sy)/(1-sx); self.rho[d+1] = rc
            # bottom-up: parent t
            change = 0.0; okall = True
            for d in range(self.D-1, -1, -1):
                tL, tR = self.t[d+1][0::2], self.t[d+1][1::2]
                tn, ok = solve_parent(self.r[d], self.rho[d], tL, tR, self.t[d].copy())
                okall &= bool(ok.all())
                change = max(change, np.max(np.abs(np.log(tn/self.t[d]))))
                self.t[d] = tn
            if change < tol: break
        return self.t[0][0], it, okall

# ---------------------------------------------------------------- walls, centre, corner tail
def unit_moments(t, xa, xb, ya, yb):
    """int X, int Y, int (X^2 - Y^2) over a unit interval (r = 1) with shape t; values xa,ya at the deeper end."""
    dX, dY = xb - xa, yb - ya
    thX, thY = t/(t+1), 1/(1+t); v = (t*t-1)/(2*(t+1)**2)
    mX, mY = xa + thX*dX, ya + thY*dY
    D = v*dX*dX - v*dY*dY          # Var X - Var Y from the exact sum law at r = 1
    return mX, mY, D + mX*mX - mY*mY

def corner_modes(t):
    thX, thY = t/(t+1), 1/(1+t); v = (t*t-1)/(2*(t+1)**2); qX = v + thX**2
    a1 = lambda l: l + thX*(1-l); a2 = lambda l: l*l + 2*l*thX*(1-l) + qX*(1-l)**2
    lam = brentq(lambda l: a2(l)/(1-l*l) - 0.5*(a1(l)**2/(1-l)**2 - 1), 0.2, 0.9, xtol=1e-15)
    mu = brentq(lambda m: (m + thY*(1-m)) - (1-lam)*(1-m)/a1(lam), 1e-9, 0.999, xtol=1e-15)
    return lam, mu

def climb(eps, tn, t_corner, N):
    """tn[n] = shape of unit interval [-(n+1), -n], n = 0..N-1; corner tail below -N uses t_corner modes.
    Returns X, Y at integers 0..N (index n <-> c = -n) and cumulative integrals at 0."""
    lam, mu = corner_modes(t_corner)
    thX, thY = t_corner/(t_corner+1), 1/(1+t_corner); v = (t_corner**2-1)/(2*(t_corner+1)**2); qX = v + thX**2; qY = v + thY**2
    X, Y = lam**N, eps*mu**N
    a1 = lam + thX*(1-lam); b1 = mu + thY*(1-mu)
    a2 = lam*lam + 2*lam*thX*(1-lam) + qX*(1-lam)**2; b2 = mu*mu + 2*mu*thY*(1-mu) + qY*(1-mu)**2
    IX = X*a1/(1-lam); IY = Y*b1/(1-mu); I2 = X*X*a2/(1-lam*lam) - Y*Y*b2/(1-mu*mu)
    xs, ys = [X], [Y]
    from scipy.optimize import fsolve
    for n in range(N-1, -1, -1):
        t = tn[n]
        def walls(z):
            x, y = z; mX, mY, m2 = unit_moments(t, X, x, Y, y)
            ix, iy, i2 = IX + mX, IY + mY, I2 + m2
            R = 0.25*i2; Ixi, Sxi = (ix + iy)/2, (x + y)/2
            return [(ix*iy - x*y)/X**2, (R - 0.5*(Ixi**2 - Sxi**2))/X**2]
        x, y = fsolve(walls, [X/lam, Y/mu if Y != 0 else 0.0], xtol=1e-15)
        mX, mY, m2 = unit_moments(t, X, x, Y, y); IX += mX; IY += mY; I2 += m2; X, Y = x, y
        xs.append(X); ys.append(Y)
    return np.array(xs[::-1]), np.array(ys[::-1]), IX, IY, I2

def shoot(tn, t_corner, N):
    def cres(e):
        X, Y, IX, IY, _ = climb(e, tn, t_corner, N); return (IX - IY)/(X[0] + Y[0]) - 1
    lo, hi = 1e-3, 10.0
    flo, fhi = cres(lo), cres(hi)
    if np.sign(flo) == np.sign(fhi): raise RuntimeError(f"centre not bracketed: {flo}, {fhi}")
    e = brentq(cres, lo, hi, xtol=1e-15, rtol=1e-15)
    X, Y, IX, IY, I2 = climb(e, tn, t_corner, N); s = 1/(X[0]+Y[0])
    X, Y = X*s, Y*s
    beta = (X[0] - Y[0])/2; h = (IX + IY)*s/2
    return dict(eps=e, X=X, Y=Y, beta=beta, h=h, ratio=2*h, centre_res=cres(e), wall_chk=h*h + beta*beta - 0.5)

# ---------------------------------------------------------------- full solve
def solve(N=40, depth=8, leaf=TAU, t_start=TAU, maxit=50, tol=1e-13, verbose=False, rng=None):
    """leaf: number, 'random' (log-uniform in [1.2, 3]) or callable(n, nleaves) -> array."""
    trees = []
    for n in range(N):
        if callable(leaf): lt = leaf(n, 2**depth)
        elif isinstance(leaf, str) and leaf == "random":
            lt = np.exp((rng or np.random.default_rng(n)).uniform(np.log(1.2), np.log(3.0), 2**depth))
        else: lt = leaf
        trees.append(Subtree(depth, lt))
    tn = np.full(N, float(t_start)); prev = None; hist = []
    for it in range(maxit):
        res = shoot(tn, tn[-1], N)
        X, Y = res["X"], res["Y"]; oks = []
        for n in range(N):
            dX, dY = X[n] - X[n+1], Y[n] - Y[n+1]
            rho = dY/dX
            tn_new, k, ok = trees[n].solve(rho, t_init=None if it else t_start); oks.append(ok)
            tn[n] = tn_new
        hist.append((res["beta"], res["ratio"]))
        if verbose: print(f"  outer {it}: beta {res['beta']:.12f} ratio {res['ratio']:.12f} t0 {tn[0]:.10f} t1 {tn[1]:.10f} all-nodes-ok {all(oks)}", flush=True)
        if prev is not None and abs(res["beta"] - prev) < tol: break
        prev = res["beta"]
    res = shoot(tn, tn[-1], N)
    res.update(tn=tn.copy(), trees=trees, iters=it+1, nodes_ok=all(oks), hist=hist)
    return res

if __name__ == "__main__":
    r = solve(verbose=True)
    print(r["beta"], r["ratio"])
