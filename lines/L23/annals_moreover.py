"""L23: the "Moreover" clause of Annals Lemma 9.8 (l.otile), which is the whole proof of the left-lattice case of
Lemma 10.2 and hence of the remark "Lap g = 1 on the web".

Claim (Annals): if h0' = h0(x - v_i0) + a_i0.x (+ const) is left-lattice adjacent to h0 along v_i0 with c_i > 1, then
every vertex x of T(h0) n T(h0') lies, together with its four lattice neighbours, in the union of the domains of
some pair of PROPER ancestor odometers (iterated subodometers) of h0 and h0' which are left-lattice adjacent.
The recursion then bottoms out at c_i = 1, where (Annals) x lies with its neighbours in four unit tiles that are
cyclically left-lattice adjacent.

Checks, for every circle C0 with 1 < c0 <= K and every x in T0 n (T0 + u), u = +-v_i0:
  As written the clause is false at the ends of the path T0 n T0' (there Nbar(x) is not even in T0 u T0'); counted
  as "as_written_fails". The intended clause (and what Lemma 10.2 needs) assumes Nbar(x) in T0 u T0'. Checked:
  MORE   among the iterated subtiles A of T0 and B of T0 + u (all depths) containing x, there is a pair of
         placements of the same circle with relation L (annals_web.relation) and Nbar(x) in A u B;
  CHAIN  following such pairs (choose the smallest circle each time) ends at a pair of unit tiles, or at a pair
         that no longer has a proper L-pair below it; we record the depth reached and the circle at the bottom;
  BASE   at the bottom, the four squares at x lie in unit tiles from the two sides (recorded).
Usage: python3 annals_moreover.py K
Lattice used for translates: Lambda = span(v_i0) (left-lattice neighbours T0 + u, u = +-v_i0).
"""
import sys, time
from collections import Counter
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, N4

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads = AO.enumerate_quads(K)
    V, conflicts = AW.collect_vectors(quads)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    vcache = {}
    def cverts(P):
        if P.C not in vcache: vcache[P.C] = AO.verts_of(P.sq)
        return vcache[P.C]
    def contains(pl, x):
        P, t = pl[0], pl[1]
        return (x[0] - t[0], x[1] - t[1]) in cverts(P)
    def subs(pl):
        P, t, al = pl
        if P.kind != "gen": return []
        return [(u["P"], ga(t, u["t"]), ga(al, u["al"])) for u in P.subs if not u["deg"]]
    def rec(pl):   # (circle, doubled centroid, slope) for annals_web.relation
        P, t, al = pl
        return (P.C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]), (P.S[0] + al[0], P.S[1] + al[1]))
    def anc(pl, x):
        out = []
        st = [pl]
        while st:
            p = st.pop()
            for s in subs(p):
                if contains(s, x): out.append(s); st.append(s)
        return out
    st = Counter(); fails = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
        AO.global_check(q, Counter(), fd)
        vs, as_ = AO.vi0(q)
        cs = [get(P) for P in q.P]
        T0 = (q, (0, 0), (0, 0))
        for (u, al, beta) in q.nb:
            # which parent: u = +-v_i0
            i = [k for k in range(3) if vs[k] == u or vs[k] == (-u[0], -u[1])][0]
            ci = q.P[i][0]
            if ci <= 1: st["skip_ci<=1"] += 1; continue
            T1 = (q, u, al)
            Vu = {(x[0] + u[0], x[1] + u[1]) for x in cverts(q)}
            for x in cverts(q) & Vu:
                nbar = [x] + [(x[0] + d[0], x[1] + d[1]) for d in N4]
                if not all(contains(T0, y) or contains(T1, y) for y in nbar):
                    st["as_written_fails_(Nbar(x) not in T0 u T0')"] += 1
                    continue
                cur = (T0, T1); depth = 0
                A_ = anc(T0, x); B_ = anc(T1, x)
                best = None
                for a in A_:
                    for b in B_:
                        if a[0].C != b[0].C: continue
                        if not all(contains(a, y) or contains(b, y) for y in nbar): continue
                        if "L" not in AW.relation(rec(a), rec(b), quads, V): continue
                        if best is None or a[0].C[0] < best[0][0].C[0]: best = (a, b)
                st["points"] += 1
                # STRING: the published argument (one sentence) needs every square at x to lie in a C_i-tile that is
                # a proper ancestor of T0 or of T0' (a string tile), and a diagonal cross pair to be left-lattice adjacent.
                Ci = q.P[i]
                sqx = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))   # NE, NW, SW, SE
                def sq_in(pl, s_):
                    P, t = pl[0], pl[1]
                    return (s_[0] - t[0], s_[1] - t[1]) in P.sq
                ownA = [[a for a in A_ if a[0].C == Ci and sq_in(a, s_)] for s_ in sqx]
                ownB = [[b for b in B_ if b[0].C == Ci and sq_in(b, s_)] for s_ in sqx]
                if all(ownA[j] or ownB[j] for j in range(4)):
                    st["STRING: all four squares in C_i-ancestors"] += 1
                    okp = False
                    for (j1, j2) in ((0, 2), (1, 3), (2, 0), (3, 1)):
                        for a in ownA[j1]:
                            for b in ownB[j2]:
                                if "L" in AW.relation(rec(a), rec(b), quads, V): okp = True
                    st["STRING: and a cross diagonal pair is L-adjacent" if okp else "STRING: but no L-adjacent cross diagonal pair"] += 1
                else:
                    st["STRING_gap: some square at x in no C_i-ancestor of T0 or T0'"] += 1
                    st["STRING_gap" + ("_FordDiamond" if fd else "_general")] += 1
                    okd = any("L" in AW.relation(rec(a), rec(b), quads, V)
                              for (j1, j2) in ((0, 2), (1, 3), (2, 0), (3, 1)) for a in ownA[j1] for b in ownB[j2])
                    st["STRING_gap: yet a C_i cross diagonal pair (L) covers Nbar(x)" if okd else
                       "STRING_gap: no C_i cross diagonal pair covers Nbar(x)"] += 1
                    if not fd and st["STRING_gap_general"] <= 3:
                        print("STRING gap example:", q.C, "C_i =", Ci, "u =", u, "x =", x,
                              "squares covered (NE,NW,SW,SE):", [bool(ownA[j] or ownB[j]) for j in range(4)])
                if best is not None:
                    st["found pair circle = C_i" if best[0][0].C == Ci else "found pair circle != C_i"] += 1
                if best is None:
                    st["MORE_fail"] += 1
                    if len(fails) < 5: fails.append((q.C, u, x))
                    continue
                # bottom of the recursion: the smallest L-pair; Annals' base case needs its direction parent c_i <= 1
                a, b = best; C = a[0].C
                if C[0] == 1: st["bottom: unit-circle pair"] += 1; continue
                d2 = (rec(b)[1][0] - rec(a)[1][0], rec(b)[1][1] - rec(a)[1][1])
                cP = [P[0] for P in quads[C].P for (v, _) in V[(P, C)] if d2 in ((2 * v[0], 2 * v[1]), (-2 * v[0], -2 * v[1]))]
                st["bottom: direction parent curvature %s" % sorted(set(cP))] += 1
                if min(cP) > 1:
                    st["CHAIN_fail"] += 1
                    if len(fails) < 5: fails.append(("chain", q.C, u, x, C))
    print("K =", K, " time %.1fs" % (time.time() - t0))
    for k in sorted(st): print("  ", k, st[k])
    print("first MORE failures:", fails)
    ok = st["MORE_fail"] == 0 and st["CHAIN_fail"] == 0
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
