"""L21 R2, route B: certify the mass identity of the Lemma 10.3 pattern and every step of its Euler proof
(lines/L21/R2_upper.md sec. 4), for every circle with 1 < c <= K, with either tile backend.

Per circle C (tile T_0, n non-degenerate subtiles, Q = T_1^+ cap T_1^-, regions = A = T_1^+ - Q, B = T_1^- - Q, Q
and the other subtiles; without overlap the regions are the subtiles):
  M0  sum over int T_0 of (1 - P) = c - 1, P = the pattern (Lemma 10.3 recursion; gtiles/ref8 implementation);
  M1  junction count: sum over W of (k(x) - 2) = n - 2   (W = int T_0 minus subtile interiors, k = # subtiles with x
      in their footprint);
  E1  deg_H(x) = k(x) at W points off foot(Q), = k(x) + 1 at W points on foot(Q) (exactly 2 of them), = 2 at the other
      vertices of dQ (H = union of subtile boundary edges);
  E2  foot(Q) lies in int T_0;
  E3  going around dT_0, the cyclic sequence of regions owning the squares of T_0 at boundary vertices has exactly one
      run per region other than Q (so D = sum over boundary vertices of (#owner runs - 1) = n);
  E4  Euler: V_H - E_H + (#regions + 1) = 2.
Usage: python3 mass_check.py K gtiles|ref8 [--log]
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name, K):
    """returns list of (C, c, squares T0 (set), list of (label, sign, squares), centre vertex or None, P on int T0,
    sq_at(v) cyclic 4 squares, corners(q), edge squares function, step)"""
    out = []
    if name == "gtiles":
        sys.path.insert(0, os.path.join(HERE, "..", "L20")); import gtiles as G
        nodes = G.build_all(K)
        at = lambda v: [(v[0] + 1, v[1] + 1), (v[0] - 1, v[1] + 1), (v[0] - 1, v[1] - 1), (v[0] + 1, v[1] - 1)]
        cor = lambda q: [(q[0] + a, q[1] + b) for a in (-1, 1) for b in (-1, 1)]
        for C in sorted(nodes):
            nd = nodes[C]
            subs = [(lab, sg, Tp) for (P, d, Tp, sg, lab) in nd.subs if Tp is not None]
            out.append((C, nd.c, set(nd.tile), subs, (0, 0), nd.lap))
        return out, at, cor
    sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8")); import ref8_tiles as R
    quads, tiles, get = R.build(K)
    at = lambda v: [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]
    cor = lambda q: [(q[0] + a, q[1] + b) for a in (0, 1) for b in (0, 1)]
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]; T.lap = R.lap_pattern(T, get)
        lp = T.lap if not isinstance(T.lap, tuple) else T.lap[0]
        subs = [(i // 2 + 1, "+-"[i % 2], set(R.shift(get(P).S, sh))) for i, (P, sh, pt) in enumerate(T.subs) if sh is not None]
        p = T.cen2; cen = (p[0] // 2, p[1] // 2) if p[0] % 2 == 0 and p[1] % 2 == 0 else None
        out.append((C, T.c, set(T.S), subs, cen, lp))
    return out, at, cor

def main(K, name):
    data, at, cor = load(name, K)
    st = Counter(); fails = []
    for (C, c, T0, subs, cen, lap) in data:
        def inner(S):
            cnt = Counter(v for q in S for v in cor(q)); return {v for v, m in cnt.items() if m == 4}
        def foot(S): return {v for q in S for v in cor(q)}
        I0 = inner(T0); F0 = foot(T0); bd0 = F0 - I0
        # M0
        if sum(1 - lap[x] for x in I0) != c - 1: fails.append(("M0", C))
        n = len(subs)
        T1 = [S for (l, s, S) in subs if l == 1]
        Q = (T1[0] & T1[1]) if len(T1) == 2 else set()
        ins = [inner(S) for (l, s, S) in subs]; fts = [foot(S) for (l, s, S) in subs]
        W = {x for x in I0 if not any(x in i for i in ins)}
        k = {x: sum(1 for f in fts if x in f) for x in W}
        if sum(k[x] - 2 for x in W) != n - 2: fails.append(("M1", C, sum(k[x] - 2 for x in W), n - 2))
        # regions
        if Q:
            A = T1[0] - Q; B = T1[1] - Q
            regions = [A, B, Q] + [S for (l, s, S) in subs if l != 1]
        else:
            regions = [S for (l, s, S) in subs]
        owner = {}
        for r, R_ in enumerate(regions):
            for q in R_:
                if q in owner: fails.append(("regions overlap", C)); break
                owner[q] = r
        if set(owner) != T0: fails.append(("regions do not cover T0", C)); continue
        def deg(v):
            sq = at(v); o = [owner.get(q, -1) for q in sq]
            return sum(1 for i in range(4) if o[i] != o[i - 1] and (o[i] != -1 or o[i - 1] != -1))
        # E2
        fQ = foot(Q) if Q else set()
        if fQ and not fQ <= I0: fails.append(("E2 foot(Q) meets dT0", C))
        # E1
        XQ = [x for x in W if x in fQ]
        if Q and len(XQ) != 2: fails.append(("E1 |W cap foot(Q)| != 2", C, len(XQ)))
        for x in W:
            want = k[x] + (1 if x in fQ else 0)
            if deg(x) != want: fails.append(("E1 deg at W point", C, x, deg(x), want)); break
        bQ = fQ - inner(Q) if Q else set()
        for x in bQ - W:
            if deg(x) != 2: fails.append(("E1 deg at dQ point", C, x)); break
        # H vertices: vertices with deg >= 1 (including the outer boundary, where -1 = outside counts as a region)
        Hv = {v for q in T0 for v in cor(q) if deg(v) > 0}
        # E4
        Hedges = set()
        for v in Hv:
            sq = at(v); o = [owner.get(q, -1) for q in sq]
            for i in range(4):
                if o[i] != o[i - 1]:
                    # edge between squares sq[i-1] and sq[i] at v: the common edge's other endpoint
                    a, b = sq[i - 1], sq[i]
                    ca = set(cor(a)) & set(cor(b)); e = frozenset(ca)
                    Hedges.add(e)
        if len(Hv) - len(Hedges) + len(regions) + 1 != 2: fails.append(("E4 Euler", C, len(Hv), len(Hedges), len(regions)))
        # E3 runs around dT0: D = sum over boundary vertices of (deg - 2) must be n
        D = sum(deg(v) - 2 for v in bd0)
        if D != n: fails.append(("E3 D != n", C, D, n))
        st[f"n={n}, overlap={bool(Q)}: all checks"] += 1
    out = [f"mass_check.py: backend {name}, {len(data)} circles with 1 < c <= {K}"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"mass_check_{name}_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
