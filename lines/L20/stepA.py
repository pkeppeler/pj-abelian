"""L20 step 3: check the hypotheses G0-G5 of Lemma A (lines/L20/general_repair.md sec. 2) and the Step B
classification (sec. 4) on every cluster of every circle of B with 1 < c <= K.

Clusters: start with {T_C}; the children of a cluster are the classes of its sub-pieces (non-degenerate subtiles of
its copies, Definition 7.1, deduplicated) under "share a square", keeping those whose circle has c > 1. This is the same as keeping the
groups with nonempty F_G (Theorem R): the only dropped groups are unit squares, and every tile with c > 1 has c >= 4
and an interior point.
For a cluster: Z = union of the copies' interiors, F = union of the sub-pieces' interiors, W = Z - F; an edge is
separating if no sub-piece contains both squares along it; s(y) = number of separating edges at y;
d(y) = 3 - s(y) - Lap g(y); Sigma = graph on W of separating edges.
  G1  sub-pieces cover the copies, F in Z;
  G2  Z^c has no finite component;
  G3  every sub-piece has a footprint vertex outside Z;
  G4  d <= 1 on W;
  G5  every component of Sigma has at most one point with d = 1.
G0 (sub-pieces edge-connected) is asserted by gtiles.build_all, which checks that every tile is a disc.
Also checked: Sigma is a forest (a consequence of G0-G3); Lemma A's conclusion (Dhar burning of Z with F frozen leaves
exactly F); (R_T) itself (plain burning of int T_C); Lap of each copy's own pattern equals Lap g_C on the copy interior
(via the recursion), every multi-piece group is one circle with arithmetic offsets, consecutive copies overlap in
exactly one shared sub-piece, and the Step B classification table.
Usage: python3 stepA.py K [--log]     exit status nonzero on any failure.
"""
import sys, os
from collections import Counter
import gtiles as G
HERE = os.path.dirname(os.path.abspath(__file__))
N4 = ((2, 0), (-2, 0), (0, 2), (0, -2))
SQ = ((1, 1), (-1, 1), (-1, -1), (1, -1))       # the 4 squares at a vertex, cyclic order (doubled offsets)

def placed(nodes, piece):
    C, d = piece
    return G.shift(G.tile_of(nodes, C), d)

def subpieces(nodes, piece):
    C, d = piece
    if C[0] <= 1: return []
    return [(P, (d[0] + dP[0], d[1] + dP[1])) for (P, dP, Tp, sg, lab) in nodes[C].subs if Tp is not None]

def dhar(region, lap, frozen):
    unb = set(region); ch = True
    while ch:
        ch = False
        for x in list(unb):
            if x in frozen: continue
            if sum((x[0] + e[0], x[1] + e[1]) in unb for e in N4) <= lap[x] + 2: unb.discard(x); ch = True
    return unb

