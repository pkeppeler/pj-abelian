"""Normalised geometry of a P-side seam gap and of the acute gap (P_a, P_m, P_b), as functions of (r, rho).

Normalisation: translate S(a) to 0, scale so that dX = X(b) - X(a) = 1; rho = dY/dX in (0, inf). r = k_b/k_a.
Coordinates: xi = (X + Y)/2, eta = (X - Y)/2. Means on [a,b]: theta_X(r) dX, theta_Y(r) dY.
Contact of P_a and P_b (L7 Lemma 4 + critical point computation, NOTES sec. 2.1):
   z = (m_xi, m_eta + r (m_xi - S_xi(a)) + (S_xi(b) - m_xi)/r).
Y side (mirror): z^Y = (m_xi + r (m_eta - S_eta(a)) + (S_eta(b) - m_eta)/r, m_eta).
"""
import numpy as np
from l10core import TAU, sX, sY, thX, thY

def S_pt(X, Y): return np.array([(X + Y) / 2, (X - Y) / 2])

def contactP(r, Xa, Ya, dX, dY):
    mX, mY = Xa + thX(r) * dX, Ya + thY(r) * dY
    m = S_pt(mX, mY); Sa = S_pt(Xa, Ya); Sb = S_pt(Xa + dX, Ya + dY)
    return np.array([m[0], m[1] + r * (m[0] - Sa[0]) + (Sb[0] - m[0]) / r])

def contactY(r, Xa, Ya, dX, dY):
    mX, mY = Xa + thX(r) * dX, Ya + thY(r) * dY
    m = S_pt(mX, mY); Sa = S_pt(Xa, Ya); Sb = S_pt(Xa + dX, Ya + dY)
    return np.array([m[0] + r * (m[1] - Sa[1]) + (Sb[1] - m[1]) / r, m[1]])

def config(r, rho, side="P"):
    """returns dict of points: Sa, Sm, Sb, zab, zam, zmb (normalised)."""
    con = contactP if side == "P" else contactY
    sx, sy = sX(r), sY(r)
    Sa, Sb = S_pt(0, 0), S_pt(1, rho)
    Sm = S_pt(sx, rho * sy)
    zab = con(r, 0, 0, 1, rho)
    zam = con(1 + r, 0, 0, sx, rho * sy)
    zmb = con(r / (1 + r), sx, rho * sy, 1 - sx, rho * (1 - sy))
    return dict(Sa=Sa, Sm=Sm, Sb=Sb, zab=zab, zam=zam, zmb=zmb)

def angles(A, B, C):
    def ang(P, Q, R):
        u, v = Q - P, R - P
        return np.degrees(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))
    return ang(A, B, C), ang(B, C, A), ang(C, A, B)

def area(A, B, C):
    return 0.5 * abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]))

if __name__ == "__main__":
    for side in ["P", "Y"]:
        worst = (180, None); best = (0, None); ratios = []
        for lr in np.linspace(-6, 6, 121):
            for lp in np.linspace(-8, 8, 161):
                r, rho = np.exp(lr), np.exp(lp)
                g = config(r, rho, side)
                a = angles(g["zam"], g["zmb"], g["zab"])
                if max(a) > best[0]: best = (max(a), (r, rho))
                if min(a) < worst[0]: worst = (min(a), (r, rho))
        print(side, "acute triangle (z_am, z_mb, z_ab): max angle", best, " min angle", worst)
