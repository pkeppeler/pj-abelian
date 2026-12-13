"""L24 test 5: THICK on the web (the 'Moreover' clause of Annals Lemma 9.5, line-checked by machine).
For x in dT0: search the pieces of the full hierarchies of T0 AND of its six left-lattice neighbours T0 + u
(placed with the glued g of Lemma 10.1) for a chain (pieces of one circle with identical global extension) whose
union contains Nbar(x), with x on the boundary of a member (members are PROPER pieces, never T0 + u itself).
THICK(x) + web for the chain's (smaller) circle => Lap g(x) = 1.  Generic circles only unless --fd.
Usage: python3 thickweb.py K [--fd]
"""
import sys, time
from collections import Counter, defaultdict
from l24common import *
from thick import key_of

def hierarchy_at(q, T, AL, B):
    out = []
    def rec(qq, T, AL, B, depth):
        if qq.kind != "gen": return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            sq = {ga(s, T) for s in u["sq"]}
            out.append((u["C"], t, al, b, sq, depth))
            rec(u["P"], t, al, b, depth + 1)
    rec(q, T, AL, B, 1)
    return out

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C] and "--fd" not in sys.argv: continue   # FD circles: Annals sec. 4 (Lemmas 4.2, 4.6)
        g = globs[q.C]
        H = hierarchy_at(q, (0, 0), (0, 0), 0)
        for (u, al, beta) in q.nb:
            H += hierarchy_at(q, u, al, beta)
        groups = defaultdict(list)
        for (C, t, al, b, sq, depth) in H:
            groups[key_of(globs, C, t, al, b)].append((verts_of(sq), interior_boundary(sq)[1], depth, C, t, al, b))
        cover = defaultdict(set); bdry = defaultdict(set)
        for gk, mem in groups.items():
            for (V, bd, depth, C, t, al, b) in mem:
                for x in V: cover[x].add(gk)
                for x in bd: bdry[x].add(gk)
        inn0, bd0 = interior_boundary(q.sq)
        for x in bd0:
            nb = [x] + [ga(x, d) for d in N4]
            cand = set(bdry[x])
            for y in nb: cand &= cover[y]
            if cand:
                # sanity: the chain's global agrees with g on Nbar(x)
                gk = next(iter(cand)); m = groups[gk][0]; G = globs[m[3]]
                for y in nb: assert G(gs(y, m[4])) + dot(m[5], y) + m[6] == g(y)
                st["web THICK" + ("_fd" if fd[q.C] else "_gen")] += 1
            else:
                st["web noTHICK" + ("_fd" if fd[q.C] else "_gen")] += 1
                if not fd[q.C] and len(ex) < 10: ex.append((q.C, x, q.P))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("web point without THICK:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
