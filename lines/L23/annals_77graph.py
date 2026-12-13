"""L23 M25 (P3 P.graph, P4 rho table): the quotient graph G of Claim 7.7 and the rho assignment, from the figure.

Vertices: the 6 tile orbits T1+, T1-, T2+, T2-, T3+, T3- (tilde: T1+ \\ Q4^-) modulo L = span(v_01, v_02, v_03),
coordinates in the basis (v_01, v_02) (v_03 = -v_01 - v_02, since sum v_i0 = (1 - i)(v21 + v32 + v13) = 0).
e.leftdecomp: R_i^0 = T_i^+ + v_0k, R_i^1 = T_i^+ - v_0j, R_i^2 = T_i^- - v_0k, R_i^3 = T_i^- + v_0j, (i,j,k) a
rotation of (1,2,3). Every figure edge (fig_tile4_adjacency.txt: adjacency or overlap) X - Y gives the edge
(orbit X, orbit Y, offset) of G (Annals' definition of G, l.1567). Purely combinatorial: no circle data.
Checks (P3): every vertex link is a single cycle, every edge lies in exactly 2 triangles, V - E + F = 0 (a triangulated
torus; its L-periodic lift is a planar triangulation, 3-connected since the link of every vertex is a cycle of
length >= 4 with no chords... reported).
Table (P4): every face orbit with its three tiles, and the source of rho(F): a Claim 7.5 triangle (P1 match, its
T4/T5 instance for Q1/Q2), or a T-only face (Claim 7.6 rho triple, P2), printed machine-readably as
  FACE <tiles with offsets> | SOURCE <...>
Usage: python3 annals_77graph.py"""
import sys, itertools
from collections import Counter, defaultdict
import annals_tiles73 as A7
import annals_75sym as P1

ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
E1, E2 = (1, 0), (0, 1)
def v0(m): return {1: E1, 2: E2, 3: (-1, -1)}[m]
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def neg(a): return (-a[0], -a[1])
place = {}
for i in (1, 2, 3):
    place["T%d+" % i] = ("T%d+" % i, (0, 0)); place["T%d-" % i] = ("T%d-" % i, (0, 0))
for (i, j, k) in ROT:
    place["R%d0" % i] = ("T%d+" % i, v0(k)); place["R%d1" % i] = ("T%d+" % i, neg(v0(j)))
    place["R%d2" % i] = ("T%d-" % i, neg(v0(k))); place["R%d3" % i] = ("T%d-" % i, v0(j))

def lift_checks(faces, edges):
    """M35 (R14's P3 FIX): the quotient checks above do not by themselves make the L-periodic lift a planar
    triangulation. Added: (S) simplicial: no loop edge (a, a, 0) and the 18 edge orbits are distinct, so no multi-edges;
    (C) connected lift: from (T1+, 0), the reachable copies of T1+ have offsets generating Z^2;
    (O) orientable: a coherent orientation of the 12 face orbits exists (each oriented edge used once).
    chi = 0 plus (C), (O) and the Z^2 deck group: the lift is the universal cover of a torus, i.e. a triangulated
    plane; with (S) it is simplicial, hence 3-connected."""
    out = []
    E_orb = {min(((a, (0, 0)), (b, d)), ((b, (0, 0)), (a, neg(d)))) for (a, b, d) in edges}
    loops = [e for e in edges if e[0] == e[1] and e[2] == (0, 0)]
    print("P3 lift (S): loops %d, edge orbits %d" % (len(loops), len(E_orb)))
    if loops: out.append(("loop", loops[:2]))
    # (C)
    seen = {("T1+", (0, 0))}; st = [("T1+", (0, 0))]
    while st:
        a, la = st.pop()
        for (x, b, d) in edges:
            if x == a:
                w = (b, add(la, d))
                if w not in seen and max(abs(w[1][0]), abs(w[1][1])) <= 6: seen.add(w); st.append(w)
    offs = [l for (a, l) in seen if a == "T1+"]
    import math
    g = 0
    for (p, r) in offs:
        for (p2, r2) in offs: g = math.gcd(g, p * r2 - r * p2)
    print("P3 lift (C): copies of T1+ reached at offsets generating a sublattice of index %d" % g)
    if g != 1: out.append(("lift not connected / index", g))
    # (O): orient each face orbit; oriented edge (a -> b, offset) must appear at most once over all orbits
    F = [list(f) for f in sorted(faces)]
    def oedges(f, sgn):
        f = f if sgn > 0 else f[::-1]
        res = []
        for k in range(3):
            (a, la), (b, lb) = f[k], f[(k + 1) % 3]
            res.append((a, b, add(lb, neg(la))))
        return res
    found = False
    for signs in itertools.product((1, -1), repeat=len(F) - 1):
        cnt = Counter()
        for f, sg in zip(F, (1,) + signs):
            for e in oedges(f, sg): cnt[e] += 1
        if all(v == 1 for v in cnt.values()) and len(cnt) == 2 * len(E_orb): found = True; break
    print("P3 lift (O): coherent orientation of the %d face orbits: %s" % (len(F), found))
    if not found: out.append(("not orientable",))
    return out

