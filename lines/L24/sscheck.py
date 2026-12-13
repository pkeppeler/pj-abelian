"""L24 (SS) census, intrinsic to F: for every Ford circle F (c <= K, every orientation in the sec. 9-10 construction), every
S-adjacent placement h (L26 cmp_df.placements, rebuilt here), every vertex x with F owning exactly 2 squares and every
diagonal (F-square, h-square) pair: is it a 9.6D failure (no subtile of F owning the F-square has L*, R or S to h)?
Tabulated by the type of x (plain side, opposite-sign seam end, same-sign seam end) and c = 4 vs c > 4.
Usage: python3 sscheck.py K LIBDIR"""
import sys, os
from collections import Counter
LIB = sys.argv[2]
for d in ("L23", "L25", "L26"): sys.path.insert(0, os.path.join(LIB, d))
import l25common as LC
from l25common import sqs_at, subs_of
import annals_odo as AO
from fractions import Fraction as Fr
K = int(sys.argv[1]); W = LC.World(K); st = Counter()
def mi(z): return (z[1], -z[0])
for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
    if not any(p[0] == 0 for p in q.P): continue
    h0 = LC.place(q, (0, 0), (0, 0)); subs0 = subs_of(h0)
    vs, as_ = AO.vi0(q)
    for i in range(3):
        Ci = q.P[i]
        if Ci[0] == 0: continue
        Pi = W.get(Ci)
        sv = LC.ga(vs[i], LC.gi(vs[i])); sa = LC.ga(as_[i], mi(as_[i]))
        for s in range(4):
            dv, da = sv, sa
            for _ in range(s): dv = LC.gi(dv); da = mi(da)
            tt = LC.gs(LC.ga(q.D, dv), Pi.D); t = (tt[0] // 2, tt[1] // 2)
            Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2)); al = (int(Sh[0] - Pi.S[0]), int(Sh[1] - Pi.S[1]))
            h = LC.place(Pi, t, al)
            for x in h[4] & h0[4]:
                sq = sqs_at(x)
                nF = sum(1 for z in sq if z in h0[3])
                if nF != 2: continue
                own = [[lb for (k, lb) in subs0 if z in k[3]] for z in sq]
                insq = [j for j in range(4) if sq[j] in h0[3]]
                labs = {tuple(own[j]) for j in insq}
                seam = "seam end" if len(labs) > 1 else "plain side"
                if seam == "seam end":
                    sg = {l[0][1] for l in labs}
                    seam += " same-sign" if len(sg) == 1 else " opposite-sign"
                for (a_, b_) in LC.DIAGS:
                    if sq[a_] in h0[3] and sq[b_] in h[3]:
                        rels = [tuple(sorted(W.rel(k, h))) for (k, _) in subs0 if sq[a_] in k[3]]
                        fail = not any(set(r) & {"L*", "R", "S"} for r in rels)
                        st[(seam, "unit" if q.C[0] == 4 else "c>4", "FAIL" if fail else "ok:" + ",".join(sorted({x for r in rels for x in r})))] += 1
for k in sorted(st): print(k, st[k])
