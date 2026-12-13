r"""L24: the shift law on L29 contacts (LAP 12.5). For each regular contact (family record r, exact partner j, raw saddle s
in L31 window), compare shift = -s - min p with the smallest NONNEGATIVE excess D(m) - s = 1/2 (m - x_c)^T H_D (m - x_c)
over p-minimisers m within 8 of the saddle point x_c; also tabulates x_c mod 1. Usage: python3 shiftlaw.py w4800_patches.json"""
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
q1 = [i for i, p in enumerate(P) if all(F(v) == 0 for v in p['p'].values())]
fr = lambda t: t - (t.numerator // t.denominator)
st = Counter(); bytr = defaultdict(Counter)
for r, pr in enumerate(P):
    if r in q1: continue
    a, b, c = [F(x) for x in pr['A']]; tr = a + b - 2
    if tr == 0 or tr == F(1, 49): continue
    for j in q1:
        cr = crit(r, j)
        if cr is None: continue
        x, y, s, (A, B, C) = cr
        if not (F(-3, 2) < s < F(1, 2)): continue
        shift = -s - pmin[r]
        # all p-minimisers within radius R of the saddle, with their quadratic excess
        R = 8; exc = []
        for X in range(int(x) - R, int(x) + R + 1):
            for Y in range(int(y) - R, int(y) + R + 1):
                if X < 1 or Y < 1: continue
                if F(pr['p'][resid(pr, Y-1, X-1)]) == pmin[r]:
                    dx, dy = X - x, Y - y
                    exc.append(A*dx*dx + B*dx*dy + C*dy*dy)
        pos = [e for e in exc if e >= 0]
        cand = min(pos) if pos else None
        st["shift = smallest NONNEGATIVE excess D(m) - s over p-minimisers m near the saddle: %s" % (cand == shift)] += 1
        st["saddle point mod 1: %s" % ((fr(x), fr(y)),)] += 1
        bytr[tr][cand == shift] += 1
for k in sorted(st, key=str): print(k, st[k])
for tr in sorted(bytr, reverse=True): print("  trace", tr, dict(bytr[tr]))
