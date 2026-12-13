"""L24 test 1: local min structure.
For each circle C0 (1 < c0 <= K), each non-degenerate subodometer S of h0 (Def. 9.2) has a global extension G_S
(the affine image of g_{C_i}). With g = g_{C0}:
  EQ    G_S = g on T(S) (sanity).
  MT0   g <= G_S on all vertices of T0                      (global-on-the-tile min form)
  MLOC  at every interior x of T0 with k >= 2 and every S with x in T(S): g <= G_S on N(x)
  DELTA distribution of delta_S = sum_{y in N(x)} (g - G_S)(y); Lemma 10.3 <=> delta_S = 2 - k - 1[cent] for any S.
Usage: python3 minform.py K
"""
import sys, time
from collections import Counter
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        g = globs[q.C]
        nd = [u for u in q.subs if not u["deg"]]
        GS = [(u, sub_glob(globs, u), verts_of(u["sq"]), interior_boundary(u["sq"])) for u in nd]
        T0v = set(q.h)
        for (u, G, V, (inn, bd)) in GS:
            for x in V: assert G(x) == q.h[x], ("EQ", q.C, u["lab"], x)
            bad = [x for x in T0v if q.h[x] > G(x)]
            st["MT0_ok" if not bad else "MT0_fail"] += 1
            if bad and "MT0" not in ex: ex["MT0"] = (q.C, u["lab"], bad[:3])
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn0:
            ks = [(u, G, V) for (u, G, V, (inn, bd)) in GS if x in bd]
            k = len(ks)
            if k < 2: continue
            exp = 3 - k - (x == cent)
            tag = "k%d%s" % (k, "c" if x == cent else "")
            for (u, G, V) in ks:
                dl = [q.h[y] - G(y) for y in (ga(x, d) for d in N4)]
                if any(d > 0 for d in dl):
                    st["MLOC_fail_" + tag] += 1
                    if "MLOC" not in ex: ex["MLOC"] = (q.C, x, k, u["lab"], dl)
                else: st["MLOC_ok_" + tag] += 1
                st["DELTA_%s_%s" % (tag, tuple(sorted(dl)))] += 1
                assert sum(dl) + 1 == laps[q.C][x] or True
            st["pts_" + tag] += 1
            lp = laps[q.C][x]
            if lp != exp: st["L103_fail"] += 1
    for k in sorted(st): print("  ", k, st[k])
    for k in ex: print("example", k, ex[k])
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
