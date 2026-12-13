r"""L24 test 3: the ghost rule.
For C0 (1 < c0 <= K), x in int T0 with k(x) >= 2, S a non-degenerate subtile with x in T(S), y in N(x) \ T(S):
  predicted (g - G_S)(y) = -1 if the edge xy is separating (no subtile owns both squares along xy), else 0;
  at x = cent(T0) one extra -1 somewhere (recorded separately).
Corner convention (points where a square lies in T_1^+ n T_1^- and a third subtile T_m^s is present): the overlap
square is assigned to T_1^{-s} only, then the same rule is applied (tag "...ov conv").
Also records, for y in N(x) n T(S), that (g - G_S)(y) = 0 (trivial) and whether some square at x lies in two
subtiles (overlap points).  Usage: python3 ghostrule.py K
"""
import sys, time
from collections import Counter
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        nd = [u for u in q.subs if not u["deg"]]
        GS = [(u, sub_glob(globs, u), verts_of(u["sq"]), interior_boundary(u["sq"])) for u in nd]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn0:
            ks = [(u, G, V) for (u, G, V, (inn, bd)) in GS if x in bd]
            k = len(ks)
            if k < 2: continue
            sq4 = sqs_at(x)
            own = [frozenset(u["lab"] for u in nd if s in u["sq"]) for s in sq4]
            ov = any(len(o) > 1 for o in own)
            # edges E, N, W, S: squares (NE,SE), (NE,NW), (NW,SW), (SW,SE)
            esq = {(1, 0): (0, 3), (0, 1): (0, 1), (-1, 0): (1, 2), (0, -1): (2, 3)}
            own_c = own
            if ov:
                third = [u["lab"] for (u, G, V) in ks if u["lab"][0] != 1]
                if len(third) == 1:
                    sgn = third[0][1]; keep = (1, "-" if sgn == "+" else "+")
                    own_c = [frozenset([keep]) if len(o) > 1 else o for o in own]
            for (u, G, V) in ks:
                pc = 0; okc = True
                for d, (a, b) in esq.items():
                    y = ga(x, d)
                    if y in V: continue
                    p_ = -1 if not (own_c[a] & own_c[b]) else 0
                    if q.h[y] - G(y) != p_: okc = False
                if ov and x != cent: st["k%d%s conv %s" % (k, "ov", "OK" if okc else "FAIL")] += 1
            for (u, G, V) in ks:
                pred = 0; actual = 0; okpt = True
                for d, (a, b) in esq.items():
                    y = ga(x, d)
                    dl = q.h[y] - G(y)
                    if y in V:
                        assert dl == 0
                        continue
                    sep = not (own[a] & own[b])
                    p = -1 if sep else 0
                    pred += p; actual += dl
                    if dl != p: okpt = False
                tag = "k%d%s%s" % (k, "c" if x == cent else "", "ov" if ov else "")
                if x == cent:
                    st["%s pred%+d actual%+d" % (tag, pred, actual)] += 1
                else:
                    st[tag + (" OK" if okpt else " FAIL")] += 1
                    if not okpt and len(ex) < 10: ex.append((q.C, x, k, u["lab"], [sorted(o) for o in own]))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("FAIL example (plain rule)", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
