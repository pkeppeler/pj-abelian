"""L13: checks every written case of C1a_ford_repair.md (chain induction for Ford tiles, idea of referee 5) for q <= Q.
Exact integers; own implementation of Annals Lemma 4.1 (via ../ford_odometer_cert.py's tile recursion).
Checks, for every Ford tile p/m with 2 <= m <= Q (0 <= p < m):
  (L) Lemma 4.2 cases used: Lap = 1 on the four arms, 0 at the two corners (both layouts), -2 at the m = 2 centre; and the
      neighbour values used in the hand computations (sec. 2 of the write-up) agree with Lemma 4.1;
  (W) the web (points of int T on >= 2 piece boundaries) is exactly arms u corners, and every other piece-boundary point
      of int T lies in the interior of another piece (both layouts);
and, running the chain induction inside every tile p/q <= Q (clusters = the groups of sec. 3.2):
  (A) Step A: with Z = union of copy interiors, outside burnt, all piece interiors frozen, the rest of Z burns; arm
      endpoints lie outside Z; arms and corners lie in no other copy's interior;
  (B) Step B: the next-level groups are exactly the classified chains/pairs/singles, of the right tile, step and
      orientation, and distinct groups are separated (no two interiors overlap or are 4-adjacent).
  (C) Lemma 4.1 consistency asserted directly (all five prescriptions agree on [0,m]^2, m <= Q); Lap g <= 1 on [0,m]^2;
  mutation controls: (i) corner Lap lowered by 1 with F frozen (weak: confirms the loop reads lap); (ii) referee 7's
  stronger control: no freezing, chains of length >= 3 from the real recursion, Lap lowered by 1 at a corner of a middle copy.
Usage: python3 ford_repair_check.py [Q=64]   Log: ford_repair_check.log   Exits nonzero on failure.
"""
import os, sys, importlib.util, io, contextlib
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
Q = int(sys.argv[1]) if len(sys.argv) > 1 else 64
_flog = os.path.join(HERE, '..', 'ford_odometer_cert.log'); _saved = open(_flog).read()
_argv = sys.argv; sys.argv = ['x', '1']
spec = importlib.util.spec_from_file_location('fc', os.path.join(HERE, '..', 'ford_odometer_cert.py'))
with contextlib.redirect_stdout(io.StringIO()):
    fc = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(fc)
    except SystemExit: pass
sys.argv = _argv; open(_flog, 'w').write(_saved)
out = open(os.path.join(HERE, 'ford_repair_check.log'), 'w')
def log(*a):
    t = ' '.join(str(v) for v in a); print(t); out.write(t + '\n'); out.flush()
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) <= 20: log('FAIL', w)
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def parents(p, m):
    (p1, q1), (p2, q2) = fc.parents(p % m, m); k = (p - p % m) // m
    return (p1 + k * q1, q1), (p2 + k * q2, q2)