def analyse(nodes, cluster, lap, fails, stats, C):
    """referee-5 formulation: Z = union of the copies' interiors; F = union of the sub-pieces' interiors; W = Z - F."""
    Z = set(); D = set()
    for p in cluster:
        T = placed(nodes, p); D |= T; Z |= G.interior_boundary(T)[0]
        Cc, dd = p
        for x, v in nodes[Cc].lap.items():          # the copy's own Lemma 10.3 pattern = Lap g_C there
            if lap[(x[0] + dd[0], x[1] + dd[1])] != v: fails.append(("copy pattern mismatch", C, p)); return []
    sub = []
    for p in cluster:
        for s in subpieces(nodes, p):
            if s not in sub: sub.append(s)
    sq = [placed(nodes, s) for s in sub]
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    owner = {}
    for i, T in enumerate(sq):
        for s in T:
            if s in owner: par[find(i)] = find(owner[s])
            else: owner[s] = i
    groups = {}
    for i in range(len(sub)): groups.setdefault(find(i), []).append(i)
    gid = {}; R = {}
    for g, idx in groups.items():
        R[g] = set().union(*(sq[i] for i in idx))
        for s in R[g]: gid[s] = g
    F = set()
    for T in sq: F |= G.interior_boundary(T)[0]
    tag = (C, tuple(cluster[:2]), len(cluster))
    # G1: the sub-pieces cover the copies and their interiors lie in Z
    if set(gid) != D: fails.append(("G1 cover", tag)); return []
    if not F <= Z: fails.append(("G1 sub-piece interior outside Z", tag)); return []
    W = Z - F
    pieces_of = {}
    for i, T in enumerate(sq):
        for q in T: pieces_of.setdefault(q, set()).add(i)
    def sep(x, y):
        """the edge xy is separating iff no sub-piece contains both squares along it"""
        if x[0] == y[0]:
            yy = max(x[1], y[1]); a = (x[0] + 1, yy - 1); b = (x[0] - 1, yy - 1)
        else:
            xx = max(x[0], y[0]); a = (xx - 1, x[1] + 1); b = (xx - 1, x[1] - 1)
        return not (pieces_of[a] & pieces_of[b])
    adj = {x: [] for x in W}; nE = 0
    for x in W:
        for e in N4:
            y = (x[0] + e[0], x[1] + e[1])
            if sep(x, y):
                if y in F: fails.append(("separating neighbour frozen (impossible)", tag)); return []
                if y in W: adj[x].append(y); nE += 1
    nE //= 2
    sc = {x: sum(sep(x, (x[0] + e[0], x[1] + e[1])) for e in N4) for x in W}
    # G2: Z^c connected (no hole): flood the complement inside a box
    xs = [v[0] for v in Z]; ys = [v[1] for v in Z]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    box = {(x, y) for x in range(x0, x1 + 1, 2) for y in range(y0, y1 + 1, 2)}
    comp = box - Z
    st = [(x0, y0)]; seen = {st[0]}
    while st:
        u = st.pop()
        for e in N4:
            v = (u[0] + e[0], u[1] + e[1])
            if v in comp and v not in seen: seen.add(v); st.append(v)
    if len(seen) != len(comp): fails.append(("G2 complement of Z not connected", tag)); return []
    # G3: every sub-piece has a footprint vertex outside Z
    for i, T in enumerate(sq):
        if G.foot(T) <= Z: fails.append(("G3 sub-piece footprint inside Z", tag, sub[i])); return []
    # G4: deficits d = 3 - s - Lap <= 1, at most one deficit point per component of the separating forest
    d = {x: 3 - sc[x] - lap[x] for x in W}
    if W and max(d.values()) > 1:
        fails.append(("G4 deficit > 1", tag, [(x, sc[x], lap[x]) for x in W if d[x] > 1][:4])); return []
    seen = set(); ncomp = 0; maxdef = 0
    for x in W:
        if x in seen: continue
        ncomp += 1; st = [x]; seen.add(x); dc = 0
        while st:
            u = st.pop(); dc += (d[u] == 1)
            for y in adj[u]:
                if y not in seen: seen.add(y); st.append(y)
        maxdef = max(maxdef, dc)
    if nE != len(W) - ncomp: fails.append(("separating graph on W not a forest (cannot happen given G1-G3)", tag)); return []
    stats["deficit-1 points"] += sum(1 for x in W if d[x] == 1)
    if maxdef > 1:
        fails.append(("G5 two deficit points in one separating tree", tag, maxdef))
    # Lemma A's conclusion, checked directly: with F frozen and Z^c burnt, Dhar burning leaves exactly F
    if dhar(Z, lap, F) != F: fails.append(("Lemma A conclusion fails: W does not burn", tag)); return []
    out = []
    for g, idx in groups.items():
        pcs = [sub[i] for i in idx]
        if len(pcs) > 1:
            if len({p[0] for p in pcs}) != 1: fails.append(("group not one circle", tag)); continue
            offs = sorted(p[1] for p in pcs)
            dif = {(b[0] - a[0], b[1] - a[1]) for a, b in zip(offs, offs[1:])}
            if len(dif) != 1: fails.append(("group not arithmetic", tag)); continue
            pcs = [(pcs[0][0], o) for o in offs]
        stats[f"group size {min(len(pcs), 3)}{'+' if len(pcs) >= 3 else ''}"] += 1
        if pcs[0][0][0] > 1: out.append(pcs)
    # Step B classification (general_repair.md sec. 4): with P the copied circle, P1 its youngest parent and
    # c4 = 2(c1 + c2 + c3) - c the curvature of its Soddy precursor,
    #   k = 1:                    one 2-chain of P1 if c4 > 0 and c1 > 1, otherwise no multi-piece group;
    #   k >= 2, shared piece T_1: one (k+1)-chain of P1 (same condition), no other multi-piece group;
    #   k >= 2, shared T_2 / T_3: k 2-chains of P1 (same condition).
    P = cluster[0][0]; k = len(cluster); nd = nodes[P]
    c4 = 2 * sum(q[0] for q in nd.P) - P[0]
    big = c4 > 0 and nd.P[0][0] > 1
    sizes = sorted(len(gp) for gp in out if len(gp) > 1)
    if any(gp[0][0] != nd.P[0] for gp in out if len(gp) > 1): fails.append(("B: multi-piece group not of P1", tag))
    if k == 1:
        exp = [2] if big else []; lab = "single"
    else:
        a = subpieces(nodes, cluster[0]); b = subpieces(nodes, cluster[1])
        sh = [x for x in a if x in b]
        if len(sh) != 1 or (placed(nodes, cluster[0]) & placed(nodes, cluster[1])) != placed(nodes, sh[0]):
            fails.append(("B: consecutive copies do not overlap in exactly one shared sub-piece", tag)); return out
        pos = [lab_ for (Q, dQ, Tp, sg, lab_) in nd.subs
               if Tp is not None and (Q, (cluster[0][1][0] + dQ[0], cluster[0][1][1] + dQ[1])) == sh[0]][0]
        if pos == 1: exp = [k + 1] if big else []; lab = "shares T1"
        else: exp = [2] * k if big else []; lab = "shares T2/T3"
    stats[f"B: {lab}, {'pair overlaps (c4 > 0, c1 > 1)' if big else 'no overlapping pair'}"] += 1
    if sizes != exp: fails.append(("B: classification", tag, sizes, exp))
    return out

