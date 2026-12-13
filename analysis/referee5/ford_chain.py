"""Referee 5: Ford tiles, (1) the Annals Prop. 4.3 Claim counterexample at p/q = 1/3, checked literally against the
Lemma 4.1 recursion; (2) a candidate repair of the induction ("chain" induction), tested level by level.

Independent implementation of Annals Lemma 4.1 (recursion on [0,q]^2; closed form ceil(p x1 x2 / q) on the outer two
layers). Exact integers only.

Chain induction (candidate repair). A *cluster* is a finite set of placed copies (tile p'/m at offset o) of Ford
tiles inside [0,q]^2, all restrictions of g_pq up to affine terms. Z(cluster) = union of the copies' interiors
o + [1, m-1]^2. Its *sub-pieces* are the four Lemma 4.1 pieces E_1..E_4 of each copy. Step A for a cluster: with every
point outside Z burnt and every point of the sub-piece interiors frozen (never burns), Dhar burning burns all of
Z minus (sub-piece interiors). Next-level clusters: sub-pieces grouped by "interiors overlap or are 4-adjacent".
If Step A holds for every cluster at every level, the tile interior burns (induction over levels, bottom level q' = 1
has empty interiors). The script checks Step A for all clusters, the cluster geometry (k copies of one tile at offsets
o + j(s,s) or o + j(-s,s), s = denominator of the non-copied parent), and the plain burning test.
Usage: python3 ford_chain.py Q    exits nonzero on failure.
"""
import sys
from math import gcd
from functools import lru_cache
Q = int(sys.argv[1]) if len(sys.argv) > 1 else 30

