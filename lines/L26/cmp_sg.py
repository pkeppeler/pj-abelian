r"""L26 test 6: SG (ghost inheritance, LAP.md sec. 8) through the flux identity F0, generic AND Ford/Diamond tiles.

For each tile T = T_C (1 < c <= K), x in dT, S a subtile owning all of T's squares at x ("one-owner") or one of the
two subtiles sharing them ("split"), u_S = G_S - g_C. Lemma F0: sum over N(x) \ T(S) of u_S = 1 - Lap g(x) = 0.
Tabulated by generic/FD, clause, n_out = |N(x) \ T(S)|, and the values (u_S at exits inside T ; u_S at exits outside T).
Also: at every exit inside T (split clause), the pair difference G_S - G_S' (S' the other subtile) there.
Usage: python3 cmp_sg.py K
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        g = globs[q.C]; tag = "FD " if fd[q.C] else "gen"
        nd = [u for u in q.subs if not u["deg"]]
        GS = {id(u): sub_glob(globs, u) for u in nd}
        inn0, bd0 = interior_boundary(q.sq)
        for x in bd0:
            mine = [s for s in sqs_at(x) if s in q.sq]
            owners = [frozenset(id(u) for u in nd if s in u["sq"]) for s in mine]
            if not [ga(x, e) for e in N4 if ga(x, e) not in q.h]: continue
            single = [u for u in nd if all(id(u) in o for o in owners)]
            cand = single if single else [u for u in nd if any(id(u) in o for o in owners)]
            for u in cand:
                G = GS[id(u)]; V = verts_of(u["sq"])
                outs = [ga(x, e) for e in N4 if ga(x, e) not in V]
                ins = tuple(int(G(z) - g(z)) for z in outs if z in q.h)
                ous = tuple(sorted(int(G(z) - g(z)) for z in outs if z not in q.h))
                ok = sum(ins) + sum(ous) == 1 - lap_at(g, x) and lap_at(g, x) == 1 and lap_at(G, x) == 1
                st["%s identity holds: %s" % (tag, ok)] += 1
                st["%s %s n_out=%d | inside T %s | outside T %s" % (tag, "one-owner" if single else "split    ",
                                                                   len(outs), ins, ous)] += 1
                if any(ous) and len(ex) < 4: ex.append((q.C, x, u["lab"], ins, ous))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("example (C, x, S, u inside, u outside)", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
