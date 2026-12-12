import sys, json; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import brentq, least_squares
from recur import split_eqs
def resid(r, tau, s):
    sig = brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
    return split_eqs(r, tau, sig, tau, tau, s)[1]
tau = brentq(lambda T: resid(1.0, T, 1), 1.5, 1.72, xtol=1e-15)
thX, thY = tau/(1+tau), 1/(1+tau); v = (tau**2-1)/(2*(1+tau)**2); qX, qY = v + thX**2, v + thY**2
print(f"tau = {tau:.15f}   thetaX = {thX:.10f}  var = {v:.10f}")
# corner (diagonal) mode
a1 = lambda l: l + thX*(1-l); a2 = lambda l: l*l + 2*l*thX*(1-l) + qX*(1-l)**2
lam = brentq(lambda l: a2(l)/(1-l*l) - 0.5*(a1(l)**2/(1-l)**2 - 1), 0.2, 0.9, xtol=1e-15)
print(f"corner ratio lambda (diagonal mode) = {lam:.12f}")
N = 70
def integrals(X, Y):
    # unit intervals [-(n+1), -n] for n = 0..N-1 ; X[n] = X(-n); X[N] = 0 tail
    Xa, Xb = X[1:], X[:-1]; Ya, Yb = Y[1:], Y[:-1]          # left end a = -(n+1), right end b = -n
    dX, dY = Xb - Xa, Yb - Ya
    iX = Xa + thX*dX; iY = Ya + thY*dY
    iX2 = Xa**2 + 2*Xa*thX*dX + qX*dX**2; iY2 = Ya**2 + 2*Ya*thY*dY + qY*dY**2
    # cumulative from the corner up to -n:  sum over m >= n
    IX = np.concatenate([np.cumsum(iX[::-1])[::-1], [0]]); IY = np.concatenate([np.cumsum(iY[::-1])[::-1], [0]])
    R = 0.25*np.concatenate([np.cumsum((iX2 - iY2)[::-1])[::-1], [0]])
    return IX, IY, R
def eqs(z):
    X = np.concatenate([z[:N], [0.0]]); Y = np.concatenate([z[N:2*N], [0.0]])
    IX, IY, R = integrals(X, Y)
    Ixi, Sxi = (IX + IY)/2, (X + Y)/2
    w1 = (IX*IY - X*Y)[:N-1]
    w2 = (R - 0.5*(Ixi**2 - Sxi**2))[:N-1]
    c1 = X[0] + Y[0] - 1; c2 = (IX[0] - IY[0])/2 - 0.5
    sc = lam**np.arange(N-1)
    return np.concatenate([w1/sc**2, w2/sc**2, [c1, c2]])
F = sorted(json.load(open("/home/user/pj-abelian/legacy/data/ford_seam.json")), key=lambda t: t[0])
meas = {round(c, 6): np.array(S) for c, S, v, u in F}
starts = {"data-like": (0.69*lam**np.arange(N), 0.31*0.175**np.arange(N)),
          "flat Y":    (0.6*lam**np.arange(N), 0.4*0.5**np.arange(N)),
          "big Y":     (0.5*0.6**np.arange(N), 0.5*0.3**np.arange(N))}
for name, (X0, Y0) in starts.items():
    sol = least_squares(eqs, np.concatenate([X0, Y0]), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=20000)
    X, Y = sol.x[:N], sol.x[N:]
    beta = (X[0] - Y[0])/2
    IX, IY, R = integrals(np.append(X, 0), np.append(Y, 0))
    print(f"[{name}] residual {np.max(np.abs(sol.fun)):.1e}  beta = {beta:.10f}  ratio 2sqrt(1/2-beta^2) = {2*np.sqrt(0.5-beta**2):.10f}  h = I_xi(0) = {(IX[0]+IY[0])/2:.8f}")
    print(f"     X ratios {np.round(X[1:5]/X[:4],5)}  Y ratios {np.round(Y[1:5]/Y[:4],5)}")
    for n in range(3):
        S = np.array([(X[n]+Y[n])/2, (X[n]-Y[n])/2]); print(f"     S({-n}) = {S.round(5)}  measured {meas.get(float(-n), None)}")
