"""L27: certificate for CH.md 7.2 Fact 1 (corner towers of Ford pieces are anchored squares) and Fact 1' (side
points), frame-free on the sec. 9 hierarchy, plus the c4 = 0 centre witnesses of (EF).
For a Ford piece P (a square) and x in dP, with S_P = P's squares at x (1 or 2 of them):
  |S_P| = 2 (x on a side, not a corner): EITHER one child owns both squares and x is again a side point of it,
            OR two children own one each and x is a corner of both (the seam end: the split);
  |S_P| = 1 (x a corner of P): the child owning the square has x as a corner (anchored square).
Checked at every level down to units:
  (a) at every boundary vertex of every canonical Ford tile with c <= K;
  (b) at the c4 = 0 centre of every generic C0 <= K: along every tower at x (one per square), from the first Ford
      piece on.
Usage: python3 fact1_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def is_square(sq):
    xs = [a for a, b in sq]; ys = [b for a, b in sq]
    w = max(xs) - min(xs) + 1; h = max(ys) - min(ys) + 1
    return w == h and len(sq) == w * w, (min(xs), min(ys), w)

def corner_of(sq, x):
    ok, (a, b, w) = is_square(sq)
    return x in ((a, b), (a + w, b), (a, b + w), (a + w, b + w))

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    st = Counter(); fails = []
    def check_from(W, kids, i, x, tag):
        """verify Fact 1 / 1' along the hierarchy below piece i at x."""
        p = W[i]
        if p["C"][0] == 1: return True
        if not isford.get(p["C"], False):
            st[(tag, "non-Ford piece below a Ford piece")] += 1; return False
        S = [s for s in sqs_at(x) if s in p["sq"]]
        ok = is_square(p["sq"])[0]
        ch = {s: [k for k in kids[i] if s in W[k]["sq"]] for s in S}
        if any(len(v) != 1 for v in ch.values()): st[(tag, "square not owned by exactly one child")] += 1; return False
        if len(S) == 2:
            a, b = ch[S[0]][0], ch[S[1]][0]
            if a == b:
                good = not corner_of(W[a]["sq"], x)
                st[(tag, "side point -> one child, side point again", good)] += 1
                return ok and good and check_from(W, kids, a, x, tag)
            good = corner_of(W[a]["sq"], x) and corner_of(W[b]["sq"], x)
            st[(tag, "side point -> split, x a corner of both children", good)] += 1
            return ok and good and check_from(W, kids, a, x, tag) and check_from(W, kids, b, x, tag)
        if len(S) == 1:
            a = ch[S[0]][0]
            good = corner_of(W[a]["sq"], x)
            st[(tag, "corner -> anchored child", good)] += 1
            return ok and good and check_from(W, kids, a, x, tag)
        st[(tag, "unexpected |S| = %d" % len(S))] += 1
        return False
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        W = []
        world(q, (0, 0), (0, 0), 0, W)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        if isford[q.C]:
            inn, bd = interior_boundary(q.sq)
            for x in bd:
                r = check_from(W, kids, 0, x, "(a) Ford tile boundary")
                st[("(a) vertices", r)] += 1
                if not r and len(fails) < 5: fails.append(("a", q.C, x))
        elif not fd[q.C]:
            if q.D[0] % 2 or q.D[1] % 2: continue
            x = (q.D[0] // 2, q.D[1] // 2)
            if x not in q.h: continue
            # c4 = 0: T_1^+ and T_1^- share no square
            t1 = [i for i in kids[0] if W[i]["lab"] in ((1, "+"), (1, "-"))]
            if len(t1) == 2 and W[t1[0]]["sq"] & W[t1[1]]["sq"]: continue
            st["(b) c4 = 0 centres"] += 1
            for s in sqs_at(x):
                # tower of s from the level-1 subtile owning it; first Ford piece on it
                cur = [i for i in kids[0] if s in W[i]["sq"]]
                if not cur: continue
                i = cur[0]
                while W[i]["C"][0] > 1 and not isford.get(W[i]["C"], False):
                    nx = [k for k in kids[i] if s in W[k]["sq"]]
                    i = nx[0]
                if W[i]["C"][0] == 1: st[("(b) tower reaches a unit before any Ford piece")] += 1; continue
                nS = sum(1 for s2 in sqs_at(x) if s2 in W[i]["sq"])
                st[("(b) first Ford piece owns", nS, "squares at the centre")] += 1
                r = check_from(W, kids, i, x, "(b) centre")
                st[("(b) towers verified", r)] += 1
                if not r and len(fails) < 5: fails.append(("b", q.C, x, s))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
