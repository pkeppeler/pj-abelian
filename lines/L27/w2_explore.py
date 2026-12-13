"""L27 (W2) exploration. W-step: T canonical tile of circle C (any kind, c > 1), x in dT with T owning exactly two
(adjacent) squares at x and x a TWO-TILE point of T's world; S a child of T owning both squares. Is x a two-tile point
of S's own world (canonical frame of S's circle, x - t_S)?  Usage: python3 w2_explore.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "unit" if C[0] == 1 else ("Ford" if isford[C] else "Diamond" if fd[C] else "generic")
    cache = {}
    def ntiles(C, x):
        """number of level-0 tiles of C's world (canonical frame) owning the four squares at x"""
        if C not in cache:
            q = quads[C]; W = []
            world(q, (0, 0), (0, 0), 0, W, maxdepth=0)
            sqs = [q.sq] + [{ga(s, u) for s in q.sq} for (u, al, b) in q.nb]
            cache[C] = sqs
        sqs = cache[C]
        own = set()
        for s in sqs_at(x):
            o = [i for i, ss in enumerate(sqs) if s in ss]
            if len(o) != 1: return None
            own.add(o[0])
        return len(own)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        inn, bd = interior_boundary(q.sq)
        for x in bd:
            mine = [s for s in sqs_at(x) if s in q.sq]
            if len(mine) != 2: continue
            n = ntiles(q.C, x)
            if n != 2: continue
            for u in q.subs:
                if u["deg"] or not all(s in u["sq"] for s in mine): continue
                C2 = u["C"]
                if C2[0] == 1: st[(kind(q.C), "child is a unit")] += 1; continue
                n2 = ntiles(C2, gs(x, u["t"]))
                st[(kind(q.C), "->", kind(C2), "two-tile in child's world", n2 == 2)] += 1
                if n2 != 2 and len(ex) < 6: ex.append((q.C, x, u["lab"], C2, n2))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("EX", e)

if __name__ == "__main__":
    main()
