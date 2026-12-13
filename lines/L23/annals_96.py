"""L23: the adjacency claims in the proof of Annals Lemma 9.10 (l.hasodom), on real tiles.

Claims (Annals, with c1 >= c2 > 1): (a) subodometers h_i^+-, h_j^-+ (i != j) are subtile-lattice adjacent;
(b) compatibility of (T_1^s, T_2^s) and (T_1^+, T_1^-) reduces, via the double decomposition, to the pairs
(S_2^-, T_2^-), (Q_2^+, T_2^+) [right-lattice] and (Q_2^+, S_3^-), (Q_3^+, S_2^-) [subtile-lattice].
Label-free form checked here (our labels need not match the paper's normalisation):
  A96  every intersecting pair (T_i^s, T_j^-s), i != j, both non-degenerate, is S-related (either direction);
  B96  for every intersecting same-sign pair (T_1^s, T_m^s): the piece X of T_1^s of circle C_m is R-related to
       T_m^s and foot(T_1^s) n foot(T_m^s) is inside foot(X);
  C96  for the seam T_1^+ n T_1^-: every pair (X piece of T_1^+, Y piece of T_1^-) of DIFFERENT circles in {C_2, C_3}
       whose footprints meet in >= 2 vertices is S-related; pairs of the SAME circle meeting in >= 2 vertices are
       counted (the paper says such pairs, its {Q2+,S2-} and {Q3+,S3-}, occur only if c_i = 0 for i in {3,4}).
Usage: python3 annals_96.py K
"""
import sys, time
from collections import Counter
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, verts_of

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads = AO.enumerate_quads(K)
    V, _ = AW.collect_vectors(quads)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    def rec(P, t, al):
        return (P.C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]), (P.S[0] + al[0], P.S[1] + al[1]))
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        if any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2: continue
        if sorted(p[0] for p in q.P)[1] <= 1: continue
        st["circles"] += 1
        nd = {u["lab"]: u for u in q.subs if not u["deg"]}
        Vt = {lab: verts_of(u["sq"]) for lab, u in nd.items()}
        R = {lab: rec(u["P"], u["t"], u["al"]) for lab, u in nd.items()}
        for a in nd:
            for b in nd:
                if a >= b or len(Vt[a] & Vt[b]) < 1: continue
                (i, s), (j, t) = a, b
                r = AW.relation(R[a], R[b], quads, V)
                if i != j and s != t:
                    st["A96_pairs"] += 1
                    if "S" not in r:
                        st["A96_fail"] += 1
                        if len(ex) < 5: ex.append(("A96", q.C, a, b, r))
        def pieces(lab):
            u = nd[lab]; out = []
            for w in u["P"].subs:
                if w["deg"]: continue
                t = ga(u["t"], w["t"]); al = ga(u["al"], w["al"])
                out.append((w["C"], verts_of({(x + u["t"][0], y + u["t"][1]) for (x, y) in w["sq"]}), rec(w["P"], t, al)))
            return out
        P1, P2, P3 = q.P
        for m in (2, 3):
            for s in ("+", "-"):
                I = Vt[(1, s)] & Vt[(m, s)]
                if not I: continue
                st["B96_pairs"] += 1
                Xs = [(C, Vx, rx) for (C, Vx, rx) in pieces((1, s)) if C == q.P[m - 1]]
                ok = any(I <= Vx and "R" in AW.relation(rx, R[(m, s)], quads, V) for (C, Vx, rx) in Xs)
                if not ok:
                    st["B96_fail"] += 1
                    if len(ex) < 8: ex.append(("B96", q.C, (1, s), (m, s)))
        Pp, Pm = pieces((1, "+")), pieces((1, "-"))
        for (Cx, Vx, rx) in Pp:
            for (Cy, Vy, ry) in Pm:
                if Cx not in (P2, P3) or Cy not in (P2, P3) or len(Vx & Vy) < 2: continue
                if Cx != Cy:
                    st["C96_pairs"] += 1
                    if "S" not in AW.relation(rx, ry, quads, V):
                        st["C96_fail"] += 1
                        if len(ex) < 10: ex.append(("C96", q.C, Cx, Cy))
                else:
                    st["C96_same_circle_pairs_meeting"] += 1
                    if len(ex) < 12: ex.append(("C96 same-circle pair meets", q.C, q.P, Cx))
    print("K =", K, " time %.1fs" % (time.time() - t0))
    for k in sorted(st): print("  ", k, st[k])
    print("examples:", ex)
    ok = not st["A96_fail"] and not st["B96_fail"] and not st["C96_fail"]
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
