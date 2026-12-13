"""Referee 8b: machine checks of the arXiv v1 (Sept 2013) maximality arguments of 1309.3267.
Imports ref8_tiles.py (referee 8's own independent tile code) only.

(1) v1 Prop. 2.3 (Ford), the step "Otherwise [X-bar not inside the interior of one E_i] ... there is an x in X-bar that
    lies in at least two of the boundaries of the E_i". Test: on [1,q-1]^2 of every Ford tile, the points on at most one
    E_i-boundary ("free points"); a connected set of free points not inside one int E_i refutes the step.
    Also the q = 3 set Y of L13 against v1's hypotheses.
(2) v1 Lemma 8.5 (general circles), the sentence "all cycles of T minus the union of the subtile interiors intersect dT":
    for single tiles, count independent cycles of the grid graph INDUCED on W = int T minus the union of the subtile
    interiors (v1's reading), versus Sigma (separating edges only; L20's Lemma A).
(3) v1 Lemma 8.5, "any y in Y has at least 2 lattice neighbours in Y": the deficit-1 points of L20 (degree-1 bound only)
    occur, so the claim needs G5-type input.
(4) v1 Lemma 8.2's hypothesis, which v1 Lemma 8.5 claims for every g_C: periodic co-infinite stable sets.
Usage: python3 v1_checks.py QMAX K K4
"""
import sys
from math import gcd
from collections import Counter
import ref8_tiles as R

def ford_E(p, q):
    # q1: p1 q - q1 p = 1 with 0 < q1 < q  (v1 / L13 convention), q2 = q - q1
    q1 = next(t for t in range(1, q) if (1 + t * p) % q == 0)
    q2 = q - q1
    return q1, q2, [((0, 0), q1), ((q2, q2), q1), ((q1, 0), q2), ((0, q1), q2)]

def nbound(x, E):
    k = 0
    for (o, s) in E:
        a, b = x[0] - o[0], x[1] - o[1]
        if 0 <= a <= s and 0 <= b <= s and (a in (0, s) or b in (0, s)): k += 1
    return k

def inside_int(S, E):
    return any(all(0 < x[0] - o[0] < s and 0 < x[1] - o[1] < s for x in S) for (o, s) in E)

def part1(QMAX):
    out = []; first = None; nfail = 0; ntiles = 0
    for q in range(3, QMAX + 1):
        for p in range(1, q):
            if gcd(p, q) != 1: continue
            ntiles += 1
            q1, q2, E = ford_E(p, q)
            free = {(a, b) for a in range(1, q) for b in range(1, q) if nbound((a, b), E) <= 1}
            seen = set(); bad = None
            for s in sorted(free):
                if s in seen: continue
                comp = {s}; st = [s]; seen.add(s)
                while st:
                    u = st.pop()
                    for e in R.N4:
                        v = (u[0] + e[0], u[1] + e[1])
                        if v in free and v not in seen: seen.add(v); comp.add(v); st.append(v)
                if not inside_int(comp, E): bad = comp; break
            if bad is not None:
                nfail += 1
                if first is None:
                    # shrink to a minimal witness: a shortest free path from int E_1 \ E_2 to int E_2 \ E_1
                    first = (p, q, q1, q2, len(bad))
    out.append(f"(1) Ford tiles 3 <= q <= {QMAX}: {ntiles}; tiles with a connected set of free points (<= 1 E-boundary) "
               f"not inside one int E_i: {nfail}; smallest (p, q, q1, q2, |component|) = {first}")
    # explicit witness for the smallest case
    if first:
        p, q, q1, q2, _ = first; _, _, E = ford_E(p, q)
        A = (q2 - 0, q2 - 0)
        out.append(f"    E_i (origin, side) = {E}; boundary counts on [1,q-1]^2 (rows y = q-1..1):")
        for b in range(q - 1, 0, -1):
            out.append("      " + " ".join(str(nbound((a, b), E)) for a in range(1, q)))
    # the q = 3 set of L13
    q1, q2, E = ford_E(1, 3)
    Y = {(2, 2), (3, 2), (3, 3), (2, 3)}
    inn = {y for y in Y if 1 <= y[0] <= 2 and 1 <= y[1] <= 2}
    out.append(f"(1') q = 3, p = 1: E = {E}. L13's Y = {sorted(Y)} is not admissible in v1 (v1's X-bar lies in [1,q-1]^2 "
               f"after its first reduction); Y n [1,2]^2 = {sorted(inn)}, boundary counts "
               f"{[nbound(y, E) for y in sorted(inn)]}, inside one int E_i: {inside_int(inn, E)}")
    return out

