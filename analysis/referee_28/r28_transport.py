"""R27 (referee_28) item 3: transport lemma E and A-transport, re-derived in own code (sympy).
Usage: python3 -I r28_transport.py
Conventions: Z^2 = Z[i]; R = multiplication by u in {1, i, -1, -i}; H symmetric real 2x2.
Transport of a quadruple's data: v' = R v, a' = R a + H R v.
E1  Def. 9.3 centroid offsets c = s(v - i v)/2 transport to R c exactly (any H).
E2  slope offsets s(a + i a)/2: the transported slope R s + H R c equals the offset computed from (v', a')
    IFF tr H = 0; the residual is exactly -s*tr(H)/2 * i R v (so nonzero whenever v != 0, tr H != 0).
E3  slope of Q_H(x) = (x^T H x + diag(H).x)/2 averaged over unit squares (Annals' square formula) is
    H*(square centre) + diag(H)/2: so the slope difference of two tiles is H*(centroid difference) (exact).
E4  Q_H is integer-valued on Z^2 when H is an integer symmetric matrix (all 4 parities of x).
E5  H traceless <=> H(iw) = -i H(w) (conjugate-linear), for symbolic H.
E6  pair vectors: if a = A v for a parent->child pair, and the flip a_kj = -i a_jk, v_kj = i v_jk (Lemma 5.1(c)),
    then a'_kj = R a_kj + H R v_kj follows from a' = A' v' (A' = R A R^T + H) on the child pair, iff tr H = 0.
A1  A_C = I/(2c) + M(w/c)/2, M(x+iy) = [[x,y],[y,-x]]: rho w -> c(2+2i) - w with R = +-90: A' - R A R^T = H_rho = [[1,1],[1,-1]]
    for both signs; z -> -z (w -> -w): H = 0; period w -> w + 2ci: H = J = [[0,1],[1,0]]; for symbolic (c, w), c != 0.
A2  a = A v  =>  a' = A' v' = R a + H R v (R orthogonal), for any (R, H) in A1.
A3  Mutants: rho with a reflection S instead of R, and w -> c(2+2i) + w: A' - S A S^T depends on (c, w) (no constant H).
U1  unit odometer (mixed difference m = A_12): rotated by R = +-90 has mixed difference -m; + Q_H adds H_12; equals A'_12.
"""
import sympy as sp
ok = True
def rep(name, good):
    global ok
    print(name, "PASS" if good else "FAIL"); ok &= bool(good)
v1, v2, a1, a2, h11, h12, h22 = sp.symbols('v1 v2 a1 a2 h11 h12 h22', real=True)
v = sp.Matrix([v1, v2]); a = sp.Matrix([a1, a2]); H = sp.Matrix([[h11, h12], [h12, h22]])
I2 = sp.Matrix([[0, -1], [1, 0]])
Rs = [I2 ** k for k in range(4)]
e1 = e2 = True; resid_ok = True
for R in Rs:
    for s in (1, -1):
        c = s * (v - I2 * v) / 2; sl = s * (a + I2 * a) / 2
        vp = R * v; ap = R * a + H * R * v
        e1 &= sp.simplify(R * c - s * (vp - I2 * vp) / 2) == sp.zeros(2, 1)
        res = sp.simplify((R * sl + H * (R * c)) - s * (ap + I2 * ap) / 2)
        want = sp.simplify(-s * (h11 + h22) / 2 * (I2 * R * v))
        resid_ok &= sp.simplify(res - want) == sp.zeros(2, 1)
rep("E1 centroid offsets transport exactly (4 rotations x 2 signs):", e1)
rep("E2 slope residual = -s tr(H)/2 * i R v (so exact iff tr H = 0):", resid_ok)
# E3
y1, y2 = sp.symbols('y1 y2', integer=True)
def QH(x, Hm): return (x[0] ** 2 * Hm[0, 0] + 2 * x[0] * x[1] * Hm[0, 1] + x[1] ** 2 * Hm[1, 1] + Hm[0, 0] * x[0] + Hm[1, 1] * x[1]) / 2
f = lambda X, Y: QH((X, Y), H)
sx = sp.Rational(1, 2) * (f(y1 + 1, y2) - f(y1, y2) + f(y1 + 1, y2 + 1) - f(y1, y2 + 1))
sy = sp.Rational(1, 2) * (f(y1, y2 + 1) - f(y1, y2) + f(y1 + 1, y2 + 1) - f(y1 + 1, y2))
cen = sp.Matrix([y1 + sp.Rational(1, 2), y2 + sp.Rational(1, 2)])
pred = H * cen + sp.Matrix([h11, h22]) / 2
rep("E3 square-slope of Q_H = H*centre + diag(H)/2:", sp.simplify(sp.Matrix([sx, sy]) - pred) == sp.zeros(2, 1))
# E4: Q_H(x) = m11 x1(x1+1)/2 + m12 x1 x2 + m22 x2(x2+1)/2 identically (each term an integer for integer x, H)
x1s, x2s = sp.symbols('x1s x2s', integer=True)
Hi = sp.Matrix([[m11 := sp.Symbol('m11'), m12 := sp.Symbol('m12')], [m12, m22 := sp.Symbol('m22')]])
rep("E4 Q_H = m11 x1(x1+1)/2 + m12 x1x2 + m22 x2(x2+1)/2 (integer-valued):",
    sp.expand(QH((x1s, x2s), Hi) - (m11 * x1s * (x1s + 1) / 2 + m12 * x1s * x2s + m22 * x2s * (x2s + 1) / 2)) == 0)
