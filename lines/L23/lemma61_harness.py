"""L23 M23a (P5 harness): counterexample search for Annals Lemma 6.1 (l.topological, l.1089), run BEFORE writing a proof.

Lemma 6.1 (as stated): T a collection of tiles, E a set of pairs, with
  P.graph    G = (T, E) a 3-connected planar triangulation;
  P.periodic T, E invariant under a full-rank lattice L, and sum over T/L of |T| = |det L|;
  P.ints     every E-pair: foot(T1) n foot(T2) has >= 2 vertices;
  P.threes   a choice rho(F) in the triple intersection for every face F, such that for faces F = {T1,T2,T3} and
             F' = {T1,T2,T4}, rho(F) and rho(F') lie on a path contained in foot(T1) n foot(T2).
Conclusion: T is a tiling; intersecting pairs are E-pairs; foot(T1) n foot(T2) is a path joining rho(F), rho(F').

Search space (exhaustive, small): ONE tile per period. T = a polyomino of n squares (n <= NMAX) whose region I(T)
is a closed disk (edge-connected, no holes, no pinch vertex). L = a lattice of determinant n with a reduced basis
(e1, e2), and E = the hexagonal triangulation with edge vectors +-e1, +-e2, +-(e1+e2), for each of the 3 choices of
which pair of the reduced basis vectors is summed. Faces: translates of {0, e1, e1+e2} and {0, e2, e1+e2}.
"Path in foot(T1) n foot(T2)", two conventions:
  IND   Annals' literal one: footprints are INDUCED subgraphs of Z^2 (l.1083);
  EDGE  the fix of REPORT sec. 6: footprints are the graphs of square edges of the tile.
For each (T, L, triangulation) the hypotheses are tested with a search over L-periodic choices of rho (2 face
orbits). If they hold, the conclusion is tested. A configuration with hypotheses TRUE and conclusion FALSE is a
counterexample, printed with a certificate (T, L, rho, and the failing clause).
Usage: python3 lemma61_harness.py NMAX"""
import sys, itertools
from collections import Counter

N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def polyominoes(n):
    """fixed polyominoes of n squares, normalised to min x = min y = 0"""
    def norm(P):
        mx = min(x for x, y in P); my = min(y for x, y in P)
        return frozenset((x - mx, y - my) for x, y in P)
    cur = {frozenset([(0, 0)])}
    for _ in range(n - 1):
        nxt = set()
        for P in cur:
            for (x, y) in P:
                for dx, dy in N4:
                    q = (x + dx, y + dy)
                    if q not in P: nxt.add(norm(P | {q}))
        cur = nxt
    return cur

def is_disk(P):
    """I(P) a closed disk: no holes (complement squares connected to infinity), no pinch vertex"""
    xs = [x for x, y in P]; ys = [y for x, y in P]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)} - set(P)
    start = (min(xs) - 1, min(ys) - 1); seen = {start}; st = [start]
    while st:
        p = st.pop()
        for dx, dy in N4:
            q = (p[0] + dx, p[1] + dy)
            if q in box and q not in seen: seen.add(q); st.append(q)
    if seen != box: return False
    for x in range(min(xs), max(xs) + 2):
        for y in range(min(ys), max(ys) + 2):
            a = ((x, y) in P, (x - 1, y) in P, (x - 1, y - 1) in P, (x, y - 1) in P)   # NE NW SW SE
            if a in ((True, False, True, False), (False, True, False, True)): return False
    return True

def verts(P): return {(x + a, y + b) for (x, y) in P for a in (0, 1) for b in (0, 1)}
def edges(P):
    E = set()
    for (x, y) in P:
        for e in (((x, y), (x + 1, y)), ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1)), ((x, y + 1), (x + 1, y + 1))):
            E.add(e)
    return E
def shift(P, v): return frozenset((x + v[0], y + v[1]) for x, y in P)

def connected_in(vs, es, a, b):
    """a and b joined by a path in the graph (vs, es)"""
    if a not in vs or b not in vs: return False
    adj = {v: [] for v in vs}
    for (p, q) in es:
        if p in adj and q in adj: adj[p].append(q); adj[q].append(p)
    seen = {a}; st = [a]
    while st:
        p = st.pop()
        if p == b: return True
        for q in adj[p]:
            if q not in seen: seen.add(q); st.append(q)
    return False

def induced_edges(vs):
    return {(p, (p[0] + 1, p[1])) for p in vs if (p[0] + 1, p[1]) in vs} | {(p, (p[0], p[1] + 1)) for p in vs if (p[0], p[1] + 1) in vs}

def is_path_between(vs, es, a, b):
    """the graph (vs, es) is a simple path with endpoints a, b (or a single vertex a = b)"""
    if a == b: return vs == {a}
    deg = Counter()
    for (p, q) in es: deg[p] += 1; deg[q] += 1
    if any(deg[v] > 2 for v in vs) or deg[a] != 1 or deg[b] != 1: return False
    if any(deg[v] != 2 for v in vs if v not in (a, b)): return False
    return connected_in(vs, es, a, b) and len(es) == len(vs) - 1

def lattices(n):
    """reduced bases (e1, e2) of lattices of determinant n: e1 = (a, 0), e2 = (b, d), a d = n, 0 <= b < a (HNF), then
    Lagrange-reduce"""
    out = set()
    for a in range(1, n + 1):
        if n % a: continue
        d = n // a
        for b in range(a):
            u, v = (a, 0), (b, d)
            while True:
                if u[0] ** 2 + u[1] ** 2 > v[0] ** 2 + v[1] ** 2: u, v = v, u
                m = round((u[0] * v[0] + u[1] * v[1]) / (u[0] ** 2 + u[1] ** 2))
                if m == 0: break
                v = (v[0] - m * u[0], v[1] - m * u[1])
            out.add((u, v))
    return out

