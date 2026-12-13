r"""L24 (LAP 13.9): how wall touching propagates along zero-saddle contacts between wall records.
Part 1 (sympy, proved): for two records with U_XX = 2 (so D = E_i - E_j has no X^2 term), D = B X (Y - Y_c) + d(Y) with
  Y_c = -(beta_x,i - beta_x,j)/B and d(Y) = D(0, Y) = E_i(0,Y) - E_j(0,Y); the saddle value of D is d(Y_c). So
  ZERO SADDLE <=> the two wall parabolas E_i(0,.), E_j(0,.) meet at the cross row Y = Y_c.
  Given min E_i(0,.) = -1/8 (i touches), min E_j(0,.) = -1/8 (j touches) <=> Y_c is a point where two parabolas with the
  prescribed minima -1/8 meet; for equal leading coefficients this is the midpoint of the two wall vertices.
Part 2 (data): for every pair of wall records with a zero envelope saddle (o = min p + shift, L31 convention for
  Ford/ladder: shift 0), check (H1) zero saddle, (H2) both touch the wall (min E(0,.) = -1/8), (H3) the cross row
  Y_c lies at the equal-minimum intersection (midpoint when leading coefficients agree).
Usage: python3 wallchain.py w4800_patches.json"""
import sys, json
import sympy as sp
from fractions import Fraction as F
from collections import Counter
# Part 1
X, Y, B, C, dX, dY, G = sp.symbols('X Y B C dX dY G')
D = B*X*Y + C*Y**2 + dX*X + dY*Y + G
Yc = -dX/B; Xc = -(2*C*Yc + dY)/B
ok1 = sp.simplify(sp.diff(D, X).subs({X: Xc, Y: Yc})) == 0 and sp.simplify(sp.diff(D, Y).subs({X: Xc, Y: Yc})) == 0
ok1 &= sp.simplify(D.subs({X: Xc, Y: Yc}) - D.subs({X: 0, Y: Yc})) == 0
print("Part 1: saddle value of D = D(0, Y_c) = d(Y_c), Y_c = -dX/B (sympy):", ok1)
# Part 2
P = json.load(open(sys.argv[1]))['pieces']
co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
wall = [i for i, r in enumerate(P) if F(r['A'][0]) == 2 and r['bbox_rowcol'][2] <= 30]
pmin = {i: min(F(v) for v in P[i]['p'].values()) for i in wall}
def Ewall(i):
    a, b, c, bx, by, g = co(P[i]); return b, by, g + pmin[i]
def wmin(i):
    b, by, g = Ewall(i); y = -by / b; return b * y * y / 2 + by * y + g, y
st = Counter()
for ii, i in enumerate(wall):
    for j in wall[ii + 1:]:
        a1, b1, c1, x1, y1, g1 = co(P[i]); a2, b2, c2, x2, y2, g2 = co(P[j])
        Bm = c1 - c2
        if Bm == 0: continue
        Cc = (b1 - b2) / 2; dXv = x1 - x2; dYv = y1 - y2; Gv = (g1 + pmin[i]) - (g2 + pmin[j])
        Ycv = -dXv / Bm
        sad = Cc * Ycv * Ycv + dYv * Ycv + Gv
        if sad != 0: continue
        mi, vi = wmin(i); mj, vj = wmin(j)
        h2 = mi == F(-1, 8) and mj == F(-1, 8)
        if b1 == b2: h3 = Ycv == (vi + vj) / 2
        else: h3 = None
        st[("H1 zero saddle", "H2 both touch: %s" % h2, "H3 midpoint (equal leading coeff): %s" % h3)] += 1
for k, v in sorted(st.items(), key=str): print(v, k)
# Part 3: is the zero-saddle graph on wall records connected to a q = 1 base (a ladder record, p = 0)?
adj = {i: set() for i in wall}
for ii, i in enumerate(wall):
    for j in wall[ii + 1:]:
        a1, b1, c1, x1, y1, g1 = co(P[i]); a2, b2, c2, x2, y2, g2 = co(P[j])
        Bm = c1 - c2
        if Bm == 0: continue
        Ycv = -(x1 - x2) / Bm
        if (b1 - b2) / 2 * Ycv * Ycv + (y1 - y2) * Ycv + (g1 + pmin[i]) - (g2 + pmin[j]) == 0: adj[i].add(j); adj[j].add(i)
seen = set(); comps = []
for s in wall:
    if s in seen: continue
    comp = {s}; stack = [s]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in comp: comp.add(w); stack.append(w)
    seen |= comp; comps.append(comp)
isq1 = lambda i: all(F(v) == 0 for v in P[i]['p'].values())
print("Part 3: wall records %d; zero-saddle components %d; sizes %s; components containing a ladder (q = 1) record: %d; isolated records: %d" % (
    len(wall), len(comps), sorted(len(c) for c in comps)[-5:], sum(1 for c in comps if any(isq1(i) for i in c)), sum(1 for c in comps if len(c) == 1)))
