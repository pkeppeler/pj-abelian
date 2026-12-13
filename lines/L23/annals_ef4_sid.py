"""L23 M62: (S-id), the (EF-4) lattice and slope clauses from the tile tables (REPORT 11.24).

The argument (11.24):
  TWIN  every slope offset used is the coefficient-conjugate ("twin") of the corresponding centroid offset, written as a
        Z[i]-combination of the quadruple's pair vectors: Lemma 5.1 (b) v10 = v13 - i v21 / a10 = a13 + i a21, (c)
        v_0i = i v_i0 / a_0i = -i a_i0, the successor rule nv = (b21 - i b32, ..) / na = (c21 + i c32, ..), Def. 9.3
        +-(v - i v)/2 / +-(a + i a)/2, and (S-inst)'s instance offsets (11.23). [Annals definitions; annals_odo code.]
  LINE  for every Ford circle C on line L, v_{L0}(C) = q_C u_L with u_L = 1 (L = (1,0)) or i (L = (-1,0)).
        c > 4: FE (11.16) gives v30 = g_C(-q i); checked here symbolically for the 4 classes. c <= 4: checked on the
        base circles. [cert] all Ford C <= K.
  PAIR  v_{L0}(C) is the pair vector v(L, C) of any quadruple containing L and C as parents (Annals' definition
        v_i0 = v(C_i, C_0)), read in the quadruple's stored vectors as v_LC if (L, C) is cyclic-consecutive, else
        -i v_CL (Lemma 5.1(c)). [cert] at every Ford Q <= K with a non-unit parent.
  EDIR  in the tile tables (annals_ef4_sym, annals_ef4_c4z), every partner direction e is parallel to the line axis,
        and r = q_C; so Delta cent = r e = +-q_C u_L = +-v(L, C) (after the frame map). [the tables, M62 check]
  INDEP the stored pair vectors v21, v32 of Q (resp. of X at the c4 = 0 centre) are C-linearly independent as
        functions of (q1, q2), in each of the 12 (FE class, placement) cases. Hence an identity
        c1 v21 + c2 v32 = d1 v21 + d2 v32 valid on the cone q1 > q2 > 0 holds coefficientwise. [proved, sympy]
  =>    Delta cent and +-v(L, C) are the same Z[i]-combination of Q's (X's) basis, so their twins agree:
        Delta slope = +-a(L, C) = +-a_{L0}(C) = A_C (+-v_{L0}(C)) = A_C Delta cent  (Lemma 5.2, [cited]; [cert] L101
        to 1500; units: BASEA, REPORT 10.11), and Delta cent = +-v_{L0}(C) is in Lambda_C (LAT).
Usage: python3 annals_ef4_sid.py K"""
import sys, itertools
from collections import Counter
import sympy as sp
from annals_fordframe import q1, q2, I, p54, CLASSES, ROTS, expand, eq, stored_from_vi0, class_of

def LINE_sym():
    ok = True
    for (line, orient), g in CLASSES.items():
        Q = q1 + q2
        u = 1 if line == "(1,0)" else I
        good = eq(g(p54(q1, q2)[3]), Q * u)
        print("LINE class (%s,%s): v30 = g(-q i) = q * %s: %s" % (line, orient, u, "PASS" if good else "FAIL"))
        ok &= good
    return ok

def INDEP():
    ok = True; n = 0
    for key, g in CLASSES.items():
        line, orient = key
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}
            if class_of(roles) != orient: continue
            P = p54(q1, q2); vs = [expand(g(P[roles[m]])) for m in range(3)]
            v21, v32, v13 = stored_from_vi0(vs)
            M = sp.Matrix([[sp.diff(v21, q1), sp.diff(v21, q2)], [sp.diff(v32, q1), sp.diff(v32, q2)]])
            dQ = sp.simplify(M.det())
            # c4 = 0 centre: X = child replacing the line (as annals_ef4_c4z.derive)
            lm = [m for m in range(3) if roles[m] == 3][0]; r = lm; v = (v21, v32, v13)
            b21, b32, b13 = (v[r], v[(r + 1) % 3], v[(r + 2) % 3])
            nv = (expand(b21 - I * b32), expand(b32), expand(b13 + I * b32))
            MX = sp.Matrix([[sp.diff(nv[0], q1), sp.diff(nv[0], q2)], [sp.diff(nv[1], q1), sp.diff(nv[1], q2)]])
            dX = sp.simplify(MX.det())
            good = dQ != 0 and dX != 0
            n += 1; ok &= good
            print("INDEP class (%s,%s) placement %s: det(Q basis) = %s, det(X basis) = %s: %s" % (line, orient, perm, dQ, dX, "PASS" if good else "FAIL"))
    print("INDEP: %d cases" % n)
    return ok

def DATA(K):
    import annals_odo as AO
    from annals_odo import gi, gk
    quads = AO.enumerate_quads(K); st = Counter()
    for C, q in quads.items():
        ls = [m for m, p in enumerate(q.P) if p[0] == 0]
        if not ls: continue
        vs, _ = AO.vi0(q); Q = int(round(C[0] ** 0.5)); L = q.P[ls[0]]
        u = (1, 0) if L[1] == (1, 0) else (0, 1)
        st["LINE cert: Ford C (c %s 4): v_L0 = q u_L %s" % ("<=" if C[0] <= 4 else ">", vs[ls[0]] == (Q * u[0], Q * u[1]))] += 1
    for Q in quads.values():
        if not any(p[0] == 0 for p in Q.P) or Q.C[0] <= 4: continue
        v21, v32, v13 = Q.v; a21, a32, a13 = Q.a
        pv = {(2, 1): v21, (3, 2): v32, (1, 3): v13}; pa = {(2, 1): a21, (3, 2): a32, (1, 3): a13}
        lm = [m for m in range(3) if Q.P[m][0] == 0][0] + 1
        for m, P in enumerate(Q.P):
            if P[0] <= 1: continue
            c = m + 1; vC, aC = AO.vi0(quads[P]); lC = [t for t, Pp in enumerate(quads[P].P) if Pp[0] == 0][0]
            wa = pa[(lm, c)] if (lm, c) in pa else gi(pa[(c, lm)])                              # twin: +i a_CL
            st["PAIR cert (twin): a_L0(C) = a(L, C) read as a_LC or +i a_CL: %s" % (aC[lC] == wa)] += 1
            want = pv[(lm, c)] if (lm, c) in pv else gi(gi(gi(pv[(c, lm)])))  # -i v_CL
            st["PAIR cert: v_L0(C) = v(L, C) read as v_LC or -i v_CL: %s" % (vC[lC] == want)] += 1
    for k, v in sorted(st.items()): print("#", k, v)
    return not any(k.endswith("False") for k in st)

if __name__ == "__main__":
    K = int(sys.argv[1])
    a = LINE_sym(); b = INDEP(); c = DATA(K)
    ok = a and b and c
    print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
