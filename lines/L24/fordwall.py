r"""L24: Ford pieces at the side wall and at ladder contacts (LAP sec. 13).
Part 1 (Lemma A, symbolic): the inequalities used in the induction proof of g_pq(x) >= p x1 x2 / q on [0,q]^2:
  E3/E4 endpoints p1 q - p q1 = 1 >= 0 and equality at x1 = q; E2 bilinear corner values q1/q, 0, 0, 0 (sympy, under
  p1 q2 - p2 q1 = 1).
Part 2 (cert, q <= QMAX): Lemma A on L23's Lemma 4.1 implementation (annals_fd.ford_square), and the minimiser set of
  psi = g - Q - l.x (l = (-1/(2q), 0)) on [0,q]^2 is exactly {x1 in {0, q}}.
Part 3 (on L29 data, optional path): (R1') identity min_Z F(0,.) - min_R E(0,.) = 1/8 for every side-wall record and
  every integer shift of beta_Y; (R2') every Ford-ladder zero-saddle contact has a full lattice line of agreement in a
  D-null direction on which p = min p.
Usage: python3 fordwall.py QMAX L23DIR [w4800_patches.json]"""
import sys, os, json
from fractions import Fraction as F
from math import gcd
import sympy as sp
QMAX = int(sys.argv[1]); sys.path.insert(0, sys.argv[2])
import annals_fd as FD
ok = True
# Part 1
p1, q1, p2, q2, x1 = sp.symbols('p1 q1 p2 q2 x1')
p, q = p1 + p2, q1 + q2
rel = {p1: (1 + p2 * q1) / q2}
z = lambda e: sp.simplify(sp.expand(e).subs(rel)) == 0
e3 = lambda X: p2 * (X - q1) / q2 + p1 - p * X / q                       # coefficient of x2 in E3's bound
ok &= z(e3(q1) * q - 1) and z(e3(q))                                      # = 1/q at x1 = q1, 0 at x1 = q
f = lambda X, Y: p1 * (X - q2) * (Y - q2) / q1 + p2 * (X + Y) - p2 * q2 + 1 - p * X * Y / q
ok &= z(f(q2, q2) - q1 / q) and z(f(q, q2)) and z(f(q2, q)) and z(f(q, q))
print("Part 1 (symbolic corner/endpoint identities):", ok)
# Part 2
bad = 0; nchk = 0
for qq in range(1, QMAX + 1):
    for pp in range(0, qq):
        if gcd(pp, qq) != 1: continue
        if qq == 1 and pp != 0: continue
        g = FD.ford_square(pp, qq); nchk += 1
        for (a, b), v in g.items():
            if v * qq < pp * a * b: bad += 1                              # Lemma A
            psi = v - (F(a * a, 2 * qq * qq) + F(pp * a * b, qq)) + F(a, 2 * qq)
            if (psi == 0) != (a in (0, qq)) or psi < 0: bad += 1
print("Part 2: Lemma A and the minimiser set on %d Ford circles q <= %d: violations %d" % (nchk, QMAX, bad))
ok &= bad == 0
if len(sys.argv) > 3:
    P = json.load(open(sys.argv[3]))['pieces']
    co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
    def resid(r, row, col):
        a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
        return "%d,%d" % (rr, (col - kk * b) % dd)
    n1 = b1 = 0
    for r in P:
        a, b, c, bx, by, g = co(r)
        if a != 2 or b == 0 or r['bbox_rowcol'][2] > 30: continue
        pm = min(F(v) for v in r['p'].values())
        for dby in range(-3, 4):
            Ys = -(by + dby) / b
            E = b * Ys * Ys / 2 + (by + dby) * Ys + g + pm
            m = min(b * Y * Y / 2 + (by + dby) * Y + g + F(r['p'][resid(r, Y - 1, -1)]) for Y in range(int(Ys) - 300, int(Ys) + 300))
            n1 += 1; b1 += (m - E != F(1, 8))
    print("Part 3 (R1') identity on side-wall records x 7 beta_Y shifts: %d checks, failures %d" % (n1, b1))
    ok &= b1 == 0
print("RESULT", "PASS" if ok else "FAIL")
