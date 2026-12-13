"""R17: independent classifier for L24 LAP 14.1 (step 2, corrected in 5283a39), BASE states only.
Own code for: the base-state enumeration (k = 3 junctions of X's level-1 tiling, and the c4 = 0 centre), A and the own
direction k, the two dT_A-neighbours of x, and the X-level owner pattern at j WITH OVERLAPS KEPT (a square may belong
to both T1+ and T1-). Cited (L21 ae0587d via L27, copied verbatim from L24 jcorner.py's loop): the joint sets J_k(C).
Classification of each own-direction joint j at boundary distance 1 from x (N = the tile across the unit edge x-j
from A, at X level):
  E  >= 3 distinct tiles (or a square outside T_X) at j, A owns exactly 1 square at j (convex corner of T_A)
  K  only A and N at j, A owns 1 (N wraps A's corner)
  O  only A and N at j, {A, N} = {T1+, T1-}, 2 of the 4 squares in both, A owns 3 (reflex corner of T_A)
  OTHER  anything else (must not occur)
Also records, for EVERY dT_A-neighbour of x (joint or not), the same pattern, as context.
Usage: L21_DIR=<lines tree at ae0587d>/L21 python3 r17_r1step2.py K"""
import sys, os
_h = os.environ["L21_DIR"]; sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from corner_tower import ct_string, ct_edges, ct_tile_at
from collections import Counter
K = int(sys.argv[1])
quads, units, globs, laps, fd, get = build_all(K)
NE, NW, SW, SE = (0, 0), (-1, 0), (-1, -1), (0, -1)
def sq4(v): return [(v[0] + a, v[1] + b) for (a, b) in (NE, NW, SW, SE)]
def jsets(q):
    J = {}
    for k in range(6):
        Ci = q.P[k // 2]
        if Ci[0] == 0: continue
        u = q.nb[k][0]
        Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
        R = ct_string(quads, Ci, Dm, Dp, q.C); Sg = ct_string(quads, Ci, Dp, Dm, q.C)
        E2 = [gk(2, e) for e in ct_edges(quads, Ci, q.C)]
        fp = {}
        def foot(Dc):
            if Dc not in fp: fp[Dc] = ct_tile_at(get, units, Ci, Dc)[1]
            return fp[Dc]
        Rset, Sset = set(R), set(Sg); rhos = []
        for path, other in ((R, Sset), (Sg, Rset)):
            for X, Y in zip(path, path[1:]):
                Z = [ga(X, e) for e in E2 if ga(X, e) in other and gs(Y, ga(X, e)) in E2]
                if len(Z) != 1: continue
                cv = verts_of(foot(X)) & verts_of(foot(Y)) & verts_of(foot(Z[0]))
                if len(cv) != 1: continue
                rhos.append(next(iter(cv)))
        J[k] = set(rhos)
    return J
Jcache = {}
st = Counter(); bad = []
for C0, q in sorted(quads.items()):
    if C0[0] <= 1 or fd.get(C0, False): continue
    own = {}
    labs = {}
    for u in q.subs:
        if u["deg"]: continue
        labs[u["lab"]] = u
        for s in u["sq"]: own.setdefault(s, set()).add(u["lab"])
    xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]
    c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
    for vx in range(min(xs), max(xs) + 2):
        for vy in range(min(ys), max(ys) + 2):
            v = (vx, vy); S4 = sq4(v)
            if not all(s in own and len(own[s]) == 1 for s in S4): continue
            ow = [next(iter(own[s])) for s in S4]
            centre = (2 * vx == q.D[0] and 2 * vy == q.D[1] and c4 == 0)
            if not (len(set(ow)) == 3 or centre): continue
            for A in set(ow):
                mine = [s for s, o in zip(S4, ow) if o == A]
                if len(mine) != 2: continue
                uA = labs[A]; CA = uA["C"]
                if CA[0] <= 1 or fd.get(CA, True): st[("state skipped: A not generic",)] += 1; continue
                qA = quads[CA]; tA = uA["t"]; SA = set(qA.sq)
                xl = (vx - tA[0], vy - tA[1]); others = [(s[0] - tA[0], s[1] - tA[1]) for s, o in zip(S4, ow) if o != A]
                ks = [k for k in range(6) if all(gs(s, qA.nb[k][0]) in SA for s in others)]
                if len(ks) != 1: bad.append(("own direction not unique", C0, v, A, ks)); continue
                k = ks[0]
                if CA not in Jcache: Jcache[CA] = jsets(qA)
                Jk = Jcache[CA].get(k, set())
                st[("generic base state", "centre" if centre else "junction")] += 1
                d = gs(mine[0], mine[1])                        # the two A squares are adjacent
                if d not in ((1, 0), (-1, 0), (0, 1), (0, -1)): bad.append(("A pair not adjacent", C0, v, A)); continue
                # A's squares at x lie on one side of a straight boundary edge through x, parallel to d
                for sgn in (1, -1):
                    j = (vx + sgn * d[0], vy + sgn * d[1])         # absolute; dT_A-neighbour along the A|other edge
                    jl = (j[0] - tA[0], j[1] - tA[1])
                    S4j = sq4(j); owj = [own.get(s, {"outside"}) for s in S4j]
                    nA = sum(1 for o in owj if A in o)
                    # N: the square across the edge x-j from A; the edge x-j has 2 incident squares (one each side)
                    ex = sorted([v, j]); 
                    if ex[0][0] == ex[1][0]:   # vertical edge at x = ex[0][0], y in [ex0y, ex0y+1]
                        inc = [(ex[0][0], ex[0][1]), (ex[0][0] - 1, ex[0][1])]
                    else:
                        inc = [(ex[0][0], ex[0][1]), (ex[0][0], ex[0][1] - 1)]
                    Ns = [o for s in inc for o in own.get(s, {"outside"}) if o != A]
                    tiles = set().union(*owj)
                    ovl = sum(1 for o in owj if len(o) >= 2)
                    N = Ns[0] if len(set(Ns)) == 1 else None
                    if len(tiles) >= 3 and nA == 1: typ = "E"
                    elif N is not None and tiles == {A, N} and nA == 1 and ovl == 0: typ = "K"
                    elif N is not None and tiles == {A, N} and {A, N} == {(1, "+"), (1, "-")} and ovl == 2 and nA == 3: typ = "O"
                    else: typ = "OTHER(nA=%d, tiles=%d, ovl=%d)" % (nA, len(tiles), ovl)
                    isj = jl in Jk
                    st[("dT_A-neighbour j", "joint" if isj else "not a joint", typ)] += 1
                    if isj and typ.startswith("OTHER"): bad.append(("joint of other type", C0, v, A, j, owj))
for k_ in sorted(st, key=str): print(k_, st[k_])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
