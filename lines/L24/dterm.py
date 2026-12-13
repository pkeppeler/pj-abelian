# L24 route (b), Diamond terminals. The Diamond terminal steps of the (B-F, c4 > 0) traces all have Q = the c = 12
# Diamond (both copies) and the two-square member = the Ford parent tile (c = 4). This script enumerates EVERY T4 and T5
# instance pattern of annals_succ.instance (all parent slots, all rotations s = 0..3) at every Diamond Q <= K, builds
# the three members in Q's frame (centre T_Q; Q-copy / parent tiles at the instance's centroid offsets), and for every
# genuine triple (pairwise edge-touching, unique common vertex x) whose two-square member at x is a FORD tile, records
# whether x is a non-corner point of that tile's LINE-FACING side (normal parallel to its line vector v_i0).
# At c = 12 this is an exhaustive finite check (the configuration depends only on (Q, kind, slots, s)): a proof for
# those two circles. Usage: python3 dterm.py K   (L23_DIR = lines/L23 at 8870f90)
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
K = int(sys.argv[1]); sys.argv = [sys.argv[0], "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter

def main():
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isford = lambda C: C in quads and any(p[0] == 0 for p in quads[C].P)
    isdiam = lambda C: C in quads and not isford(C) and sum(1 for p in quads[C].P if p[0] == 1) >= 2
    def rot(s_, v):
        for _ in range(s_): v = gi(v)
        return v
    def place(C, dcent):         # tile of circle C with doubled centroid dcent
        P = get(C); t = gs(dcent, P.D); assert t[0] % 2 == 0 and t[1] % 2 == 0
        t = (t[0] // 2, t[1] // 2); return {ga(s, t) for s in P.sq}
    def lineside(C, S, x):
        Pq = quads[C]; vs, _ = AO.vi0(Pq); li = [m for m, P_ in enumerate(Pq.P) if P_[0] == 0][0]; lv = vs[li]
        xs = [a for a, b in S]; ys = [b for a, b in S]
        x0, x1, y0, y1 = min(xs), max(xs) + 1, min(ys), max(ys) + 1
        if x[0] in (x0, x1) and y0 < x[1] < y1: nrm = "x"
        elif x[1] in (y0, y1) and x0 < x[0] < x1: nrm = "y"
        else: return "corner/other"
        return "line-facing" if (nrm == "x" and lv[1] == 0) or (nrm == "y" and lv[0] == 0) else "NON-line"
    st = Counter()
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdiam(Q.C): continue
        vs, _ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}
        X = set(Q.sq)
        insts = []
        for Pi, vi in par.items():
            if Pi[0] == 0: continue
            for s_ in range(4):
                insts.append((("T4", s_ % 2), {"centre": (Q.C, X), "Qcopy": (Q.C, {ga(a, rot(s_, vi)) for a in X}),
                                               "tile_i": (Pi, place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi))))))}))
                for Pj, vj in par.items():
                    if Pj == Pi or Pj[0] == 0: continue
                    insts.append((("T5", s_ % 2), {"centre": (Q.C, X), "tile_i": (Pi, place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi)))))),
                                                   "tile_j": (Pj, place(Pj, ga(Q.D, rot(s_, gs(vj, gi(vj))))))}))
        for (kind, par_), M in insts:
            V = [verts_of(S) for _, S in M.values()]
            com = V[0] & V[1] & V[2]
            if len(com) != 1: continue
            (x,) = tuple(com)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [n for n, (C, S) in M.items() if sum(s in S for s in sq4) == 2]
            if len(two) != 1 or not isford(M[two[0]][0]): continue
            C2, S2 = M[two[0]]
            tag = "c = 12" if Q.C[0] == 12 else "c > 12"
            st[(tag, kind, "s parity", par_, "Ford two-square member", two[0], "x on", lineside(C2, S2, x))] += 1
    for k, v in sorted(st.items(), key=str): print(" ", k, v)

main()
