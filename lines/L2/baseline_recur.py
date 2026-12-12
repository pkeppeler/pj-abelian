import numpy as np
from scipy.optimize import brentq, fsolve
def th(r, t, s):   # s=+1 for X, -1 for Y ; returns normalized mean theta and second moment q (about left end, interval [0,1])
    if s > 0: th_ = t/(t+r); v = r*(t*t-1)/(2*(t+r)**2)
    else:     th_ = 1/(1+r*t); v = r*(t*t-1)/(2*(1+r*t)**2)
    return th_, v + th_**2
def split_eqs(r, t, sig, tL, tR, s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, Q = th(r, t, s); TL, QL = th(rL, tL, s); TR, QR = th(rR, tR, s)
    e1 = wL*sig*TL + wR*(sig + (1-sig)*TR) - T
    e2 = wL*sig**2*QL + wR*(sig**2 + 2*sig*(1-sig)*TR + (1-sig)**2*QR) - Q
    return e1, e2
if __name__ == "__main__":
    t = np.sqrt(3)
    print("constant t = sqrt(3): solve each coordinate's mean equation for sigma, then check the second-moment equation")
    for r in (0.1, 0.25, 0.5, 1, 2, 3, 4, 10):
        for s in (+1, -1):
            sig = brentq(lambda g: split_eqs(r, t, g, t, t, s)[0], 1e-9, 1-1e-9)
            print(f"  r={r:5.2f} {'X' if s>0 else 'Y'}: sigma {sig:.6f}  second-moment residual {split_eqs(r, t, sig, t, t, s)[1]:+.2e}")
