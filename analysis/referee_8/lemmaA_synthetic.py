"""Referee 8: brute-force stress test of L20 Lemma A as a purely combinatorial statement.

Written from the statement in lines/L20/general_repair.md sec. 2 only; imports nothing from the project.

Random clusters: a few random edge-connected polyominoes ("copies"), each cut into random edge-connected pieces
("sub-pieces"), optionally with extra overlapping pieces (unions of two adjacent pieces of one copy) and pieces shared
between copies. Lap is chosen ADVERSARIALLY: Lap = -10 on F (so F is always stable and helps W survive), and on W
Lap = 3 - s - d with d as large as G4/G5 allow (d = 1 at one point per Sigma component, d = 0 elsewhere), or random
d <= 0 at a fraction of points.

For every sample: compute G1..G5 exactly as written; if all hold, the largest stable subset of Z (Dhar burning with Z^c
burnt) must lie in F. Also run the same samples with one hypothesis dropped, to see that each of G2, G3, G4, G5 is
really needed (i.e. the test is not vacuous).

Coordinates: squares are integer pairs (i, j) = the unit square [i, i+1] x [j, j+1]; vertices are integer pairs.
Usage: python3 lemmaA_synthetic.py [samples] [seed]
"""
import sys, random
from collections import Counter

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def sq_at(v):
    x, y = v
    return [(x, y), (x - 1, y), (x - 1, y - 1), (x, y - 1)]

def corners(q):
    i, j = q
    return [(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)]

def interior(S):
    cnt = Counter(v for q in S for v in corners(q))
    return {v for v, k in cnt.items() if k == 4}

def edge_squares(u, v):
    """the two squares along the lattice edge uv"""
    (x1, y1), (x2, y2) = u, v
    if x1 == x2:
        y = min(y1, y2); return (x1 - 1, y), (x1, y)
    x = min(x1, x2); return (x, y1 - 1), (x, y1)

def connected(S):
    S = set(S)
    if not S: return False
    st = [next(iter(S))]; seen = {st[0]}
    while st:
        a = st.pop()
        for e in N4:
            b = (a[0] + e[0], a[1] + e[1])
            if b in S and b not in seen: seen.add(b); st.append(b)
    return len(seen) == len(S)

def grow(rng, n, box, start):
    S = {start}
    while len(S) < n:
        a = rng.choice(sorted(S)); e = rng.choice(N4); b = (a[0] + e[0], a[1] + e[1])
        if 0 <= b[0] < box and 0 <= b[1] < box: S.add(b)
    return S

def partition(rng, S, m):
    S = list(S); seeds = rng.sample(S, min(m, len(S)))
    lab = {s: i for i, s in enumerate(seeds)}
    front = list(seeds)
    while len(lab) < len(S):
        a = rng.choice(front); e = rng.choice(N4); b = (a[0] + e[0], a[1] + e[1])
        if b in S and b not in lab: lab[b] = lab[a]; front.append(b)
    parts = {}
    for s, i in lab.items(): parts.setdefault(i, set()).add(s)
    return [frozenset(p) for p in parts.values()]

