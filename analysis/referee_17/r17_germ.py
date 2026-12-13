"""R17 (germ): independent recount of L24 jcorner GERM lines, plus a LEVEL-2 refinement.
Part of r17_r1step2.py copied (jsets = L21/L27 joint sets, cited). Own code: T_C membership, k(w) (the world neighbour
holding both outside squares at w, via q.nb), level-1 / level-2 subtile ownership from annals_odo subs, seam ends.
GERM (as in jcorner): w a straight boundary point of T_C, both outside squares in ONE world neighbour k(w); c an adjacent
convex corner of T_C (edge w-c on dT_C) with c in J_{k(w)}; neither w nor c a level-1 seam end; c's square and w's two
squares in one level-1 subtile. Count w in J_{k(w)}.
LEVEL-2: the same with level-2 subtiles (the level-1 subtile's own Def. 9.3 pieces): signature (w seam end L2, c seam
end L2, one L2 subtile). Recorded for counterexamples (w in J) and non-counterexamples, to see whether level-2 data
separate them.
Usage: L21_DIR=... python3 r17_germ.py K
(original header follows)
R17: independent classifier for L24 LAP 14.1 (step 2, corrected in 5283a39), BASE states only.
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

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
st = Counter()
for C0, q in sorted(quads.items()):
    if C0[0] <= 1 or fd.get(C0, False): continue
    S = set(q.sq); J = jsets(q)
    L1 = {}; L2 = {}
    for u in q.subs:
        if u["deg"]: continue
        for s in u["sq"]: L1.setdefault(s, set()).add(u["lab"])
        P = u["P"]
        if getattr(P, "kind", None) == "gen":
            for w_ in P.subs:
                if w_["deg"]: continue
                for s in w_["sq"]: L2.setdefault((s[0] + u["t"][0], s[1] + u["t"][1]), set()).add((u["lab"], w_["lab"]))
        else:
            for s in u["sq"]: L2.setdefault(s, set()).add((u["lab"], "unit"))
    def own(L, s): return frozenset(L.get(s, ()))
    def seam(L, v): return len({own(L, s) for s in sq4(v) if s in S}) >= 2
    def m(v): return [s in S for s in sq4(v)]
    def straight(v):
        a = m(v); return sum(a) == 2 and (a[0] == a[1] or a[1] == a[2])
    verts = {(s[0] + a, s[1] + b) for s in S for a in (0, 1) for b in (0, 1)}
    for w in verts:
        if not straight(w): continue
        out = [s for s in sq4(w) if s not in S]
        ks = [k for k in range(6) if all(gs(s, q.nb[k][0]) in S for s in out)]
        if len(ks) != 1: continue
        Jw = J.get(ks[0], set())
        for d in N4:
            c = ga(w, d)
            if sum(m(c)) != 1: continue
            shared = [s for s in sq4(c) if s in sq4(w)]
            if sum(s in S for s in shared) != 1: continue
            if c not in Jw: continue
            cs = [s for s in sq4(c) if s in S][0]; ws = [s for s in sq4(w) if s in S]
            same1 = len({own(L1, s) for s in ws}) == 1 and own(L1, cs) == own(L1, ws[0])
            if seam(L1, w) or seam(L1, c) or not same1: continue
            inJ = w in Jw
            st[("GERM (level 1)", "w in J_{k(w)}", inJ)] += 1
            same2 = len({own(L2, s) for s in ws}) == 1 and own(L2, cs) == own(L2, ws[0])
            st[("LEVEL-2 signature", "w seam L2", seam(L2, w), "c seam L2", seam(L2, c), "one L2 subtile", same2, "w in J", inJ)] += 1
for k_ in sorted(st, key=str): print(k_, st[k_])