# E5
w1, w2 = sp.symbols('w1 w2', real=True); w = sp.Matrix([w1, w2])
lhs = H * (I2 * w) + I2 * (H * w)
sol = sp.solve(list(sp.expand(lhs)), [h22], dict=True)
rep("E5 H(iw) = -iH(w) for all w <=> h22 = -h11:", sol == [{h22: -h11}])
# E6: child pair (j -> k): a_jk = A_k v_jk; flipped pair: v_kj = i v_jk, a_kj = -i a_jk (Lemma 5.1(c)).
b11, b12, b22 = sp.symbols('b11 b12 b22', real=True)
Ak = sp.Matrix([[b11, b12], [b12, b22]])
vjk = v; ajk = Ak * vjk; vkj = I2 * vjk; akj = -I2 * ajk
e6 = True
for R in Rs:
    Akp = R * Ak * R.T + H
    vjkp = R * vjk; ajkp = Akp * vjkp; vkjp = I2 * vjkp; akjp = -I2 * ajkp
    resid = sp.simplify(akjp - (R * akj + H * R * vkj))
    e6 &= sp.simplify(resid.subs(h22, -h11)) == sp.zeros(2, 1) and sp.simplify(resid.subs({h11: 1, h22: 0, h12: 0})) != sp.zeros(2, 1)
rep("E6 flipped pair vectors transport by the same rule iff tr H = 0:", e6)
# A1
c, W1, W2 = sp.symbols('c W1 W2', real=True)
def AC(c, W1, W2): return sp.eye(2) / (2 * c) + sp.Matrix([[W1, W2], [W2, -W1]]) / (2 * c)
A = AC(c, W1, W2)
Hrho = sp.Matrix([[1, 1], [1, -1]]); J = sp.Matrix([[0, 1], [1, 0]])
a1ok = all(sp.simplify(AC(c, 2 * c - W1, 2 * c - W2) - R * A * R.T - Hrho) == sp.zeros(2) for R in (I2, I2.T))
a1b = all(sp.simplify(AC(c, -W1, -W2) - R * A * R.T) == sp.zeros(2) for R in (I2, I2.T))
a1c = sp.simplify(AC(c, W1, W2 + 2 * c) - A - J) == sp.zeros(2)
rep("A1 rho: A' - R A R^T = [[1,1],[1,-1]] for R = +-90:", a1ok)
rep("A1 z -> -z: A' = R A R^T (H = 0):", a1b)
rep("A1 period w -> w + 2ci: A' - A = J:", a1c)
rep("A1 H_rho, J traceless integer:", Hrho.trace() == 0 and J.trace() == 0)
# A2
e_ = True
for R, Hh in ((I2, Hrho), (I2.T, Hrho), (sp.eye(2), J)):
    Ap = R * A * R.T + Hh
    e_ &= sp.simplify(Ap * (R * v) - (R * (A * v) + Hh * R * v)) == sp.zeros(2, 1)
rep("A2 a = A v  =>  a' = A' v' = R a + H R v:", e_)
# A3 mutants
S = sp.Matrix([[0, 1], [1, 0]])
m1 = sp.simplify(AC(c, 2 * c - W1, 2 * c - W2) - S * A * S.T)
m2 = sp.simplify(AC(c, 2 * c + W1, 2 * c + W2) - I2 * A * I2.T)
dep = lambda M: any(sp.diff(e, x) != 0 for e in M for x in (c, W1, W2))
rep("A3 mutants (reflection; w -> c(2+2i)+w) give a (c,w)-dependent difference:", dep(m1) and dep(m2))
# U1
m, zr = sp.symbols('m zr', real=True)
f = lambda x, y: m * x * y            # unit odometer up to affine: mixed difference m
u1 = True
for R, Hh in ((I2, Hrho), (I2.T, Hrho), (sp.eye(2), J)):
    Ri = R.T
    g = lambda x, y: f(*(Ri * sp.Matrix([x, y]))) + QH((x, y), Hh)
    md = sp.simplify(g(1, 1) - g(1, 0) - g(0, 1) + g(0, 0))
    Au = AC(1, 1 + 2 * zr, 2 * m)        # unit (1, 1 + 2z), Im z = m: A_12 = m
    want = (R * Au * R.T + Hh)[0, 1]
    u1 &= sp.simplify(md - want) == 0
rep("U1 unit base: transported mixed difference = A'_12 (rho both signs, period):", u1)
print("RESULT", "PASS" if ok else "FAIL")