def cdiv(a, b): return -((-a) // b)
def T(p, m): return fc.tile(p % m, m)   # dict on [0,m]^2 (p mod m; shifts by x1 x2 do not change Lap)
def lapT(p, m):
    t = T(p, m)
    return {(a, b): sum(t[(a + d[0], b + d[1])] for d in N4) - 4 * t[(a, b)] for a in range(1, m) for b in range(1, m)}
def pieces_boxes(m, q1, q2):
    return [(0, q1, 0, q1), (q2, m, q2, m), (q1, m, 0, q2), (0, q2, q1, m)]
def onbd(x, b): return b[0] <= x[0] <= b[1] and b[2] <= x[1] <= b[3] and (x[0] in (b[0], b[1]) or x[1] in (b[2], b[3]))
def inint(x, b): return b[0] < x[0] < b[1] and b[2] < x[1] < b[3]
def web_formula(m, q1, q2):
    if m == 2: return set(), {(1, 1)}, {(1, 1)}
    if q1 > q2:
        a, b = q2, q1
        arms = {(b, t) for t in range(1, a)} | {(s, a) for s in range(b + 1, m)} | {(a, t) for t in range(b + 1, m)} | {(s, b) for s in range(1, a)}
        corners = {(b, a), (a, b)}
    else:
        a, b = q1, q2
        arms = {(a, t) for t in range(1, a)} | {(s, a) for s in range(1, a)} | {(b, t) for t in range(b + 1, m)} | {(s, b) for s in range(b + 1, m)}
        corners = {(a, a), (b, b)}
    return arms, corners, arms | corners

# ---------- (L), (W) per tile ----------
ntiles = 0
for m in range(2, Q + 1):
    for p in range(m):
        if gcd(p, m) != 1: continue
        ntiles += 1
        (p1, q1), (p2, q2) = parents(p, m)
        check(p1 * q2 - p2 * q1 == 1 and q1 + q2 == m, f'Farey relation {p}/{m}')
        L = lapT(p, m); t = T(p, m)
        # (C) Lemma 4.1 consistency, asserted directly from the parents' tiles
        def Tfull(r, n):
            k_ = (r - r % n) // n; b_ = T(r, n)
            return {x_: v_ + k_ * x_[0] * x_[1] for x_, v_ in b_.items()}
        g1, g2 = Tfull(p1, q1), Tfull(p2, q2)
        for x0 in range(m + 1):
            for y0 in range(m + 1):
                vs = []
                if not (2 <= x0 <= m - 2 and 2 <= y0 <= m - 2): vs.append(cdiv(p * x0 * y0, m))
                if x0 <= q1 and y0 <= q1: vs.append(g1[(x0, y0)])
                if x0 >= q2 and y0 >= q2: vs.append(g1[(x0 - q2, y0 - q2)] + p2 * (x0 + y0) - p2 * q2 + 1)
                if x0 >= q1 and y0 <= q2: vs.append(g2[(x0 - q1, y0)] + p1 * y0)
                if x0 <= q2 and y0 >= q1: vs.append(g2[(x0, y0 - q1)] + p1 * x0)
                check(len(vs) >= 1 and all(v == t[(x0, y0)] for v in vs), f'Lemma 4.1 consistency {p}/{m} {(x0, y0)}')
        check(max(L.values()) <= 1, f'Lap <= 1 fails on int T {p}/{m}')
        arms, corners, web = web_formula(m, q1, q2)
        for x in arms: check(L[x] == 1, f'arm Lap {p}/{m} {x}')
        for x in corners: check(L[x] == (0 if m > 2 else -2), f'corner Lap {p}/{m} {x}')
        B = pieces_boxes(m, q1, q2)
        kk = {x: sum(onbd(x, b) for b in B) for x in L}
        check({x for x in L if kk[x] >= 2} == web, f'web = arms u corners {p}/{m}')
        # sec. 2.2: the web is exactly int T minus the union of the open piece interiors
        check({x for x in L if not any(inint(x, b) for b in B)} == web, f'web = int T minus piece interiors {p}/{m}')
        for x in L:
            if kk[x] == 1: check(any(inint(x, b) for b in B), f'k=1 point not interior to another piece {p}/{m} {x}')
            if kk[x] == 0: check(any(inint(x, b) for b in B), f'uncovered {p}/{m} {x}')
        # neighbour values used in the hand computations (sec. 2), via Lemma 4.1's outer-layer formula of the parents
        G1 = lambda x: cdiv(p1 * x[0] * x[1], q1) if q1 > 1 else x[0] * (x[0] - 1) // 2 + p1 * x[0] * x[1]
        G2 = lambda x: cdiv(p2 * x[0] * x[1], q2) if q2 > 1 else x[0] * (x[0] - 1) // 2 + p2 * x[0] * x[1]
        def val(x):
            # the representation used in the write-up: E_1, E_2 (P1 copies), E_3, E_4 (P2 copies)
            a_, b_ = x
            vals = []
            if a_ <= q1 and b_ <= q1 and min(a_, b_, q1 - a_, q1 - b_) <= 1: vals.append(G1(x))
            y = (a_ - q2, b_ - q2)
            if 0 <= y[0] <= q1 and 0 <= y[1] <= q1 and min(y[0], y[1], q1 - y[0], q1 - y[1]) <= 1:
                vals.append(G1(y) + p2 * a_ + p2 * b_ - p2 * q2 + 1)
            y = (a_ - q1, b_)
            if 0 <= y[0] <= q2 and 0 <= y[1] <= q2 and min(y[0], y[1], q2 - y[0], q2 - y[1]) <= 1: vals.append(G2(y) + p1 * b_)
            y = (a_, b_ - q1)
            if 0 <= y[0] <= q2 and 0 <= y[1] <= q2 and min(y[0], y[1], q2 - y[0], q2 - y[1]) <= 1: vals.append(G2(y) + p1 * a_)
            return vals
        for x in web:
            for d in N4 + ((0, 0),):
                y = (x[0] + d[0], x[1] + d[1])
                vs = val(y)
                check(vs and all(v == t[y] for v in vs), f'outer-layer neighbour value {p}/{m} {y}: {vs} vs {t[y]}')
log(f'(L),(W): {ntiles} Ford tiles 2 <= m <= {Q} checked')

# ---------- (A), (B): chain induction inside every tile ----------
def copy_interior(c):
    (p, m), (ox, oy) = c
    return {(ox + a, oy + b) for a in range(1, m) for b in range(1, m)}
def sub_pieces(c):
    (p, m), (ox, oy) = c
    (p1, q1), (p2, q2) = parents(p, m)
    return [((p1, q1), (ox, oy)), ((p1, q1), (ox + q2, oy + q2)), ((p2, q2), (ox + q1, oy)), ((p2, q2), (ox, oy + q1))]
def classify(chain):
    """chain: list of copies ((p,m),offset) in order, with orientation 'D' (step q2) or 'A' (step q1).
    returns list of groups (each a chain with orientation), per sec. 4."""
    (p, m), _ = chain[0]['copies'][0]
    if m == 1: return []
    (p1, q1), (p2, q2) = parents(p, m)
    ori = chain[0]['ori']; cps = chain[0]['copies']; k = len(cps)
    groups = []
    E = [sub_pieces(c) for c in cps]
    if m == 2: return []   # sub-pieces are m = 1 tiles with empty interiors
    if ori == 'D' and q1 > q2:
        groups.append({'ori': 'D', 'copies': [E[j][0] for j in range(k)] + [E[k - 1][1]]})
        for j in range(k): groups += [{'ori': 'D', 'copies': [E[j][2]]}, {'ori': 'D', 'copies': [E[j][3]]}]
    elif ori == 'D' and q1 < q2:
        for j in range(k): groups.append({'ori': 'A', 'copies': [E[j][2], E[j][3]]})
        groups += [{'ori': 'D', 'copies': [E[j][0]]} for j in range(k)] + [{'ori': 'D', 'copies': [E[k - 1][1]]}]
    elif ori == 'A' and q1 < q2:
        groups.append({'ori': 'A', 'copies': [E[j][2] for j in range(k)] + [E[k - 1][3]]})
        for j in range(k): groups += [{'ori': 'D', 'copies': [E[j][0]]}, {'ori': 'D', 'copies': [E[j][1]]}]
    else:   # ori == 'A' and q1 > q2
        for j in range(k): groups.append({'ori': 'D', 'copies': [E[j][0], E[j][1]]})
        groups += [{'ori': 'D', 'copies': [E[j][2]]} for j in range(k)] + [{'ori': 'D', 'copies': [E[k - 1][3]]}]
    return [groups]
nclus = 0; m2_total = m2_caught = 0
for q in range(2, Q + 1):
    for p in range(q):
        if gcd(p, q) != 1: continue
        lap = lapT(p, q)
        level = [{'ori': 'D', 'copies': [((p, q), (0, 0))]}]
        while level:
            nxt = []
            for ch in level:
                nclus += 1
                cps = ch['copies']; (pp, m), _ = cps[0]
                Z = set().union(*(copy_interior(c) for c in cps))
                if m == 1: continue
                (p1, q1), (p2, q2) = parents(pp, m)
                # chain geometry
                if len(cps) > 1:
                    v = (cps[1][1][0] - cps[0][1][0], cps[1][1][1] - cps[0][1][1])
                    exp = (q2, q2) if ch['ori'] == 'D' else (-q1, q1)
                    check(v == exp and all((cps[j + 1][1][0] - cps[j][1][0], cps[j + 1][1][1] - cps[j][1][1]) == v for j in range(len(cps) - 1)),
                          f'chain step {p}/{q} {ch}')
                    check(len({c[0] for c in cps}) == 1, f'chain of one tile {p}/{q}')
                subs = []
                for c in cps:
                    for s in sub_pieces(c):
                        if s not in subs: subs.append(s)
                F = set().union(*(copy_interior(s) for s in subs if s[0][1] >= 2)) if m > 2 else set()
                # arms/corners of each copy lie in no other copy's interior; arm endpoints outside Z
                for c in cps:
                    arms, corners, web = web_formula(m, q1, q2)
                    o = c[1]
                    others = set().union(*(copy_interior(d) for d in cps if d != c)) if len(cps) > 1 else set()
                    for x in web:
                        X = (x[0] + o[0], x[1] + o[1])
                        check(X not in others, f'web point inside another copy {p}/{q} {X}')
                    if m > 2:
                        a, b = (q2, q1) if q1 > q2 else (q1, q2)
                        ends = [(b, 0), (m, a), (a, m), (0, b)] if q1 > q2 else [(a, 0), (0, a), (b, m), (m, b)]
                        for e_ in ends:
                            check((e_[0] + o[0], e_[1] + o[1]) not in Z, f'arm endpoint inside Z {p}/{q} {e_}')
                # Step A
                unb = set(Z); ch_ = True
                while ch_:
                    ch_ = False
                    for x in list(unb):
                        if x in F: continue
                        kn = sum((x[0] + d[0], x[1] + d[1]) in unb for d in N4)
                        if kn <= lap[x] + 2: unb.discard(x); ch_ = True
                check(unb == F, f'Step A {p}/{q} {ch["ori"]} m={m} k={len(cps)}')
                # mutation control (ii), referee 7: no freezing, k >= 3, Lap - 1 at a corner of a middle copy
                if len(cps) >= 3 and q <= 40:
                    o = cps[len(cps) // 2][1]; c = min(web_formula(m, q1, q2)[1]); c = (c[0] + o[0], c[1] + o[1])
                    lm = dict(lap); lm[c] -= 1; u2 = set(Z); ch2 = True
                    while ch2:
                        ch2 = False
                        for x in list(u2):
                            if sum((x[0] + d[0], x[1] + d[1]) in u2 for d in N4) <= lm[x] + 2: u2.discard(x); ch2 = True
                    m2_total += 1; m2_caught += bool(u2)
                # Step B classification and separation
                for groups in classify([ch]):
                    allsubs = set(s for g_ in groups for s in g_['copies'])
                    check(allsubs == set(subs), f'groups cover sub-pieces {p}/{q}')
                    Zs = [set().union(*(copy_interior(s) for s in g_['copies'])) for g_ in groups]
                    for i in range(len(groups)):
                        Ni = Zs[i] | {(x[0] + d[0], x[1] + d[1]) for x in Zs[i] for d in N4}
                        for j in range(i + 1, len(groups)):
                            check(not (Ni & Zs[j]), f'groups not separated {p}/{q} {groups[i]} {groups[j]}')
                    nxt += [g_ for g_ in groups if g_['copies'][0][0][1] >= 2]
            level = nxt
# mutation control: lowering Lap by 1 at one corner of each tile (q <= 12) must make Step A fail
mut_total = mut_caught = 0
for q in range(3, 13):
    for p in range(q):
        if gcd(p, q) != 1: continue
        lap = dict(lapT(p, q)); (p1, q1), (p2, q2) = parents(p, q)
        arms, corners, web = web_formula(q, q1, q2); c = min(corners); lap[c] -= 1
        F = set()
        for b in pieces_boxes(q, q1, q2): F |= {(x, y) for x in range(b[0] + 1, b[1]) for y in range(b[2] + 1, b[3])}
        unb = {(x, y) for x in range(1, q) for y in range(1, q)}; ch_ = True
        while ch_:
            ch_ = False
            for x in list(unb):
                if x in F: continue
                if sum((x[0] + d[0], x[1] + d[1]) in unb for d in N4) <= lap[x] + 2: unb.discard(x); ch_ = True
        mut_total += 1; mut_caught += (unb != F)
log(f'mutation control (i) (corner Lap lowered by 1, 3 <= q <= 12): Step A fails in {mut_caught}/{mut_total} tiles')
check(mut_caught == mut_total, 'mutation not detected')
log(f'(A),(B): chain induction inside every Ford tile p/q, 2 <= q <= {Q}: {nclus} chains checked')
log(f'mutation control (ii) (no freezing, chains k >= 3, q <= 40, corner of a middle copy Lap - 1): Z fails to burn in {m2_caught}/{m2_total} chains')
check(m2_caught == m2_total, 'mutation (ii) not detected')
# Count only, for comparison with referee 5's ford_chain.py, which groups the m >= 2 sub-pieces of a cluster by
# "interiors overlap or are 4-adjacent" and recurses on those clusters (no classification). Independent reimplementation.
nref = 0
for q in range(2, Q + 1):
    for p in range(q):
        if gcd(p, q) != 1: continue
        level = [[((p, q), (0, 0))]]
        while level:
            nxt = []
            for cl in level:
                nref += 1
                subs = []
                for c in cl:
                    for s_ in sub_pieces(c):
                        if s_ not in subs: subs.append(s_)
                sp = [x for x in subs if x[0][1] >= 2]; In = [copy_interior(x) for x in sp]; par = list(range(len(sp)))
                def fd(i):
                    while par[i] != i: par[i] = par[par[i]]; i = par[i]
                    return i
                for i in range(len(sp)):
                    di = In[i] | {(x[0] + d[0], x[1] + d[1]) for x in In[i] for d in N4}
                    for j in range(i + 1, len(sp)):
                        if di & In[j]: par[fd(i)] = fd(j)
                gr = {}
                for i in range(len(sp)): gr.setdefault(fd(i), []).append(sp[i])
                nxt += list(gr.values())
            level = nxt
log(f'  comparison count: the recursion with adjacency clusters (referee 5 grouping) visits {nref} clusters')
log('RESULT:', 'PASS' if not FAIL else f'FAIL ({len(FAIL)})')
out.close(); sys.exit(1 if FAIL else 0)
