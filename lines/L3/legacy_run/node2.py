import sys; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import fsolve
from recur import th
def sig_and_q(r, t, tL, tR, s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, Q = th(r, t, s); TL, QL = th(rL, tL, s); TR, QR = th(rR, tR, s)
    sig = (T - wR*TR)/(wL*TL + wR*(1-TR))
    e2 = wL*sig**2*QL + wR*(sig**2 + 2*sig*(1-sig)*TR + (1-sig)**2*QR) - Q
    return sig, e2
def G(r, t, v):
    tL, tR = v
    return [sig_and_q(r, t, tL, tR, 1)[1], sig_and_q(r, t, tL, tR, -1)[1]]
def all_roots(r, t, lo=1.0005, hi=12.0, n=60):
    roots = []
    grid = np.exp(np.linspace(np.log(lo), np.log(hi), n))
    for a in grid:
        for b in grid:
            z, info, ier, msg = fsolve(lambda v: G(r, t, v), [a, b], full_output=True, xtol=1e-14)
            if ier == 1 and z[0] > 1 and z[1] > 1 and max(abs(np.array(G(r, t, z)))) < 1e-12:
                sx = sig_and_q(r, t, *z, 1)[0]; sy = sig_and_q(r, t, *z, -1)[0]
                if 0 < sx < 1 and 0 < sy < 1 and not any(np.allclose(z, q[:2], atol=1e-7) for q in roots): roots.append((z[0], z[1], sx, sy))
    return roots
if __name__ == "__main__":
    for t in (1.69, 1.70, 1.705, 1.71, 1.73205):
        print(f"r=1 t={t}:", [tuple(round(float(x), 5) for x in q) for q in all_roots(1.0, t)])
