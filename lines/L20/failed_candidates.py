"""L20: reproduce the candidate Step A lemmas that FAIL on real tiles, with their smallest counterexamples
(general_repair.md sec. 3.1-3.2). Clusters are generated as in stepA.py (square-sharing groups of sub-pieces).

 F1  "Ford-style Step A": with Z^c burnt and sub-piece interiors frozen, the Lap = 1 points that touch burnt points
     burn, then every junction (Lap <= 0) burns in ONE round, and nothing is left. (Referee 5 sec. 3.2 for Ford tiles.)
 F2  "S* / group-dissection form": with D = union of the copies and Z* = int D, every group region R(G) contains a
     vertex of dD (hypothesis H3 of the first attempt).
 F3  same form, H5: every component of the group-interface forest on W* = int D - U int R(G) contains at most one
     point with deficit 3 - m - Lap = 1 (m = number of groups at the point).
For each, prints the number of failing clusters and the failing cluster of smallest top curvature.
Usage: python3 failed_candidates.py K
"""
import sys
import gtiles as G
import stepA as S
N4, SQ = S.N4, S.SQ
K = int(sys.argv[1]) if len(sys.argv) > 1 else 60
nodes = G.build_all(K)

def nb(x): return [(x[0] + e[0], x[1] + e[1]) for e in N4]

def groups(cluster):
    sub = []
    for p in cluster:
        for s in S.subpieces(nodes, p):
            if s not in sub: sub.append(s)
    sq = [S.placed(nodes, s) for s in sub]
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: i = par[i]
        return i
    own = {}
    for i, T in enumerate(sq):
        for q in T:
            if q in own: par[find(i)] = find(own[q])
            else: own[q] = i
    gs = {}
    for i in range(len(sub)): gs.setdefault(find(i), []).append(i)
    return sub, sq, list(gs.values())

def f1_rounds(cluster, lap):
    Z = set()
    for p in cluster: Z |= G.interior_boundary(S.placed(nodes, p))[0]
    sub, sq, _ = groups(cluster)
    F = set()
    for T in sq: F |= G.interior_boundary(T)[0]
    W = Z - F; burnt = set(); rounds = 0
    def isb(y): return y not in Z or y in burnt
    while True:
        ch = True
        while ch:
            ch = False
            for x in W - burnt:
                if lap[x] >= 1 and any(isb(y) for y in nb(x)): burnt.add(x); ch = True
        new = [x for x in W - burnt if sum(isb(y) for y in nb(x)) >= 2 - lap[x]]
        if not new: break
        rounds += 1; burnt |= set(new)
    return rounds, burnt == W

def f23(cluster, lap):
    D = set()
    for p in cluster: D |= S.placed(nodes, p)
    intD, bdD = G.interior_boundary(D)
    sub, sq, gs = groups(cluster)
    gid = {}; R = []
    for gi, idx in enumerate(gs):
        Rg = set().union(*(sq[i] for i in idx)); R.append(Rg)
        for q in Rg: gid[q] = gi
    h3 = any(not (G.foot(Rg) & bdD) for Rg in R)
    m = {x: len({gid[(x[0] + o[0], x[1] + o[1])] for o in SQ}) for x in intD}
    W = {x for x in intD if m[x] >= 2}
    d = {x: 3 - m[x] - lap[x] for x in W}
    def sep(x, y):
        if x[0] == y[0]:
            yy = max(x[1], y[1]); a = (x[0] + 1, yy - 1); b = (x[0] - 1, yy - 1)
        else:
            xx = max(x[0], y[0]); a = (xx - 1, x[1] + 1); b = (xx - 1, x[1] - 1)
        return gid[a] != gid[b]
    seen = set(); h5 = False
    for x in W:
        if x in seen: continue
        st = [x]; seen.add(x); dc = 0
        while st:
            u = st.pop(); dc += (d[u] == 1)
            for y in nb(u):
                if y in W and y not in seen and sep(u, y): seen.add(y); st.append(y)
        h5 |= dc > 1
    return h3, h5

res = {"F1": [], "F2": [], "F3": []}
for C in sorted(nodes):
    lap = G.periodic_lap(nodes[C]); clusters = [[(C, (0, 0))]]
    while clusters:
        nxt = []
        for cl in clusters:
            r, ok = f1_rounds(cl, lap)
            if r >= 2 or not ok: res["F1"].append((C, cl[:2], len(cl), r))
            h3, h5 = f23(cl, lap)
            if h3: res["F2"].append((C, cl[:2], len(cl)))
            if h5: res["F3"].append((C, cl[:2], len(cl)))
            sub, sq, gs = groups(cl)
            for idx in gs:
                pcs = sorted((sub[i] for i in idx), key=lambda p: p[1])
                if pcs[0][0][0] > 1: nxt.append(pcs)
        clusters = nxt
print(f"failed_candidates.py: circles with 1 < c <= {K}: {len(nodes)}")
for k, v in res.items():
    print(f"  {k}: {len(v)} failing clusters; smallest: {min(v, key=lambda t: (t[0][0], t[2])) if v else None}")
