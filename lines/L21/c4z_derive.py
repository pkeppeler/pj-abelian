"""L21 c4z_derive.py (JC.md sec. 2.42): derive c4z3.py's layout inputs L1-L3 symbolically from L23's Ford frame
equivariance (REPORT 11.16, FE = CL + EQ, annals_fordframe.py at 93a6d88; the helpers below are copied from it, not
imported, and marked), instead of certifying them on data.

Setting. X generic with c4(X) = 0: X is the child of a Ford circle C (size n = q1 + q2, q1 > q2 >= 1, line L) that
REPLACES C's LINE slot (enumerate_quads: child of rotation r has stored parents (C, A[1], A[2]) with A = rot r, and
vectors nv = (b21 - i b32, b32, b13 + i b32); this is annals_odo's code, which L24/L27's build_all calls, so my
"slots" are these stored slots by construction).
STORED [proved by construction, every q >= 3]: enumerate_quads gives every child stored parents (C0, A[1], A[2]) with
C0 the parent node's own circle, and a proper quadruple has c0 > its parents (Annals l.840), so stored slot 1 is the
child's largest parent; for a Ford circle that is its larger Ford parent (R16, referee_17 sec. 14). So of the 6 role
placements only the 2 with Annals label 1 in slot 1 occur (line in slot 2 or 3). Data corroboration: 568/568.
For each L in {(1,0), (-1,0)} and each of those 2 placements of C's Annals roles in its stored slots (FE: C's stored
vi0 = g_C(p54(q1, q2)) in those roles):
 (L1) X's six level-1 pieces at Def. 7.1 offsets s (v_kj - i v_kj)/2 (sizes n, and C's other two parents) equal, after
      ONE D4 map g_X, the canonical boxes of c4z3.py (a = X slot-2 size, b = slot-3 size).  [sympy identities]
 (L2) every Ford block B of X (C itself; or a Ford parent of C in either of the two STORED placements (line in slot 2 or 3), own sizes r1 > r2, same
      L): g_X applied to B's own Def. 7.1 level-2 pieces (signed) is fcz3's layout mapped by the transpose if B's line
      is in B's stored slot 2, by the quarter turn z -> i z if in slot 3, with {E1, E3} one sign.  [sympy identities]
 (L3) T1: C's line is in slot 3 iff a > b. T2/T3 with m > o: B (the q1-circle of C) is the parent of C's quadruple, C
      replaced B's (m - o)-parent; B's line is in slot 3 iff o < m - o (B in X's slot 2) or o > m - o (B in slot 3).
      [combinatorial: both STORED placements of B, both orders of o, m - o]
Usage: python3 c4z_derive.py"""
import itertools, sympy as sp

q2, t, r2, u = sp.symbols('q2 t r2 u', positive=True); q1 = q2 + t; r1 = r2 + u; I = sp.I   # q1 > q2, r1 > r2
# ---- copied from L23 annals_fordframe.py (93a6d88), unchanged in substance
def p54(a, b):
    Q = a + b
    return {1: Q + a * I, 2: -Q + b * I, 3: -Q * I}
