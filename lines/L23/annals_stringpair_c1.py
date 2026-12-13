r"""L23 M12: the l.stringpair step of Lemma 9.8 (otile) for parents of curvature c_i = 1, with G1 strings
NOTE (M60, R17 referee_18 sec. 5): the diagonal below is keyed on the parity of Im z. That rule agrees with the
invariant delta = +-v(U, C_i) (REPORT 10.15(2)) only in the z = 0 class enumerated here (enumerate_quads' period), so
the logs are valid; the code is not the invariant statement. R17 checked the invariant rule in classes -1, 0, 1, 2.
(REPORT 10.8/10.15: G1 = Z^2 with edges +-1, +-i, +-unit_diag(C_i); unit_diag = 1+i for (1,1), 1-i for (1,1+2i)), checked on the statement itself.
For every proper quadruple q = (C0; P1,P2,P3), c0 <= K, and slot i with c_i = 1, build T0 (Def. 9.3 tiles, via
annals_odo.build) and put T0^i = T0 + v_i0. R^-+ are the unit squares with cent = cent(T0) + (v_i0 -+ v_0i)/2.
  RS   R = G1-string from R^- to R^+ and S = G1-string from R^+ to R^- exist and are unique; S is the central
       reflection of R (the reflection that swaps R^- and R^+).
  IN   (Lemma 9.7 as used in 9.8) every interior tile of R is a square of T0, every interior tile of S a square of
       T0^i.
  SP   (the step) foot(T0) ∩ foot(T0^i) = int(R) ∩ int(S), where int = union of the footprints (4 vertices) of the
       interior tiles. Also: this set is a simple 4-path in Z^2 (Lemma 7.3: T0, T0^i touch).
  ENDP verts(R^-) ∩ P and verts(R^+) ∩ P are single points, the two endpoints of the path P = foot(T0) ∩ foot(T0^i).
  SUB  R^- and R^+ are squares of C0-tiles T0 + lam with lam in Lambda_{C0} \ {0, v_i0} (so the endpoint is a triple
       point of the C0 tiling).
  NB   every touching pair (U in R, U' in S), with U, U' sharing an edge, differs by +-e_k (a G1 edge), as the slope
       computation of 9.8 needs; recorded.
Usage: python3 annals_stringpair_c1.py K"""
import sys
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
import annals_s81_c1 as S1
def unit_diag(C):
    # M24 (correction, from L27): each unit circle uses its OWN diagonal: (1, 1 + 2z) with Im z even -> 1+i, odd -> 1-i
    return (1, 1) if (C[1][1] // 2) % 2 == 0 else (1, -1)
def G1of(C): d = unit_diag(C); return S1.N4 + [d, (-d[0], -d[1])]
def is_simple_path(V):
    V = set(V); deg = {p: sum((p[0] + e[0], p[1] + e[1]) in V for e in S1.N4) for p in V}
    if len(V) < 2 or any(d > 2 for d in deg.values()) or sum(d == 1 for d in deg.values()) != 2: return False
    seen = set(); st = [next(iter(V))]
    while st:
        p = st.pop()
        if p in seen: continue
        seen.add(p); st += [(p[0] + e[0], p[1] + e[1]) for e in S1.N4 if (p[0] + e[0], p[1] + e[1]) in V]
    return seen == V
def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    st = Counter(); bad = []; stats = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, stats)
        if not any(P[0] == 1 for P in q.P): continue
        vs, _ = AO.vi0(q); D0 = q.D
        V0 = verts_of(q.sq)
        for i, P in enumerate(q.P):
            if P[0] != 1: continue
            vi0 = vs[i]; T0i = {(x + vi0[0], y + vi0[1]) for (x, y) in q.sq}; Vi = verts_of(T0i)
            def sq_at(D2):   # doubled centroid -> lower-left corner of the unit square
                return ((D2[0] - 1) // 2, (D2[1] - 1) // 2)
            Rm = sq_at(ga(D0, gs(vi0, gi(vi0)))); Rp = sq_at(ga(D0, ga(vi0, gi(vi0))))
            G1 = G1of(P); R = S1.strings(Rm, Rp, G1); Sx = S1.strings(Rp, Rm, G1)
            ok_rs = len(R) == 1 and len(Sx) == 1
            if ok_rs:
                R, Sx = R[0], Sx[0]
                c = ga(Rm, Rp)
                ok_rs = [gs(c, x) for x in R] == Sx
            st["RS"] += ok_rs
            if not ok_rs: bad.append(("RS", q.C, P)); continue
            ok_in = all(x in q.sq for x in R[1:-1]) and all(x in T0i for x in Sx[1:-1])
            st["IN"] += ok_in
            iR = verts_of(set(R[1:-1])); iS = verts_of(set(Sx[1:-1]))
            I0 = V0 & Vi
            ok_sp = I0 == (iR & iS) and is_simple_path(I0)
            st["SP"] += ok_sp
            ends = [p for p in I0 if sum((p[0] + e[0], p[1] + e[1]) in I0 for e in S1.N4) == 1]
            a_ = verts_of({Rm}) & I0; b_ = verts_of({Rp}) & I0
            ok_end = len(a_) == 1 and len(b_) == 1 and sorted(a_ | b_) == sorted(ends)
            st["ENDP"] += ok_end
            lams = [ga(gk(m1, vs[0]), gk(m2, vs[1])) for m1 in range(-3, 4) for m2 in range(-3, 4)]
            def owner(X): return [l for l in lams if (X[0] - l[0], X[1] - l[1]) in q.sq]
            oa, ob = owner(Rm), owner(Rp)
            ok_sub = len(oa) == 1 and len(ob) == 1 and oa[0] not in ((0, 0), vi0) and ob[0] not in ((0, 0), vi0)
            st["SUB"] += ok_sub
            if not (ok_end and ok_sub): bad.append(("ENDP/SUB", q.C, P, ok_end, ok_sub))
            for U in R:
                for U2 in Sx:
                    d = gs(U2, U)
                    if d in S1.N4: st["NB touching pairs"] += 1; st["NB in G1"] += d in G1
            st["instances"] += 1
            st["len(R) %s" % (len(R) if len(R) <= 6 else ">6")] += 1
            if not (ok_in and ok_sp): bad.append(("IN/SP", q.C, P, ok_in, ok_sp))
    for k in sorted(st): print("  ", k, st[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