def parents(p, q):
    P1 = P2 = None
    for q1 in range(0, q):
        if (1 + q1 * p) % q == 0: P1 = ((1 + q1 * p) // q, q1); break
    for q2 in range(1, q + 1):
        if (q2 * p - 1) % q == 0: P2 = ((q2 * p - 1) // q, q2); break
    return P1, P2

def cdiv(a, b): return -((-a) // b)

@lru_cache(maxsize=None)
def tile(p, q):
    if q == 1:
        return {(a, b): a * (a - 1) // 2 + p * a * b for a in range(2) for b in range(2)}
    (p1, q1), (p2, q2) = parents(p, q)
    g1, g2 = tile(p1, q1), tile(p2, q2)
    G = {}
    def put(x, v):
        if x in G: assert G[x] == v, ("Lemma 4.1 inconsistent", p, q, x)
        else: G[x] = v
    for a in range(q + 1):
        for b in range(q + 1):
            if not (2 <= a <= q - 2 and 2 <= b <= q - 2): put((a, b), cdiv(p * a * b, q))
            if a <= q1 and b <= q1: put((a, b), g1[(a, b)])
            if a >= q2 and b >= q2: put((a, b), g1[(a - q2, b - q2)] + p2 * a + p2 * b - p2 * q2 + 1)
            if a >= q1 and b <= q2: put((a, b), g2[(a - q1, b)] + p1 * b)
            if a <= q2 and b >= q1: put((a, b), g2[(a, b - q1)] + p1 * a)
    assert len(G) == (q + 1) ** 2
    return G

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def lap_interior(p, q):
    T = tile(p, q)
    return {(a, b): sum(T[(a + d[0], b + d[1])] for d in N4) - 4 * T[(a, b)]
            for a in range(1, q) for b in range(1, q)}

def pieces(copy):
    (p, m), (ox, oy) = copy
    if m == 1: return []
    (p1, q1), (p2, q2) = parents(p, m)
    return [((p1, q1), (ox, oy)), ((p1, q1), (ox + q2, oy + q2)),
            ((p2, q2), (ox + q1, oy)), ((p2, q2), (ox, oy + q1))]

def interior(copy):
    (p, m), (ox, oy) = copy
    return {(ox + a, oy + b) for a in range(1, m) for b in range(1, m)}

def dhar(region, lap, burnt_outside=True, frozen=frozenset()):
    """burn region (dict membership); points outside region are burnt; frozen points never burn. Returns unburnt set."""
    unb = set(region)
    changed = True
    while changed:
        changed = False
        for x in list(unb):
            if x in frozen: continue
            k = sum((x[0] + d[0], x[1] + d[1]) in unb for d in N4)
            if k <= lap[x] + 2: unb.discard(x); changed = True
    return unb

def counterexample_q3():
    T = tile(1, 3)
    x = (2, 2)
    lapg = sum(T[(x[0] + d[0], x[1] + d[1])] for d in N4) - 4 * T[x]
    Y = {(2, 2), (3, 2), (3, 3), (2, 3)}
    lap1Y = sum((x[0] + d[0], x[1] + d[1]) in Y for d in N4) - 4
    (p1, q1), (p2, q2) = parents(1, 3)
    E = {1: lambda a, b: a <= q1 and b <= q1, 2: lambda a, b: a >= q2 and b >= q2,
         3: lambda a, b: a >= q1 and b <= q2, 4: lambda a, b: a <= q2 and b >= q1}
    bd = [y for y in Y if not (1 <= y[0] <= 2 and 1 <= y[1] <= 2)]
    meets = [i for i in E if any(E[i](*y) for y in bd)]
    # simply connected: complement of Y connected (4-adjacency) in a box around [0,3]^2
    box = {(a, b) for a in range(-2, 6) for b in range(-2, 6)} - Y
    st = [(-2, -2)]; seen = {(-2, -2)}
    while st:
        u = st.pop()
        for d in N4:
            v = (u[0] + d[0], u[1] + d[1])
            if v in box and v not in seen: seen.add(v); st.append(v)
    sc = len(seen) == len(box)
    st = [bd[0]]; seen = {bd[0]}
    while st:
        u = st.pop()
        for d in N4:
            v = (u[0] + d[0], u[1] + d[1])
            if v in bd and v not in seen: seen.add(v); st.append(v)
    conn = len(seen) == len(bd)
    print(f"q=3 counterexample: parents {(p1, q1)}, {(p2, q2)}; g on [0,3]^2 rows (x2=3..0):")
    for b in range(3, -1, -1): print("   ", [T[(a, b)] for a in range(4)])
    print(f"  Lap g(2,2) = {lapg}, Lap 1_Y(2,2) = {lap1Y}, difference = {lapg - lap1Y} (Claim needs > 1)")
    print(f"  hypotheses: simply connected {sc}; Y n [1,2]^2 = {sorted(Y & {(1,1),(1,2),(2,1),(2,2)})}; "
          f"Y minus [1,2]^2 connected {conn}; meets E_i for i in {meets}")
    ok = (lapg - lap1Y == 0) and sc and conn and meets == [2]
    print("  -> Claim of Prop. 4.3 fails as stated" if ok else "  -> NOT reproduced")
    return ok

def run(Q):
    bad = []; maxk = {}; nclus = 0
    for q in range(2, Q + 1):
        for p in range(q):
            if gcd(p, q) != 1: continue
            lap = lap_interior(p, q)
            if dhar(lap, lap): bad.append((p, q, "plain burning fails")); continue
            clusters = [[((p, q), (0, 0))]]
            while clusters:
                nxt = []
                for cl in clusters:
                    nclus += 1
                    Z = set().union(*(interior(c) for c in cl))
                    sub = []
                    for c in cl:
                        for s in pieces(c):
                            if s not in sub: sub.append(s)
                    subint = set().union(*(interior(s) for s in sub)) if sub else set()
                    if not subint <= Z: bad.append((p, q, "sub-piece interior leaves Z", cl)); continue
                    web = {x: lap[x] for x in Z}
                    left = dhar(web, lap, frozen=frozenset(subint))
                    if left != subint: bad.append((p, q, "Step A fails", cl, len(left - subint))); continue
                    # group sub-pieces with nonempty interior
                    sp = [s for s in sub if s[0][1] >= 2]
                    I = [interior(s) for s in sp]
                    parent = list(range(len(sp)))
                    def find(i):
                        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
                        return i
                    for i in range(len(sp)):
                        di = I[i] | {(x[0] + d[0], x[1] + d[1]) for x in I[i] for d in N4}
                        for j in range(i + 1, len(sp)):
                            if di & I[j]: parent[find(i)] = find(j)
                    groups = {}
                    for i in range(len(sp)): groups.setdefault(find(i), []).append(sp[i])
                    for gr in groups.values():
                        types = {c[0] for c in gr}
                        if len(gr) > 1:
                            if len(types) != 1: bad.append((p, q, "mixed cluster", gr)); continue
                            offs = sorted(c[1] for c in gr)
                            dif = {(b[0] - a[0], b[1] - a[1]) for a, b in zip(offs, offs[1:])}
                            if len(dif) != 1: bad.append((p, q, "non-arithmetic cluster", gr)); continue
                        maxk[len(gr)] = maxk.get(len(gr), 0) + 1
                        nxt.append(gr)
                clusters = nxt
    return bad, maxk, nclus

if __name__ == "__main__":
    ok = counterexample_q3()
    bad, maxk, nclus = run(Q)
    print(f"chain induction, all Ford p/q with 2 <= q <= {Q}: {nclus} clusters checked; cluster sizes {dict(sorted(maxk.items()))}")
    for b in bad[:20]: print("  FAIL", b)
    print("RESULT:", "PASS" if ok and not bad else "FAIL")
    sys.exit(0 if ok and not bad else 1)
