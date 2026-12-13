"""L13 Route A round 2: tests of (a) copy-by-copy burning orders, (b) 'web lines first', (c) locality / lookahead along the
staircase (the finite-state question). Exact; Ford tiles q < 24 (lookahead test q < 19, n = 5). Prints PASS counts and
smallest counterexamples.  Log: ra2_checks.log.  Uses repair_checks.py's machinery (ra2_lib.py)."""
import os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ra2_lib import *
out = open(os.path.join(HERE, 'ra2_checks.log'), 'w')
def say(*a):
    t = ' '.join(str(v) for v in a); print(t); out.write(t + '\n'); out.flush()
res = Counter(); first = {}
def rec(name, typ, ok, tag):
    k = (name, typ, ok); res[k] += 1
    if k not in first: first[k] = tag
for p, q in fracs():
    # (b) W1: the four full level-1 lines x, y in {q1, q2} burn with everything else held
    g = fc.Odo(p, q)
    lapt = {(a, b): fc.lap(g, (a, b)) for a in range(0, q + 1) for b in range(0, q + 1)}
    I = {(a, b) for a in range(1, q) for b in range(1, q)}
    (p1, q1), (p2, q2) = fc.parents(p, q)
    line = {x for x in I if x[0] in (q1, q2) or x[1] in (q1, q2)}
    rec('(b) W1 full level-1 lines burn first', 'tile', not burn(lapt, I, held=I - line), (p, q))
    for n in (2, 3):
        G, U, Iu, lap, pcs, e, d, cons = staircase(p, q, n)
        typ = 'e>d' if e > d else 'e<d'
        bx = [box((i * d, i * d + q, i * d, i * d + q)) for i in range(n)]
        c0 = bx[0]; rest = set().union(*bx[1:]); first_ = set().union(*bx[:-1])
        Y = burn(lap, Iu, held=(rest - c0) & Iu)
        rec('(a) A1 copy 0 burns, later copies (exclusive parts) held', typ, not (Y & c0), (p, q, n))
        rec('(a) A2 copy-0 exclusive part burns, copies >= 1 held', typ, not burn(lap, Iu, held=rest & Iu), (p, q, n))
        rec('(a) A3 last-copy exclusive part burns, earlier copies held', typ, not burn(lap, Iu, held=first_ & Iu), (p, q, n))
    if q < 19:
        G, U, Iu, lap, pcs, e, d, cons = staircase(p, q, 5)
        typ = 'e>d' if e > d else 'e<d'
        bx = [box((i * d, i * d + q, i * d, i * d + q)) for i in range(5)]
        for m in (1, 2, 3):
            near = set().union(*bx[:m + 1])
            Y = burn(lap, Iu, held=(U - near) & Iu)
            rec(f'(c) lookahead m={m}: copy 0 of S(Q,d,5) burns with copies > m held', typ, not (Y & bx[0]), (p, q))
say('ra2_checks.py: Ford tiles q < 24 (staircases n = 2, 3); lookahead test q < 19, n = 5')
names = sorted({(k[0], k[1]) for k in res})
for nm, typ in names:
    P = res[(nm, typ, True)]; F = res[(nm, typ, False)]
    say(f'  {nm} [{typ}]: {P} pass, {F} fail' + (f'; smallest counterexample {first[(nm, typ, False)]}' if F else ''))
out.close()
