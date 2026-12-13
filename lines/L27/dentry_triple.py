"""L27 (T7), Diamond-entry case: at every level-1 junction of a generic C0 <= K whose two-square subtile A is a
Diamond tile, record the touching triple (A, B, C), the family of C0 (kinds of its three parents), A's label, B's
and C's labels and circle kinds, and the position of x among A's tips: pole/split, and WHICH tip in terms of A's
own two unit pieces (split tips lie between two units; for a pole, which D_{k-1} child holds the two squares).
Claim (natural, orchestrator): B and C never meet A at a split tip.  Usage: python3 dentry_triple.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    st = Counter(); ex = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        fam = "".join(sorted(kind(P) for P in q.P))
        subs = [u for u in q.subs if not u["deg"]]
        for x in q.h:
            sq4 = sqs_at(x); own = [[i for i, u in enumerate(subs) if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]; rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                A = subs[labs[rest[0]]]
                if kind(A["C"]) != "D": continue
                B, C = subs[Bi], subs[Ci]
                qa = quads[A["C"]]
                xa = gs(x, A["t"]); mine = [gs(sq4[k], A["t"]) for k in rest]
                ch = [u for u in qa.subs if not u["deg"] and any(s in u["sq"] for s in mine)]
                split = len(ch) == 2
                st[("family", fam, "A", A["lab"], "B,C kinds", "".join(sorted((kind(B["C"]), kind(C["C"])))),
                    "x split tip of A", split)] += 1
                st[("x split tip of A", split)] += 1
                st[("A-children at x", tuple(sorted(kind(u["C"]) for u in ch)))] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])

if __name__ == "__main__":
    main()
