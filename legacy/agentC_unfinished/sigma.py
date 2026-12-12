import numpy as np, sys, time
from scipy.optimize import least_squares
U, N = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0, int(sys.argv[2]) if len(sys.argv) > 2 else 201
u = np.linspace(-U, U, N); r = np.exp(u)
ul = np.log1p(r); ur = u - np.log1p(r)            # children: 1+r and r/(1+r)
w1, w2 = r/(1+r), 1/(1+r)
def interp(A, x): return np.interp(x, u, A)        # clamps at the ends
def unpack(z): return z[:N], z[N:2*N], z[2*N:]
def resid(z):
    sg, A1, A2 = unpack(z)
    a1l, a1r, a2l, a2r = interp(A1, ul), interp(A1, ur), interp(A2, ul), interp(A2, ur)
    E1 = A1 - (w1*sg*a1l + w2*(sg + (1-sg)*a1r))
    E2 = A2 - (w1*sg**2*a2l + w2*(sg**2 + 2*sg*(1-sg)*a1r + (1-sg)**2*a2r))
    L = r*A1**2 - (1-A1)**2/r; V2 = 2*(A2 - A1**2)
    E3 = (L - V2)/(abs(r*A1**2) + (1-A1)**2/r + abs(V2) + 1e-30)
    return np.concatenate([E1, E2, E3])
def moments_given_sigma(sg, iters=20000):
    A1 = np.full(N, 0.5); A2 = np.full(N, 1/3)
    for _ in range(iters):
        a1l, a1r, a2l, a2r = interp(A1, ul), interp(A1, ur), interp(A2, ul), interp(A2, ur)
        n1 = w1*sg*a1l + w2*(sg + (1-sg)*a1r); n2 = w1*sg**2*a2l + w2*(sg**2 + 2*sg*(1-sg)*a1r + (1-sg)**2*a2r)
        if max(abs(n1-A1).max(), abs(n2-A2).max()) < 1e-15: return n1, n2
        A1, A2 = n1, n2
    return A1, A2
def solve(sg0):
    A1, A2 = moments_given_sigma(sg0); z0 = np.concatenate([sg0, A1, A2])
    lb = np.concatenate([np.zeros(N), np.zeros(N), np.zeros(N)]); ub = np.ones(3*N)
    sol = least_squares(resid, np.clip(z0, 1e-9, 1-1e-9), bounds=(lb, ub), method="trf", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=500)
    return sol
if __name__ == "__main__":
    i1 = np.argmin(abs(u))
    # Minkowski check: law residual with sigma = 1/2
    A1, A2 = moments_given_sigma(np.full(N, 0.5))
    print(f"Minkowski sigma=1/2 at r=1: A1={A1[i1]:.4f} 2Var={2*(A2[i1]-A1[i1]**2):.4f} law LHS={A1[i1]**2-(1-A1[i1])**2:.4f}")
    for name, sg0 in (("sigma0=1/2", np.full(N, 0.5)), ("sigma0=r/(1+r)", r/(1+r)), ("sigma0=1/(1+r)", 1/(1+r)), ("sigma0=0.7", np.full(N, 0.7))):
        t0 = time.time(); sol = solve(sg0); sg, A1, A2 = unpack(sol.x); E = resid(sol.x)
        print(f"{name:16s} cost {sol.cost:.2e} max|E1,E2| {np.abs(E[:2*N]).max():.1e} max|law| {np.abs(E[2*N:]).max():.1e}  sigma(r=1/4,1/2,1,2,4) = "
              f"{[round(float(np.interp(np.log(x), u, sg)),4) for x in (0.25,0.5,1,2,4)]}  A1(1)={A1[i1]:.5f} A2(1)={A2[i1]:.5f}  {time.time()-t0:.0f}s", flush=True)
        np.save(f"sol_{name.replace('/','_')}.npy", sol.x)
