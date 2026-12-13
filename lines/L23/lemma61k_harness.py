"""L23 M23b (P5 harness, k tiles per period): counterexample search for Lemma 6.1 (EDGE form) and Lemma 6.1*.

Configurations: k = 1 or 2 tiles per period, T_1 (and T_2 = a polyomino translated by t), each with I(T) a closed
disk; L a lattice with det L = |T_1| + |T_2| (P.periodic's area identity); n = det L <= NMAX.
E is taken to be GEOMETRIC: the pairs whose footprints share >= 2 vertices (P.ints then holds by definition; Lemma
6.1's conclusion "intersecting pairs are E-pairs" can then fail only through single-vertex contacts).
P.graph is tested combinatorially on the torus quotient: every edge lies in exactly 2 triangles, the link of every
vertex is one cycle, and V - E + F = 0 (a triangulated torus, whose lift is a planar triangulation of the plane).
P.threes (EDGE convention: paths along common square edges) with a search over L-periodic rho, and for 6.1* the
extra hypothesis: with shortest common-edge paths between consecutive rho's, each boundary walk W_T (around the link of
T) is a simple closed curve.
Conclusion: tiling (squares distinct mod L); every intersecting pair (any common vertex) is an E-pair; every E-pair
intersection (EDGE) is a simple path joining the two rho's.
Reported: configurations satisfying the 6.1 (EDGE) hypotheses / the 6.1* hypotheses, and counterexamples to each.
Usage: python3 lemma61k_harness.py NMAX KMAX"""
import sys, itertools
from collections import Counter, deque
from fractions import Fraction
import lemma61_harness as H, os
CONV = os.environ.get('CONV', 'EDGE')   # IND = Annals' literal convention (power check)

def lam_of(e1, e2, a, b): return (a * e1[0] + b * e2[0], a * e1[1] + b * e2[1])

