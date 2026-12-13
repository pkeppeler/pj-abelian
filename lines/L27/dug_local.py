"""L27 (T7-D) DUg: local pattern at the split tips of Diamond subtiles A, by chain index n.
For each DUg circle (and the DDU/DFU base n = 1), each Diamond subtile A, each split tip p of A: the ownership pattern
of the 6x6 block of squares around p, as (label of the owning level-1 subtile or 'out'), translated to p.
If the pattern set at each (key, A-label, tip) is the same for all n >= n0, the configuration at A's split tips is
n-independent, and a finite check plus induction on n would settle DUg.  Usage: python3 dug_local.py K [R]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1]); R = int(sys.argv[2]) if len(sys.argv) > 2 else 3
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
    pats = defaultdict(lambda: defaultdict(set))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        n = chain_n(q)
        if n is None: continue
        Dk = max((P for P in q.P if kind(P) == "D"), key=lambda P: P[0])
        Uc = [P for P in q.P if kind(P) == "U"][0]
        subs = [u for u in q.subs if not u["deg"]]
        for A in subs:
            if kind(A["C"]) != "D" or A["C"] != Dk: continue
            qa = quads[A["C"]]; inn, bd = interior_boundary(qa.sq)
            for v in bd:
                ms = [s for s in sqs_at(v) if s in qa.sq]
                if len(ms) != 2: continue
                if len({id(u) for u in qa.subs if not u["deg"] for s in ms if s in u["sq"]}) != 2: continue
                p = ga(v, A["t"])
                pat = []
                for a in range(-R, R):
                    for b in range(-R, R):
                        s = (p[0] + a, p[1] + b)
                        o = [("A" if u is A else kind(u["C"]) + u["lab"][1]) for u in subs if s in u["sq"]]
                        pat.append(tuple(sorted(o)) if o else ("out",))
                k = [kk for kk in range(2, 400) if 2 * kk * (kk + 1) == Dk[0]][0]
                pats[(Uc, A["lab"], gs(gk(2, v), qa.D))][(n, k)].add(tuple(pat))
    for key, d in sorted(pats.items(), key=str):
        byn = defaultdict(set)
        for (n, k), s in d.items(): byn[n] |= s
        allp = set().union(*byn.values())
        print("key", key, "n values", sorted(byn), "distinct local patterns", len(allp),
              "patterns per n", [len(byn[n]) for n in sorted(byn)])

if __name__ == "__main__":
    main()
