"""L23 M11: Lemma 8.1 (l.boundarystring) for parents C_i of curvature c_i = 1 (hypothesis c_i > 0 admits them).
NOTE (M60, R17 referee_18 sec. 5): the diagonal below is keyed on the parity of Im z. That rule agrees with the
invariant delta = +-v(U, C_i) (REPORT 10.15(2)) only in the z = 0 class enumerated here (enumerate_quads' period), so
the logs are valid; the code is not the invariant statement. R17 checked the invariant rule in classes -1, 0, 1, 2.
For c_i = 1 the tile is a single square s_x, Lambda_{C_i} = Z^2, and two tiles touch iff they share an edge
(touch = boundary intersection a simple path with >= 2 vertices), so the touching graph G is the 4-neighbour grid
(Annals' proof of l.stringpair: "G is ... triangular ... unless c_0 = 1").
For every proper quadruple (C0; P1,P2,P3) with c0 <= K and a parent C_i with c_i = 1, put A = cent R_i^-, M = cent
T_i^-, B = cent R_i^+ (Def. 7.1 / sec. 8 offsets; A = 0, coordinates in Z^2) and enumerate ALL sequences satisfying
the string definition (i)-(iii) (simple paths; (ii),(iii) force interior points into a bounded band, searched
exhaustively inside the box spanned by A, B plus margin 2). Report: number of strings A->B, A->M, M->B, and whether
the concatenation holds, for
  4-grid  the paper's touching graph (the literal statement),
  king    8-neighbour graph (comparison),
  G1      triangular graph: 4-grid plus diagonals +-(1,1) = +-v(P, C) for the base quadruple's parent vectors
          e = vi0(base) = (-1-i, 1, i) (the proposed fix),
  G1'     4-grid plus diagonals +-(1,-1) (comparison).
UNI(unit_diag): alpha = A - M and -beta = M - B lie in one closed sector of consecutive G1 directions (the mediant invariant of
REPORT 10.7; its base cases for c_i = 1 are the base quadruple: C_i = (1,1) is the centre (BASE applies), and for
C_i = (1,1+2i) (slot 0 of the base) (a, b) = (-1, i), consecutive in G1).
Usage: python3 annals_s81_c1.py K"""
import sys
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk
def cr(u, v): return u[0] * v[1] - u[1] * v[0]
N4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
N8 = N4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]
def strings(A, B, NB):
    d = (B[0] - A[0], B[1] - A[1])
    h = lambda P: cr(d, (P[0] - A[0], P[1] - A[1]))
    lo0, hi0 = min(A[0], B[0]) - 2, max(A[0], B[0]) + 2; lo1, hi1 = min(A[1], B[1]) - 2, max(A[1], B[1]) + 2
    def ok(P):
        return h(P) >= 0 and any(h((P[0] + e[0], P[1] + e[1])) < 0 for e in NB)
    band = {(x, y) for x in range(lo0, hi0 + 1) for y in range(lo1, hi1 + 1) if ok((x, y))} - {A, B}
    out = []
    def dfs(path, seen):
        if len(out) > 3: return
        P = path[-1]
        for e in NB:
            Q = (P[0] + e[0], P[1] + e[1])
            if Q == B: out.append(path + [B]); continue
            if Q in band and Q not in seen:
                seen.add(Q); dfs(path + [Q], seen); seen.discard(Q)
    dfs([A], {A})
    return out
def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); st = Counter(); ex = {}; bad = []
    for q in quads.values():
        v21, v32, v13 = q.v; vs, _ = AO.vi0(q); off = {0: v32, 1: v13, 2: v21}
        for i, P in enumerate(q.P):
            if P[0] != 1: continue
            vi0 = vs[i]; Rm2 = gs(vi0, gi(vi0)); Rp2 = ga(vi0, gi(vi0)); Tm2 = gk(-1, gs(off[i], gi(off[i])))
            B = gs(Rp2, Rm2); M = gs(Tm2, Rm2); B = (B[0] // 2, B[1] // 2); M = (M[0] // 2, M[1] // 2); A = (0, 0)
            rk = sorted([p[0] for p in q.P], reverse=True).index(1) + 1
            al = (A[0] - M[0], A[1] - M[1]); b = (M[0] - B[0], M[1] - B[1])
            dg = (1, 1) if (P[1][1] // 2) % 2 == 0 else (1, -1)     # unit_diag(C_i) (M24)
            D6 = sorted([(1, 0), (0, 1), (-1, 0), (0, -1), dg, (-dg[0], -dg[1])], key=lambda e: __import__('math').atan2(e[1], e[0]))
            def insec(x, p, r): return cr(x, r) * cr(p, r) >= 0 and cr(p, x) * cr(p, r) >= 0
            uni = any(insec(al, D6[k], D6[(k + 1) % 6]) and insec(b, D6[k], D6[(k + 1) % 6]) for k in range(6))
            st["UNI(unit_diag) rank %d: %s" % (rk, uni)] += 1; ex.setdefault("UNI(unit_diag) rank %d: %s" % (rk, uni), (q.C, P, M, B))
            if not uni: bad.append((q.C, P))
            for name, NB in (("4-grid", N4), ("king", N8), ("G1", N4 + [(1, 1), (-1, -1)]), ("G1'", N4 + [(1, -1), (-1, 1)]), ("unit_diag", N4 + [dg, (-dg[0], -dg[1])])):
                sab = strings(A, B, NB); sam = strings(A, M, NB); smb = strings(M, B, NB)
                conc = len(sab) == 1 and len(sam) == 1 and len(smb) == 1 and sam[0] + smb[0][1:] == sab[0]
                key = "%s rank %d: #str(A,B)=%d #str(A,M)=%d #str(M,B)=%d concat=%s" % (name, rk, min(len(sab), 2), min(len(sam), 2), min(len(smb), 2), conc)
                st[key] += 1; ex.setdefault(key, (q.C, P, M, B))
                if name == "unit_diag" and not conc: bad.append((q.C, P, name))
                if name == "4-grid" and len(sab) > 0: bad.append((q.C, P, "4-grid string exists"))
    for k in sorted(st): print("  ", k, st[k], " e.g. C0, C_i, M, B =", ex[k])
    print("claims: (1) no 4-grid string A->B in any instance; (2) G1 concatenation and UNI(G1) in every instance")
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