def check(P, e1, e2, conv, st):
    n = len(P)
    e3 = (e1[0] + e2[0], e1[1] + e2[1])
    E = [e1, e2, e3]
    Vp = verts(P); Ep = edges(P)
    def foot(lam):
        Q = shift(P, lam); return verts(Q), edges(Q)
    def inter(l1, l2):
        V1, E1 = foot(l1); V2, E2 = foot(l2); vs = V1 & V2
        es = (E1 & E2) if conv == "EDGE" else induced_edges(vs)
        return vs, es
    # P.ints
    for e in E:
        if len(inter((0, 0), e)[0]) < 2: return "hyp"
    # faces: F1 = {0, e1, e3}, F2 = {0, e2, e3} (and translates). rho periodic: rho(F + lam) = rho(F) + lam
    def tri(F): return verts(shift(P, F[0])) & verts(shift(P, F[1])) & verts(shift(P, F[2]))
    F1 = ((0, 0), e1, e3); F2 = ((0, 0), e2, e3)
    c1, c2 = tri(F1), tri(F2)
    if not c1 or not c2: return "hyp"
    # adjacent face pairs sharing an edge (up to translation): edge {0,e1}: F1 and F2 - e2 = {-e2, e1 - e2? ...}
    # enumerate: for each face orbit representative and each of its 3 edges, find the other face containing it
    faces = []
    for t in itertools.product(range(-2, 3), repeat=2):
        lam = (t[0] * e1[0] + t[1] * e2[0], t[0] * e1[1] + t[1] * e2[1])
        faces.append((1, lam, tuple((f[0] + lam[0], f[1] + lam[1]) for f in F1)))
        faces.append((2, lam, tuple((f[0] + lam[0], f[1] + lam[1]) for f in F2)))
    pairs = []
    for (k, lam, F) in faces[:0] + [(1, (0, 0), F1), (2, (0, 0), F2)]:
        for a_, b_ in itertools.combinations(F, 2):
            other = [g for g in faces if a_ in g[2] and b_ in g[2] and set(g[2]) != set(F)]
            assert len(other) == 1, (F, a_, b_, other)
            pairs.append(((k, lam), other[0][:2], a_, b_))
    found = None
    for r1 in c1:
        for r2 in c2:
            rho = {1: r1, 2: r2}
            def R(k, lam): return (rho[k][0] + lam[0], rho[k][1] + lam[1])
            ok = True
            for (f, g, a_, b_) in pairs:
                vs, es = inter(a_, b_)
                if not connected_in(vs, es, R(*f), R(*g)): ok = False; break
            if ok: found = rho; break
        if found: break
    if not found: return "hyp"
    st["hypotheses hold (%s)" % conv] += 1
    # conclusion
    # tiling: squares distinct mod L (n = det): residues
    det = e1[0] * e2[1] - e1[1] * e2[0]
    def red(s):   # coordinates of s in basis (e1, e2), fractional part key
        a = Fraction(s[0] * e2[1] - s[1] * e2[0], det); b = Fraction(e1[0] * s[1] - e1[1] * s[0], det)
        return (a - (a.numerator // a.denominator), b - (b.numerator // b.denominator))
    tiling = len({red(s) for s in P}) == n
    bad = []
    if not tiling: bad.append("not a tiling")
    # intersecting pairs must be E-pairs: check all small lambda
    for t in itertools.product(range(-3, 4), repeat=2):
        lam = (t[0] * e1[0] + t[1] * e2[0], t[0] * e1[1] + t[1] * e2[1])
        if lam == (0, 0) or lam in E or (-lam[0], -lam[1]) in E: continue
        if Vp & verts(shift(P, lam)): bad.append("non-E pair intersects: lam=%s" % (lam,)); break
    for (f, g, a_, b_) in pairs:
        vs, es = inter(a_, b_)
        ra = (found[f[0]][0] + f[1][0], found[f[0]][1] + f[1][1]); rb = (found[g[0]][0] + g[1][0], found[g[0]][1] + g[1][1])
        if not is_path_between(vs, es, ra, rb): bad.append("intersection not a path between the rhos: %s %s" % (a_, b_)); break
    if bad:
        st["COUNTEREXAMPLE (%s)" % conv] += 1
        return ("CE", conv, sorted(P), e1, e2, found, bad)
    st["conclusion holds (%s)" % conv] += 1
    return "ok"

from fractions import Fraction

def main():
    NMAX = int(sys.argv[1]); st = Counter(); ces = []
    for n in range(1, NMAX + 1):
        polys = [P for P in polyominoes(n) if is_disk(P)]
        L = lattices(n)
        st["n=%d disk polyominoes" % n] = len(polys)
        for P in polys:
            for (u, v) in L:
                for (e1, e2) in ((u, v), (u, (-v[0], -v[1])), (v, (-u[0], -u[1]))):   # the 3 hexagonal triangulations up to sign
                    for conv in ("IND", "EDGE"):
                        r = check(P, e1, e2, conv, st)
                        if isinstance(r, tuple): ces.append(r)
    for k in sorted(st): print("  ", k, st[k])
    print("counterexamples:", len(ces))
    for c in ces[:10]: print("  CE", c)
    print("RESULT", "NO COUNTEREXAMPLE" if not ces else "COUNTEREXAMPLE FOUND")

if __name__ == "__main__":
    main()
