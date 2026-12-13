"""L22: NI and NI2 (see ni.py) on referee 8's independent tiles (analysis/referee_8/ref8_tiles.py).

For every cluster with k >= 2 and every copy j: W_j = int T^j minus the interiors of T^j's own sub-pieces.
  NI : no sub-piece of the cluster that is not a sub-piece of T^j has a footprint vertex in W_j;
  NI2: no vertex of W_j is 4-adjacent to a vertex of W outside int T^j.
Usage: python3 xcheck_ni_ref8.py K [--log]
"""
import sys, os, time
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8"))
import ref8_tiles as R
from xcheck_ref8 import children
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    quads, tiles, get = R.build(K)
    st = Counter(); ex = []
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        todo = [[(C, (0, 0))]]
        while todo:
            clu = todo.pop()
            ch, sub, sq = children(clu, get)
            todo += ch
            if len(clu) < 2: continue
            inn = [R.inner(R.placed(cp, get)) for cp in clu]
            F = set().union(*(R.inner(S) for S in sq))
            W = set().union(*inn) - F
            for j, cp in enumerate(clu):
                mine = set(R.subpieces(cp, get))
                Fj = set().union(*(R.inner(R.placed(p, get)) for p in mine))
                Wj = inn[j] - Fj
                for p, S in zip(sub, sq):
                    if p in mine: continue
                    if Wj & R.foot(S):
                        st["NI fail"] += 1
                        if len(ex) < 5: ex.append(("NI", C, clu[0][0], len(clu), j, p))
                    else: st["NI ok"] += 1
                bad = [y for y in Wj for e in N4 if (y[0] + e[0], y[1] + e[1]) in W and (y[0] + e[0], y[1] + e[1]) not in inn[j]]
                st["NI2 fail" if bad else "NI2 ok"] += 1
                if bad and len(ex) < 5: ex.append(("NI2", C, clu[0][0], len(clu), j, bad[:2]))
    out = [f"xcheck_ni_ref8.py K={K}: {len(tiles)} circles, {time.time() - t0:.0f}s"] + \
          [f"  {k}: {v}" for k, v in sorted(st.items())] + [f"  example: {e}" for e in ex]
    out.append("RESULT: " + ("PASS" if not ex else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"xcheck_ni_ref8_{K}.log"), "w").write("\n".join(out) + "\n")
