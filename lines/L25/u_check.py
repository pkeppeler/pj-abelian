"""L25: claim (U') for unit-parent directions (CHAINS.md sec. 4.3).

(U') For generic C0 with a unit parent C_i (c_i = 1) and the seam pi = T0 n (T0 + v_i0) (a simple path, T3): every unit
square having a side on pi (a side = an edge between two consecutive vertices of pi) is a unit piece of C_i of T0 or
of T0 + v_i0, and all these pieces are pairwise L* (one chain).
(U') implies (U): at a 2-2 seam point the two seam edges at x are opposite, so all four squares at x have a side on pi.
Also checked: pi is a simple path (consecutive vertices adjacent, no repeats), and (U) itself at every 2-2 point.
Usage: python3 u_check.py K
"""
import sys, time
from collections import Counter
from l25common import *
import annals_odo as AO
from mproof import all_pieces

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        vs, as_ = AO.vi0(q)
        for i in range(3):
            Ci = q.P[i]
            if Ci[0] != 1: continue
            st["unit-direction seams"] += 1
            T0 = place(q, (0, 0), (0, 0)); T1 = place(q, vs[i], as_[i])
            seamV = T0[4] & T1[4]
            # seam edges: lattice edges both of whose endpoints are seam vertices and whose two squares are one in T0,
            # one in T0' (i.e. edges of dT0 n dT0')
            E = []
            for x in seamV:
                for d in ((1, 0), (0, 1)):
                    y = ga(x, d)
                    if y not in seamV: continue
                    s1, s2 = ((x[0], x[1]), (x[0], x[1] - 1)) if d == (1, 0) else ((x[0], x[1]), (x[0] - 1, x[1]))
                    if (s1 in T0[3] and s2 in T1[3]) or (s1 in T1[3] and s2 in T0[3]): E.append((x, y, s1, s2))
            deg = Counter()
            for (x, y, _, _) in E: deg[x] += 1; deg[y] += 1
            ends = [v for v in seamV if deg[v] == 1]
            if not (len(E) == len(seamV) - 1 and len(ends) == 2 and all(deg[v] <= 2 for v in seamV)):
                bad.append(("pi not a simple path", q.C, i)); continue
            pcs = {}
            for p in all_pieces(T0) + all_pieces(T1):
                if p[0] == Ci: pcs.setdefault(next(iter(p[3])), []).append(p)
            sq = set()
            for (x, y, s1, s2) in E: sq.add(s1); sq.add(s2)
            st["squares with a side on pi"] += len(sq)
            miss = [s for s in sq if s not in pcs]
            if miss: bad.append(("square on pi not a unit piece of C_i", q.C, i, miss[:3])); continue
            flat = [pcs[s][0] for s in sq]
            if not all(p is r or W.lstar(p, r) for p in flat for r in flat):
                bad.append(("not one L* class", q.C, i)); continue
            # (U) at 2-2 points
            for x in seamV:
                o0 = sum(1 for s in sqs_at(x) if s in T0[3]); o1 = sum(1 for s in sqs_at(x) if s in T1[3])
                if o0 == 2 and o1 == 2:
                    st["2-2 points"] += 1
                    if not all(s in sq for s in sqs_at(x)): bad.append(("(U) fails", q.C, i, x))
    for k in sorted(st): print("  ", k, st[k])
    for b in bad[:20]: print("FAIL", b)
    print("K =", K, "failures", len(bad), "time %.1fs" % (time.time() - t0))
    print("RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
