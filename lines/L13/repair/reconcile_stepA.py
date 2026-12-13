"""L13: reconciliation of round-1/2 Lemma I (C1a_repair.md sec. 3, 6) with referee 5's Step A (docs/referee_5.md sec. 3).
Round 1 ran its staircase tests on Iu = interior of the UNION of the copies. Referee 5's statement (S) is about
Z = union of the copies' INTERIORS. For n >= 2, Iu \\ Z is nonempty: it consists of crossing points of copy boundaries,
which in a real tile are junctions burnt at the parent level. This script re-runs the round-1 tests I, N, LL (and S, H)
on Z, outside of Z counted as burnt, for all staircases S(Q, d, n), Ford q < 24, n = 1..4, and prints the 2/5, n = 2
details. Log: reconcile_stepA.log. Exact integers.
"""
import os, sys, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
_rl = os.path.join(HERE, 'repair_checks.log'); _saved = open(_rl).read()
sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import ra2_lib as R
open(_rl, 'w').write(_saved)
out = open(os.path.join(HERE, 'reconcile_stepA.log'), 'w')
def log(*a):
    t = ' '.join(str(v) for v in a); print(t); out.write(t + '\n'); out.flush()
from collections import defaultdict
res = defaultdict(lambda: [0, 0, None])
def rec(name, ok, tag):
    r = res[name]; r[0] += 1
    if not ok:
        r[1] += 1
        if r[2] is None: r[2] = tag
for p, q in R.fracs():
    for n in (1, 2, 3, 4):
        G, U, Iu, lap, pcs, e, d, cons = R.staircase(p, q, n)
        copies = [(i * d, i * d + q, i * d, i * d + q) for i in range(n)]
        Z = set().union(*(R.interior(R.box(b)) for b in copies))
        tag = (p, q, n, 'e>d' if e > d else 'e<d')
        rec('Iu \\ Z nonempty (n >= 2) / empty (n = 1)', bool(Iu - Z) == (n >= 2), tag)
        over = 'e' if e > d else 'd'
        singles = set(); overU = set(); allpi = set()
        for b, t in pcs:
            allpi |= R.interior(R.box(b))
            if t == over: overU |= R.box(b)
            else: singles |= R.interior(R.box(b))
        overI = R.interior(overU)
        # round-1 I on Iu (reproduces the failures) and on Z
        rec('I on Iu (round 1)', not R.burn(lap, Iu, held=(singles | overI) & Iu), tag)
        rec('I on Z', not R.burn(lap, Z, held=(singles | overI) & Z), tag)
        rec('Step A (referee 5): Z, all piece interiors frozen', R.burn(lap, Z, held=allpi & Z) == set(), tag)
        rec('S on Z: Z burns', not R.burn(lap, Z), tag)
        rec('H on Z: hold singles, rest burns', not R.burn(lap, Z, held=singles & Z), tag)
        kk = {x: sum(1 for b, t in pcs if R.onbd(x, b)) for x in Z}
        rec('N on Z: network first', not R.burn(lap, Z, held={x for x in Z if kk[x] <= 1}), tag)
        exp = {2: 1, 3: 0, 4: -2}
        rec('LL on Z: Lap = 1, 0, -2 at points of Z on 2, 3, 4 piece boundaries', all(lap[x] == exp.get(kk[x], lap[x]) for x in Z if kk[x] >= 2), tag)
        if (p, q, n) == (2, 5, 2):
            log('2/5, n = 2: (e, d) =', (e, d), '|Z| =', len(Z), '|Iu| =', len(Iu), 'Iu \\ Z =', sorted(Iu - Z))
            log('  pieces:', pcs)
            log('  I on Iu leaves', sorted(R.burn(lap, Iu, held=(singles | overI) & Iu) - ((singles | overI) & Iu)))
            log('  I on Z leaves', sorted(R.burn(lap, Z, held=(singles | overI) & Z) - ((singles | overI) & Z)), '; Step A leaves', sorted(R.burn(lap, Z, held=allpi & Z) - allpi))
log('reconcile_stepA.py: Ford q < 24, staircases n = 1..4')
for k, (t, b, ex) in res.items():
    log(f'  {k}: {t} cases, ' + ('PASS' if not b else f'{b} FAIL, first {ex}'))
out.close()
