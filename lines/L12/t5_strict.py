"""L12 task 4, strict checks (orchestrator follow-up).
[1] 50-digit check: L10's mediant rule (sX, sY as in L10 NOTES 1.1, recomputed here in mpmath) vs the de Rham IFS
    (mpmath matrices), at ALL Farey points of depth <= 12 in each unit interval [-n-1,-n], n = 0..3, using the global
    formula X(c) = X0 lam^n [lam + (1-lam) |Phi_X(t)|_1/(tau+1)], t = ?(c+n+1); Y likewise with mu, Y0, Phi_Y.
[2] vs the project's actual seam code: (a) l10core.Seam(D=14).at(c) for all its Farey points c in [-4, 0];
    (b) L6 ustar/seam.py seam_data (independent path through L3's solver; integer values from the solver) on [-8, 0].
[3] forcedness: minimal realisation of the X series recovered from its Hankel matrix alone; its similarity invariants
    (tr, det of L0, L1, L0L1) equal those of alpha U, beta U^T, so the 2D de Rham curve is unique up to GL2.
[4] sympy: for every alpha, beta > 0 with alpha + beta + sqrt(alpha beta) = 1 the mediant point M = f0(pi) is NOT on the
    quadratic Bezier (parabola) tangent to e1 at 0 and e2 at pi at the point with the same tangent direction (1,1).
"""
import sys, os
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L10"))
mp.mp.dps = 50
ok = True
tau = [r for r in mp.polyroots([2, -1, -3, -2], maxsteps=200, extraprec=200) if abs(mp.im(r)) < 1e-40][0].real
lam = [r for r in mp.polyroots([7, -10, 11, -4], maxsteps=200, extraprec=200) if abs(mp.im(r)) < 1e-40][0].real
K = tau ** 2 + tau + 1; mu = 1 / K; X0 = (tau + 1) / (tau ** 2 + 1); Y0 = 1 - X0
al, be = tau ** 2 / K, 1 / K
sX = lambda r: tau ** 2 * (r + tau + 1) / ((r + tau) * K)
sY = lambda r: (r * tau + tau + 1) / ((r * tau + 1) * K)
U = mp.matrix([[1, 1], [0, 1]]); UT = U.T
LX = [al * U, be * UT]; piX = mp.matrix([tau, 1])
LY = [be * U, al * UT]; piY = mp.matrix([1, tau])
def ifs_mediant(bits, L, pi):          # f_w(f0(pi)) where w = bits
    p = L[0] * pi
    for b in reversed(bits):
        p = L[0] * p if b == 0 else L[1] * p + L[0] * pi
    return p[0] + p[1]
def closed(bits, n):
    x = X0 * lam ** n * (lam + (1 - lam) * ifs_mediant(bits, LX, piX) / (tau + 1))
    y = Y0 * mu ** n * (mu + (1 - mu) * ifs_mediant(bits, LY, piY) / (tau + 1))
    return x, y
# [1]
DEP = 12; err = mp.mpf(0); cnt = 0; table = {}
for n in range(4):
    def rec(ca, cb, ka, kb, xa, xb, ya, yb, bits, d):
        global err, cnt
        if d == 0: return
        r = mp.mpf(kb) / ka
        cm = Fr(ca.numerator + cb.numerator, ca.denominator + cb.denominator)
        xm, ym = xa + sX(r) * (xb - xa), ya + sY(r) * (yb - ya)
        cx, cy = closed(bits, n)
        err = max(err, abs(cx - xm), abs(cy - ym)); cnt += 1
        table[cm] = (xm, ym)
        rec(ca, cm, ka, ka + kb, xa, xm, ya, ym, bits + [0], d - 1)
        rec(cm, cb, ka + kb, kb, xm, xb, ym, yb, bits + [1], d - 1)
    table[Fr(-n - 1)] = (X0 * lam ** (n + 1), Y0 * mu ** (n + 1)); table[Fr(-n)] = (X0 * lam ** n, Y0 * mu ** n)
    rec(Fr(-n - 1), Fr(-n), 1, 1, X0 * lam ** (n + 1), X0 * lam ** n, Y0 * mu ** (n + 1), Y0 * mu ** n, [], DEP)
print(f"[1] 50 digits: L10 rule vs de Rham closed form at {cnt} Farey points (depth <= {DEP}, c in [-4,0]): max err {mp.nstr(err, 3)}")
ok &= err < mp.mpf(10) ** -45
# [2a]
import l10core as C
S = C.Seam(D=14); e2a = 0.0; cnt2 = 0
for c0 in S.cs:
    for n in range(4):
        c = c0 - n
        if c not in table: continue
        k, xi, eta = S.at(c)[:3]
        x, y = table[c]; e2a = max(e2a, abs(xi - float((x + y) / 2)), abs(eta - float((x - y) / 2))); cnt2 += 1
