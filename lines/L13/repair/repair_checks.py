"""L13 Route A: exhaustive tests of candidate lemmas for interior finite rigidity of the Ford odometers g_pq
(LPS Annals sec. 4.2). Each candidate is tested on all Ford tiles 0 <= p < q < QMAX (and staircases with n copies);
for each we print PASS or the smallest counterexample. Exact integer arithmetic (uses ../ford_odometer_cert.py).
Usage: python3 repair_checks.py [QMAX=24]      Log: repair_checks.log
Candidates (see C1a_repair.md):
  C0  interior rigidity itself (sanity)                         C1  min representation g = min of the four parent pieces
  F1  Annals Prop 4.3 Claim (boundary points allowed)            F2  corner-L hold (top-right L of length >= 2 held)
  F3  stage-A by subtile (hold int E_2 + its boundary L)          S   staircase burning S(Q,d,n), n = 1..3
  H   hold-singles lemma in staircases                            I   interface lemma (hold singles + overlapping family)
  N   'network first' in staircases                              LL  local Laplacian rule k -> {1,0,-2} in staircases
"""
import os, sys, importlib.util, io, contextlib
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
QMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 24
_argv = sys.argv; sys.argv = ['x', '1']
_flog = os.path.join(HERE, '..', 'ford_odometer_cert.log'); _saved = open(_flog).read()   # the import rewrites it
spec = importlib.util.spec_from_file_location('fc', os.path.join(HERE, '..', 'ford_odometer_cert.py'))
with contextlib.redirect_stdout(io.StringIO()):
    fc = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(fc)
    except SystemExit: pass
sys.argv = _argv
open(_flog, 'w').write(_saved)
# ford_odometer_cert.py rewrites its log on import with Q=1; restore by not touching: we write ours separately
out = open(os.path.join(HERE, 'repair_checks.log'), 'w')
def log(*a):
    t = ' '.join(str(v) for v in a); print(t); out.write(t + '\n'); out.flush()
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def odo(P, Q):
    o = fc.Odo(P % Q, Q); k = (P - P % Q) // Q
    return lambda x: o(x) + k * x[0] * x[1]
def parents(P, Q):
    (p1, q1), (p2, q2) = fc.parents(P % Q, Q); k = (P - P % Q) // Q
    return (p1 + k * q1, q1), (p2 + k * q2, q2)
def burn(lap, region, held=frozenset(), alive_extra=frozenset()):
    """Dhar burning of region minus held; held (and alive_extra) points never burn. Returns the unburnt rest."""
    Y = set(region) - set(held); alive = set(region) | set(held) | set(alive_extra); ch = True
    while ch:
        ch = False
        for x in list(Y):
            nb = sum((x[0] + d[0], x[1] + d[1]) in alive for d in N4)
            if lap[x] - (nb - 4) > 1: Y.discard(x); alive.discard(x); ch = True
    return Y
def box(b): return {(a, c) for a in range(b[0], b[1] + 1) for c in range(b[2], b[3] + 1)}
def interior(S): return {x for x in S if all((x[0] + d[0], x[1] + d[1]) in S for d in N4)}
def inbox(x, b): return b[0] <= x[0] <= b[1] and b[2] <= x[1] <= b[3]
def onbd(x, b): return inbox(x, b) and (x[0] in (b[0], b[1]) or x[1] in (b[2], b[3]))

def fracs():
    for q in range(2, QMAX):
        for p in range(q):
            if gcd(p, q) == 1: yield p, q

def staircase(P, Q, n):
    """n copies of tile P/Q on the diagonal, offset (d,d), d = denominator of the p2-type parent, glued by Lemma 4.1's
    E_2 rule; returns (G, region, interior, lap, pieces[(box,type)], e, d)."""
    (pe, e), (pd, d) = parents(P, Q)
    base = odo(P, Q); fs = [base]
    for i in range(1, n):
        prev = fs[-1]
        fs.append(lambda x, prev=prev: prev((x[0] - d, x[1] - d)) + pd * x[0] + pd * x[1] - pd * d + 1)
    boxes = [(i * d, i * d + Q, i * d, i * d + Q) for i in range(n)]
    U = set().union(*[box(b) for b in boxes])
    def G(x): return min(f(x) for f, b in zip(fs, boxes) if inbox(x, b))
    Iu = interior(U)
    lap = {x: sum(G((x[0] + dd[0], x[1] + dd[1])) for dd in N4) - 4 * G(x) for x in Iu}
    # consistency of consecutive copies on overlaps
    cons = all(fs[i](x) == fs[i + 1](x) for i in range(n - 1) for x in box(boxes[i]) & box(boxes[i + 1]))
    pcs = {}
    for (x0, _, y0, _) in boxes:
        pcs[(x0, x0 + e, y0, y0 + e)] = 'e'; pcs[(x0 + d, x0 + Q, y0 + d, y0 + Q)] = 'e'
        pcs[(x0 + e, x0 + Q, y0, y0 + d)] = 'd'; pcs[(x0, x0 + d, y0 + e, y0 + Q)] = 'd'
    return G, U, Iu, lap, list(pcs.items()), e, d, cons