def run_config(tiles, e1, e2, st, ces):
    """tiles: list of frozensets (one representative per orbit). Returns None."""
    k = len(tiles); n = sum(len(T) for T in tiles)
    det = e1[0] * e2[1] - e1[1] * e2[0]
    R = range(-2, 3)
    nodes = [(i, lam_of(e1, e2, a, b)) for i in range(k) for a in R for b in R]
    def sq(nd): return H.shift(tiles[nd[0]], nd[1])
    VV = {nd: H.verts(sq(nd)) for nd in nodes}; EE = {nd: H.edges(sq(nd)) for nd in nodes}
    base = [(i, (0, 0)) for i in range(k)]
    def norm(nd, rel):   # translate node into orbit representative frame
        return (nd[0], (nd[1][0] - rel[0], nd[1][1] - rel[1]))
    # adjacency (>= 2 common vertices), from base nodes
    nbr = {b: [nd for nd in nodes if nd != b and len(VV[b] & VV[nd]) >= 2] for b in base}
    if any(len(nbr[b]) < 3 for b in base): return
    def adj(x, y):
        # x, y arbitrary nodes; use translation to put x at base
        y2 = norm(y, x[1]); x2 = (x[0], (0, 0))
        return y2 in nbr[x2]
    # triangles containing each base node
    tris = {b: [(u, v) for u, v in itertools.combinations(nbr[b], 2) if adj(u, v)] for b in base}
    # P.graph: link of b is a single cycle on nbr[b] with edges = tris
    for b in base:
        deg = Counter()
        for u, v in tris[b]: deg[u] += 1; deg[v] += 1
        if any(deg[u] != 2 for u in nbr[b]): return
        # single cycle
        g = {u: [] for u in nbr[b]}
        for u, v in tris[b]: g[u].append(v); g[v].append(u)
        seen = {nbr[b][0]}; st_ = [nbr[b][0]]
        while st_:
            x = st_.pop()
            for y in g[x]:
                if y not in seen: seen.add(y); st_.append(y)
        if len(seen) != len(nbr[b]): return
    Ecount = sum(len(nbr[b]) for b in base) / 2; Fcount = sum(len(tris[b]) for b in base) / 3
    if k - Ecount + Fcount != 0: return
    st["P.graph holds (k=%d)" % k] += 1
    # faces as frozensets of nodes; orbit representatives: faces containing a base node, keyed up to translation
    def fkey(F):
        m = min(F, key=lambda nd: (nd[0], nd[1]))
        return frozenset(norm(nd, m[1]) for nd in F)
    face_orbits = {}
    for b in base:
        for u, v in tris[b]:
            F = frozenset((b, u, v)); face_orbits.setdefault(fkey(F), F)
    orbs = list(face_orbits.values())
    def trip(F):
        a, b_, c = list(F); return VV[a] & VV[b_] & VV[c] if all(x in VV for x in F) else set()
    cands = [sorted(trip(F)) for F in orbs]
    if any(not c for c in cands): return
    def rho_of(F, choice):
        key = fkey(F); i = list(face_orbits.keys()).index(key); rep = orbs[i]
        m_rep = min(rep, key=lambda nd: (nd[0], nd[1])); m_F = min(F, key=lambda nd: (nd[0], nd[1]))
        sh = (m_F[1][0] - m_rep[1][0], m_F[1][1] - m_rep[1][1])
        r = choice[i]; return (r[0] + sh[0], r[1] + sh[1])
    def common(x, y):
        if x not in VV:  # outside the window: recompute
            return None
        vs = VV[x] & VV[y]; es = EE[x] & EE[y]; return vs, es
    def shortest(vs, es, a, b):
        g = {v: [] for v in vs}
        for p, q in es:
            if p in g and q in g: g[p].append(q); g[q].append(p)
        if a not in g or b not in g: return None
        prev = {a: None}; dq = deque([a])
        while dq:
            x = dq.popleft()
            if x == b: break
            for y in g[x]:
                if y not in prev: prev[y] = x; dq.append(y)
        if b not in prev: return None
        path = [b]
        while path[-1] != a: path.append(prev[path[-1]])
        return path[::-1]
    # adjacent face pairs around each base node, in link order
    import math
    total_choices = 1
    for c in cands: total_choices *= len(c)
    if total_choices > 5000: st["skipped (too many rho choices)"] += 1; return
    hyp_found = None; hyp_star = None
    for choice in itertools.product(*cands):
        ok = True; walks_simple = True
        for b in base:
            # order the link cycle
            g = {u: [] for u in nbr[b]}
            for u, v in tris[b]: g[u].append(v); g[v].append(u)
            cyc = [nbr[b][0]]; prevn = None
            while True:
                nx = [y for y in g[cyc[-1]] if y != prevn and (len(cyc) < 2 or y != cyc[-2])]
                y = g[cyc[-1]][0] if prevn is None else [y for y in g[cyc[-1]] if y != prevn][0]
                if y == cyc[0]: break
                prevn = cyc[-1]; cyc.append(y)
            W = []
            for idx in range(len(cyc)):
                N = cyc[idx]; Fa = frozenset((b, cyc[idx - 1], N)); Fb = frozenset((b, N, cyc[(idx + 1) % len(cyc)]))
                ra, rb = rho_of(Fa, choice), rho_of(Fb, choice)
                vs = VV[b] & VV[N]; es = (EE[b] & EE[N]) if CONV == 'EDGE' else H.induced_edges(vs)
                if not H.connected_in(vs, es, ra, rb): ok = False; break
                p = shortest(vs, es, ra, rb); W.extend(p[:-1])
            if not ok: break
            if len(set(W)) != len(W): walks_simple = False
        if ok:
            if hyp_found is None: hyp_found = choice
            if walks_simple: hyp_star = choice; break
    if hyp_found is None: return
    st["6.1 (EDGE) hypotheses hold (k=%d)" % k] += 1
    if hyp_star is not None: st["6.1* hypotheses hold (k=%d)" % k] += 1
    # conclusion
    def red(s):
        a = Fraction(s[0] * e2[1] - s[1] * e2[0], det); b = Fraction(e1[0] * s[1] - e1[1] * s[0], det)
        return (a % 1, b % 1)
    allsq = [s for T in tiles for s in T]
    bad = []
    if len({red(s) for s in allsq}) != n: bad.append("not a tiling")
    for b in base:
        for nd in nodes:
            if nd == b or nd in nbr[b]: continue
            if VV[b] & VV[nd]: bad.append("non-E pair meets: %s %s" % (b, nd)); break
    if bad:
        for tag, ch in (("6.1-EDGE", hyp_found), ("6.1*", hyp_star)):
            if ch is None: continue
            st["COUNTEREXAMPLE %s (k=%d)" % (tag, k)] += 1
            ces.append((tag, [sorted(T) for T in tiles], e1, e2, ch, bad))
    else:
        st["conclusion holds (k=%d)" % k] += 1

def main():
    NMAX, KMAX = int(sys.argv[1]), int(sys.argv[2]); st = Counter(); ces = []
    polys = {m: [P for P in H.polyominoes(m) if H.is_disk(P)] for m in range(1, NMAX + 1)}
    for n in range(1, NMAX + 1):
        lats = H.lattices(n)
        for (e1, e2) in lats:
            det = abs(e1[0] * e2[1] - e1[1] * e2[0])
            # coset representatives of Z^2 / L
            reps = set()
            for x in range(-n, n + 1):
                for y in range(-n, n + 1):
                    a = Fraction(x * e2[1] - y * e2[0], e1[0] * e2[1] - e1[1] * e2[0]); b = Fraction(e1[0] * y - e1[1] * x, e1[0] * e2[1] - e1[1] * e2[0])
                    reps.add((a % 1, b % 1))
            if 1 <= KMAX:
                for P in polys[n]: run_config([P], e1, e2, st, ces)
            if KMAX >= 2:
                for a_ in range(1, n // 2 + 1):
                    for P in polys[a_]:
                        for Qp in polys[n - a_]:
                            if a_ == n - a_ and sorted(P) > sorted(Qp): continue
                            for tx in range(-2, 4):
                                for ty in range(-2, 4):
                                    Q = H.shift(Qp, (tx, ty))
                                    run_config([P, Q], e1, e2, st, ces)
    for k_ in sorted(st): print("  ", k_, st[k_])
    print("counterexamples:", len(ces))
    for c in ces[:8]: print("  CE", c)
    print("RESULT", "NO COUNTEREXAMPLE" if not ces else "COUNTEREXAMPLE FOUND")

if __name__ == "__main__":
    main()
