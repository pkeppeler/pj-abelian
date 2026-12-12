"""Coupled node equations: given children t's (separated base moments; the children's deviations e cancel exactly
in the parent's (S), see NOTES sec. 8), r and rho, solve (D) for sigma_Y(sigma_X) and count roots of
G(sigma_X) = EX + rho^2 EY on sigma_X in (0,1) with sigma_Y in [0,1]. Also verify the e-cancellation numerically."""
import numpy as np
def momX(r, t): th = t / (t + r); return th, r * (t * t - 1) / (2 * (t + r)**2) + th**2
def momY(r, t): th = 1 / (1 + r * t); return th, r * (t * t - 1) / (2 * (1 + r * t)**2) + th**2
def comb(r, s, L, R):
    w1, w2 = r / (1 + r), 1 / (1 + r)
    return w1 * s * L[0] + w2 * (s + (1 - s) * R[0]), w1 * s**2 * L[1] + w2 * (s**2 + 2 * s * (1 - s) * R[0] + (1 - s)**2 * R[1])
def G(r, rho, sx, tL, tR, eL=0.0, eR=0.0):
    rL, rR = 1 + r, r / (1 + r)
    XL = list(momX(rL, tL)); XR = list(momX(rR, tR)); YL = list(momY(rL, tL)); YR = list(momY(rR, tR))
    A1 = comb(r, sx, XL, XR)[0]
    B1 = (1 - A1) / (r * r * A1 + 1 - A1)           # (D)
    w1, w2 = r / (1 + r), 1 / (1 + r)
    sy = (B1 - w2 * YR[0]) / (w1 * YL[0] + w2 * (1 - YR[0]))
    rhoL, rhoR = rho * sy / sx, rho * (1 - sy) / (1 - sx)
    XL[1] -= eL; XR[1] -= eR; YL[1] -= eL / rhoL**2; YR[1] -= eR / rhoR**2   # children deviations
    A1, A2 = comb(r, sx, XL, XR); B1b, B2 = comb(r, sy, YL, YR)
    EX = r * A1**2 - (1 - A1)**2 / r - 2 * (A2 - A1**2); EY = r * B1b**2 - (1 - B1b)**2 / r + 2 * (B2 - B1b**2)
    return EX + rho**2 * EY, sy
rng = np.random.default_rng(1); sx = np.linspace(1e-4, 1 - 1e-4, 20001)
# e-cancellation check
for _ in range(5):
    r, rho, tL, tR = np.exp(rng.uniform(-4, 4)), np.exp(rng.uniform(-3, 3)), *rng.uniform(1, 1 + 2**.5, 2)
    s0 = rng.uniform(0.2, 0.8)
    print(f"cancellation: |G(e=0.3,-0.2) - G(e=0)| = {abs(G(r, rho, s0, tL, tR, .3, -.2)[0] - G(r, rho, s0, tL, tR)[0]):.1e}")
worst = 0; multi = []
for k in range(20000):
    r, rho = np.exp(rng.uniform(-6, 6)), np.exp(rng.uniform(-5, 5)); tL, tR = rng.uniform(1, 1 + 2**.5, 2)
    g, sy = G(r, rho, sx, tL, tR); ok = (sy >= 0) & (sy <= 1)
    gg = np.where(ok, g, np.nan); sgn = np.sign(gg); ch = np.nonzero(sgn[1:] * sgn[:-1] < 0)[0]
    if len(ch) != 1: multi.append((r, rho, tL, tR, len(ch)))
print(f"random (r, rho, tL, tR) samples: 20000; cases with != 1 admissible root: {len(multi)}")
for m in multi[:10]: print("  ", np.round(m, 4))

# admissibility of each root: parent X and Y variances within [0, A1(1-A1)], parent t >= 1
from scipy.optimize import brentq
def parent(r, rho, s, tL, tR):
    rL, rR = 1 + r, r / (1 + r)
    A1, A2 = comb(r, s, momX(rL, tL), momX(rR, tR)); _, sy = G(r, rho, s, tL, tR)
    B1, B2 = comb(r, sy, momY(rL, tL), momY(rR, tR))
    return dict(t=r * A1 / (1 - A1), VA=A2 - A1**2, VAmax=A1 * (1 - A1), VB=B2 - B1**2, VBmax=B1 * (1 - B1), sy=sy)
rng = np.random.default_rng(2); stats = {"sep_adm": 0, "other_adm": 0, "other_inadm": 0}; ex = []
for k in range(20000):
    r, rho = np.exp(rng.uniform(-6, 6)), np.exp(rng.uniform(-5, 5)); tL, tR = rng.uniform(1, 1 + 2**.5, 2)
    g, sy = G(r, rho, sx, tL, tR); ok = (sy >= 0) & (sy <= 1)
    gg = np.where(ok, g, np.nan); ch = np.nonzero(np.sign(gg[1:]) * np.sign(gg[:-1]) < 0)[0]
    sig2 = (3*r*tR + 2*r + 3*tL*tR + 2*tL + 3*tR + 2) / (2*r*tL*tR + 2*r*tL + 2*r*tR + r + 5*tL*tR + 2*tL + 2*tR + 2)
    for i in ch:
        s = brentq(lambda z: G(r, rho, z, tL, tR)[0], sx[i], sx[i + 1], xtol=1e-15)
        P = parent(r, rho, s, tL, tR)
        adm = P["t"] >= 1 - 1e-9 and -1e-12 <= P["VA"] <= P["VAmax"] + 1e-12 and -1e-12 <= P["VB"] <= P["VBmax"] + 1e-12
        if abs(s - sig2) < 1e-7: stats["sep_adm"] += adm
        elif adm: stats["other_adm"] += 1; ex.append((r, rho, tL, tR, s, sig2, P["t"], P["VA"] / P["VAmax"], P["VB"] / P["VBmax"]))
        else: stats["other_inadm"] += 1
print(stats)
for e in ex[:8]: print("  r rho tL tR s sig2 t VA/max VB/max:", np.round(e, 4))
