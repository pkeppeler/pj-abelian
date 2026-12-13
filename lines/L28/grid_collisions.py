"""Grid side: collisions showing that L15 contact points are not given by any rule
    z = N( L z_cont(A_i, A_j) + F(A_i, A_j, W mod m) ),   N = nearest point of (1/2 Z)^2 (any tie-break),
with F arbitrary. In the continuum the Hessian pair (A_i, A_j) fixes the contact and its whole neighbourhood at every
radius (each circle of the packing occurs once in the quarter), so a W-independent local rule of ANY radius r in the
continuum data, plus W mod m, is of this form. Collision: same pair, same W mod m, offsets z - L z_cont differing by
> 1/2 in a coordinate (then no F works: both offsets lie in F + [-1/4, 1/4]^2).
Inputs (read-only): lines/L15/results/contacts.csv.gz (exact half-integer z from verified identities), L10 closed-form
continuum pieces (lines/L10/l10core.py, via lines/L15/continuum.py) for z_cont: FLOAT, so this is [measured] with a
float margin: we only use collisions whose offset difference is >= 1 (float error is < 1e-6 cells here).
Restricted to P/Y pieces, pairs with exactly one recorded contact at that W, |offset| <= 6 at both widths.
usage: python3 grid_collisions.py"""
import os, sys, gzip, csv, collections
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'L15')); sys.path.insert(0, os.path.join(HERE, '..', 'L10'))
from continuum import lookup          # noqa: E402
from l10core import gap as cgap       # noqa: E402

rows = list(csv.DictReader(gzip.open(os.path.join(HERE, '..', 'L15', 'results', 'contacts.csv.gz'), 'rt')))
cache = {}; inst = []
for r in rows:
    Ai = tuple(Fr(x) for x in r['A_i'].split()); Aj = tuple(Fr(x) for x in r['A_j'].split())
    if (Ai, Aj) not in cache:
        li, lj = lookup(Ai), lookup(Aj)
        v = None
        if len(li) == 1 and len(lj) == 1 and li[0][0][0] in 'PY' and lj[0][0][0] in 'PY':
            try: v = (li[0][0], lj[0][0], cgap(li[0][1], lj[0][1])[0])
            except Exception: v = None
        cache[(Ai, Aj)] = v
    v = cache[(Ai, Aj)]
    if v is None: continue
    W = int(r['W']); L = W + 1
    inst.append((v[0], v[1], W, Fr(r['z_x']), Fr(r['z_y']), float(Fr(r['z_x'])) - L * v[2][0], float(Fr(r['z_y'])) - L * v[2][1]))
cnt = collections.Counter((a, b, W) for a, b, W, *_ in inst)
by = collections.defaultdict(list)
for a, b, W, zx, zy, dx, dy in inst:
    if cnt[(a, b, W)] == 1 and max(abs(dx), abs(dy)) <= 6:
        by[(a, b)].append((W, zx, zy, dx, dy))
print('instances used: %d (pairs %d, widths %s)' % (sum(map(len, by.values())), len(by), sorted({x[0] for v in by.values() for x in v})))
for m in list(range(1, 13)) + [60, 120, 600, 1200, 2400, 4800]:
    best = None; n = 0
    for k, v in by.items():
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                W1, zx1, zy1, x1, y1 = v[i]; W2, zx2, zy2, x2, y2 = v[j]
                if W1 == W2 or (W1 - W2) % m: continue
                d = max(abs(x1 - x2), abs(y1 - y2))
                if d >= 1:
                    n += 1
                    sc = max(abs(x1), abs(y1), abs(x2), abs(y2))
                    if best is None or sc < best[0]:
                        best = (sc, k, (W1, str(zx1), str(zy1), round(x1, 3), round(y1, 3)), (W2, str(zx2), str(zy2), round(x2, 3), round(y2, 3)))
    print('m = %4d: %4d collisions (offset difference >= 1).%s' % (m, n, '' if not best else
          ' Example %s: W=%d z=(%s,%s) offset (%.3f,%.3f) | W=%d z=(%s,%s) offset (%.3f,%.3f)' % ((best[1],) + best[2] + best[3])))
