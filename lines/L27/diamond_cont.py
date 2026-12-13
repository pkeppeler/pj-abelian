"""L27: (P), Diamond clause, continuation part. For every Diamond canonical tile D (c <= K) and each of its four tips
(boundary vertices where D owns exactly 2 squares): split or not (the two squares in two different subtiles), and at
a NON-split tip: the child owning both squares, its kind, and whether x is again a non-split tip of it (Diamond child)
or a seam end of it (Ford child, c = 4). Also: the split tips' direction relative to the tile centre.
Usage: python3 diamond_cont.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    isdia = {C: fd[C] and not isford[C] for C in quads}
    st = Counter()
    def tips(qq):
        inn, bd = interior_boundary(qq.sq)
        return [v for v in bd if sum(1 for s in sqs_at(v) if s in qq.sq) == 2]
    def split(qq, v):
        ms = [s for s in sqs_at(v) if s in qq.sq]
        own = [[u for u in qq.subs if not u["deg"] and s in u["sq"]] for s in ms]
        return own, len({id(o[0]) for o in own}) == 2
    for C, q in sorted(quads.items()):
        if not isdia[C]: continue
        tp = tips(q)
        st[("Diamond tiles: number of tips", len(tp))] += 1
        cx, cy = q.D[0] / 2, q.D[1] / 2
        for v in tp:
            own, sp = split(q, v)
            direction = "horizontal" if v[1] == cy else "vertical" if v[0] == cx else "other"
            st[("tip", direction, "split", sp)] += 1
            if sp: continue
            u = own[0][0]; C2 = u["C"]; v2 = gs(v, u["t"])
            if C2 in quads and isdia[C2]:
                own2, sp2 = split(quads[C2], v2)
                st[("non-split tip -> Diamond child", "x a tip of child", v2 in tips(quads[C2]), "child split there", sp2)] += 1
            elif C2 in quads and isford[C2]:
                own2, sp2 = split(quads[C2], v2)
                st[("non-split tip -> Ford child c=%d" % C2[0], "x a seam end of the child", sp2)] += 1
            else:
                st[("non-split tip -> other child", C2)] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])

if __name__ == "__main__":
    main()