results = {}
def record(name, ok, example):
    r = results.setdefault(name, [0, 0, None]); r[0] += 1
    if not ok:
        r[1] += 1
        if r[2] is None: r[2] = example

# ---- single-tile tests ----
for p, q in fracs():
    g = fc.Odo(p, q)
    lap = {(a, b): fc.lap(g, (a, b)) for a in range(0, q + 1) for b in range(0, q + 1)}
    I = {(a, b) for a in range(1, q) for b in range(1, q)}
    record('C0 interior rigidity', not burn(lap, I), (p, q))
    (p1, q1), (p2, q2) = fc.parents(p, q)
    k = lambda P, Q: (P - P % Q) // Q
    par = lambda P, Q: (lambda x, o=fc.Odo(P % Q, Q), kk=k(P, Q): o(x) + kk * x[0] * x[1])
    g1, g2 = par(p1, q1), par(p2, q2)
    F = [g1, lambda x: g1((x[0] - q2, x[1] - q2)) + p2 * x[0] + p2 * x[1] - p2 * q2 + 1,
         lambda x: g2((x[0] - q1, x[1])) + p1 * x[1], lambda x: g2((x[0], x[1] - q1)) + p1 * x[0]]
    ok = all(g((a, b)) == min(f((a, b)) for f in F) for a in range(q + 1) for b in range(q + 1))
    record('C1 min representation g = min(F_1..F_4) on [0,q]^2', ok, (p, q))
    # F2: corner L of length >= 2 held (the repair Case 4 would need): burning must fail somewhere for the claim to be 'false'
    TR = {(q, t) for t in range(q - 1, q + 1)} | {(t, q) for t in range(q - 1, q + 1)}   # L with m = q-2 (length 2 arms)
    lapx = dict(lap)
    record('F2 corner-L hold (top-right L, arms of length 2) still burns', not burn(lapx, I, alive_extra=TR), (p, q))
    intE2 = {(a, b) for a in range(q2 + 1, q) for b in range(q2 + 1, q)}
    TRL = {(q, t) for t in range(q2, q + 1)} | {(t, q) for t in range(q2, q + 1)}
    record('F3 stage-A: hold int E_2 + its boundary L, rest burns', not burn(lap, I, held=intE2 & I, alive_extra=TRL), (p, q))

# F1: the Annals Claim with boundary points, explicit q = 3 counterexample (verified separately by hand)
g = fc.Odo(1, 3)
Y = {(2, 2), (3, 2), (3, 3), (2, 3)}
x = (2, 2); val = fc.lap(g, x) - (sum((x[0] + d[0], x[1] + d[1]) in Y for d in N4) - 4)
record('F1 Annals Prop. 4.3 Claim (q = 3 instance Y = 2x2 block at the corner)', val > 1, ('1/3', 'Lap g(2,2) - Lap 1_Y(2,2) =', val))

# ---- staircases ----
for p, q in fracs():
    for n in (1, 2, 3):
        G, U, Iu, lap, pcs, e, d, cons = staircase(p, q, n)
        tag = (p, q, n, 'e>d' if e > d else 'e<d')
        record('S0 staircase copies agree on overlaps', cons, tag)
        record('S  staircase S(Q,d,n) burns from its boundary', not burn(lap, Iu), tag)
        over = 'e' if e > d else 'd'
        singles = set(); overU = set()
        for b, t in pcs:
            if t == over: overU |= box(b)
            else: singles |= interior(box(b))
        singles &= Iu; overI = interior(overU) & Iu
        record('H  hold interiors of single pieces: rest burns', not burn(lap, Iu, held=singles), tag)
        record('I  hold singles + overlapping-family interior: interfaces burn', not burn(lap, Iu, held=singles | overI), tag)
        kk = {x: sum(1 for b, t in pcs if onbd(x, b)) for x in Iu}
        held = {x for x in Iu if kk[x] <= 1}
        record('N  network first: points on >= 2 piece boundaries burn with the rest held', not burn(lap, Iu, held=held), tag)
        exp = {2: 1, 3: 0, 4: -2}
        record('LL local rule Lap = 1, 0, -2 at points on 2, 3, 4 piece boundaries',
               all(lap[x] == exp[kk[x]] for x in Iu if kk[x] >= 2), tag)

log(f'repair_checks.py: Ford tiles 0 <= p < q < {QMAX}; staircases n = 1, 2, 3')
for name, (tot, bad, ex) in results.items():
    log(f'  {name}: {tot} cases, ' + ('PASS' if not bad else f'{bad} FAIL, first (smallest) counterexample {ex}'))
out.close()