def run(K):
    nodes = G.build_all(K)
    fails = []; stats = Counter()
    for C in sorted(nodes):
        nd = nodes[C]; lap = G.periodic_lap(nd)
        # (S*) at the top: int T_C burns from dT_C (plain finite rigidity)
        if dhar(set(nd.lap), lap, set()): fails.append(("(R_T) fails: plain burning of int T_C leaves points", C))
        clusters = [[(C, (0, 0))]]
        while clusters:
            nxt = []
            for cl in clusters:
                stats["clusters"] += 1
                nxt += analyse(nodes, cl, lap, fails, stats, C)
            clusters = nxt
    return nodes, fails, stats

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    nodes, fails, stats = run(K)
    lines = [f"stepA.py: {len(nodes)} circles with 1 < c <= {K}; clusters {stats['clusters']}"]
    for k, v in sorted(stats.items()):
        if k != "clusters": lines.append(f"  {k}: {v}")
    fk = Counter(f[0] for f in fails)
    for k, v in fk.items(): lines.append(f"  FAIL {k}: {v}")
    seen = set()
    for f in fails:
        if f[0] not in seen: seen.add(f[0]); lines.append(f"    smallest example: {f}")
    lines.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(lines))
    if "--log" in sys.argv: open(os.path.join(HERE, "stepA.log"), "w").write("\n".join(lines) + "\n")
    sys.exit(1 if fails else 0)
