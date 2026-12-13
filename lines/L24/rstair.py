"""L24 test 8: right-lattice pairs. For C (1 < c <= K, generic and FD), T = T_C with global g, and w = +-v_{0i} =
+-i v_{i0}: the right-lattice translate has global G_w(x) = g(x - w) + a.x + beta with a = +-a_{0i}, beta fixed by
compatibility on T n (T + w) (Lemma 9.9, checked). D = G_w - g satisfies D(x + v) = D(x) - (w.v)/c for v in Lambda
[proved: a_{0i} - A_C w = -w/c], so p = D + (w.x)/c is Lambda-periodic. STAIR: osc(p) < 1 over a period, i.e.
D(x) = ceil(kappa - (w.x)/c) for a constant kappa: D is a staircase in the linear form w.x.
Usage: python3 rstair.py K"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        g = globs[q.C]; c = q.C[0]
        vs, as_ = AO.vi0(q)
        T = list(q.h)
        Tset = set(T)
        for v, a in zip(vs, as_):
            for sg in (1, -1):
                w = gk(sg, gi(v)); al = gk(sg, (a[1], -a[0]))     # a(C,P) = -i a(P,C): -i(a0 + i a1) = a1 - i a0
                com = [x for x in T if gs(x, w) in Tset]
                if not com: st["no overlap"] += 1; continue
                f = lambda x: g(gs(x, w)) + dot(al, x)
                beta = g(com[0]) - f(com[0])
                okc = all(g(x) == f(x) + beta for x in com)
                st["compatible %s" % okc] += 1
                if not okc: continue
                ps = [g(gs(x, w)) + dot(al, x) + beta - g(x) + Fr(dot(w, x), c) for x in T]
                osc = max(ps) - min(ps)
                stair = osc < 1
                st["%s STAIR %s" % ("FD" if fd[q.C] else "gen", stair)] += 1
                if not stair and len(ex) < 5: ex.append((q.C, w, float(osc)))
                bucket = (c // 100) * 100
                st["max osc, c in [%d,%d)" % (bucket, bucket + 100)] = max(st.get("max osc, c in [%d,%d)" % (bucket, bucket + 100), 0), float(osc))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("not a staircase:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
