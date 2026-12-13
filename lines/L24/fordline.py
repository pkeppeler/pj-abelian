r"""L24 (LAP 13.3): at every Ford-ladder zero-saddle contact (L29 records, trace 1/q^2, q >= 2; exact partner with p = 0;
s + min p = 0), look for a lattice line through a touching point along which U_r = U_j at 13 consecutive points; report
its direction, whether it is D-null, and whether p is constant on it. Usage: python3 fordline.py w4800_patches.json"""
import json, sys
from fractions import Fraction as F
from collections import Counter
d = json.load(open(sys.argv[1])); P = d['pieces']
co = lambda p: [F(x) for x in p['A']] + [F(x) for x in p['beta']] + [F(p['gamma'])]
def resid(r, row, col):
    a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
    return "%d,%d" % (rr, (col - kk * b) % dd)
def U(r, X, Y):
    a, b, c, bx, by, g = co(r)
    return a*X*X/2 + c*X*Y + b*Y*Y/2 + bx*X + by*Y + g + F(r['p'][resid(r, Y-1, X-1)])
def crit(r1, r2):
    a1,b1,c1,x1,y1,g1 = co(r1); a2,b2,c2,x2,y2,g2 = co(r2)
    A,B,C,Dd,E,G = (a1-a2)/2, c1-c2, (b1-b2)/2, x1-x2, y1-y2, g1-g2
    det = 4*A*C - B*B
    if det == 0: return None
    x = (-2*C*Dd + B*E)/det; y = (-2*A*E + B*Dd)/det
    return x, y, A*x*x + B*x*y + C*y*y + Dd*x + E*y + G, (A, B, C)
pmin = [min(F(v) for v in p['p'].values()) for p in P]
q1 = [i for i, p in enumerate(P) if all(F(v) == 0 for v in p['p'].values())]
st = Counter()
DIRS = [(dx, dy) for dx in range(-6, 7) for dy in range(0, 7) if (dy > 0 or dx > 0) and __import__('math').gcd(dx, dy) == 1]
for r, pr in enumerate(P):
    a, b, c = [F(x) for x in pr['A']]; tr = a + b - 2
    if tr <= 0 or not (1 / tr).denominator == 1: continue
    cc = int(1 / tr); qq = int(round(cc ** 0.5)); qq = qq if qq * qq == cc else None
    if not qq or qq == 1: continue          # Ford families only (trace 1/q^2), q >= 2
    for j in q1:
        cr = crit(pr, P[j])
        if cr is None: continue
        x, y, s, (A, B, C) = cr
        if s + pmin[r] != 0: continue       # zero-saddle contact (shift 0)
        # find lattice lines through touching minimiser points along which U_r - U_j vanishes (>= 5 consecutive points)
        best = None
        for X in range(int(x) - 4, int(x) + 5):
            for Y in range(int(y) - 4, int(y) + 5):
                if X < 1 or Y < 1 or U(pr, X, Y) != U(P[j], X, Y): continue
                for (dx, dy) in DIRS:
                    n = 0
                    for t in range(-6, 7):
                        XX, YY = X + t*dx, Y + t*dy
                        if XX >= 1 and YY >= 1 and U(pr, XX, YY) == U(P[j], XX, YY): n += 1
                    if n == 13:
                        null = A*dx*dx + B*dx*dy + C*dy*dy == 0
                        # Ford minimiser line direction: p constant along it
                        pconst = len({F(pr['p'][resid(pr, YY-1, XX-1)]) for t in range(-6, 7) for XX, YY in [(X+t*dx, Y+t*dy)] if XX >= 1 and YY >= 1}) == 1
                        best = (dx, dy, null, pconst)
        st[("Ford q=%d - ladder zero-saddle contact" % qq, "full line of agreement through a touching point (dir, D-null, p const on it)", best)] += 1
for k, v in sorted(st.items(), key=str): print(v, k)
