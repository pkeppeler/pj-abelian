"""L12 task 4: the L10 seam as projections of de Rham curves.
[1] closed form of increments: for a Farey interval [a,b] in [-1,0] reached by l left / r right steps, denominators
    (ka, kb):  dX = dX0 (tau^2/K)^l K^-r (kb + tau ka)/(tau+1),   dY = dY0 K^-l (tau^2/K)^r (tau kb + ka)/(tau+1).
    Compared with L10's mediant rule (l10core.sX, sY) at every Farey point of depth <= 14.
[2] de Rham form: Phi_X = attractor of f0(x) = L0 x, f1(x) = L1 x + L0 piX, L0 = (tau^2/K) U, L1 = (1/K) U^T,
    U = [[1,1],[0,1]], piX = (tau, 1);  X(c) = X(-1) + dX0 <(1,1), Phi_X(?(c+1))>/(tau+1). Same for Y with
    L0 = (1/K) U, L1 = (tau^2/K) U^T, piY = (1, tau). Evaluated by the IFS along the address, vs l10core.Seam.
    Checks (L0+L1) pi = pi and alpha + beta + sqrt(alpha beta) = 1 (family D_{alpha,beta}; Apollonian = D_{1/3,1/3}).
[3] Hankel ranks: X series rank 2, Y rank 2, joint (X,Y) rank (expected 4 => not a planar 2-map de Rham curve
    with this address structure).
[4] mutual singularity dX vs dY: conditional left-step probability sX(r) >= tau^2/K > 1/2 > (tau+1)/K >= sY(r);
    MC fraction of left steps along dX- and dY-random paths.
"""
import sys, math, random
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, "../L10")
import l10core as C
tau, K, lam = C.TAU, C.K, C.LAM
al, be = tau ** 2 / K, 1 / K
ok = True
print(f"tau={tau:.15f} K={K:.12f} alpha=tau^2/K={al:.12f} beta=1/K={be:.12f}")
fam = al + be + math.sqrt(al * be) - 1
print(f"alpha+beta+sqrt(alpha beta)-1 = {fam:.2e}"); ok &= abs(fam) < 1e-14
U = np.array([[1.0, 1.0], [0.0, 1.0]])
LX = [al * U, be * U.T]; piX = np.array([tau, 1.0])
LY = [be * U, al * U.T]; piY = np.array([1.0, tau])
e1 = np.abs((LX[0] + LX[1]) @ piX - piX).max(); e2 = np.abs((LY[0] + LY[1]) @ piY - piY).max()
print(f"(L0+L1)pi = pi: X {e1:.1e}, Y {e2:.1e}"); ok &= max(e1, e2) < 1e-14
D = 14
S = C.Seam(D=D)
Xa, Xb = S.pts[Fr(-1)][1], S.pts[Fr(0)][1]; Ya, Yb = S.pts[Fr(-1)][2], S.pts[Fr(0)][2]
dX0, dY0 = Xb - Xa, Yb - Ya
# [1] recursive walk with closed-form increments
err1 = 0.0
def rec(ca, cb, ka, kb, l, r, xa, ya, d):
    global err1
    dX = dX0 * al ** l * be ** r * (kb + tau * ka) / (tau + 1)
    dY = dY0 * be ** l * al ** r * (tau * kb + ka) / (tau + 1)
    err1 = max(err1, abs(xa - S.pts[ca][1]), abs(ya - S.pts[ca][2]),
               abs(xa + dX - S.pts[cb][1]), abs(ya + dY - S.pts[cb][2]))
    if d == 0: return
    cm = Fr(ca.numerator + cb.numerator, ca.denominator + cb.denominator)
    dXL = dX0 * al ** (l + 1) * be ** r * (ka + kb + tau * ka) / (tau + 1)
    dYL = dY0 * be ** (l + 1) * al ** r * (tau * (ka + kb) + ka) / (tau + 1)
    rec(ca, cm, ka, ka + kb, l + 1, r, xa, ya, d - 1)
    rec(cm, cb, ka + kb, kb, l, r + 1, xa + dXL, ya + dYL, d - 1)
