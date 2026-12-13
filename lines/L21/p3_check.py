"""L21 P3: test the localization lemma for chain clusters (lines/L21/P3_chains.md) on every chain cluster of
Theorem R's recursion (as built in p2_check.py), for every circle with 1 < c <= K, with either tile backend.

For a chain V_0..V_{k-1} with sub-pieces Sub = union of Sub(V_l): Z = union int V_l, F = union of int S (S in Sub),
W = Z - F; W_l = int V_l minus the interiors of V_l's own subtiles (the single-tile W of V_l). Checked:
  L-ii   W cap int V_l = W_l for every l;
  L-iii  the W_l are pairwise disjoint (so W is their disjoint union);
  L-iv   for y in W_l, each edge at y is separating in the chain iff it is separating in the single tile {V_l};
  L-v    no separating edge joins W_l and W_m for l != m (Sigma is the disjoint union of the single-tile Sigma_l).
Also recorded: number of chain clusters with k >= 2 and of W points (so the check is not vacuous).
Usage: python3 p3_check.py K gtiles|ref8 [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from p2_check import backend

def main(K, name):
    circles, squares, subs, top = backend(name, K)
    st = Counter(); fails = []
    sqc = {}
    def S(p):
        if p not in sqc: sqc[p] = frozenset(squares(p))
        return sqc[p]
    # unit-square geometry, independent of the coordinate convention: infer the grid step from a tile
    def geom(T):
        xs = sorted({q[0] for q in T}); step = 1
        if len(xs) > 1: step = min(b - a for a, b in zip(xs, xs[1:]))
        return step
    def run_cluster(U, tag):
        st["chain clusters (k >= 2)"] += 1
        step = geom(S(U[0])) if len(S(U[0])) > 1 else None
        if step is None: return
        h = step  # squares are step apart; for gtiles (doubled centres) step = 2, vertices = centre +- 1;
        # for ref8 (lower-left corners) step = 1, vertices = corner + {0,1}
        if h == 2:
            corners = lambda q: [(q[0] + a, q[1] + b) for a in (-1, 1) for b in (-1, 1)]
            at = lambda v: [(v[0] + 1, v[1] + 1), (v[0] - 1, v[1] + 1), (v[0] - 1, v[1] - 1), (v[0] + 1, v[1] - 1)]
            E = ((2, 0), (0, 2), (-2, 0), (0, -2))
            def edge_sq(y, z):
                if y[0] == z[0]: m = max(y[1], z[1]) - 1; return (y[0] + 1, m), (y[0] - 1, m)
                m = max(y[0], z[0]) - 1; return (m, y[1] + 1), (m, y[1] - 1)
        else:
            corners = lambda q: [(q[0] + a, q[1] + b) for a in (0, 1) for b in (0, 1)]
            at = lambda v: [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]
            E = ((1, 0), (0, 1), (-1, 0), (0, -1))
            def edge_sq(y, z):
                if y[0] == z[0]: m = min(y[1], z[1]); return (y[0] - 1, m), (y[0], m)
                m = min(y[0], z[0]); return (m, y[1] - 1), (m, y[1])
        def interior(T):
            cnt = Counter(v for q in T for v in corners(q)); return {v for v, n in cnt.items() if n == 4}
        k = len(U)
        sub_l = [[p for p, _, _ in subs(u)] for u in U]
        allsub = list(dict.fromkeys(p for sl in sub_l for p in sl))
        own = {}
        for p in allsub:
            for q in S(p): own.setdefault(q, set()).add(p)
        Z = set(); intV = []
        for u in U: I = interior(S(u)); intV.append(I); Z |= I
        F = set()
        for p in allsub: F |= interior(S(p))
        W = Z - F
        Wl = []
        for l in range(k):
            Fl = set()
            for p in sub_l[l]: Fl |= interior(S(p))
            Wl.append(intV[l] - Fl)
            if W & intV[l] != Wl[l]: fails.append(("L-ii", tag, l)); return
        for l in range(k):
            for m in range(l + 1, k):
                if Wl[l] & Wl[m]: fails.append(("L-iii", tag)); return
        idx = {}
        for l in range(k):
            for y in Wl[l]: idx[y] = l
        st["W points in chain clusters"] += len(W)
        for y in W:
            l = idx[y]; mine = set(sub_l[l])
            for e in E:
                z = (y[0] + e[0], y[1] + e[1]); a, b = edge_sq(y, z)
                sep_chain = not (own.get(a, set()) & own.get(b, set()))
                sep_single = not (own.get(a, set()) & own.get(b, set()) & mine)
                if sep_chain != sep_single: fails.append(("L-iv", tag)); return
                if sep_chain and z in W and idx[z] != l: fails.append(("L-v", tag)); return
    for C in circles:
        clusters = [[top(C)]]
        while clusters:
            nxt = []
            for U in clusters:
                if len(U) >= 2: run_cluster(U, (C, len(U), U[0][0]))
                # children: multi-piece groups (same construction as p2_check)
                allsub = list(dict.fromkeys(p for u in U for p, _, _ in subs(u)))
                par = {p: p for p in allsub}
                def f(x):
                    while par[x] != x: par[x] = par[par[x]]; x = par[x]
                    return x
                ow = {}
                for p in allsub:
                    for q in S(p):
                        if q in ow: par[f(p)] = f(ow[q])
                        else: ow[q] = p
                gs = {}
                for p in allsub: gs.setdefault(f(p), []).append(p)
                for g in gs.values():
                    if len(g) > 1 and g[0][0][0] > 1: nxt.append(sorted(g, key=lambda p: p[1]))
            clusters = nxt
    out = [f"p3_check.py: backend {name}, {len(circles)} circles with 1 < c <= {K}"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    smallest: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"p3_check_{name}_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
