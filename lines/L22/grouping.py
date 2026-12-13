"""L22 side question (brief item 4): can another grouping of sub-pieces in Theorem R's Step B avoid chains longer
than 2?

Step B needs the groups to be SEPARATED: for sub-pieces A, B in different groups, no vertex of int A equals or is
4-adjacent to a vertex of int B (referee 8 sec. 2: then F splits into pairwise non-adjacent F_G and a stable
Y in F splits into stable pieces).  So every admissible grouping is a coarsening of the FINEST admissible grouping:
the connected components of the graph "int A and int B overlap or are 4-adjacent".  If the finest grouping already
has a group of >= 3 sub-pieces of one circle, no admissible grouping avoids chains longer than 2.

This script runs the recursion with the finest admissible grouping (copies of a group = its sub-pieces) and reports,
per curvature band, the largest group and the smallest cluster forcing a group of size >= 3.  It also re-checks
G1-G5 on every cluster of this recursion (so the finest grouping is itself a valid alternative recursion).
Usage: python3 grouping.py K
"""
import sys, os
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L20"))
import gtiles as G
import stepA as S

N4 = ((2, 0), (-2, 0), (0, 2), (0, -2))


def finest_groups(nodes, cluster):
    sub = []
    for p in cluster:
        for s in S.subpieces(nodes, p):
            if s not in sub: sub.append(s)
    inn = [G.interior_boundary(S.placed(nodes, s))[0] for s in sub]
    owner = {}
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i, I in enumerate(inn):
        for v in I:
            for e in ((0, 0),) + N4:
                u = (v[0] + e[0], v[1] + e[1])
                j = owner.get(u)
                if j is not None and j != i: par[find(i)] = find(j)
        for v in I: owner.setdefault(v, i)
    # second pass: owner keeps only the first piece per vertex, so redo adjacency against all owners
    allown = defaultdict(set)
    for i, I in enumerate(inn):
        for v in I: allown[v].add(i)
    for v, ii in allown.items():
        ii = list(ii)
        for j in ii[1:]: par[find(j)] = find(ii[0])
        for e in N4:
            u = (v[0] + e[0], v[1] + e[1])
            for j in allown.get(u, ()): par[find(j)] = find(ii[0])
    groups = defaultdict(list)
    for i in range(len(sub)): groups[find(i)].append(sub[i])
    return [sorted(g, key=lambda p: p[1]) for g in groups.values() if g[0][0][0] > 1]


if __name__ == "__main__":
    K = int(sys.argv[1])
    nodes = G.build_all(K, check=False)
    st = Counter(); fails = []
    big = defaultdict(lambda: (0, None)); first3 = None
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        lap = G.periodic_lap(nodes[C])
        todo = [[(C, (0, 0))]]
        while todo:
            cl = todo.pop()
            st["clusters"] += 1
            fl = []
            S.analyse(nodes, cl, lap, fl, Counter(), C)    # G1-G5 (and control) on this cluster
            fl = [f for f in fl if not f[0].startswith("B:")]   # the Step B table refers to the other grouping
            if fl: fails.append(fl[0])
            gs = finest_groups(nodes, cl)
            for g in gs:
                n = len(g)
                st[f"group size {min(n, 3)}{'+' if n >= 3 else ''}"] += 1
                if len({p[0] for p in g}) != 1: st["mixed-circle groups"] += 1
                b = (C[0] - 1) // 250
                if n > big[b][0]: big[b] = (n, (C, g[0][0], len(cl)))
                if n >= 3 and first3 is None: first3 = (C, cl, g)
            todo += gs
    print(f"grouping.py K={K}: {len(nodes)} circles")
    for k, v in sorted(st.items()): print(f"  {k}: {v}")
    for b in sorted(big): print(f"  c in {b * 250 + 1}..{b * 250 + 250}: largest group {big[b][0]} at (C, circle, parent cluster size) = {big[b][1]}")
    print("  first cluster forcing a group of >= 3 sub-pieces:", first3)
    for f in fails[:3]: print("  FAIL", f)
    print("RESULT:", "PASS (G1-G5 on every cluster of the finest-grouping recursion)" if not fails else f"FAIL ({len(fails)})")
