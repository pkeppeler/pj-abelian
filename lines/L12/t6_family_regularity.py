"""L12 task 2 for the seam curves (family D_{alpha,beta}) + Hoelder exponents of the seam coordinates.
[1] proved-margin checks: seam X singular in t: log 2 + (1/2) log(alpha beta) + 0.39646 < 0; Apollonian: log(2/3) + 0.39646 < 0
[2] endpoint asymptotics of D_{alpha,beta}: l1 length of f0^n arc = alpha^n |U^n pi|_1 = alpha^n (tau + 1 + n), tangent span 1/(n+1)
[3] numerical global Hoelder exponents by enumerating all depth-n intervals (n = 8..20):
    X(c) and Y(c) in c (Lebesgue length 1/(ka kb)), X(t), Y(t) in the dyadic parameter t = ?(c), Apollonian y(t) in t.
    exponent_n = min over depth-n intervals of log(increment/total) / log(length).  (finite-n proxies, numerical only)
"""
import math, numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L10"))
import l10core as C
tau, K = C.TAU, C.K; al, be = tau ** 2 / K, 1 / K
ok = True
m1 = math.log(2) + 0.5 * math.log(al * be) + 0.396455; m2 = math.log(2 / 3) + 0.396455
print(f"[1] seam X,Y in t: exponent bound {m1:.4f} < 0 ; Apollonian in t: {m2:.4f} < 0")
ok &= m1 < 0 and m2 < 0
U = np.array([[1., 1.], [0., 1.]]); pi = np.array([tau, 1.])
for n in (5, 10, 20):
    v = np.linalg.matrix_power(U, n) @ pi
    print(f"[2] n={n}: |U^n pi|_1 = {v.sum():.6f} vs tau+1+n = {tau+1+n:.6f}")
    ok &= abs(v.sum() - (tau + 1 + n)) < 1e-9
# [3]
ka = np.array([1], dtype=np.float64); kb = np.array([1.]); l = np.array([0]); r = np.array([0])
for n in range(1, 21):
    ka, kb, l, r = np.concatenate([ka, ka + kb]), np.concatenate([ka + kb, kb]), np.concatenate([l + 1, l]), np.concatenate([r, r + 1])
    if n in (8, 12, 16, 20):
        lenc = -np.log(ka * kb)
        lX = l * math.log(al) + r * math.log(be) + np.log((kb + tau * ka) / (tau + 1))
        lY = l * math.log(be) + r * math.log(al) + np.log((tau * kb + ka) / (tau + 1))
        lA = -n * math.log(3) + np.log((ka + kb) / 2)          # Apollonian l1 arc on depth-n interval, total 2
        lt = -n * math.log(2)
        print(f"[3] n={n:2d}: in c: X {np.min(lX/lenc):.4f} Y {np.min(lY/lenc):.4f} | in t: X {np.max(lX)/lt:.4f} "
              f"Y {np.max(lY)/lt:.4f} Apollonian y {np.max(lA)/lt:.4f}")
print("    (L10 Thm 1(b) proved exponent 0.20 in c; these are the finite-depth minima, decreasing slowly in n)")
# [4] tangent variable = c + 1: at the point of Phi_X with Stern-Brocot address w (mediant c of that node), the tangent
#     is L_w (1,1); check u = y/(x+y) of it equals c + 1 exactly (rational arithmetic), all nodes of depth <= 12
from fractions import Fraction as Fr
ok4 = True
def rec(ca, cb, Mw, d):
    global ok4
    cm = Fr(ca.numerator + cb.numerator, ca.denominator + cb.denominator)
    v = (Mw[0][0] + Mw[0][1], Mw[1][0] + Mw[1][1])          # U-word (integer part of L_w) applied to (1,1)
    ok4 &= Fr(v[1], v[0] + v[1]) == cm + 1
    if d == 0: return
    UL = ((1, 1), (0, 1)); UR = ((1, 0), (1, 1))
    mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    rec(ca, cm, mm(Mw, UL), d - 1); rec(cm, cb, mm(Mw, UR), d - 1)
rec(Fr(-1), Fr(0), ((1, 0), (0, 1)), 12)
print(f"[4] tangent of Phi_X (and of every D_(alpha,beta)) at the node with mediant c is (1-u, u) with u = c+1: {ok4}")
ok &= ok4
print("PASS" if ok else "FAIL")
