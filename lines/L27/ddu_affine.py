"""L27 (T7-D), base families: is the junction geometry affine in k?
For every generic C0 <= K whose parents are (D_k, D_{k-1} or the c=4 Ford block, U) (families DDU / DFU), group by
the "shape key" (which Diamond chain, which unit circle, orientation of the quadruple), order by k, and record per
junction (labelled by the subtile labels of A, B, C): rho - cent(T0) (doubled) and the offset tau = rho - cent(A).
Check second differences in k vanish.  Usage: python3 ddu_affine.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    rows = defaultdict(dict)
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        ks = [kind(P) for P in q.P]
        if sorted(ks) not in (["D", "D", "U"], ["D", "F", "U"]): continue
        cD = max(P[0] for P in q.P if kind(P) == "D")
        k = [kk for kk in range(2, 200) if 2 * kk * (kk + 1) == cD][0]
        U = [P for P in q.P if kind(P) == "U"][0]
        slots = tuple(ks)
        subs = [u for u in q.subs if not u["deg"]]
        juncs = []
        for x in q.h:
            sq4 = sqs_at(x); own = [[i for i, u in enumerate(subs) if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [subs[o[0]]["lab"] for o in own]
            if len(set(labs)) != 3: continue
            juncs.append((tuple(sorted(set(labs))), gs(gk(2, x), q.D)))
        # shape key: slot kinds, unit circle, and the direction class of v vectors (sign pattern)
        sgn = lambda a: (a > 0) - (a < 0)
        key = (slots, U, tuple(tuple(sgn(c) for c in v) for v in q.v))
        rows[key][k] = (q.C, sorted(juncs))
    nkeys = 0; nok = 0; nbad = 0
    for key, byk in sorted(rows.items(), key=str):
        ks_ = sorted(byk)
        nkeys += 1
        if len(ks_) < 3:
            print("key", key, "k values", ks_, "(too few for an affinity test)"); continue
        ok = True
        for a, b, c in zip(ks_, ks_[1:], ks_[2:]):
            if not (b - a == c - b): continue
            ja, jb, jc = byk[a][1], byk[b][1], byk[c][1]
            if [l for l, _ in ja] != [l for l, _ in jb] or [l for l, _ in jb] != [l for l, _ in jc]:
                ok = False; print("label pattern changes", key, a, b, c); continue
            for (la, ra), (lb, rb), (lc, rc) in zip(ja, jb, jc):
                if (ra[0] - 2 * rb[0] + rc[0], ra[1] - 2 * rb[1] + rc[1]) != (0, 0):
                    ok = False
        print("key", key, "k values", ks_, "junction offsets affine in k:", ok)
        nok += ok; nbad += (not ok)
    print("keys", nkeys, "affine", nok, "not affine", nbad)

if __name__ == "__main__":
    main()
