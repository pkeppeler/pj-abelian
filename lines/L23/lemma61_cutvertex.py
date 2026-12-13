"""L23 M27 (P5, risk step): the cut-vertex / contiguous-cell step of Annals' proof of Lemma 6.1 (l.1150ff), checked on the
actual graph G of Claim 7.7 (annals_77graph: the 6-orbit torus triangulation, lifted to the plane), exhaustively over
all "disk" sets K of G-vertices up to size NMAX containing a fixed seed.
For K: C = the boundary of the union of the dual cells (dual edges of G-edges with exactly one end in K). K is a disk
set if C is a single simple cycle of G*. H = members of K with a neighbour outside K. For T in H: T meets C
CONTIGUOUSLY iff its outside neighbours form one run in T's (cyclic) link.
Checks:
  CUT    every T in H meeting C discontiguously is a cut vertex of the graph G[H] (Annals' claim);
  SHELL  some T in K meets C contiguously and is not all of C's support, and removing it leaves a disk set (the
         contraction step: C' bounds K \\ {T}, one fewer face);
  MUT    mutant: the same checks on a set whose dual union is an annulus (not a disk) must fail SHELL's disk test.
Usage: python3 lemma61_cutvertex.py NMAX"""
import sys, itertools
from collections import defaultdict
import annals_77graph as G7
import annals_tiles73 as A7

def build():
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    edges = set()
    for (x, y) in E:
        (a, la), (b, lb) = G7.place[x], G7.place[y]
        d = G7.add(lb, G7.neg(la)); edges.add((a, b, d)); edges.add((b, a, G7.neg(d)))
    nb = defaultdict(set)
    for (a, b, d) in edges: nb[a].add((b, d))
    def N(v):
        a, l = v; return {(b, G7.add(l, d)) for (b, d) in nb[a]}
    return N

def link_cycle(N, v):
    ns = list(N(v)); g = {u: [w for w in ns if w in N(u)] for u in ns}
    cyc = [ns[0]]; prev = None
    while True:
        nxt = [w for w in g[cyc[-1]] if w != prev][0] if prev is not None else g[cyc[-1]][0]
        if nxt == cyc[0]: break
        prev = cyc[-1]; cyc.append(nxt)
    assert len(cyc) == len(ns)
    return cyc

def boundary_ok(N, K):
    """C single simple cycle? via: every vertex T of K has its outside neighbours; boundary dual edges = (T, u) u outside.
    Dual vertices = triangles; a boundary triangle {T, u, w} ... use the standard test: union of closed stars of K
    is a disk iff the boundary edge set forms one cycle in G*. Implemented via triangles."""
    bd = []   # dual edges as pairs of triangles
    for T in K:
        cyc = link_cycle(N, T)
        for i, u in enumerate(cyc):
            if u in K: continue
            f1 = frozenset((T, cyc[i - 1], u)); f2 = frozenset((T, u, cyc[(i + 1) % len(cyc)]))
            bd.append((f1, f2))
    if not bd: return False
    deg = defaultdict(int); g = defaultdict(list)
    for f1, f2 in bd: deg[f1] += 1; deg[f2] += 1; g[f1].append(f2); g[f2].append(f1)
    if any(d != 2 for d in deg.values()): return False
    start = bd[0][0]; seen = {start}; st = [start]
    while st:
        x = st.pop()
        for y in g[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == len(deg)

def contiguous(N, K, T):
    cyc = link_cycle(N, T); out = [u not in K for u in cyc]
    if not any(out): return None
    if all(out): return True                 # |K| = 1: T is the whole cell (Annals treats it separately)
    runs = sum(1 for i in range(len(out)) if out[i] and not out[i - 1])
    return runs == 1

def is_cut(N, H, T):
    rest = [h for h in H if h != T]
    if len(rest) <= 1: return False
    seen = {rest[0]}; st = [rest[0]]
    while st:
        x = st.pop()
        for y in N(x):
            if y in seen or y not in rest: continue
            seen.add(y); st.append(y)
    return len(seen) != len(rest)

def main():
    NMAX = int(sys.argv[1]); N = build()
    seed = ("T1+", (0, 0))
    # grow connected sets containing seed
    sets = {frozenset([seed])}; allsets = set(sets)
    for _ in range(NMAX - 1):
        nxt = set()
        for K in sets:
            for v in K:
                for u in N(v):
                    if u not in K: nxt.add(K | {u})
        sets = nxt; allsets |= nxt
    stats = defaultdict(int); bad = []
    for K in allsets:
        if not boundary_ok(N, K): stats["not a disk set"] += 1; continue
        stats["disk sets"] += 1
        H = [T for T in K if any(u not in K for u in N(T))]
        for T in H:
            if contiguous(N, K, T) is False and not is_cut(N, H, T): bad.append(("CUT", sorted(K), T))
        if len(K) >= 2:
            ok = any(contiguous(N, K, T) and boundary_ok(N, K - {T}) for T in H)
            stats["SHELL ok"] += ok
            if not ok: bad.append(("SHELL", sorted(K)))
    # mutant: an annulus (a vertex's full link without the vertex) must not be a disk set
    ring = frozenset(N(seed)); stats["MUT annulus rejected"] += (not boundary_ok(N, ring))
    for k in sorted(stats): print("  ", k, stats[k])
    print("failures:", len(bad), bad[:3]); print("RESULT", "PASS" if not bad and stats["MUT annulus rejected"] else "FAIL")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
