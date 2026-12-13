"""L27 exploration for the (EF) terminal-circle question. At every top-level junction x of a generic T0 (A owns two
squares, B and C one each; boundary_check.py's enumeration), record:
 - A's tower at x down to the first piece A' whose two squares at x lie in different children E, E' (the split);
 - for each of B, C: the tower at x owning its square, and whether it contains the mirror Q of the A-child E/E'
   edge-adjacent across A's side (same circle, square = child's square set reflected through the side line);
 - the circle relations: is circle(Q) a parent / ancestor of circle(B)? which slot? and C0's parents.
Usage: python3 ef_explore.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); rows = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    def parents(C): return quads[C].P if C in quads else ()
    def ancestors(C):
        out = set(); todo = [C]
        while todo:
            D = todo.pop()
            for P in parents(D):
                if P[0] > 0 and P not in out: out.add(P); todo.append(P)
        return out
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        subs = kids[0]
        def tower(i, s):
            out = [i]
            while True:
                nx = [k for k in kids[out[-1]] if s in W[k]["sq"]]
                if not nx: return out
                out.append(nx[0])
        for x in q.h:
            sq4 = sqs_at(x)
            own = [[i for i in subs if s in W[i]["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]
                rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                Ai = labs[rest[0]]
                # A's tower: follow while one child owns both A squares
                sA = [sq4[k] for k in rest]
                cur = Ai; path = [W[Ai]["C"]]
                while True:
                    ch = [[k for k in kids[cur] if s in W[k]["sq"]] for s in sA]
                    if not ch[0] or not ch[1]: split = None; break
                    if ch[0][0] == ch[1][0]: cur = ch[0][0]; path.append(W[cur]["C"]); continue
                    split = (cur, ch[0][0], ch[1][0]); break
                if split is None: st["A tower never splits"] += 1; continue
                Ap, E0, E1 = split
                st[("split piece", "Ford" if fd.get(W[Ap]["C"]) else "other", "depth below A", len(path) - 1)] += 1
                for side, Xi, sidx in (("B", Bi, a_), ("C", Ci, b_)):
                    sX = sq4[sidx]
                    # the A child owning the A-square edge-adjacent to sX
                    adj = [k for k, s in zip((E0, E1), sA) if abs(s[0] - sX[0]) + abs(s[1] - sX[1]) == 1][0]
                    E = W[adj]
                    # mirror through the side line: the side is perpendicular to d (= y - x); reflect squares
                    if d[0] != 0:   # side is vertical line x = x[0]
                        mir = {(2 * x[0] - 1 - a, b) for (a, b) in E["sq"]}
                    else:
                        mir = {(a, 2 * x[1] - 1 - b) for (a, b) in E["sq"]}
                    tw = tower(Xi, sX)
                    hit = [i for i in tw if W[i]["sq"] == mir and W[i]["C"] == E["C"]]
                    X = W[Xi]
                    rel = ("Q = X" if hit and hit[0] == Xi else
                           "circle(Q) parent of circle(X)" if E["C"] in parents(X["C"]) else
                           "circle(Q) ancestor of circle(X)" if E["C"] in ancestors(X["C"]) else "unrelated")
                    st[(side, "mirror on X's tower", bool(hit), rel)] += 1
                    # relation of E's circle to A's circle and to C0's parents
                    st[("E circle", "parent of A" if E["C"] in parents(W[Ai]["C"]) else
                        "ancestor of A" if E["C"] in ancestors(W[Ai]["C"]) else "?",
                        "is a parent of C0" if E["C"] in q.P else "not a parent of C0")] += 1
                    selfanc = lambda C: ancestors(C) | {C}
                    common = selfanc(W[Ai]["C"]) & selfanc(X["C"])
                    youngest = max(common, key=lambda C: C[0]) if common else None
                    st[(side, "E circle vs youngest common ancestor(A, X)",
                        "equal" if youngest == E["C"] else "E older" if E["C"] in common else "E not common")] += 1
                    if youngest != E["C"] and len(rows) < 40:
                        rows.append(("YCA", q.C, x, side, W[Ai]["C"], X["C"], E["C"], youngest, W[Ap]["C"]))
                    if hit:
                        depthQ = tw.index(hit[0])
                        st[(side, "depth of Q on X's tower", depthQ)] += 1
                        rows.append((q.C, x, side, X["C"], E["C"], depthQ, [W[i]["C"][0] for i in tw[:depthQ + 1]]))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for r in rows[:15]: print("ROW", r)

if __name__ == "__main__":
    main()
