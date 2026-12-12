"""Closed-form seam data (constant tau) at every Farey point c in [-N, 0] up to Stern-Brocot depth d.
Uses L3's seam_solver (copied verbatim) for the integer values X_n, Y_n and the corner tail.
Returns arrays c, k (denominator), S_xi, S_eta, I_xi, I_eta (= int_{-inf}^c S), R (= int S_xi S_eta)."""
import numpy as np
from fractions import Fraction
import seam_solver as ss

TAU = ss.TAU


def seam_data(N=30, depth=8):
    res = ss.solve(N=N, depth=4)
    X, Y = res["X"], res["Y"]           # index n <-> c = -n, normalised so the centre holds
    t = TAU
    lam, mu = ss.corner_modes(t)
    pts = []                            # (Fraction c, k, X, Y)
    moments = []                        # per leaf interval in increasing c: (c_a, c_b, D, mX, mY, m2)
    def rec(ca, cb, ka, kb, Xa, Xb, Ya, Yb, d):
        r = kb / ka
        D = float(cb - ca)
        if d == 0:
            thX, thY = ss.theta(r, t, 1), ss.theta(r, t, -1)
            vX, vY = ss.vnorm(r, t, 1), ss.vnorm(r, t, -1)
            dX, dY = Xb - Xa, Yb - Ya
            mX, mY = Xa + thX * dX, Ya + thY * dY
            m2 = vX * dX * dX - vY * dY * dY + mX * mX - mY * mY
            moments.append((ca, cb, D, mX, mY, m2))
            return
        sx, sy = ss.sigma(r, t, t, t, 1), ss.sigma(r, t, t, t, -1)
        km = ka + kb
        cm = Fraction(ca.numerator + cb.numerator, ca.denominator + cb.denominator)
        Xm, Ym = Xa + sx * (Xb - Xa), Ya + sy * (Yb - Ya)
        rec(ca, cm, ka, km, Xa, Xm, Ya, Ym, d - 1)
        pts.append((cm, km, Xm, Ym))
        rec(cm, cb, km, kb, Xm, Xb, Ym, Yb, d - 1)
    for n in range(N, 0, -1):            # unit interval [-n, -(n-1)], deeper end a = -n
        ca, cb = Fraction(-n), Fraction(-(n - 1))
        pts.append((ca, 1, X[n], Y[n]))
        rec(ca, cb, 1, 1, X[n], X[n - 1], Y[n], Y[n - 1], depth)
    pts.append((Fraction(0), 1, X[0], Y[0]))
    # corner tail below -N (same formulas as seam_solver.climb)
    thX, thY = t / (t + 1), 1 / (1 + t); v = (t * t - 1) / (2 * (t + 1) ** 2)
    qX, qY = v + thX ** 2, v + thY ** 2
    XN, YN = X[N], Y[N]
    a1 = lam + thX * (1 - lam); b1 = mu + thY * (1 - mu)
    a2 = lam * lam + 2 * lam * thX * (1 - lam) + qX * (1 - lam) ** 2
    b2 = mu * mu + 2 * mu * thY * (1 - mu) + qY * (1 - mu) ** 2
    IX, IY, I2 = XN * a1 / (1 - lam), YN * b1 / (1 - mu), XN * XN * a2 / (1 - lam * lam) - YN * YN * b2 / (1 - mu * mu)
    # cumulative integrals at every point, walking up in c
    pts.sort(key=lambda p: p[0])
    moments.sort(key=lambda m: m[0])
    cum = {pts[0][0]: (IX, IY, I2)}
    for (ca, cb, D, mX, mY, m2) in moments:
        IX += D * mX; IY += D * mY; I2 += D * m2
        cum[cb] = (IX, IY, I2)
    out = []
    for (c, k, Xc, Yc) in pts:
        IXc, IYc, I2c = cum[c]
        out.append((float(c), k, (Xc + Yc) / 2, (Xc - Yc) / 2, (IXc + IYc) / 2, (IXc - IYc) / 2, I2c / 4))
    return np.array(out), res


if __name__ == "__main__":
    A, res = seam_data()
    c0 = A[A[:, 0] == 0][0]
    h = c0[4]
    print("points", len(A), "S(0)", c0[2:4], "I(0)", c0[4:6], "R(0)", c0[6])
    print("beta", c0[3], "h", h, "solver beta/h", res["beta"], res["h"])
    print("wall law at 0: R + 1/8 - h^2/2 =", c0[6] + 0.125 - h * h / 2)
    # wall laws at integers: R = (I_xi^2 - S_xi^2)/2 and = (I_eta^2 - S_eta^2)/2
    for row in A[(A[:, 1] == 1)][-4:]:
        c, k, sx, se, ix, ie, R = row
        print(c, "wallP", R - 0.5 * (ix * ix - sx * sx), "wallY", R - 0.5 * (ie * ie - se * se))
