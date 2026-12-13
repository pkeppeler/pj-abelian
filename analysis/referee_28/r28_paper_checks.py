"""R27 (referee_28) sec. 2 checks, own code, sympy.  Usage: python3 -I r28_paper_checks.py
P1  Lemma 4.1's three rules have linear part a = A_pq v (p1 q - q1 p = 1, p2 q - q2 p = -1), all p, q.
P2  Lemma 4.5's three rules have a = A_k v, all k.
P3  Prop. 5.4 as printed: a(C3,C0) = -p i != A v30 = -p; the printed a's do not sum to 0.
P4  For a right-line Ford circle (q >= 2) no grid symmetry S (8 of them) and no left-line Ford circle C' of the same
    q gives A_C - S A_C' S^T = 0: an affine-only FD-ID is impossible there (FIX 2).  Units (q = 1): possible.
P5  Unit base: with the printed value m = Im(z)/2 the rho-transported unit odometer is NOT the unit odometer of rho U;
    with m = Im z it is (FIX 4).
A_C = I/(2c) + (1/2) M(w/c), M(x + iy) = [[x, y], [y, -x]]  (Annals: a_i0 = v/(2c) + (z0/2) conj v)."""
import sympy as sp
ok = True
def AC(c, w1, w2):
    return sp.Matrix([[(1 + w1) / (2 * c), w2 / (2 * c)], [w2 / (2 * c), (1 - w1) / (2 * c)]]) if c != 0 else None
def AC_(c, w1, w2):  # general c
    return sp.Matrix([[sp.Rational(1, 2) / c + w1 / (2 * c), w2 / (2 * c)], [w2 / (2 * c), sp.Rational(1, 2) / c - w1 / (2 * c)]])
p, q, p1, q1, p2, q2, k = sp.symbols('p q p1 q1 p2 q2 k', positive=True)
# P1: Ford C_pq = (q^2, 1 + 2pq i); p1 = (1 + p q1)/q, p2 = (p q2 - 1)/q
A = AC_(q**2, 1, 2 * p * q)
P1v = {"(0,-q)": ((0, -q), (-p, 0)), "(q,q1)": ((q, q1), ((1 + p * q1) / q, p)), "(-q,q2)": ((-q, q2), ((p * q2 - 1) / q, -p))}
r1 = all(sp.simplify(A * sp.Matrix(v) - sp.Matrix(a)) == sp.zeros(2, 1) for v, a in P1v.values())
print("P1 Lemma 4.1 rules: a = A_pq v for all three generators:", r1); ok &= r1
# P2: Diamond C_k = (2k(k+1), 2k^2-1 + 2k(k+1) i)
A = AC_(2 * k * (k + 1), 2 * k**2 - 1, 2 * k * (k + 1))
P2v = [((0, -2 * k), (-k, k - 1)), ((k + 1, k), (k, 1)), ((-k - 1, k), (0, -k))]
r2 = all(sp.simplify(A * sp.Matrix(v) - sp.Matrix(a)) == sp.zeros(2, 1) for v, a in P2v)
print("P2 Lemma 4.5 rules: a = A_k v for all three generators:", r2); ok &= r2
# P3
A = AC_(q**2, 1, 2 * p * q)
Av30 = sp.simplify(A * sp.Matrix([0, -q]))
printed = [(p1, p), (p2, -p), (0, -p)]          # p1 + p i, p2 - p i, -p i
s = [sp.simplify(sum(x[j] for x in printed).subs({p1: (1 + p * q1) / q, p2: (p * q2 - 1) / q, q1: q - q2})) for j in (0, 1)]
r3 = list(Av30) == [-p, 0] and s != [0, 0]
print("P3 Prop 5.4: A v30 =", list(Av30), "(so a30 = -p, printed -p i); printed a-sum =", s, ":", r3); ok &= r3
# P4
SYM = [sp.Matrix(m) for m in ([[1,0],[0,1]], [[0,-1],[1,0]], [[-1,0],[0,-1]], [[0,1],[-1,0]],
                              [[1,0],[0,-1]], [[-1,0],[0,1]], [[0,1],[1,0]], [[0,-1],[-1,0]])]
y, yp = sp.symbols('y yp', real=True)
r4 = True; r4u = False
for qq in (1, 2, 3, 5):
    c = qq**2
    Ar = AC_(c, 2 * c - 1, y * c)       # right-line Ford: centre (2 - 1/c, y)
    Al = AC_(c, 1, yp * c)              # left-line Ford: centre (1/c, yp)
    for S in SYM:
        D = Ar - S * Al * S.T
        sol = sp.solve([D[0, 0], D[0, 1], D[1, 1]], [y, yp], dict=True)
        if qq >= 2 and sol: r4 = False
        if qq == 1 and sol: r4u = True
print("P4 right-line Ford q>=2: no grid symmetry gives H = 0:", r4, "; q = 1 (units): some does:", r4u); ok &= r4 and r4u
# P5: unit U = (1, 1 + 2z), z = zr + i zi; rho U = (1, c(2+2i) - w) = (1, 1 + 2 z'), z' = i - z.  R = 90 deg rotation.
zi = sp.symbols('zi', integer=True)
for lab, m_of in (("printed Im(z)/2", lambda t: t / 2), ("corrected Im z", lambda t: t)):
    m = m_of(zi)                         # mixed difference of the unit odometer of U
    m_rot = -m                           # f o R^-1 on the rotated square: mixed difference changes sign (R = +-90)
    m_tr = m_rot + 1                     # + Q_H, H_12 = 1
    want = m_of(1 - zi)                  # Im z' = 1 - Im z
    good = sp.simplify(m_tr - want) == 0
    print("P5 unit base, %s: transported mixed diff %s, required %s: %s" % (lab, m_tr, want, good))
    ok &= (good if lab.startswith("corrected") else not good)
print("RESULT", "PASS" if ok else "FAIL")
