"""L24 test 4: string thickening.
All pieces of the full hierarchy of T0 (subtiles, their subtiles, ...; Def. 7.1 / 9.2) are placed with their global
extensions G_P(x) = g_{C(P)}(x - t) + al.x + b. Pieces of the same circle with t = t' mod Lambda_{C(P)} and equal
G at three points have IDENTICAL global extensions ("same chain"); they are grouped.
THICK(x): there is a group whose union of footprints contains Nbar(x) and with x on the boundary of a member.
   THICK(x) => Lap g(x) = Lap G_P(x) = 1 (web of C(P)).
Records THICK at every interior x of T0, by k (k = number of level-1 subtile boundaries through x) and the
smallest depth needed. Expect THICK at k = 2 (non-centre), never at k = 3 (Lap = 0 there).
Generic circles only unless --fd (FD circles are Annals sec. 4).
Usage: python3 thick.py K [--fd]
"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def hierarchy(q, quads, globs):
    """list of (circle, t, al, b, squares, depth, toplab) for all non-degenerate pieces below T0 (T0 excluded)."""
    out = []
    def rec(qq, T, AL, B, depth, top):
        if qq.kind != "gen": return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            sq = {ga(s, T) for s in u["sq"]}
            tp = top if top else u["lab"]
            out.append((u["C"], t, al, b, sq, depth, tp))
            rec(u["P"], t, al, b, depth + 1, tp)
    rec(q, (0, 0), (0, 0), 0, 1, None)
    return out

def key_of(globs, C, t, al, b):
    G = globs[C]
    if G.unit is not None:
        tm = (0, 0)   # Lambda = Z^2
    else:
        a_, b_ = G.coords(t)
        tm = (a_ - floorfr(a_), b_ - floorfr(b_))
    vals = tuple(G(gs(p, t)) + dot(al, p) + b for p in ((0, 0), (1, 0), (0, 1)))
    return (C, tm, vals)

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C] and "--fd" not in sys.argv: continue   # FD circles: Annals sec. 4 (Lemmas 4.2, 4.6)
        H = hierarchy(q, quads, globs)
        groups = defaultdict(list)
        for (C, t, al, b, sq, depth, top) in H:
            groups[key_of(globs, C, t, al, b)].append((verts_of(sq), interior_boundary(sq)[1], depth))
        # per vertex: groups covering it
        cover = defaultdict(set)
        bdry = defaultdict(set)
        mind = {}
        for gk, mem in groups.items():
            for (V, bd, depth) in mem:
                for x in V: cover[x].add(gk)
                for x in bd: bdry[x].add(gk)
                mind[gk] = min(mind.get(gk, 99), depth)
        inn0, bd0 = interior_boundary(q.sq)
        nd = [u for u in q.subs if not u["deg"]]
        bds = [interior_boundary(u["sq"])[1] for u in nd]
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn0:
            k = sum(1 for b_ in bds if x in b_)
            nb = [x] + [ga(x, d) for d in N4]
            cand = set(bdry[x])
            for y in nb: cand &= cover[y]
            tag = "k%d%s" % (min(k, 2) if k < 2 else k, "c" if x == cent else "")
            if k < 2: tag = "k<=1"
            if cand:
                dmin = min(mind[c] for c in cand)
                st["%s THICK depth%d" % (tag, dmin)] += 1
                lp = laps[q.C][x]
                assert lp == 1 or k < 2, ("THICK but Lap != 1", q.C, x, k, lp)
            else:
                st["%s noTHICK lap=%d" % (tag, laps[q.C][x])] += 1
                if tag == "k2" and len(ex) < 10: ex.append((q.C, x))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("k2 without THICK:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__" and (len(sys.argv) == 2 or sys.argv[2] != "compose"):
    main()

def compose(K):
    """which pieces form the covering chain at k = 2 points: labels of the two level-1 subtiles at x, the chain's
    circle relative to theirs, and the (depth, top-level subtile) of the members used to cover Nbar(x)."""
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        H = hierarchy(q, quads, globs)
        groups = defaultdict(list)
        for (C, t, al, b, sq, depth, top) in H:
            groups[key_of(globs, C, t, al, b)].append((verts_of(sq), interior_boundary(sq)[1], depth, top, C))
        inn0, bd0 = interior_boundary(q.sq)
        nd = [u for u in q.subs if not u["deg"]]
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn0:
            at = [u for u in nd if x in interior_boundary(u["sq"])[1]]
            if len(at) != 2 or x == cent: continue
            nb = [x] + [ga(x, d) for d in N4]
            best = None
            for gk, mem in groups.items():
                rel = [m for m in mem if any(y in m[0] for y in nb)]
                if not all(any(y in m[0] for m in rel) for y in nb): continue
                if not any(x in m[1] for m in rel): continue
                # minimal description: sorted (depth, top) of members touching Nbar(x)
                desc = tuple(sorted(set((m[2], "%d%s" % m[3]) for m in rel)))
                cc = rel[0][4]
                cl = "=".join("%d%s" % u["lab"] for u in at if u["C"] == cc) or "other"
                d = (max(m[2] for m in rel), cl)
                if best is None or d < best[0]: best = (d, desc)
            labs = tuple(sorted("%d%s" % u["lab"] for u in at))
            st[(labs, best[0][1], best[1])] += 1
    for k in sorted(st): print("  ", k, st[k])

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "compose":
    compose(int(sys.argv[1]))
