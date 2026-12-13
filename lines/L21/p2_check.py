"""L21 P2: test the chain induction behind the Step B classification (lines/L21/P2_stepB.md) on every cluster of
Theorem R's recursion, for every circle with 1 < c <= K, with either tile implementation.

A piece is a placed tile (circle, position). A chain is a list U_0..U_{k-1} of pieces of one circle P.
Per circle P (K1): the non-degenerate subtiles of P share squares only in the pair (T_1^+, T_1^-), and when they do,
T_1^+ cap T_1^- is (as a square set) one piece that is a subtile of both T_1^+ and T_1^- (the C_4 piece).
Per chain cluster:
  K2  consecutive copies: U_j cap U_{j+1} is exactly one piece that is a subtile of both;
  IP  interval property: U_a cap U_b is contained in U_c for all a < c < b;
  K3  (child chains) the shared pieces are T_tau^sigma(V_j) = T_tau^{-sigma}(V_{j+1}), tau and sigma constant;
  GR  the classes of the cluster's sub-pieces under 'share a square' are exactly the predicted ones:
        shared piece of type T_1 (or k = 1) and T_1^+- overlap: one chain of P_1 (k + 1 copies; 2 if k = 1),
        shared piece of type T_2/T_3 and T_1^+- overlap: k chains of P_1 with 2 copies each,
        otherwise: all singletons;
      and the predicted chains are arithmetic with the parent's step (k >= 2, type T_1).
  The predicted chains with c > 1 are the next clusters.
Also counted: non-consecutive overlaps U_a cap U_b != empty (b >= a + 2), so IP is not vacuous.
Usage: python3 p2_check.py K gtiles|ref8 [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

def backend(name, K):
    if name == "gtiles":
        sys.path.insert(0, os.path.join(HERE, "..", "L20")); import gtiles as G
        nodes = G.build_all(K)
        circles = sorted(nodes)
        def squares(p): return G.shift(G.tile_of(nodes, p[0]), p[1])
        def subs(p):
            C, d = p
            if C[0] <= 1: return []
            return [((P, (d[0] + dP[0], d[1] + dP[1])), lab, sg) for (P, dP, Tp, sg, lab) in nodes[C].subs if Tp is not None]
        top = lambda C: (C, (0, 0))
        return circles, squares, subs, top
    sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8")); import ref8_tiles as R
    quads, tiles, get = R.build(K)
    circles = sorted(tiles, key=lambda C: (C[0], C[1]))
    def squares(p): return R.shift(get(p[0]).S, p[1])
    def subs(p):
        C, t = p
        if C[0] <= 1: return []
        out = []
        for i, (P, sh, pt) in enumerate(get(C).subs):
            if sh is not None: out.append(((P, (t[0] + sh[0], t[1] + sh[1])), i // 2 + 1, "+-"[i % 2]))
        return out
    top = lambda C: (C, (0, 0))
    return circles, squares, subs, top

def main(K, name):
    circles, squares, subs, top = backend(name, K)
    st = Counter(); fails = []
    sqc = {}
    def S(p):
        if p not in sqc: sqc[p] = squares(p)
        return sqc[p]
    for C in circles:
        clusters = [([top(C)], None)]           # (chain, type of the shared piece or None)
        while clusters:
            nxt = []
            for U, typ in clusters:
                st["clusters"] += 1; k = len(U); P = U[0][0]; tag = (C, k, P)
                # K2
                for j in range(k - 1):
                    I = S(U[j]) & S(U[j + 1])
                    a = {p for p, _, _ in subs(U[j])}; b = {p for p, _, _ in subs(U[j + 1])}
                    if not any(S(p) == I for p in a & b): fails.append(("K2 consecutive overlap is not one shared sub-piece", tag))
                # IP
                for a_ in range(k):
                    for b_ in range(a_ + 2, k):
                        I = S(U[a_]) & S(U[b_])
                        if I:
                            st["non-consecutive overlapping copy pairs"] += 1
                            if any(not I <= S(U[c_]) for c_ in range(a_ + 1, b_)): fails.append(("IP", tag))
                # actual groups
                allsub = []; lab = {}
                for j, u in enumerate(U):
                    for p, l, sg in subs(u):
                        lab.setdefault(p, []).append((j, l, sg))
                        if p not in allsub: allsub.append(p)
                par = {p: p for p in allsub}
                def f(x):
                    while par[x] != x: par[x] = par[par[x]]; x = par[x]
                    return x
                own = {}
                for p in allsub:
                    for q in S(p):
                        if q in own: par[f(p)] = f(own[q])
                        else: own[q] = p
                groups = {}
                for p in allsub: groups.setdefault(f(p), []).append(p)
                actual = sorted(sorted(g) for g in groups.values() if len(g) > 1)
                # predicted groups
                one = {}
                for j, u in enumerate(U):
                    for p, l, sg in subs(u):
                        if l == 1: one[(j, sg)] = p
                big = len(one) == 2 * k and bool(S(one[(0, "+")]) & S(one[(0, "-")]))
                # K1 for P (checked on U_0)
                if big:
                    I = S(one[(0, "+")]) & S(one[(0, "-")])
                    sa = {p for p, _, _ in subs(one[(0, "+")])}; sb = {p for p, _, _ in subs(one[(0, "-")])}
                    if not any(S(p) == I for p in sa & sb): fails.append(("K1 T1+ cap T1- is not a common sub-piece", tag))
                pred = []
                if big:
                    if k == 1 or typ == 1:
                        pcs = []
                        for j in range(k):
                            for sg in "+-":
                                if one[(j, sg)] not in pcs: pcs.append(one[(j, sg)])
                        pred = [pcs]
                    else:
                        pred = [[one[(j, "+")], one[(j, "-")]] for j in range(k)]
                if sorted(sorted(g) for g in pred) != actual:
                    fails.append(("GR groups differ from the prediction", tag, len(actual), [len(g) for g in pred]))
                    continue
                for g in pred:
                    # order the chain by position along the step and record the type of its shared pieces
                    ref = g[0][1]
                    if len(g) > 2:
                        dif = (g[1][1][0] - g[0][1][0], g[1][1][1] - g[0][1][1])
                        okar = all((g[i + 1][1][0] - g[i][1][0], g[i + 1][1][1] - g[i][1][1]) == dif for i in range(len(g) - 1))
                        if not okar:
                            # sort along the step
                            g = sorted(g, key=lambda p: p[1])
                            dif = (g[1][1][0] - g[0][1][0], g[1][1][1] - g[0][1][1])
                            if not all((g[i + 1][1][0] - g[i][1][0], g[i + 1][1][1] - g[i][1][1]) == dif for i in range(len(g) - 1)):
                                fails.append(("GR chain not arithmetic", tag)); continue
                    if g[0][0][0] <= 1: continue
                    I = S(g[0]) & S(g[1])
                    sub1 = {q: (l, sg) for q, l, sg in subs(g[1])}
                    t2 = [l for p, l, sg in subs(g[0]) if S(p) == I and p in sub1]
                    # K3: along the child chain the shared pieces are T_tau^sigma(g[j]) = T_tau^{-sigma}(g[j+1])
                    sh = []
                    for j in range(len(g) - 1):
                        Ij = S(g[j]) & S(g[j + 1]); a1 = {q: (l, sg) for q, l, sg in subs(g[j])}
                        b1 = {q: (l, sg) for q, l, sg in subs(g[j + 1])}
                        com = [q for q in a1 if q in b1 and S(q) == Ij]
                        if len(com) != 1 or a1[com[0]][0] != b1[com[0]][0] or a1[com[0]][1] == b1[com[0]][1]:
                            fails.append(("K3 sign/type alternation", tag)); break
                        sh.append(a1[com[0]])
                    if len(set(sh)) > 1: fails.append(("K3 type/sign not constant along the chain", tag))
                    st[f"child chains of length {min(len(g), 4)}{'+' if len(g) >= 4 else ''}"] += 1
                    nxt.append((g, t2[0] if t2 else None))
            clusters = nxt
    out = [f"p2_check.py: backend {name}, {len(circles)} circles with 1 < c <= {K}"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    smallest: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"p2_check_{name}_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
