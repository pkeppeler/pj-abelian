"""L27 (W2) along JC towers. At every top-level junction x of a generic C0 <= K (A two squares, B, C one each), walk
A's tower Y_0 = A, Y_1, ... while one child owns both A-squares. At each Y (in Y's OWN canonical world):
  W2: x is a two-tile point (one translate Y + lam owns the other two squares);
  and for the step Y -> Y' (child owning both A-squares): the child of Y + lam owning the other squares, its label vs
  Y''s label, and whether lam lies in Lambda_{C_Y'} (then Y' + lam is a tile of Y''s world).
Also the same quantities at every 2-square boundary point of every canonical tile (GENERAL), for contrast.
Usage: python3 w2_tower.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford[C] else "D" if fd[C] else "g")
    def inlat(C, v):
        if C[0] == 1: return True
        a_, b_ = globs[C].coords(v)
        return a_.denominator == 1 and b_.denominator == 1
    def analyse(C, x, mine, tag, st, ex):
        """C canonical, x with T owning squares `mine` (2 adjacent). returns (two-tile?, child or None, x)"""
        q = quads[C]
        tr = [(0, 0)] + [u for (u, al, b) in q.nb]
        others = [s for s in sqs_at(x) if s not in mine]
        own = {s: [j for j, u in enumerate(tr) if gs(s, u) in q.sq] for s in sqs_at(x)}
        if any(len(v) != 1 for v in own.values()): st[(tag, "ambiguous")] += 1; return None
        nb = {own[s][0] for s in others}
        two = len(nb) == 1
        st[(tag, kind(C), "two-tile", two)] += 1
        ch = [u for u in q.subs if not u["deg"] and all(s in u["sq"] for s in mine)]
        if not ch: return None
        S = ch[0]
        if two:
            lam = tr[nb.pop()]
            och = [u for u in q.subs if not u["deg"] and any(gs(s, lam) in u["sq"] for s in others)]
            same = len(och) == 1 and och[0]["lab"] == S["lab"]
            st[(tag, kind(C), "->", kind(S["C"]), "other side: one child with the same label", same,
                "lam in Lambda(child)", inlat(S["C"], lam) if S["C"][0] > 1 else "unit")] += 1
        if S["C"][0] == 1: return None
        return S["C"], gs(x, S["t"]), [gs(s, S["t"]) for s in mine]
    st = Counter(); ex = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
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
                cur = (A["C"], gs(x, A["t"]), [gs(sq4[k], A["t"]) for k in rest])
                while cur is not None and cur[0][0] > 1:
                    cur = analyse(cur[0], cur[1], cur[2], "JC", st, ex)
    for k in sorted(st, key=str): print("  ", k, st[k])

if __name__ == "__main__":
    main()