rec(Fr(-1), Fr(0), 1, 1, 0, 0, Xa, Ya, D)
print(f"[1] closed-form increments vs L10 mediant rule, all Farey points depth <= {D}: max err {err1:.2e}")
ok &= err1 < 1e-14
# [2] de Rham IFS evaluation at Farey points via address
def address(c):   # Stern-Brocot path of c in (-1,0) inside [-1,0]: list of bits, 0 = left
    a, b = Fr(-1), Fr(0); bits = []
    while True:
        m = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
        if c == m: return bits + [1]   # c = right endpoint of the left child = address ...0 1 1 1... ; use (bits,0) then all-1 tail
        if c < m: bits.append(0); b = m
        else: bits.append(1); a = m
def phi(bits, L, pi):
    # point f_{b1} o ... o f_{bk}(P1) with P1 = pi (right endpoint); c = mediant = f_w(f0(P1)) = f_w (L0 pi)
    p = L[0] @ pi
    for b in reversed(bits[:-1]):
        p = L[0] @ p if b == 0 else L[1] @ p + L[0] @ pi
    return p
err2 = 0.0
for c in S.cs:
    if c in (Fr(-1), Fr(0)): continue
    bits = address(c)
    X = Xa + dX0 * phi(bits, LX, piX).sum() / (tau + 1)
    Y = Ya + dY0 * phi(bits, LY, piY).sum() / (tau + 1)
    err2 = max(err2, abs(X - S.pts[c][1]), abs(Y - S.pts[c][2]))
print(f"[2] X = X(-1) + dX0 |Phi_X(?(c+1))|_1/(tau+1), Y likewise, at {len(S.cs)-2} Farey points: max err {err2:.2e}")
ok &= err2 < 1e-13
# [3] Hankel ranks over words (prefix u, suffix v), lengths <= 6
def incr(w, L, pi):
    v = pi.copy()
    for b in reversed(w): v = L[b] @ v
    return v.sum()
words = [tuple((i >> j) & 1 for j in range(n)) for n in range(7) for i in range(2 ** n)]
HX = np.array([[incr(u + v, LX, piX) for v in words] for u in words])
HY = np.array([[incr(u + v, LY, piY) for v in words] for u in words])
sv = lambda H: np.linalg.svd(H, compute_uv=False)
rk = lambda H: int((sv(H) > 1e-10 * sv(H)[0]).sum())
rX, rY, rXY = rk(HX), rk(HY), rk(np.hstack([HX, HY]))
print(f"[3] Hankel ranks: X {rX}, Y {rY}, joint (X,Y) {rXY}")
ok &= (rX, rY, rXY) == (2, 2, 4)
# [4]
r_grid = np.concatenate([np.logspace(-6, 6, 2001)])
print(f"[4] min sX(r) = {C.sX(r_grid).min():.6f} (bound tau^2/K = {al:.6f}), max sY(r) = {C.sY(r_grid).max():.6f} (bound (tau+1)/K = {(tau+1)/K:.6f})")
ok &= C.sX(r_grid).min() >= al - 1e-12 and C.sY(r_grid).max() <= (tau + 1) / K + 1e-12 and al > 0.5 > (tau + 1) / K
rng = random.Random(3)
def frac_left(sfun, n=20000):
    ka, kb, l = 1, 1, 0
    for _ in range(n):
        if rng.random() < sfun(kb / ka): kb += ka; l += 1
        else: ka += kb
        g = math.gcd(ka, kb); ka //= g; kb //= g      # keep ratio exact-ish without blowup
        if ka > 1e12 or kb > 1e12: ka, kb = (max(1, round(ka / kb * 1e6)), 10 ** 6) if ka > kb else (10 ** 6, max(1, round(kb / ka * 1e6)))
    return l / n
fX = [frac_left(C.sX) for _ in range(10)]; fY = [frac_left(C.sY) for _ in range(10)]
print(f"[4] fraction of left steps: dX-random {np.mean(fX):.4f}, dY-random {np.mean(fY):.4f} (disjoint => dX ⊥ dY)")
print("PASS" if ok else "FAIL")
