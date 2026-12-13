"""L23 M7: the instances of Lemma 8.1 / 9.7 on real circles. For each C0 (1 < c0 <= K) and parent C_i with c_i > 1,
work in the C_i tiling (lattice Lambda_{C_i}, neighbour vectors w1 = v(P1,C_i), w2 = v(P2,C_i), w3 = -(w1 + w2),
coordinates (a, b) w.r.t. (w1, w2), swapped if det(w1, w2) < 0 so orientation is preserved). Check:
  INST  T_i^- lies on the (unique simple) string from R_i^- to R_i^+, and the string equals the concatenation of the
        strings R_i^- -> T_i^- and T_i^- -> R_i^+ (the claim of Lemma 8.1 for this instance).
  CROSS the invariant: an edge from T_i^- to a C_i-neighbour strictly right crosses the open segment R_i^- R_i^+.
Lattice: Lambda_{C_i}. Usage: python3 annals_s81_inst.py K"""
import sys
from collections import Counter
import annals_odo as AO
import s81_check as S
from annals_odo import ga, gs, gi, gk

def cr(u, v): return u[0] * v[1] - u[1] * v[0]
def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); st = Counter(); bad = []
    for q in quads.values():
        v21, v32, v13 = q.v; vs, _ = AO.vi0(q)
        off = {0: v32, 1: v13, 2: v21}                  # T_{i+1} offsets (Def. 7.1)
        for i, P in enumerate(q.P):
            if P[0] <= 1: continue
            w = AO.vi0(quads[P])[0]
            w1, w2 = w[0], w[1]
            D = cr(w1, w2)
            vi0 = vs[i]; v0i = gi(vi0)
            Rm2 = gs(vi0, v0i); Rp2 = ga(vi0, v0i)        # doubled offsets from cent(T0)
            Tm2 = gk(-1, gs(off[i], gi(off[i])))
            def coords(d2):
                d = (d2[0] // 2, d2[1] // 2); assert d2[0] % 2 == 0 and d2[1] % 2 == 0
                a = cr(d, w2); b = cr(w1, d)
                assert a % D == 0 and b % D == 0
                a //= D; b //= D
                return (a, b) if D > 0 else (b, a)
            B = coords(gs(Rp2, Rm2)); M = coords(gs(Tm2, Rm2)); A = (0, 0)
            sab = S.strings(A, B)
            if len(sab) != 1: bad.append(("nonunique", q.C, P)); continue
            s1 = S.strings(A, M); s2 = S.strings(M, B)
            okM = M in sab[0]; okc = len(s1) == 1 and len(s2) == 1 and s1[0] + s2[0][1:] == sab[0]
            st["instances"] += 1; st["T_i^- on string"] += okM; st["concatenation holds"] += okc
            st["string length %d" % len(sab[0])] += 1
            # the invariant: some edge (T_i^-, N), N a C_i-neighbour strictly right of the ray, crosses the open segment
            def crs(P, Q, R, T_):
                d1 = cr((Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])); d2 = cr((Q[0] - P[0], Q[1] - P[1]), (T_[0] - P[0], T_[1] - P[1]))
                e1 = cr((T_[0] - R[0], T_[1] - R[1]), (P[0] - R[0], P[1] - R[1])); e2 = cr((T_[0] - R[0], T_[1] - R[1]), (Q[0] - R[0], Q[1] - R[1]))
                return d1 * d2 < 0 and e1 * e2 < 0
            # WEDGE (equivalent to CROSS by Pick): edge directions strictly inside the angle A M B, by rank of C_i
            EDG = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
            a_ = (A[0] - M[0], A[1] - M[1]); b_ = (B[0] - M[0], B[1] - M[1]); sg_ = cr(a_, b_)
            inside = [e for e in EDG if cr(a_, e) * sg_ > 0 and cr(e, b_) * sg_ > 0]
            rk = sorted([pp[0] for pp in q.P], reverse=True).index(P[0]) + 1
            st["WEDGE rank %d: |det|=%d, A-M edge %s, B-M edge %s, edge dirs inside %d" % (rk, abs(sg_), a_ in EDG, b_ in EDG, len(inside))] += 1
            st["edge from T_i^- crosses the open segment"] += any(cr(B, (M[0] + e[0], M[1] + e[1])) < 0 and crs(A, B, M, (M[0] + e[0], M[1] + e[1])) for e in S.E)
            if not (okM and okc): bad.append((q.C, P, A, M, B))
    for k in sorted(st): print("  ", k, st[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
if __name__ == "__main__":
    main()
