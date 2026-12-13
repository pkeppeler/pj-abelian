"""L22: the non-interference condition NI behind reduce_single.py.

(NI) For every cluster with k >= 2 copies, every copy T^j and every sub-piece A of the cluster that is NOT a
sub-piece of T^j: no vertex of W_j (the W of the single-copy cluster {T^j}) lies in the footprint of A.
(NI2) For every copy T^j: no vertex of W_j is 4-adjacent to a vertex of W (the cluster's) outside int T^j.
Also reported: (NI-) the weaker form with "int A" in place of "footprint of A", and where NI fails, whether the
offending A meets T^j in squares at all.
Usage: python3 ni.py K [--log]
"""
import sys, os, time
from collections import Counter
import clmap as M
from ntypes import clusters_of
from sigma_types import sigma
G = M.G
HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    nodes = G.build_all(K, check=False)
    st = Counter(); ex = []
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        lap = G.periodic_lap(nodes[C])
        for cl in clusters_of(nodes, C):
            if len(cl) < 2: continue
            X = M.Cluster(nodes, cl)
            for j, cp in enumerate(cl):
                Wj = sigma(M.Cluster(nodes, [cp]), lap)[0]
                mine = {(P, o) for (P, o, i, sg) in M.subpieces_of(nodes, cp)}
                for A in X.subs:
                    if A in mine: continue
                    TA = M.placed(nodes, A)
                    hit = Wj & G.foot(TA)
                    if hit:
                        st["NI fail (W_j meets foot A)"] += 1
                        if Wj & G.interior_boundary(TA)[0]: st["NI- fail (W_j meets int A)"] += 1
                        if len(ex) < 5: ex.append((C, cl[0][0], len(cl), j, A, sorted(hit)[:3]))
                    else: st["NI ok"] += 1
            # NI2: no vertex of W_j is 4-adjacent to a vertex of W outside int T^j
            W = sigma(X, lap)[0]
            for j, cp in enumerate(cl):
                Ij = G.interior_boundary(X.copysq[j])[0]
                Wj = sigma(M.Cluster(nodes, [cp]), lap)[0]
                bad = [y for y in Wj for e in ((2, 0), (-2, 0), (0, 2), (0, -2))
                       if (y[0] + e[0], y[1] + e[1]) in W and (y[0] + e[0], y[1] + e[1]) not in Ij]
                st["NI2 fail" if bad else "NI2 ok"] += 1
                if bad and len(ex) < 8: ex.append(("NI2", C, cl[0][0], len(cl), j, bad[:2]))
    out = [f"ni.py K={K}: {time.time() - t0:.0f}s"] + [f"  {k}: {v}" for k, v in sorted(st.items())]
    for e in ex: out.append(f"  example (C, circle, k, j, A, hits): {e}")
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"ni_{K}.log"), "w").write("\n".join(out) + "\n")