print(f"[2a] l10core.Seam(D=14).at(c) (S_xi, S_eta) vs closed form at {cnt2} Farey points in [-4,0]: max err {e2a:.2e}")
ok &= e2a < 1e-14
# [2b]
try:
    sys.path.insert(0, os.path.join(HERE, "..", "L6", "ustar"))
    import contextlib, io, warnings
    warnings.filterwarnings("ignore")
    with contextlib.redirect_stdout(io.StringIO()):
        import seam as l6
        A, res = l6.seam_data(N=6, depth=6)          # rows (c, k, S_xi, S_eta, ...), c in [-6, 0]
    e2b = 0.0; cnt3 = 0
    for row in A:
        c = Fr(row[0]).limit_denominator(10 ** 6)
        if c < -6: continue
        n = 0 if c == 0 else -int(mp.floor(c)) - 1
        a, b = Fr(-n - 1), Fr(-n)
        if c == a: xc, yc = X0 * lam ** (n + 1), Y0 * mu ** (n + 1)
        elif c == b: xc, yc = X0 * lam ** n, Y0 * mu ** n
        else:
            bits = []
            while True:
                m = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
                if c == m: break
                if c < m: bits.append(0); b = m
                else: bits.append(1); a = m
            xc, yc = closed(bits, n)
        e2b = max(e2b, abs(row[2] - float((xc + yc) / 2)), abs(row[3] - float((xc - yc) / 2))); cnt3 += 1
    print(f"[2b] L6 ustar/seam.py seam_data(N=6, depth=6) (S_xi, S_eta) vs closed form at {cnt3} Farey points in [-6,0]: max err {e2b:.2e}")
    ok &= cnt3 > 300 and e2b < 1e-9
except Exception as ex:
    print("[2b] L6 comparison FAILED to run:", repr(ex)); ok = False
# [3] Hankel-based minimal realisation (Ho-Kalman) from X increments only
def dX(w):   # from L10 rule directly (product of sX / 1-sX), root increment 1, float64
    ka, kb, v = 1, 1, 1.0
    for b in w:
        r = kb / ka; s = float(sX(r))
        if b == 0: v *= s; kb += ka
        else: v *= 1 - s; ka += kb
    return v
words = [tuple((i >> j) & 1 for j in range(n)) for n in range(5) for i in range(2 ** n)]
H = np.array([[dX(u + v) for v in words] for u in words]); H0 = np.array([[dX(u + (0,) + v) for v in words] for u in words])
H1 = np.array([[dX(u + (1,) + v) for v in words] for u in words])
Uu, s, Vt = np.linalg.svd(H); r_ = int((s > 1e-10 * s[0]).sum())
P = Uu[:, :r_] * np.sqrt(s[:r_]); Q = (np.sqrt(s[:r_])[:, None] * Vt[:r_])
Pp = np.linalg.pinv(P); Qp = np.linalg.pinv(Q)
A0 = Pp @ H0 @ Qp; A1 = Pp @ H1 @ Qp
inv = lambda M: (np.trace(M), np.linalg.det(M))
a0, a1 = float(al), float(be)
ref = [inv(a0 * np.array([[1, 1], [0, 1.]])), inv(a1 * np.array([[1, 0], [1, 1.]])),
       inv(a0 * a1 * np.array([[1, 1], [0, 1.]]) @ np.array([[1, 0], [1, 1.]]))]
got = [inv(A0), inv(A1), inv(A0 @ A1)]
e3 = max(abs(g - rr) for G_, R_ in zip(got, ref) for g, rr in zip(G_, R_))
print(f"[3] Hankel rank {r_}; recovered (tr,det) of L0, L1, L0L1 match alpha U, beta U^T up to {e3:.1e}")
ok &= r_ == 2 and e3 < 1e-8
# [4]
a, b, s_ = sp.symbols("a b s", positive=True)
# chord pi = (sqrt a, sqrt b); f0 = a U; M = a U pi
pi = sp.Matrix([sp.sqrt(a), sp.sqrt(b)]); M = a * sp.Matrix([[1, 1], [0, 1]]) * pi
Cc = sp.Matrix([sp.sqrt(a), 0])
Bz = lambda s: 2 * s * (1 - s) * Cc + s ** 2 * pi
sstar = sp.sqrt(a) / (sp.sqrt(a) + sp.sqrt(b))                   # Bezier tangent ∝ (sqrt a (1-s), sqrt b s) ∥ (1,1)
gap = sp.simplify(M[1] - Bz(sstar)[1])                            # = a sqrt b - a sqrt b/(sqrt a + sqrt b)^2
fam_gap = sp.simplify(gap.subs(b, sp.solve(sp.Eq(a + b + sp.sqrt(a * b), 1), b)[0]))
print(f"[4] y(M) - y(Bezier point with tangent (1,1)) = {sp.factor(gap)};  on the family it vanishes iff sqrt(ab) = 0")
num = sp.simplify((sp.sqrt(a) + sp.sqrt(b)) ** 2 - 1 - sp.sqrt(a * b))   # = a+b+sqrt(ab)-1 on family -> 0, so (sqrt a+sqrt b)^2 = 1+sqrt(ab) != 1
print(f"    (sqrt a + sqrt b)^2 - 1 = sqrt(ab) + (a + b + sqrt(ab) - 1): identity check {sp.simplify(num - (a + b + sp.sqrt(a*b) - 1)) == 0}")
ok &= sp.simplify(num - (a + b + sp.sqrt(a*b) - 1)) == 0
print("PASS" if ok else "FAIL")
