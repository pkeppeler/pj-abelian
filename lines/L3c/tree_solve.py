"""Symmetric corner equation on the Calkin-Wilf tree, solved bottom-up.
Each Farey interval [a,b] with denominators (k_a,k_b) has r = k_b/k_a, normalized profile moments
A1 (mean) and A2 (second moment) of t = (s - s(a))/(s(b) - s(a)) under uniform dc on [a,b].
Children: left [a, med] has r_L = 1 + r, weight w1 = r/(1+r); right [med, b] has r_R = r/(1+r), weight w2 = 1/(1+r).
sigma = normalized s at the mediant. Law: r A1^2 - (1-A1)^2/r = 2 (A2 - A1^2).
Given the children's moments, the law is a quadratic in sigma: the tree is solved bottom-up from leaf data.
Question: does the root forget the leaf data (unique solution)?"""
import numpy as np

def cw_level(D):
    r = np.array([1.0])
    levels = [r]
    for _ in range(D):
        r = np.stack([1 + r, r / (1 + r)], 1).ravel()   # children order: left, right
        levels.append(r)
    return levels

def node(r, L1, L2, R1, R2, pick="mid"):
    w1, w2 = r / (1 + r), 1 / (1 + r)
    al = w1 * L1 + w2 * (1 - R1); ga = w2 * R1
    P = w1 * L2 + w2 * (1 - 2 * R1 + R2); Q = 2 * w2 * (R1 - R2); C = w2 * R2
    # f(s) = (r + 2) A1^2 - (1 - A1)^2 / r ... expand: law = r A1^2 - (1-A1)^2/r - 2 A2 + 2 A1^2
    k = r + 2 - 1 / r
    # A1 = al s + ga ; (1-A1)^2 = (1-ga)^2 - 2(1-ga) al s + al^2 s^2
    a = k * al**2 - 2 * P + 0.0
    # careful: k*A1^2 + 2 A1/r - 1/r - 2 A2  (since -(1-A1)^2/r = -1/r + 2A1/r - A1^2/r)
    a = k * al**2 - 2 * P
    b = 2 * k * al * ga + 2 * al / r - 2 * Q
    c = k * ga**2 + 2 * ga / r - 1 / r - 2 * C
    disc = b * b - 4 * a * c
    sq = np.sqrt(np.maximum(disc, 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        s1 = (-b + sq) / (2 * a); s2 = (-b - sq) / (2 * a)
    ok1 = (s1 > 0) & (s1 < 1); ok2 = (s2 > 0) & (s2 < 1)
    s = np.where(ok1 & ~ok2, s1, np.where(ok2 & ~ok1, s2, np.where(ok1 & ok2, np.nan, np.nan)))
    nboth = int((ok1 & ok2).sum()); nnone = int((~ok1 & ~ok2).sum()) + int((disc < 0).sum())
    A1 = al * s + ga; A2 = P * s**2 + Q * s + C
    return s, A1, A2, nboth, nnone

def solve(D, leaf):
    levels = cw_level(D)
    A1, A2 = leaf(levels[D])
    bad = []
    for d in range(D - 1, -1, -1):
        r = levels[d]
        L1, R1 = A1[0::2], A1[1::2]; L2, R2 = A2[0::2], A2[1::2]
        s, A1, A2, nb, nn = node(r, L1, L2, R1, R2)
        bad.append((d, nb, nn))
    return s[0], A1[0], A2[0], bad

def tau_leaf(t):
    def f(r):
        th = t / (t + r); v = r * (t * t - 1) / (2 * (t + r)**2)
        return th, v + th**2
    return f

LEAVES = {
    "linear (A1=1/2,A2=1/3)": lambda r: (np.full_like(r, 0.5), np.full_like(r, 1 / 3)),
    "step-left (0,0)+eps": lambda r: (np.full_like(r, 0.05), np.full_like(r, 0.05)),
    "step-right (1,1)-eps": lambda r: (np.full_like(r, 0.95), np.full_like(r, 0.95)),
    "tau=1.3": tau_leaf(1.3), "tau=1.7148": tau_leaf(1.7148059167339877), "tau=2.5": tau_leaf(2.5),
    "minkowski-like (0.5, 0.375)": lambda r: (np.full_like(r, 0.5), np.full_like(r, 0.375)),
}

def lam_from(a1u, a2u):
    from scipy.optimize import brentq
    a1 = lambda l: l + a1u * (1 - l); a2 = lambda l: l * l + 2 * l * a1u * (1 - l) + a2u * (1 - l)**2
    return brentq(lambda l: a2(l) / (1 - l * l) - 0.5 * (a1(l)**2 / (1 - l)**2 - 1), 0.05, 0.95, xtol=1e-15)

if __name__ == "__main__":
    for D in (4, 8, 12, 16, 20):
        print(f"--- depth {D}")
        for name, lf in LEAVES.items():
            s, a1, a2, bad = solve(D, lf)
            nb = sum(b[1] for b in bad); nn = sum(b[2] for b in bad)
            try: lam = lam_from(a1, a2)
            except Exception: lam = np.nan
            print(f"  {name:28s} sigma(1)={s:.10f} A1(1)={a1:.10f} A2(1)={a2:.10f} lambda={lam:.10f}  ambiguous {nb} noroot {nn}")
