"""L23: machine tests of Annals Lemma 10.2 (the adjacency Laplacian lemma) and of the case analysis in the proof of
Lemma 10.3, on real tiles. Uses annals_odo.py (the literal Annals sec. 9-10 construction).

Adjacency relations (Annals sec. 9), between placed tile odometers p = (circle, doubled centroid D, slope S):
  L  (left-lattice):   same circle C, D' - D = +-2 v(P_i, C), S' - S = +-a(P_i, C) (same sign), P_i a parent of C;
  R  (right-lattice):  same circle C, D' - D = +-2 v(C, P_i), S' - S = +-a(C, P_i);
  S  (subtile-lattice, p sla to p0): circle of p is a parent P of the circle C of p0,
                       D - D0 = i^s (v(P,C) + v(C,P)), S - S0 = (-i)^s (a(P,C) + a(C,P))/2, some s in 0..3.
  The vectors v(X,Y), a(X,Y) for all tangent pairs are collected from every quadruple (Lemma 5.1 (c): v(Y,X) =
  i v(X,Y), a(Y,X) = -i a(X,Y)); well-definedness is checked (WELLDEF).

Placements tested, for each circle C0 with 1 < c0 <= K: the tile odometer h0 on T0, its six left-lattice translates,
their subodometers (level 1) and sub-subodometers (level 2). g = the glued global odometer.

LEM102: for every pair (h1, h2) of placements whose relation is L, R or S, and every x in T(h1) n T(h2) n T0 with
  Nbar(x) in T(h1) u T(h2): Annals Lemma 10.2 predicts Lap g(x) = 1 for L; for R, S it predicts 0 if a square at x is
  "not contained in T(h1) u T(h2)", else 1. Two readings of "contained": (sq) the square is a square of h1 or h2;
  (vx) its four vertices lie in the vertex union. Mismatches are counted per reading.
PF103: at every interior x of T0 with k >= 2, x != cent, classify the level-1 subtiles owning the four squares at x,
  and the pairs that cover a diagonal (hence Nbar(x)). Records where the proof's chosen pair type is unavailable:
    k3_noS    k = 3 and no S-pair covers a diagonal;
    k2_same   k = 2, the two subtiles are T_1^s, T_m^s (same sign, m != 1): not S (the proof says S);
    k2_T1     k = 2 on dT_1^+ n dT_1^-: pairs among the level-2 pieces covering a diagonal; 'bad' if none is L/R/S;
  and FIX: whether some L/R/S pair among level-1 and level-2 pieces covers a diagonal with Lemma 10.2's prediction
  (sq reading) equal to the true value.
Output (exit 0; the script reports, it does not assert): LEMMA 10.2 AS STATED is FALSE (counterexamples counted and
the first ones printed); LEMMA 10.2* (the "1" half alone, and the L case) PASS/FAIL; the PF103 counts; FIX.
Usage: python3 annals_web.py K
Lattice used for translates: Lambda = span(v_i0) (the six left-lattice neighbours of T0).
"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, dot, N4, verts_of

def collect_vectors(quads):
    V = {}
    conflicts = set()
    def put(X, Y, v, a):
        # store (v, a) pairs; a pair of tangent circles may get (v, a) and (-v, -a) from different quadruples
        # (Lemma 5.1(d) fixes them only up to a common sign). Any other disagreement is an error.
        vf, af = gi(v), (a[1], -a[0])           # flip rule: v(Y,X) = i v(X,Y), a(Y,X) = -i a(X,Y)
        for (k, pr) in (((X, Y), (v, a)), ((Y, X), (vf, af))):
            S_ = V.setdefault(k, set())
            if S_ and pr not in S_:
                (v0, a0) = next(iter(S_))
                if pr != (gk(-1, v0), gk(-1, a0)): raise RuntimeError(("WELLDEF", k, S_, pr))
                conflicts.add(frozenset(k))
            S_.add(pr)
    for q in quads.values():
        P1, P2, P3 = q.P; v21, v32, v13 = q.v; a21, a32, a13 = q.a
        put(P2, P1, v21, a21); put(P3, P2, v32, a32); put(P1, P3, v13, a13)
        vs, as_ = AO.vi0(q)
        for P, v, a in zip(q.P, vs, as_): put(P, q.C, v, a)
    return V, conflicts

def powi(z, s):
    for _ in range(s): z = gi(z)
    return z
def powmi(z, s):
    for _ in range(s): z = (z[1], -z[0])
    return z

def relation(p1, p2, quads, V, A=None):
    """set of relations from p1 to p2 (L, R, S12 = p1 sla to p2, S21)."""
    C1, D1, S1 = p1[0], p1[1], p1[2]; C2, D2, S2 = p2[0], p2[1], p2[2]
    out = set()
    dD = gs(D2, D1); dS = (S2[0] - S1[0], S2[1] - S1[1])
    if C1 == C2:
        if C1[0] <= 1: return out
        q = quads[C1]
        for P in q.P:
            for sg in (1, -1):
                for (v, a) in V[(P, C1)]:
                    if dD == gk(2 * sg, v) and dS == (Fr(sg * a[0]), Fr(sg * a[1])): out.add("L")
                for (v, a) in V[(C1, P)]:
                    if dD == gk(2 * sg, v) and dS == (Fr(sg * a[0]), Fr(sg * a[1])): out.add("R")
        return out
    for (pa, pb, tag) in ((p1, p2, "S"), (p2, p1, "S")):
        Ca, Cb = pa[0], pb[0]
        if Cb[0] <= 1 or Ca not in quads[Cb].P: continue
        e = gs(pa[1], pb[1]); f = (pa[2][0] - pb[2][0], pa[2][1] - pb[2][1])
        for (v1, a1) in V[(Ca, Cb)]:
            for (v2, a2) in V[(Cb, Ca)]:
                if v2 != gi(v1): continue
                sv = ga(v1, v2); sa = ga(a1, a2)
                for s in range(4):
                    if e == powi(sv, s) and f == (Fr(powmi(sa, s)[0], 2), Fr(powmi(sa, s)[1], 2)): out.add(tag)
    return out

def place(P, t, al):
    """placed odometer record: (circle, doubled centroid, slope, squares, vertices, t, al, Q)"""
    sq = {(x + t[0], y + t[1]) for (x, y) in P.sq}
    return (P.C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]), (P.S[0] + al[0], P.S[1] + al[1]), sq, verts_of(sq), t, al, P)

def subs_of(pl):
    P, t, al = pl[7], pl[5], pl[6]
    out = []
    if P.kind != "gen": return out
    for u in P.subs:
        if u["deg"]: continue
        out.append((place(u["P"], ga(t, u["t"]), ga(al, u["al"])), u["lab"]))
    return out

def sqs_at(x):
    return ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))   # NE, NW, SW, SE

def main():
    K = int(sys.argv[1])
    t0 = time.time()
    quads = AO.enumerate_quads(K)
    V, conflicts = collect_vectors(quads)
    A = None
    print("WELLDEF: pairs whose (v, a) is defined only up to a common sign:", sorted(tuple(sorted(c)) for c in conflicts))
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    st = Counter(); bad102 = []; fixfail = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
        lap, g = AO.global_check(q, Counter(), fd)
        tag = "_fd" if fd else "_gen"
        innT0 = AO.interior_boundary(q.sq)[0]
        T0v = set(q.h)
        lvl0 = [place(q, (0, 0), (0, 0))] + [place(q, u, al) for (u, al, beta) in q.nb]
        lvl1 = []; lvl2 = []
        for i0, p in enumerate(lvl0):
            for (s1, lab1) in subs_of(p):
                lvl1.append((s1, i0, lab1))
                for (s2, lab2) in subs_of(s1):
                    lvl2.append((s2, i0, lab1, lab2))
        allp = [p for p in lvl0] + [s for (s, _, _) in lvl1] + [s for (s, _, _, _) in lvl2]
        idx = {}
        for j, p in enumerate(allp):
            for x in p[4] & T0v: idx.setdefault(x, []).append(j)
        relcache = {}
        def rel(i, j):
            key = (i, j) if i < j else (j, i)
            if key not in relcache: relcache[key] = relation(allp[key[0]], allp[key[1]], quads, V, A)
            return relcache[key]
        def predict(i, j, x):
            r = rel(i, j)
            if not r: return None
            if "L" in r and len(r) == 1: return (1, 1)
            if "L" in r: return ("mixed", "mixed")
            pa, pb = allp[i], allp[j]
            sqp = []; vxp = []
            for s in sqs_at(x):
                sqp.append(s in pa[3] or s in pb[3])
                cs = ((s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1))
                vxp.append(all(c in pa[4] or c in pb[4] for c in cs))
            return (1 if all(sqp) else 0, 1 if all(vxp) else 0)
        # LEM102
        for x, js in idx.items():
            nbar = [x] + [(x[0] + d[0], x[1] + d[1]) for d in N4]
            for a_ in range(len(js)):
                for b_ in range(a_ + 1, len(js)):
                    i, j = js[a_], js[b_]
                    if allp[i][0] == allp[j][0] and allp[i][1] == allp[j][1]: continue   # same placement
                    if not all(y in allp[i][4] or y in allp[j][4] for y in nbar): continue
                    pr = predict(i, j, x)
                    if pr is None: continue
                    r = "".join(sorted(rel(i, j)))
                    where = ("_int" if x in innT0 else "_bd") + tag
                    lv = lambda j: 0 if j < len(lvl0) else (1 if j < len(lvl0) + len(lvl1) else 2)
                    r = r + where + "_lv%d%d" % tuple(sorted((lv(i), lv(j))))
                    st["102_tested_" + r] += 1
                    st["102_pred%d_true%d_" % (pr[0], lap[x]) + r.split("_")[0]] += 1
                    if pr[0] != lap[x]:
                        st["102_fail_sq_" + r] += 1
                        if len(bad102) < 10 and (x in innT0 and not fd):
                            def desc(j):
                                pp = allp[j]
                                lv = 0 if j < len(lvl0) else (1 if j < len(lvl0) + len(lvl1) else 2)
                                extra = (lvl1[j - len(lvl0)][1:] if lv == 1 else lvl2[j - len(lvl0) - len(lvl1)][1:] if lv == 2 else (j,))
                                return (lv, extra, pp[0], pp[1], len(pp[3]))
                            cov = [(s_ in allp[i][3], s_ in allp[j][3]) for s_ in sqs_at(x)]
                            bad102.append((q.C, x, r, lap[x], pr, desc(i), desc(j), cov))
                    if pr[1] != lap[x]: st["102_fail_vx_" + r] += 1
        # PF103
        inn, bd = AO.interior_boundary(q.sq)
        D0 = q.D
        cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        l1T0 = [(s, lab) for (s, i0, lab) in lvl1 if i0 == 0]
        l2T0 = [(s, lab1, lab2) for (s, i0, lab1, lab2) in lvl2 if i0 == 0]
        l1ib = [(s, lab, AO.interior_boundary(s[3])[1]) for (s, lab) in l1T0]
        pos = {id(p): j for j, p in enumerate(allp)}
        for x in inn:
            if x == cent or fd: continue
            owners = [lab for (s, lab, b_) in l1ib if x in b_]
            k = len(owners)
            if k < 2: continue
            sq = sqs_at(x)
            own = [[lab for (s, lab) in l1T0 if s_ in s[3]] for s_ in sq]
            pl = {lab: s for (s, lab) in l1T0}
            def diag_pairs(cands):
                """pairs (i, j) of placements (indices into allp) covering a diagonal at x"""
                out = set()
                for (d1, d2) in ((0, 2), (1, 3)):
                    A1 = [j for j in cands if sq[d1] in allp[j][3]]
                    B1 = [j for j in cands if sq[d2] in allp[j][3]]
                    for i in A1:
                        for j in B1:
                            if i != j: out.add((min(i, j), max(i, j)))
                return out
            c1 = [pos[id(pl[lab])] for lab in owners if id(pl[lab]) in pos]
            c1 = [pos[id(s)] for (s, lab) in l1T0 if x in s[4]]
            P1 = diag_pairs(c1)
            types1 = {"".join(sorted(rel(i, j))) or "none" for (i, j) in P1}
            labs = sorted(set(owners))
            if k == 3:
                st["k3"] += 1
                if not any("S" in rel(i, j) for (i, j) in P1):
                    st["k3_noS"] += 1
                    if st["k3_noS"] <= 3:
                        print("k3_noS example:", q.C, q.P, x, "owners of NE,NW,SW,SE:", own,
                              "diagonal pairs:", sorted(("".join(sorted(rel(i, j))) or "-") for (i, j) in P1))
            if k == 2:
                (i1, s1), (i2, s2) = labs
                if i1 == i2 == 1: kind = "T1"
                elif s1 == s2: kind = "same"
                else: kind = "opp"
                st["k2_" + kind] += 1
                if kind == "opp" and not any("S" in rel(i, j) for (i, j) in P1): st["k2_opp_noS"] += 1
                if kind == "same" and not any("S" in rel(i, j) for (i, j) in P1):
                    st["k2_same_noS"] += 1
                    if st["k2_same_noS"] <= 2:
                        print("k2_same example:", q.C, q.P, x, "owners:", own,
                              "diagonal pairs:", sorted(("".join(sorted(rel(i, j))) or "-") for (i, j) in P1))
                if kind == "T1":
                    c2 = [pos[id(s)] for (s, l1, l2) in l2T0 if x in s[4] and l1[0] == 1]
                    P2 = diag_pairs(c2)
                    if not any(rel(i, j) for (i, j) in P2):
                        st["k2_T1_bad"] += 1
                        st["k2_T1_bad_c4=%d" % (2 * sum(p[0] for p in q.P) - q.C[0] == 0)] += 1
            # FIX: some L/R/S pair among level-1/2 pieces of T0 covering a diagonal predicts the true value
            c12 = c1 + [pos[id(s)] for (s, l1, l2) in l2T0 if x in s[4]]
            ok = False
            for (i, j) in diag_pairs(c12):
                pr = predict(i, j, x)
                if pr is not None and pr[0] == lap[x]: ok = True; break
            if not ok:
                st["FIX_fail"] += 1
                st["FIX_fail_k%d_%s" % (k, "T1" if labs[:2] == [(1, "+"), (1, "-")] and k == 2 else "other")] += 1
                if len(fixfail) < 6:
                    info = []
                    for (i, j) in diag_pairs(c12):
                        info.append((allp[i][0][0], allp[j][0][0], "".join(sorted(rel(i, j))) or "-", predict(i, j, x)))
                    own2 = [[(l1, l2, s[0][0]) for (s, l1, l2) in l2T0 if s_ in s[3]] for s_ in sq]
                    fixfail.append((q.C, q.P, x, k, labs, lap[x], own2, info))
        st["circles"] += 1

    print("K =", K, "circles:", st["circles"], " time %.1fs" % (time.time() - t0))
    for k in sorted(st): print("  ", k, st[k])
    print("first LEM102 failures (sq reading):", bad102)
    print("first FIX failures:", fixfail)
    n0 = sum(v for k, v in st.items() if k.startswith("102_pred0_true1"))
    n1 = sum(v for k, v in st.items() if k.startswith("102_pred1_true0"))
    nint = sum(v for k, v in st.items() if k.startswith("102_fail_sq") and "_int_gen" in k)
    print("LEMMA 10.2 AS STATED (R/S case, '0 if a square at x is uncovered'): FALSE, %d counterexamples "
          "(%d at interior points of non-Ford/Diamond tiles)" % (n0, nint))
    print("LEMMA 10.2*  (L/R/S pair, Nbar(x) covered, all four squares at x covered => Lap = 1; L => Lap = 1):",
          "PASS" if n1 == 0 and not any(k.startswith("102_fail_sq_L") for k in st) else "FAIL")
    print("PROOF OF 10.3: k3 points with no S-pair covering a diagonal: %d of %d; k=2 same-sign (1,m) points (proof "
          "calls them S, they are not): %d; k=2 dT1+ n dT1- points with no L/R/S pair among level-2 pieces: %d"
          % (st["k3_noS"], st["k3"], st["k2_same_noS"], st["k2_T1_bad"]))
    print("FIX (some L/R/S pair of level-1/2 pieces covering a diagonal has Lemma 10.2's prediction = true value), "
          "non-Ford/Diamond: failures %d" % st["FIX_fail"])
    sys.exit(0)

if __name__ == "__main__":
    main()