def main():
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    edges = set()
    for (x, y) in E:
        (a, la), (b, lb) = place[x], place[y]
        d = add(lb, neg(la))
        edges.add((a, b, d)); edges.add((b, a, neg(d)))
    V = sorted({place[n][0] for n in names})
    def adj(a, la, b, lb): return (a, b, add(lb, neg(la))) in edges
    bad = []
    nbrs = {a: sorted({(b, d) for (x, b, d) in edges if x == a}) for a in V}
    faces = set()
    for a in V:
        N = nbrs[a]
        tri = [(u, w) for u, w in itertools.combinations(N, 2) if adj(u[0], u[1], w[0], w[1])]
        deg = Counter()
        for u, w in tri: deg[u] += 1; deg[w] += 1
        if any(deg[u] != 2 for u in N): bad.append(("link not 2-regular", a, dict(deg)))
        g = defaultdict(list)
        for u, w in tri: g[u].append(w); g[w].append(u)
        seen = {N[0]}; st = [N[0]]
        while st:
            x = st.pop()
            for y in g[x]:
                if y not in seen: seen.add(y); st.append(y)
        if len(seen) != len(N): bad.append(("link not one cycle", a))
        for u, w in tri:
            # canonical face orbit: translate so the lexicographically first member is at 0
            F = [(a, (0, 0)), u, w]
            m = min(F)
            faces.add(tuple(sorted((t, add(l, neg(m[1]))) for t, l in F)))
    nE = len(edges) // 2; nF = len(faces)
    # orbit counting: edges/faces above are listed with base points; normalise orbits
    E_orb = {tuple(sorted([(a, (0, 0)), (b, d)], key=str)) for (a, b, d) in edges}
    E_orb = {min(((a, (0, 0)), (b, d)), ((b, (0, 0)), (a, neg(d)))) for (a, b, d) in edges}
    euler = len(V) - len(E_orb) + nF
    print("P3: V = %d tile orbits, E = %d edge orbits, F = %d face orbits, V - E + F = %d" % (len(V), len(E_orb), nF, euler))
    print("    vertex degrees:", {a: len(nbrs[a]) for a in V})
    if euler != 0: bad.append(("Euler", euler))
    bad += lift_checks(faces, edges)
    # P4: rho sources
    # map figure triangles (P1 scope) to face orbits
    tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(p) in {frozenset(e) for e in E} for p in itertools.combinations(t, 2))]
    src = {}
    for t in tris:
        F = [place[x] for x in t]; m = min(F)
        key = tuple(sorted((a, add(l, neg(m[1]))) for a, l in F))
        if any(x.startswith("R") for x in t):
            mt = P1.match(t)
            src.setdefault(key, ("Claim 7.5 triangle %s -> %s" % (t, mt[:2] + mt[5:] if mt else "NO MATCH")))
        else:
            # T-only faces: rho from Claim 7.6 (P2): (T1+, T2+, T3-) -> (Q2+, T2+, T3-); (T1+, T1-, T2+) -> (Q2+, T2+, S3-); and central reflections
            rho = {frozenset(("T1+", "T2+", "T3-")): "(Q2+, T2+, T3-) T4 for Q2 [P2]", frozenset(("T1-", "T2-", "T3+")): "(S2-, T2-, T3+) T4 for Q2 [P2, reflection]",
                   frozenset(("T1+", "T1-", "T2+")): "(Q2+, S3-, T2+) T4 for Q2 [P2] + L+ argument", frozenset(("T1+", "T1-", "T2-")): "(Q3+, S2-, T2-) T4 for Q2 [P2, reflection] + L+ argument"}.get(frozenset(t))
            src.setdefault(key, "T-only face %s -> %s" % (t, rho if rho else "NO SOURCE"))
    print("P4 rho table (face orbit | source):")
    for F in sorted(faces):
        s = src.get(F, "NO FIGURE TRIANGLE")
        print("  FACE %s | SOURCE %s" % (" ".join("%s@%s" % (a, l) for a, l in F), s))
        if "NO" in s: bad.append(("rho", F))
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
