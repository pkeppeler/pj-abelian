"""L22 normalisation N2: types of Sigma-components (G4/G5 are statements about one component at a time).

For each cluster (Theorem R recursion, all circles 1 < c <= K) compute W, the separating edges and Sigma exactly as
lines/L20/stepA.py does, then each component of Sigma as a tree.  Contract: suppress every vertex of Sigma-degree 2
with d = 0 (arm interiors), keep branch points, leaves and d = 1 points.  The N2 type of a component is the
isomorphism class of the contracted tree with vertex marks (Sigma-degree, d, s, k), computed by AHU canonical
encoding over all roots (min).
Reports per band of 250: max contracted size, max raw size, number of new N2 types.
Usage: python3 sigma_types.py K [--log]
"""
import sys, os, time
from collections import Counter, defaultdict
import clmap as M
from ntypes import clusters_of
G = M.G
HERE = os.path.dirname(os.path.abspath(__file__))
N4 = ((2, 0), (-2, 0), (0, 2), (0, -2))


def sigma(X, lap):
    Z = set()
    for T in X.copysq: Z |= G.interior_boundary(T)[0]
    F = set()
    for (P, off) in X.subs: F |= G.interior_boundary(M.placed(X.nodes, (P, off)))[0]
    W = Z - F
    def sep(x, y):
        if x[0] == y[0]:
            yy = max(x[1], y[1]); a = (x[0] + 1, yy - 1); b = (x[0] - 1, yy - 1)
        else:
            xx = max(x[0], y[0]); a = (xx - 1, x[1] + 1); b = (xx - 1, x[1] - 1)
        return not (X.L(a) & X.L(b))
    adj = {}; s = {}
    for x in W:
        sp = [(x[0] + e[0], x[1] + e[1]) for e in N4 if sep(x, (x[0] + e[0], x[1] + e[1]))]
        s[x] = len(sp); adj[x] = [y for y in sp if y in W]
    d = {x: 3 - s[x] - lap[x] for x in W}
    return W, adj, s, d


def contract(comp, adj, mark):
    """suppress degree-2 vertices with trivial mark; return adjacency of the contracted tree"""
    keep = {x for x in comp if len(adj[x]) != 2 or mark[x][1] != 0}
    if not keep: keep = {min(comp)}
    cadj = {x: [] for x in keep}
    for x in keep:
        for y in adj[x]:
            prev, cur = x, y
            while cur not in keep:
                nxt = [z for z in adj[cur] if z != prev][0]; prev, cur = cur, nxt
            cadj[x].append(cur)
    return cadj


def ahu(cadj, mark, root):
    def enc(v, p):
        return "(" + str(mark[v]) + "".join(sorted(enc(u, v) for u in cadj[v] if u != p)) + ")"
    sys.setrecursionlimit(100000)
    return enc(root, None)


if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    nodes = G.build_all(K, check=False)
    seen = set(); new = Counter(); mx = Counter(); mraw = Counter(); g5 = 0; ex = {}
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        b = (C[0] - 1) // 250
        lap = G.periodic_lap(nodes[C])
        for cl in clusters_of(nodes, C):
            X = M.Cluster(nodes, cl)
            W, adj, s, d = sigma(X, lap)
            mark = {x: (len(adj[x]), d[x], s[x]) for x in W}
            done = set()
            for x in W:
                if x in done: continue
                comp = [x]; done.add(x); i = 0
                while i < len(comp):
                    for y in adj[comp[i]]:
                        if y not in done: done.add(y); comp.append(y)
                    i += 1
                if sum(d[y] == 1 for y in comp) > 1: g5 += 1
                ca = contract(comp, adj, mark)
                if len(ca) > mx[b]: mx[b] = len(ca); ex[b] = (C, cl[0][0], len(cl))
                mraw[b] = max(mraw[b], len(comp))
                t = min(ahu(ca, mark, r) for r in ca) if len(ca) <= 60 else ("big", len(ca))
                if t not in seen: seen.add(t); new[b] += 1
    out = [f"sigma_types.py K={K}: {len(nodes)} circles, {len(seen)} N2 types, G5 violations {g5}, {time.time() - t0:.0f}s"]
    for b in sorted(mx):
        out.append(f"  {b * 250 + 1:5d}-{b * 250 + 250:<5d} max contracted size {mx[b]:4d} (at {ex[b]}), "
                   f"max raw size {mraw[b]:5d}, new N2 types {new[b]}")
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"sigma_types_{K}.log"), "w").write("\n".join(out) + "\n")
