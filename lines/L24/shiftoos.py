r"""L24: out-of-sample test of the Diamond shift conjecture shift(D_k) = (k-1)/(8(k+1)) (LAP 12.3) on L29 records whose
periodic part is exactly the LPS Diamond k periodic part (diamondp.py). For each such record r and each other record j,
the raw saddle s of U_r - U_j and the touching lattice points within 6 of the saddle; reports -s - min p for contacts
that have a touching point which is a p-minimiser (no window on s). Usage: python3 shiftoos.py w4800_patches.json K"""
import sys, json
from fractions import Fraction as F
from collections import Counter
import diamondsg as D
path, k = sys.argv[1], int(sys.argv[2]); c = 2 * k * (k + 1)
P = json.load(open(path))['pieces']
co = lambda p: [F(x) for x in p['A']] + [F(x) for x in p['beta']] + [F(p['gamma'])]
def resid(r, row, col):
    a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
    return "%d,%d" % (rr, (col - kk * b) % dd)
def U(r, X, Y):
    a, b, cc, bx, by, g = co(r)
    return a*X*X/2 + cc*X*Y + b*Y*Y/2 + bx*X + by*Y + g + F(r['p'][resid(r, Y-1, X-1)])
def crit(r1, r2):
    a1,b1,c1,x1,y1,g1 = co(r1); a2,b2,c2,x2,y2,g2 = co(r2)
    A,B,C,Dd,E,G = (a1-a2)/2, c1-c2, (b1-b2)/2, x1-x2, y1-y2, g1-g2
    det = 4*A*C - B*B
    if det == 0: return None
    x = (-2*C*Dd + B*E)/det; y = (-2*A*E + B*Dd)/det
    return x, y, A*x*x + B*x*y + C*y*y + Dd*x + E*y + G
# LPS Diamond k periodic multiset
import subprocess
out = subprocess.run([sys.executable, "diamondp.py", path], capture_output=True, text=True).stdout
recs = [r for r in P if F(r['A'][0]) + F(r['A'][1]) - 2 == F(1, c)]
# keep records whose min p equals the Diamond min p printed by diamondp
line = [l for l in out.splitlines() if l.startswith("k=%d " % k)][0]
dmin = F(line.split("min p=")[1].split()[0])
recs = [r for r in recs if min(F(v) for v in r['p'].values()) == dmin]
print("k = %d, c = %d: %d record(s) with the Diamond periodic part (min p = %s); conjectured shift %s" % (k, c, len(recs), dmin, F(k - 1, 8 * (k + 1))))
for r in recs:
    st = Counter()
    for j in P:
        if j is r: continue
        cr = crit(r, j)
        if cr is None: continue
        x, y, s = cr
        if not (-10 < x < 10000 and -10 < y < 10000): continue
        hit = False
        for X in range(int(x) - 6, int(x) + 7):
            for Y in range(int(y) - 6, int(y) + 7):
                if X < 1 or Y < 1: continue
                if U(r, X, Y) == U(j, X, Y) and F(r['p'][resid(r, Y-1, X-1)]) == dmin: hit = True
        if hit: st["partner trace %s: -s - min p = %s" % (F(j['A'][0]) + F(j['A'][1]) - 2, -s - dmin)] += 1
    print("  record", r['A'], dict(st))
