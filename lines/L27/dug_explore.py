"""L27 (T7-D), chain family DUg: at each Diamond subtile A of T0 (circle D_k), at each of A's two SPLIT tips p:
which subtiles own the two squares at p outside A, and the circles of the depth-2 pieces owning them.
Also the chain index n (n = 1 for the DDU/DFU circle, n(C0) = n(X) + 1 along parents (D_k, U, X)).
Usage: python3 dug_explore.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    nidx = {}
    def chain_n(q):
        if q.C in nidx: return nidx[q.C]
        ks = sorted(kind(P) for P in q.P)
        if ks in (["D", "D", "U"], ["D", "F", "U"]): nidx[q.C] = 1; return 1
        if ks == ["D", "U", "g"]:
            X = [P for P in q.P if kind(P) == "g"][0]
            r = chain_n(quads[X]); nidx[q.C] = None if r is None else r + 1; return nidx[q.C]
        nidx[q.C] = None; return None
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        if sorted(kind(P) for P in q.P) != ["D", "U", "g"]: continue
        n = chain_n(q)
        subs = [u for u in q.subs if not u["deg"]]
        for A in subs:
            if kind(A["C"]) != "D": continue
            qa = quads[A["C"]]; inn, bd = interior_boundary(qa.sq)
            for v in bd:
                ms = [s for s in sqs_at(v) if s in qa.sq]
                if len(ms) != 2: continue
                split = len({id(u) for u in qa.subs if not u["deg"] for s in ms if s in u["sq"]}) == 2
                if not split: continue
                x = ga(v, A["t"])
                out = [s for s in sqs_at(x) if s not in A["sq"]]
                owners = [tuple(u["lab"] for u in subs if s in u["sq"]) for s in out]
                kinds = [tuple(kind(u["C"]) for u in subs if s in u["sq"]) for s in out]
                same = len(set(owners)) == 1
                st[("n", n if n is not None and n <= 3 else ">3" if n else None, "split tip of A: outside squares in one subtile", same,
                    "owner kinds", tuple(sorted(kinds)))] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])

if __name__ == "__main__":
    main()
