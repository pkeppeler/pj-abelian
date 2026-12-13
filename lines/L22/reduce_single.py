"""L22: test whether G4/G5 for a multi-copy cluster reduce to single tiles.

For every cluster with k >= 2 copies and every copy j, compare the cluster's Sigma with the single-copy cluster
{T^j}'s Sigma_j (both with the ambient Lap g_C):
  H1  W cap int T^j  is a subset of W_j, and d = d_j there;
  H2  every Sigma-component K of the cluster, lying in int T^j, is a full component of Sigma_j (same vertex set,
      same edges);
  H3  every Sigma_j-component either survives whole (it is a Sigma-component of the cluster) or is disjoint from W.
If H2 holds, G4 and G5 for the cluster follow from G4 and G5 for the single tiles {T^j}.
Usage: python3 reduce_single.py K [--log]
"""
import sys, os, time
from collections import Counter
import clmap as M
from ntypes import clusters_of
from sigma_types import sigma
G = M.G
HERE = os.path.dirname(os.path.abspath(__file__))


def comps(W, adj):
    done = {}; out = []
    for x in W:
        if x in done: continue
        c = [x]; done[x] = len(out); i = 0
        while i < len(c):
            for y in adj[c[i]]:
                if y not in done: done[y] = len(out); c.append(y)
            i += 1
        out.append(frozenset(c))
    return out, done


if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    nodes = G.build_all(K, check=False)
    st = Counter(); fails = []
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        lap = G.periodic_lap(nodes[C])
        for cl in clusters_of(nodes, C):
            if len(cl) < 2: continue
            st["clusters k>=2"] += 1
            X = M.Cluster(nodes, cl)
            W, adj, s, d = sigma(X, lap)
            cs, cid = comps(W, adj)
            single = []
            for j, cp in enumerate(cl):
                Xj = M.Cluster(nodes, [cp]); Wj, aj, sj, dj = sigma(Xj, lap)
                csj, cidj = comps(Wj, aj)
                single.append((G.interior_boundary(X.copysq[j])[0], Wj, aj, dj, csj, cidj))
            tag = (C, cl[0][0], len(cl))
            for K_ in cs:
                js = [j for j, sg in enumerate(single) if K_ <= sg[0]]
                if not js: fails.append(("component not inside one copy", tag)); continue
                ok2 = False
                for j in js:
                    I, Wj, aj, dj, csj, cidj = single[j]
                    if not K_ <= Wj: st["H1 fail: W not in W_j"] += 1; continue
                    if any(d[y] != dj[y] for y in K_): st["H1 fail: d != d_j"] += 1; continue
                    x = next(iter(K_))
                    if csj[cidj[x]] == K_ and all(sorted(adj[y]) == sorted(aj[y]) for y in K_): ok2 = True
                if ok2: st["H2 component = full single-tile component"] += 1
                else: st["H2 FAIL"] += 1; fails.append(("H2", tag)) if len(fails) < 20 else None
            for j, (I, Wj, aj, dj, csj, cidj) in enumerate(single):
                for Kj in csj:
                    if Kj & W:
                        if Kj in set(cs): st["H3 single comp survives whole"] += 1
                        else: st["H3 FAIL partial"] += 1
                    else: st["H3 single comp swallowed (disjoint from W)"] += 1
    out = [f"reduce_single.py K={K}: {time.time() - t0:.0f}s"] + [f"  {k}: {v}" for k, v in sorted(st.items())]
    for f in fails[:5]: out.append(f"  example: {f}")
    out.append("RESULT: " + ("H2 holds on every component" if not any(f[0] != "x" for f in fails) else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"reduce_single_{K}.log"), "w").write("\n".join(out) + "\n")
