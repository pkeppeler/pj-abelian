r"""L24 (LAP 13.4): Diamond analogue of Corollary B, machine-proved (z3, nonlinear integer arithmetic, all k >= 2).
psi = g_k - Q_k - l.x on T_k (Lemma 4.5 closed form), Q_k = x^T A_k x / 2, A_k = 1/2 [[k/(k+1), 1], [1, (1-k)/k]],
l = (0, -1/2) (forced by the rules; checked numerically for k <= 8 in this script). Claims, multiplied by 4k(k+1):
 M1  psi(x) >= -k/(4(k+1)) for every x in T_k;
 M2  equality only at (1,0), (-1,0), (1,2k), (-1,2k), (k,k), (-k,k): two classes mod L_k, [(1,0)] and [(-1,0)].
Cases: sign of x1, parity of x1 - x2 (floor((x1-x2)^2/4) = ((x1-x2)^2 - par)/4).
Usage: python3 diamondmin.py"""
import z3
from fractions import Fraction as F
import diamondsg as D
ok = True
# numeric check of l = (0, -1/2) for k <= 8
for k in range(2, 9):
    A = [[F(k, 2*(k+1)), F(1, 2)], [F(1, 2), F(1-k, 2*k)]]
    Q = lambda x: (A[0][0]*x[0]*x[0] + 2*A[0][1]*x[0]*x[1] + A[1][1]*x[1]*x[1]) / 2
    g = lambda x: D.g(k, x)[0]
    psi = lambda x: g(x) - Q(x) + F(x[1], 2)
    for v in ((0, -2*k), (k+1, k)):
        for x in ((0, k), (1, 3), (-2, k)):
            ok &= psi((x[0]+v[0], x[1]+v[1])) == psi(x)
print("l = (0, -1/2) makes psi L_k-periodic (k <= 8, numeric):", ok)
import sympy as sp
K, X1, X2 = sp.symbols('K X1 X2')
QQ = lambda a, b: (K/(2*(K+1))*a*a + 2*sp.Rational(1, 2)*a*b + (1-K)/(2*K)*b*b) / 2
for (v, av, bv) in (((0, -2*K), (-K, K-1), -K*(K-2)), ((K+1, K), (K, 1), K*(K+1)/2), ((-K-1, K), (0, -K), -K*(K+1)/2)):
    diff = av[0]*X1 + av[1]*X2 + bv - (QQ(X1+v[0], X2+v[1]) - QQ(X1, X2)) + sp.Rational(1, 2)*v[1]
    ok &= sp.simplify(diff) == 0
print("l = (0, -1/2): psi(x+v) = psi(x) for the three Lemma 4.5 rules, identically in (x, k) (sympy):", ok)
k, x1, x2 = z3.Ints("k x1 x2")
def inT(x):
    a, b = z3.If(x[0] >= 0, x[0], -x[0]), z3.If(x[1] - k >= 0, x[1] - k, k - x[1])
    return z3.And(a <= k, b <= k, a + b - 1 <= k)
res = []
for sg in (1, -1):
    for par in (0, 1):
        a = sg * x1          # |x1| on this case
        d = x1 - x2
        # 4k(k+1) psi = 4k(k+1)[a(a-1)/2 - (d^2 - par)/4] - [k^2 x1^2 + 2k(k+1) x1 x2 + (1-k)(k+1) x2^2]/... computed below
        # Q * 4k(k+1) = k^2 x1^2 + 2k(k+1) x1 x2 + (1 - k)(k + 1) x2^2 ... (from A_k / 2 times 4k(k+1))
        S = 2*k*(k+1)*a*(a-1) - k*(k+1)*(d*d - par) - (k*k*x1*x1 + 2*k*(k+1)*x1*x2 + (1-k)*(k+1)*x2*x2) / 2 * 1 + 2*k*(k+1)*x2
        # careful: Q = (A11 x1^2 + 2 A12 x1 x2 + A22 x2^2)/2 with A11 = k/(2(k+1)), A12 = 1/2, A22 = (1-k)/(2k)
        # 4k(k+1) Q = k^2 x1^2 + 2k(k+1) x1 x2 + (1-k)(k+1) x2^2 ... times 1/... verify: 4k(k+1) * A11/2 x1^2 = k^2 x1^2 ok;
        # 4k(k+1)*A12 x1x2 = 2k(k+1) x1 x2 ok; 4k(k+1)*A22/2 x2^2 = (1-k)(k+1) x2^2 ok.
        S = 2*k*(k+1)*a*(a-1) - k*(k+1)*(d*d - par) - (k*k*x1*x1 + 2*k*(k+1)*x1*x2 + (1-k)*(k+1)*x2*x2) + 2*k*(k+1)*x2
        base = [k >= 2, inT((x1, x2)), sg*x1 >= 0, (d % 2) == par]
        s = z3.Solver(); s.set("timeout", 120000); s.add(*base, S < -k*k)     # 4k(k+1) * (-k/(4(k+1))) = -k^2
        r1 = s.check()
        eqpts = z3.Or(*[z3.And(x1 == a_, x2 == b_) for (a_, b_) in ((1, 0), (-1, 0))] +
                      [z3.And(x1 == 1, x2 == 2*k), z3.And(x1 == -1, x2 == 2*k), z3.And(x1 == k, x2 == k), z3.And(x1 == -k, x2 == k)])
        s2 = z3.Solver(); s2.set("timeout", 120000); s2.add(*base, S == -k*k, z3.Not(eqpts))
        r2 = s2.check()
        s3 = z3.Solver(); s3.add(*base, S == -k*k); r3 = s3.check()
        res.append((sg, par, str(r1), str(r2)))
        ok &= r1 == z3.unsat and r2 == z3.unsat
        print("  case sign x1 %+d, parity %d: M1 counterexample? %s   M2 other equality point? %s   equality realised? %s" % (sg, par, r1, r2, r3))
print("RESULT", "PASS" if ok else "FAIL (or unknown)")
