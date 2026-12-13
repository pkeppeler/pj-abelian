"""L23 M6 (R12 F4): the Ford sec.-4 odometer restricted to [0,q]^2 is a Def. 9.3 tile odometer with the E_i as
subodometers -- the centroid and slope conditions of Def. 9.3, checked SYMBOLICALLY in (p, q, p1, q1, p2, q2) with
q = q1 + q2, p = p1 + p2, p1 q2 - p2 q1 = 1.
ERRATUM found here: Prop. 5.4 prints a(C3,C0) = -p i. Then a10 + a20 + a30 = p - p i != 0, contradicting
Lemma 5.1; and A_pq (0,-q) = (-p, 0), which is also the affine term of Lemma 4.1's rule g(x + (0,-q)) = g(x) + (-p,0).x.
So a(C3,C0) = -p. With -p i the third Lemma 5.1(b) relation fails (asserted below).
Inputs: Lemma 4.1's prescriptions (E_i placements and affine terms), Prop. 5.4 (p.fordlattice: v10 = q + q1 i,
v20 = -q + q2 i, v30 = -q i, a10 = p1 + p i, a20 = p2 - p i, a30 = -p i), Lemma 5.1 (a), (b).
slope(g_pq on [0,q]^2) = (p/2)(1 + i): from the outer-layer formula ceil(p x1 x2 / q) by telescoping (g = 0 on the
two axes, g(q, y) = p y, g(x, q) = p x) -- proved in the docstring, and asserted numerically below.
Usage: python3 annals_fordid_sym.py   (needs sympy)"""
import sympy as sp
p, q, p1, q1, p2, q2 = sp.symbols('p q p1 q1 p2 q2')
I = sp.I
sub = {q: q1 + q2, p: p1 + p2}
v10, v20, v30 = q + q1 * I, -q + q2 * I, -q * I
a10, a20, a30 = p1 + p * I, p2 - p * I, -p      # Prop. 5.4 prints a30 = -p i: typo (see below)
v21, v32, v13 = sp.symbols('v21 v32 v13'); a21, a32, a13 = sp.symbols('a21 a32 a13')
solv = sp.solve([sp.Eq(v10, v13 - I * v21), sp.Eq(v20, v21 - I * v32), sp.Eq(v21 + v32 + v13, 0)], [v21, v32, v13], dict=True)[0]
bad = sp.expand(((p1 + p * I) + (p2 - p * I) + (-p * I)).subs({p: p1 + p2}))
assert bad != 0  # the printed a30 violates sum a_i0 = 0
sola = sp.solve([sp.Eq(a10, a13 + I * a21), sp.Eq(a20, a21 + I * a32), sp.Eq(a21 + a32 + a13, 0)], [a21, a32, a13], dict=True)[0]
# check the third (b) equation is consistent
assert sp.expand(((solv[v32] - I * solv[v13]) - v30).subs({q: q1 + q2, p: p1 + p2})) == 0, 'third (b) for v'
assert sp.expand(((sola[a32] + I * sola[a13]) - a30).subs({q: q1 + q2, p: p1 + p2})) == 0, 'third (b) for a'
def c(x): return sp.expand(x.subs(sub))
off = {1: (solv[v32], sola[a32]), 2: (solv[v13], sola[a13])}
need = {}
for i in (1, 2):
    V, A = off[i]
    for sg in (1, -1):
        need[(i, sg)] = (c(sg * (V - I * V) / 2), c(sg * (A + I * A) / 2))
cent0 = (q / 2) * (1 + I); sig0 = (p / 2) * (1 + I)
E = {"E1": (q1 / 2 * (1 + I), p1 / 2 * (1 + I), 1),
     "E2": (q2 * (1 + I) + q1 / 2 * (1 + I), p1 / 2 * (1 + I) + p2 * (1 + I), 1),
     "E3": (q1 + q2 / 2 + q2 / 2 * I, p2 / 2 * (1 + I) + p1 * I, 2),
     "E4": (q2 / 2 + (q1 + q2 / 2) * I, p2 / 2 * (1 + I) + p1, 2)}
ok = True; labels = []   # M50 (R18 referee_19 sec. 2.3, F7/F8): the E -> label map must be a bijection
for nm, (ce, sl, i) in E.items():
    d = (c(ce - cent0), c(sl - sig0))
    hit = [sg for sg in (1, -1) if sp.simplify(d[0] - need[(i, sg)][0]) == 0 and sp.simplify(d[1] - need[(i, sg)][1]) == 0]
    print(nm, "= T_%d^%s" % (i, {1: "+", -1: "-"}[hit[0]]) if hit else "NO MATCH", " offset", d)
    ok &= bool(hit)
    if hit: labels.append((i, hit[0]))
ok &= sorted(labels) == [(1, -1), (1, 1), (2, -1), (2, 1)]
print("bijection E_1..E_4 -> {T_1^+-, T_2^+-}:", sorted(labels) == [(1, -1), (1, 1), (2, -1), (2, 1)])
# numeric check of the slope formula slope(g_pq) = (p/2)(1+i) on real Lemma 4.1 squares
import annals_fd as FD
from fractions import Fraction as Fr
from math import gcd
for qq in range(1, 30):
    for pp in range(0, qq + 1):
        if gcd(pp, qq) != 1: continue
        g = FD.ford_square(pp, qq)
        sx = sum(g[(x + 1, y)] - g[(x, y)] + g[(x + 1, y + 1)] - g[(x, y + 1)] for x in range(qq) for y in range(qq))
        sy = sum(g[(x, y + 1)] - g[(x, y)] + g[(x + 1, y + 1)] - g[(x + 1, y)] for x in range(qq) for y in range(qq))
        assert Fr(sx, 2 * qq * qq) == Fr(pp, 2) and Fr(sy, 2 * qq * qq) == Fr(pp, 2), (pp, qq)
print("slope(g_pq) = (p/2)(1+i): numeric check q < 30 PASS")
print("RESULT", "PASS: Lemma 4.1's E_1..E_4 satisfy Def. 9.3's centroid and slope conditions identically" if ok else "FAIL")
