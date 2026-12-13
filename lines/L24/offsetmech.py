r"""L24: the envelope offset shift (L31 RECURSION.md 2.7, shift_table.md) -- the contact mechanism, on L29's true-patch
records. For every record r with nonzero periodic part p and every exact-quadratic record j (p = 0) whose raw saddle
value s of U_r - U_j lies in L31's window (-3/2, 1/2): shift := -s - min p (L31's definition). Test: some lattice point
x* within 8 of the saddle point where U_r(x*) = U_j(x*) (a touching point) has p_r(x*) = min p AND
D(x*) - s = shift, where D = the quadratic+affine difference (so D(x*) - s = 1/2 (x* - x_c)^T H_D (x* - x_c)).
Also reports nmin = the number of residues attaining min p, per trace.
Usage: python3 offsetmech.py path/to/w4800_patches.json   (git show origin/claude/line-L29-pieces:lines/L29/data/...)"""
import json, sys
from fractions import Fraction as F
from collections import Counter, defaultdict
d = json.load(open(sys.argv[1])); P = d['pieces']
co = lambda p: [F(x) for x in p['A']] + [F(x) for x in p['beta']] + [F(p['gamma'])]
def resid(r, row, col):
    a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
    return "%d,%d" % (rr, (col - kk * b) % dd)
def U(r, X, Y):
    a, b, c, bx, by, g = co(r)
    return a*X*X/2 + c*X*Y + b*Y*Y/2 + bx*X + by*Y + g + F(r['p'][resid(r, Y-1, X-1)])
def crit(i, j):
    a1,b1,c1,x1,y1,g1 = co(P[i]); a2,b2,c2,x2,y2,g2 = co(P[j])
    A,B,C,Dd,E,G = (a1-a2)/2, c1-c2, (b1-b2)/2, x1-x2, y1-y2, g1-g2
    det = 4*A*C - B*B
    if det == 0: return None
    x = (-2*C*Dd + B*E)/det; y = (-2*A*E + B*Dd)/det
    return x, y, A*x*x + B*x*y + C*y*y + Dd*x + E*y + G, (A, B, C)
pmin = {i: min(F(v) for v in p['p'].values()) for i, p in enumerate(P)}
nmin = {i: sum(1 for v in p['p'].values() if F(v) == pmin[i]) for i, p in enumerate(P)}
q1 = [i for i, p in enumerate(P) if all(F(v) == 0 for v in p['p'].values())]
st = Counter(); fam = defaultdict(Counter)
for r, pr in enumerate(P):
    if r in q1: continue
    a, b, c = [F(x) for x in pr['A']]; tr = a + b - 2
    for j in q1:
        cr = crit(r, j)
        if cr is None: continue
        x, y, s, (A, B, C) = cr
        if not (F(-3, 2) < s < F(1, 2)): continue
        shift = -s - pmin[r]
        touch = []
        R = 8
        for X in range(int(x) - R, int(x) + R + 1):
            for Y in range(int(y) - R, int(y) + R + 1):
                if X < 1 or Y < 1: continue
                if U(P[r], X, Y) == U(P[j], X, Y):
                    dx, dy = X - x, Y - y
                    touch.append((A*dx*dx + B*dx*dy + C*dy*dy, F(pr['p'][resid(pr, Y-1, X-1)]) - pmin[r], (dx, dy)))
        # mechanism: some touching point is a p-minimiser with D - s = shift
        ok = any(dv == shift and pp == 0 for (dv, pp, _) in touch)
        st["contacts: a touching lattice point is a p-minimiser with D(x*) - s = shift: %s" % ok] += 1
        fam[(tr, str(pr['A']))]["ok" if ok else "no"] += 1
        fam[(tr, str(pr['A']))]["nmin=%d" % nmin[r]] += 1
        if not ok and st["printed"] < 4:
            st["printed"] += 1
            print("  counterexample", pr['A'], "shift", shift, "touch", sorted(touch, key=lambda t: abs(t[0]))[:5])
for k, v in sorted(st.items()): print(k, v)
bytr = defaultdict(Counter)
for (tr, A), cnt in fam.items():
    for kk, vv in cnt.items(): bytr[tr][kk] += vv
for tr in sorted(bytr, reverse=True): print(" trace", tr, dict(bytr[tr]))