CLASSES = {("(1,0)", "cw"): lambda z: I * z, ("(-1,0)", "cw"): lambda z: -z,
           ("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: sp.conjugate(z)}
ROTS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
def eq(a, b): return sp.simplify(sp.expand(a - b)) == 0
def stored_from_vi0(vs):
    x, y = sp.symbols('x y')
    sol = sp.solve([sp.Eq(vs[0], (-x - y) - I * x), sp.Eq(vs[1], x - I * y)], [x, y], dict=True)[0]
    v21, v32 = sol[x], sol[y]; v13 = -v21 - v32
    assert eq(vs[2], v32 - I * v13)
    return (v21, v32, v13)
def class_of(roles):
    inv = {lab: m for m, lab in roles.items()}
    return "cw" if (inv[1], inv[2], inv[3]) in ROTS else "mirror"
# ---- end of copy
def stored_vectors(line, roles, a, b):
    g = CLASSES[(line, class_of(roles))]; P = p54(a, b)
    return stored_from_vi0([sp.expand(g(P[roles[m]])) for m in range(3)])
def child(v, r):
    b21, b32, b13 = v[r], v[(r + 1) % 3], v[(r + 2) % 3]
    return (sp.expand(b21 - I * b32), b32, sp.expand(b13 + I * b32))
def pieces(v, sizes):
    """Def. 7.1 signed level-1 pieces: (slot, sign, centre offset, size)"""
    v21, v32, v13 = v; vkj = {0: v32, 1: v13, 2: v21}; out = []
    for m in range(3):
        w = sp.expand((vkj[m] - I * vkj[m]) / 2)
        out += [(m, +1, w, sizes[m]), (m, -1, sp.expand(-w), sizes[m])]
    return out
D4 = [lambda z: z, lambda z: I * z, lambda z: -z, lambda z: -I * z,
      lambda z: sp.conjugate(z), lambda z: I * sp.conjugate(z), lambda z: -sp.conjugate(z), lambda z: -I * sp.conjugate(z)]
D4N = ["z", "iz", "-z", "-iz", "conj", "i conj (transpose)", "-conj", "-i conj"]
def canon_centres(n, a, b):
    bx = {(0, +1): ((-n, 0), (-a, n - a)), (0, -1): ((0, n), (-b, n - b)), (1, +1): ((0, a), (-n, a - n)),
          (1, -1): ((-a, 0), (b, n)), (2, +1): ((0, b), (a, n)), (2, -1): ((-b, 0), (-n, b - n))}
    return {k: (sp.Rational(1, 2) * (x0 + x1) + I * sp.Rational(1, 2) * (y0 + y1)) for k, ((x0, x1), (y0, y1)) in bx.items()}
def fcz_rel(Q1, Q2):
    """fcz3 / 9.6 E-block centres relative to the block centre, with sizes"""
    Q = Q1 + Q2; c0 = Q / 2 * (1 + I)
    E = {"E1": (Q1 / 2 * (1 + I), Q1), "E2": (Q2 * (1 + I) + Q1 / 2 * (1 + I), Q1),
         "E3": (Q1 + Q2 / 2 + Q2 / 2 * I, Q2), "E4": (Q2 / 2 + (Q1 + Q2 / 2) * I, Q2)}
    return {k: (sp.expand(c - c0), s) for k, (c, s) in E.items()}
H = {1: lambda z: I * sp.conjugate(z), 2: lambda z: I * z}     # line in stored slot index 1 -> transpose; 2 -> quarter turn

def L2_block(gX, v, sizes, lineslot, R1, R2):
    """B's signed level-2 pieces mapped by gX equal fcz3 under H[lineslot], {E1,E3} one sign?"""
    E = fcz_rel(R1, R2); h = H[lineslot]
    tgt = {k: sp.expand(h(c)) for k, (c, s) in E.items()}
    pcs = [(sg, sp.expand(gX(w)), s) for (m, sg, w, s) in pieces(v, sizes) if s != 0]
    plus = set()
    for sg, w, s in pcs:
        hit = [k for k in tgt if eq(w, tgt[k]) and eq(s, E[k][1])]
        if len(hit) != 1: return False
        if sg > 0: plus.add(hit[0])
    return plus in ({"E1", "E3"}, {"E2", "E4"})

ok = True; nL1 = nL2 = nL3 = 0; gx_used = {}
for line in ("(1,0)", "(-1,0)"):
    for perm in itertools.permutations((1, 2, 3)):
        if perm[0] != 1: continue                                     # STORED: slot 1 holds the q1-parent (see header)
        rolesC = {m: perm[m] for m in range(3)}
        vC = stored_vectors(line, rolesC, q1, q2)
        szC = {m: {1: q1, 2: q2, 3: 0}[rolesC[m]] for m in range(3)}
        r = [m for m in range(3) if rolesC[m] == 3][0]                 # X replaces C's line slot
        vX = child(vC, r); A = ROTS[r]
        szX = {0: q1 + q2, 1: szC[A[1]], 2: szC[A[2]]}
        n, a, b = szX[0], szX[1], szX[2]
        # (L1)
        can = canon_centres(n, a, b)
        px = pieces(vX, szX)
        gs_ = [k for k, g in enumerate(D4) if all(eq(g(w), can[(m, sg)]) for (m, sg, w, s) in px)]
        good1 = len(gs_) >= 1; nL1 += 1; ok &= good1
        gX = D4[gs_[0]] if gs_ else None
        print("L1  L=%s C roles %s (%s): X slots (n, %s, %s): D4 maps onto canonical: %s %s" % (
            line, perm, class_of(rolesC), a, b, [D4N[k] for k in gs_], "PASS" if good1 else "FAIL"))
        gx_used[(line, perm)] = gs_
        if not gX: continue
        # (L2) for C itself (T1 block)
        good2 = L2_block(gX, vC, szC, r, q1, q2)
        nL2 += 1; ok &= good2
        print("L2  T1 (C, line in stored slot %d): %s" % (r + 1, "PASS" if good2 else "FAIL"))
        # (L2) for any Ford block B with the same line, any role placement, own sizes r1 > r2
        for permB in itertools.permutations((1, 2, 3)):
            if permB[0] != 1: continue
            rolesB = {m: permB[m] for m in range(3)}
            vB = stored_vectors(line, rolesB, r1, r2)
            szB = {m: {1: r1, 2: r2, 3: 0}[rolesB[m]] for m in range(3)}
            rb = [m for m in range(3) if rolesB[m] == 3][0]
            good = L2_block(gX, vB, szB, rb, r1, r2)
            nL2 += 1; ok &= good
            print("L2  B (any Ford block, same L) roles %s, line in stored slot %d: %s" % (permB, rb + 1, "PASS" if good else "FAIL"))
        # (L3) T1
        good3 = (r == 2) == bool(sp.simplify(a - b) .is_positive)
        nL3 += 1; ok &= good3
        print("L3  T1: C line slot %d, a > b: %s -> %s" % (r + 1, sp.simplify(a - b).is_positive, "PASS" if good3 else "FAIL"))
# (L3) T2/T3, m > o: B = parent of C's quadruple. B's roles: 1 = larger of (o, m-o), 2 = smaller, 3 = line.
for o_big in (True, False):              # o > m - o  (o is B's label 1)   or   o < m - o  (o is label 2)
    for permB in itertools.permutations((1, 2, 3)):
        if permB[0] != 1: continue                                    # STORED: slot 1 holds B's larger Ford parent
        rolesB = {m: permB[m] for m in range(3)}
        rb = [m for m in range(3) if rolesB[m] == 3][0]
        lab_mo = 2 if o_big else 1                                    # the (m-o)-circle's Annals label in B
        rr = [m for m in range(3) if rolesB[m] == lab_mo][0]           # C replaces it
        A = ROTS[rr]
        # C's stored slots: 0 = B, 1 = B's A[1], 2 = B's A[2]; contents by B's labels
        contC = {0: "B", 1: {1: "o" if o_big else "m-o", 2: "m-o" if o_big else "o", 3: "L"}[rolesB[A[1]]],
                 2: {1: "o" if o_big else "m-o", 2: "m-o" if o_big else "o", 3: "L"}[rolesB[A[2]]]}
        rc = [m for m in range(3) if contC[m] == "L"][0]              # X replaces C's line slot
        A2 = ROTS[rc]
        contX = {0: "C", 1: contC[A2[1]], 2: contC[A2[2]]}
        bslot = [m for m in (1, 2) if contX[m] == "B"][0]
        o_lt = not o_big
        exp = o_lt if bslot == 1 else (not o_lt)
        good = (rb == 2) == exp
        nL3 += 1; ok &= good
        print("L3  T%d: B roles %s, %s: B line slot %d -> %s" % (bslot + 1, permB, "o > m-o" if o_big else "o < m-o", rb + 1, "PASS" if good else "FAIL"))
print("L1 %d cases, L2 %d cases, L3 %d cases" % (nL1, nL2, nL3))
gate = (nL1, nL2, nL3) == (4, 12, 8)
print("GATE case counts (L1, L2, L3) = (%d, %d, %d), want (4, 12, 8): %s" % (nL1, nL2, nL3, "PASS" if gate else "FAIL"))
ok &= gate
print("RESULT", "PASS" if ok else "FAIL")
import sys; sys.exit(0 if ok else 1)