def sample(rng):
    box = rng.randint(6, 11)
    ncopy = rng.choice([1, 1, 2, 2, 3])
    copies = []
    for _ in range(ncopy):
        n = rng.randint(8, box * box // 2)
        copies.append(frozenset(grow(rng, n, box, (rng.randrange(box), rng.randrange(box)))))
    pieces = []
    for T in copies:
        ps = partition(rng, T, rng.randint(2, 7))
        pieces += ps
        if rng.random() < 0.5 and len(ps) >= 2:         # overlapping extra piece: union of two adjacent pieces
            a, b = rng.sample(ps, 2)
            if connected(a | b): pieces.append(a | b)
    pieces = list(dict.fromkeys(pieces))
    return copies, pieces

def analyse(copies, pieces, rng, mode):
    D = set().union(*copies)
    Z = set().union(*(interior(T) for T in copies))
    F = set().union(*(interior(P) for P in pieces)) if pieces else set()
    W = Z - F
    covered = set().union(*pieces)
    G = {}
    G[1] = covered == D and F <= Z
    # G2: Z^c has no finite component
    xs = [v[0] for v in Z] or [0]; ys = [v[1] for v in Z] or [0]
    x0, x1, y0, y1 = min(xs) - 1, max(xs) + 1, min(ys) - 1, max(ys) + 1
    comp = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)} - Z
    st = [(x0, y0)]; seen = {st[0]}
    while st:
        a = st.pop()
        for e in N4:
            b = (a[0] + e[0], a[1] + e[1])
            if b in comp and b not in seen: seen.add(b); st.append(b)
    G[2] = len(seen) == len(comp)
    G[3] = all(any(v not in Z for q in P for v in corners(q)) for P in pieces)
    owners = {}
    for i, P in enumerate(pieces):
        for q in P: owners.setdefault(q, set()).add(i)
    def sep(u, v):
        a, b = edge_squares(u, v)
        return not (owners.get(a, set()) & owners.get(b, set()))
    s = {y: sum(sep(y, (y[0] + e[0], y[1] + e[1])) for e in N4) for y in W}
    adj = {y: [(y[0] + e[0], y[1] + e[1]) for e in N4
               if (y[0] + e[0], y[1] + e[1]) in W and sep(y, (y[0] + e[0], y[1] + e[1]))] for y in W}
    # components of Sigma
    compid = {}; comps = []
    for y in W:
        if y in compid: continue
        c = [y]; compid[y] = len(comps); st = [y]
        while st:
            a = st.pop()
            for b in adj[a]:
                if b not in compid: compid[b] = len(comps); c.append(b); st.append(b)
        comps.append(c)
    # adversarial Lap
    d = {}
    for c in comps:
        c = sorted(c); rng.shuffle(c)
        for idx, y in enumerate(c):
            if mode == "G4off" and idx == 0: d[y] = 2
            elif mode == "plain": d[y] = 0; continue
            elif idx == 0: d[y] = 1
            elif mode == "G5off" and idx == 1: d[y] = 1
            else: d[y] = 0 if rng.random() < 0.8 else -1
    lap = {y: 3 - s[y] - d[y] for y in W}
    for y in F: lap[y] = -10
    G[4] = all(d[y] <= 1 for y in W)
    G[5] = all(sum(d[y] == 1 for y in c) <= 1 for c in comps)
    # largest stable subset (Dhar): y survives iff >= Lap(y) + 3 neighbours survive
    U = set(Z); ch = True
    while ch:
        ch = False
        for y in list(U):
            if sum((y[0] + e[0], y[1] + e[1]) in U for e in N4) < lap[y] + 3: U.discard(y); ch = True
    concl = U <= F
    forest = sum(len(a) for a in adj.values()) // 2 == len(W) - len(comps)
    return G, concl, forest, len(W)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    rng = random.Random(seed)
    stats = Counter(); bad = []
    for t in range(n):
        copies, pieces = sample(rng)
        for mode in ("normal", "G4off", "G5off"):
            G, concl, forest, nW = analyse(copies, pieces, rng, mode)
            if nW == 0: stats["W empty"] += 1; continue
            hyp = tuple(k for k in (1, 2, 3, 4, 5) if G[k])
            allok = len(hyp) == 5
            if mode == "normal":
                stats[f"normal: G1-G5 {'all hold' if allok else 'not all'}"] += 1
                if allok:
                    stats["normal: all hold, conclusion " + ("TRUE" if concl else "FALSE")] += 1
                    if not forest: stats["normal: all hold but Sigma not a forest"] += 1
                    if not concl or not forest: bad.append((copies, pieces))
                else:
                    missing = tuple(k for k in (1, 2, 3, 4, 5) if not G[k])
                    if G[1] and G[4] and G[5] and len(missing) == 1:
                        stats[f"only G{missing[0]} fails: conclusion {'true' if concl else 'FALSE'}"] += 1
            else:
                drop = 4 if mode == "G4off" else 5
                if all(G[k] for k in (1, 2, 3, 4, 5) if k != drop) and not G[drop]:
                    stats[f"only G{drop} fails: conclusion {'true' if concl else 'FALSE'}"] += 1
    # deterministic example: G2 is needed. One copy = 11x11 block minus a central 3x3 hole; two sub-pieces = the
    # inner annulus (Chebyshev distance 2..3 from the centre square) and the outer annulus (4..5). The interface is a
    # Sigma-cycle with s = 2, and Lap = 1 there gives d = 0: G1, G3, G4, G5 hold, G2 fails, and Z is stable.
    blk = {(x, y) for x in range(11) for y in range(11)}
    dist = lambda q: max(abs(q[0] - 5), abs(q[1] - 5))
    copy = frozenset(q for q in blk if dist(q) >= 2)
    inn = frozenset(q for q in copy if dist(q) <= 3); out = frozenset(q for q in copy if dist(q) >= 4)
    import types
    G, concl, forest, nW = analyse([copy], [inn, out], types.SimpleNamespace(shuffle=lambda c: None, random=lambda: 0.5), "plain")
    print(f"  G2-necessity example: G = {G}, |W| = {nW}, Sigma a forest: {forest}, conclusion Y in F: {concl}")
    if concl or G[2] or not all(G[k] for k in (1, 3, 4)): bad.append("G2 example did not behave as designed")
    print(f"lemmaA_synthetic.py: {n} random clusters, seed {seed}")
    for k, v in sorted(stats.items()): print(f"  {k}: {v}")
    print("RESULT:", "PASS" if not bad else f"FAIL ({len(bad)} counterexamples to Lemma A)")
    sys.exit(1 if bad else 0)
