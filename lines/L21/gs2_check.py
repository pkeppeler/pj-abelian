"""L21 gs2_check.py (JC.md sec. 2.22): positional dichotomy for seam ends of generic tiles at two-tile points.
For every generic tile T (c <= K) and every boundary vertex x where T owns exactly 2 squares and x is a two-tile point
of T's world (one lattice translate T + v owns the other two), with v = +-v_j of T's lattice and C_i the parent circle
paired with v_j (ref8 lattice_of / quad order, as in k3_pairs.py):
  F1: is there ONE piece of T's hierarchy of circle C_i owning both squares? (vs two different C_i pieces, vs none)
  split: do the two squares lie in different subtiles of T (seam end)?
Usage: python3 gs2_check.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h)
import r2_dom as RD
from collections import Counter
R8 = RD.R8
def main():
    K = int(sys.argv[1]); quads, tiles, get = R8.build(K); st = Counter()
    def hier(P, sh):
        out = [(P, sh, frozenset(R8.shift(get(P).S, sh)))]
        if P[0] > 1:
            for (Q, sh2, pt) in tiles[P].subs:
                if sh2 is None: continue
                out += hier(Q, (sh[0] + sh2[0], sh[1] + sh2[1]))
        return out
    for C, T in tiles.items():
        if C[0] <= 4: continue
        qcs = sorted(Q[0] for Q in T.quad[1:4])
        if qcs[0] == 0 or qcs[1] == 1: continue          # generic only
        lat = R8.lattice_of(T); qs = T.quad[1:4]
        H = hier(C, (0, 0))
        lvl1 = [frozenset(R8.shift(get(P).S, sh)) for (P, sh, pt) in T.subs if sh is not None]
        inner = R8.inner(T.S)
        for x in R8.foot(T.S):
            if x in inner: continue
            sq = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            mine = [q for q in sq if q in T.S]
            if len(mine) != 2: continue
            dirs = [(j, sg) for j, v in enumerate(lat) for sg in (1, -1)
                    if any(q in R8.shift(T.S, (sg * v[0], sg * v[1])) for q in sq if q not in T.S)]
            if len(dirs) != 1: continue
            j = dirs[0][0]; Ci = qs[j]
            own = [set(i for i, U in enumerate(lvl1) if q in U) for q in mine]
            split = not (own[0] & own[1])
            ci_pieces = [(P, sh) for (P, sh, S) in H if P == Ci and any(q in S for q in mine)]
            both = [(P, sh) for (P, sh, S) in H if P == Ci and all(q in S for q in mine)]
            f1 = "one C_i piece owns both" if both else ("two C_i pieces" if len(ci_pieces) >= 2 else ("one C_i piece owns one" if ci_pieces else "no C_i piece"))
            st[("split" if split else "no split", "c_i " + ("1" if Ci[0] == 1 else ">1"), f1)] += 1
    out = ["gs2_check.py: K = %d, generic tiles, two-square two-tile boundary vertices" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "gs2_check_%d.log" % K), "w").write("\n".join(out) + "\n")
main()
