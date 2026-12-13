"""L27 (W2_D) tabulation. On A's tower at every top-level junction of generic C0 <= K, find the first Diamond piece
Y_D (A itself allowed). Record: its parent's kind and Y_D's label in the parent; which of Y_D's four tips x is, in
Y_D's canonical frame (relative to the tile's centre); whether that tip is a seam end (split) of Y_D; whether x is a
two-tile point of Y_D's world. Usage: python3 w2d_explore.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford[C] else "D" if fd[C] else "g")
    st = Counter()
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    def ntiles(C, x):
        q = quads[C]; sqs = [q.sq] + [{ga(s, u) for s in q.sq} for (u, al, b) in q.nb]
        own = set()
        for s in sqs_at(x):
            o = [i for i, ss in enumerate(sqs) if s in ss]
            own.add(o[0])
        return len(own)
    def tips(C):
        q = quads[C]; V = verts_of(q.sq)
        xs = [a for a, b in V]; ys = [b for a, b in V]
        return {"E": max(V, key=lambda v: (v[0], 0)), "W": min(V, key=lambda v: (v[0], 0)),
                "N": max(V, key=lambda v: (v[1], 0)), "S": min(V, key=lambda v: (v[1], 0))}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        subs = [u for u in q.subs if not u["deg"]]
        for x in q.h:
            sq4 = sqs_at(x)
            own = [[i for i, u in enumerate(subs) if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]
                rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                A = subs[labs[rest[0]]]
                C, xx, mine, parent, lab = A["C"], gs(x, A["t"]), [gs(sq4[k], A["t"]) for k in rest], q.C, A["lab"]
                while C[0] > 1 and kind(C) != "D":
                    qq = quads[C]
                    ch = [u for u in qq.subs if not u["deg"] and all(s in u["sq"] for s in mine)]
                    if not ch: C = None; break
                    u = ch[0]; parent, lab = C, u["lab"]
                    C, xx, mine = u["C"], gs(xx, u["t"]), [gs(s, u["t"]) for s in mine]
                if C is None or kind(C) != "D": st["no Diamond on tower"] += 1; continue
                qd = quads[C]
                inn, bd = interior_boundary(qd.sq)
                two = [v for v in bd if sum(1 for s in sqs_at(v) if s in qd.sq) == 2]
                def is_split(v):
                    ms = [s for s in sqs_at(v) if s in qd.sq]
                    return len({i for i, u in enumerate(qd.subs) if not u["deg"] for s in ms if s in u["sq"]}) == 2
                tp = ("2-square vertices of Y_D: %d (split %d)" % (len(two), sum(map(is_split, two))), "x among them", xx in two)
                split = is_split(xx)
                st[("first Diamond: parent kind", kind(parent), "label", lab, "x is tip", tuple(tp), "split", split,
                    "two-tile", ntiles(C, xx) == 2)] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])

if __name__ == "__main__":
    main()