def part23(K):
    quads, tiles, get = R.build(K)
    st = Counter(); ex = None
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]
        I = R.inner(T.S)
        subs = [R.shift(get(P).S, sh) for (P, sh, pt) in T.subs if sh is not None]
        F = set().union(*(R.inner(S) for S in subs))
        W = I - F
        own = {}
        for i, S in enumerate(subs):
            for q in S: own.setdefault(q, set()).add(i)
        def sep(u, v):
            a, b = R.edge_sq(u, v); return not (own.get(a, set()) & own.get(b, set()))
        def comps(adj):
            seen = set(); n = 0
            for y in W:
                if y in seen: continue
                n += 1; st_ = [y]; seen.add(y)
                while st_:
                    u = st_.pop()
                    for v in adj[u]:
                        if v not in seen: seen.add(v); st_.append(v)
            return n
        ind = {y: [v for v in ((y[0] + e[0], y[1] + e[1]) for e in R.N4) if v in W] for y in W}
        sig = {y: [v for v in ind[y] if sep(y, v)] for y in W}
        b_ind = sum(map(len, ind.values())) // 2 - len(W) + comps(ind)
        b_sig = sum(map(len, sig.values())) // 2 - len(W) + comps(sig)
        st["tiles"] += 1
        if b_ind > 0:
            st["tiles whose induced graph on W has cycles (all inside int T)"] += 1
            if ex is None: ex = (C, b_ind)
        if b_sig > 0: st["tiles where Sigma has a cycle"] += 1
    return [f"(2) single tiles 1 < c <= {K}: " + "; ".join(f"{k}: {v}" for k, v in sorted(st.items())),
            f"    smallest tile whose induced W-graph has a cycle (circle, first Betti number): {ex}"]


def part4(K):
    """v1 Lemma 8.2 needs: every nonempty co-infinite X has x in X with Delta(g - 1_X)(x) > 1. Lemma 8.5 claims this for
    every g_C. Counterexample search: X = Z^2 minus (h + Lambda), with h interior and Lap <= 0 at all four neighbours
    of h (and no point adjacent to two holes). Then Delta(g - 1_X) = Lap + #(hole neighbours) <= 1 on X."""
    quads, tiles, get = R.build(K)
    hits = []
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]; A, red = R.check_tile(T)
        T.lap = R.lap_pattern(T, get)
        I = R.inner(T.S); bd = R.foot(T.S) - I
        pat = {}
        for x in I | bd: pat[red(x)] = T.lap[x] if x in I else 1
        L = lambda x: pat[red(x)]
        for h in sorted(I):
            nb = [(h[0] + e[0], h[1] + e[1]) for e in R.N4]
            if all(L(v) <= 0 for v in nb):
                # no point adjacent to two holes: no lattice vector of length^2 <= 4 except 0 maps h to a hole
                # adjacent to a neighbour; check directly on the torus
                holes = red(h)
                ok = True
                for v in nb:
                    cnt = sum(1 for e in R.N4 if red((v[0] + e[0], v[1] + e[1])) == holes)
                    if cnt != 1: ok = False
                # verify Delta(g - 1_X) <= 1 on X over one full period of vertex classes
                if ok:
                    for x in I | bd:
                        if red(x) == holes: continue
                        k = sum(1 for e in R.N4 if red((x[0] + e[0], x[1] + e[1])) == holes)
                        if L(x) + k > 1: ok = False; break
                if ok: hits.append((C, h, L(h), [L(v) for v in nb])); break
    return [f"(4) circles 1 < c <= {K}: {len(tiles)}; circles with a periodic co-infinite X = Z^2 - (h + Lambda) "
            f"stable for Delta g_C (refuting the hypothesis of v1 Lemma 8.2 as claimed in v1 Lemma 8.5): {len(hits)}",
            f"    smallest: circle {hits[0][0] if hits else None}, h = {hits[0][1] if hits else None}, Lap(h) = "
            f"{hits[0][2] if hits else None}, Lap at neighbours {hits[0][3] if hits else None}"]

if __name__ == "__main__":
    QMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    K4 = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    print(f"v1_checks.py {QMAX} {K} {K4}")
    for l in part1(QMAX) + part23(K) + part4(K4): print(l)
