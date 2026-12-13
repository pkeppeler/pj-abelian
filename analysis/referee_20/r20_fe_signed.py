"""R19 (referee_20): signed frame equivariance for the Ford base, symbolic in the sizes (all q).

annals_fordframe.py's EQ compares Def. 7.1 piece centres with 9.6's E-blocks as UNSIGNED multisets, so it does not
fix which block is T_i^+ and which is T_i^-. The Ford table (annals_fordbase.py) uses the signs: R tiles, T6 (b), (c),
the double decomposition Q/S. This script proves the signed statements for all sizes, in all four FE classes and all
role placements, from the stored vectors that CL gives. Nothing here samples: every comparison is a sympy identity in
positive symbols.

Independent pieces (written here, not copied): the successor rule, Def. 7.1 offsets, the D4 frame map, the canonical
rectangles. annals_fordbase.py is imported ONLY to read its hard-coded tables PIECES and QS, which are the objects
under test, and objects() for the R/T4/T5 comparison.

  SEQ  (12 cases) C's six Def. 7.1 pieces in its STORED labels, mapped to the canonical frame by the unique D4 map lin
       with lin(v_m0) = V0[role m] (V0 = i * p54, the eps = -1 class of 11.14), equal PIECES["T<role><sign>"]:
       same sign, centre and size; line points included.
  RT   (12 cases) the real R tiles (e.leftdecomp from stored rotations, v_0m = i v_m0 in stored labels) and the T4/T5
       placements, mapped by lin, equal objects(vsign = det lin, rots = ROT or ROT_MIRROR)[name], named by role.
  CL'  (inside DD) an independent re-derivation of 11.16 CL: the child's stored vectors (own successor rule) obey
       the class law of the child's class, for every class and placement of C1 and both Ford children.
  DD   (24 cases: 4 classes x role placements of C1 x the 2 Ford children C of C1) C1's own Def. 7.1 pieces, in C1's
       stored labels, translated onto C's T1^+ (prefix Q) and T1^- (prefix S), named 4 / 2 / 3 for the circle C replaced
       / the circle C kept / the line, mapped by C's lin, equal QS[name] (centre and size, line points included). The
       two children are exactly the cases q1 > 2 q2 (C replaced C1's larger parent) and q1 < 2 q2.
Usage: python3 r20_fe_signed.py PATH_TO_lines/L23 [mutant]"""
import sys, itertools
import sympy as sp

L23 = sys.argv[1]; MUT = sys.argv[2] if len(sys.argv) > 2 else ""
sys.path.insert(0, L23)
import annals_fordbase as FB

I = sp.I
y, t = sp.symbols('y t', positive=True)          # a Ford circle with Ford parent sizes x = y + t > y >= 1
x = y + t

def p54(a, b):
    Q = a + b
    return {1: Q + a * I, 2: -Q + b * I, 3: -Q * I}
G = {("(1,0)", "cw"): lambda z: I * z, ("(-1,0)", "cw"): lambda z: -z,
     ("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: sp.conjugate(z)}
if MUT == "swapmirror":   # mutant: exchange the two reflection-class maps (stays a reflection: expected to PASS)
    G[("(1,0)", "mirror")], G[("(-1,0)", "mirror")] = G[("(-1,0)", "mirror")], G[("(1,0)", "mirror")]
if MUT == "mirrorrot":    # mutant: give the mirror classes rotation maps (orientation wrong: expected to FAIL)
    G[("(1,0)", "mirror")], G[("(-1,0)", "mirror")] = G[("(1,0)", "cw")], G[("(-1,0)", "cw")]
if MUT == "cwrefl":       # mutant: give the clockwise classes reflection maps
    G[("(1,0)", "cw")], G[("(-1,0)", "cw")] = (lambda z: -I * sp.conjugate(z)), (lambda z: sp.conjugate(z))
ROTS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
D4 = {"z": lambda z: z, "iz": lambda z: I * z, "-z": lambda z: -z, "-iz": lambda z: -I * z,
      "conj": lambda z: sp.conjugate(z), "i conj": lambda z: I * sp.conjugate(z),
      "-conj": lambda z: -sp.conjugate(z), "-i conj": lambda z: -I * sp.conjugate(z)}
DET = {"z": 1, "iz": 1, "-z": 1, "-iz": 1, "conj": -1, "i conj": -1, "-conj": -1, "-i conj": -1}
def Z(e): return sp.expand(e)
def eq(a, b): return sp.simplify(sp.expand(a - b)) == 0

def orient(roles):
    inv = {lab: m for m, lab in roles.items()}
    return "cw" if (inv[1], inv[2], inv[3]) in ROTS else "mirror"
def stored_from_vi0(vs):
    """(v21, v32, v13) from stored v_m0 with v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13 (annals_odo.vi0)"""
    a, b = sp.symbols('a b')
    sol = sp.solve([sp.Eq(vs[0], (-a - b) - I * a), sp.Eq(vs[1], a - I * b)], [a, b], dict=True)[0]
    v21, v32 = Z(sol[a]), Z(sol[b]); v13 = Z(-v21 - v32)
    assert eq(vs[2], v32 - I * v13)
    return (v21, v32, v13)
def vi0(v):
    v21, v32, v13 = v
    return (Z(v13 - I * v21), Z(v21 - I * v32), Z(v32 - I * v13))
def succ(v, r):
    """annals_odo.enumerate_quads: child replacing stored slot r; child's stored parents (C0, P[r+1], P[r+2])"""
    b21, b32, b13 = v[r], v[(r + 1) % 3], v[(r + 2) % 3]
    if MUT == "succsign": return (Z(b21 + I * b32), b32, Z(b13 + I * b32))
    return (Z(b21 - I * b32), b32, Z(b13 + I * b32))
def w71(v, m, s):
    """Def. 7.1: cent(T_m^s) - cent(T0) = s (v_kj - i v_kj)/2, (m, j, k) a rotation: slot 0 -> v32, 1 -> v13, 2 -> v21"""
    vk = {0: v[1], 1: v[2], 2: v[0]}[m]
    if MUT == "def71sign": return Z(s * (vk + I * vk) / 2)
    return Z(s * (vk - I * vk) / 2)

def circle(line, roles, a, b):
    """stored vectors of a Ford circle of class (line, orient(roles)) with Ford parent sizes a > b (FE: v = g_C(p54))"""
    g = G[(line, orient(roles))]; P = p54(a, b)
    return stored_from_vi0([Z(g(P[roles[m]])) for m in range(3)])

def frame(vs, roles, a, b):
    """the D4 maps lin with lin(v_m0) = V0[role m] = i p54_role(a, b) (eps = -1)"""
    P = p54(a, b)
    return [k for k, f in D4.items() if all(eq(f(vs[m]), I * P[roles[m]]) for m in range(3))]

def rect_c(o, a, b):
    """centre (complex) and side of a fordbase rect/point; forms are (coef q1, coef q2) evaluated at q1 = a, q2 = b"""
    ev = lambda f: f[0] * a + f[1] * b
    if o[0] == "R":
        x0, x1, y0, y1 = (ev(f) for f in o[1:])
        return Z((x0 + x1) / 2 + I * (y0 + y1) / 2), Z(x1 - x0), Z(y1 - y0)
    return Z(ev(o[1]) + I * ev(o[2])), 0, 0

def SEQ():
    ok = True; n = 0
    for line in ("(1,0)", "(-1,0)"):
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}
            a, b = x, y; Q = a + b
            v = circle(line, roles, a, b); vs = vi0(v)
            lins = frame(vs, roles, a, b)
            good = len(lins) == 1
            if good:
                lin = D4[lins[0]]; cc = Q / 2 * (1 + I)
                size = {1: a, 2: b, 3: 0}
                for m in range(3):
                    for s in (1, -1):
                        name = "T%d%s" % (roles[m], "+" if s > 0 else "-")
                        if MUT == "swaplabels" and roles[m] == 1: name = name[:2] + ("-" if name[2] == "+" else "+")
                        c, sx, sy = rect_c(FB.PIECES[name][0], a, b)
                        good &= eq(cc + lin(w71(v, m, s)), c) and eq(sx, size[roles[m]]) and eq(sy, size[roles[m]])
            n += 1; ok &= good
            print("SEQ L=%s roles %s (%s): lin = %s, det %s: %s" % (line, perm, orient(roles), lins,
                  [DET[k] for k in lins], "PASS" if good else "FAIL"))
    print("SEQ: %d cases: %s" % (n, "PASS" if ok else "FAIL"))
    return ok

def RT():
    """R tiles and T4/T5 placements, as annals_fordbase.val builds them from real data, for all sizes"""
    ok = True; n = 0
    a, b = sp.Integer(0), sp.Integer(0)
    for line in ("(1,0)", "(-1,0)"):
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}
            a, b = x, y; Q = a + b; cc = Q / 2 * (1 + I)
            v = circle(line, roles, a, b); vs = vi0(v)
            k = frame(vs, roles, a, b)[0]; lin = D4[k]; det = DET[k]
            O = FB.objects(vsign=det, rots=FB.ROT if orient(roles) == "cw" else FB.ROT_MIRROR)
            v0 = {m: Z(I * vs[m]) for m in range(3)}                        # real v_0m = i v_m0, stored labels
            size = {1: a, 2: b, 3: 0}
            def piece(m, s): return cc + lin(w71(v, m, s))
            good = True
            for (m, n_, o) in ROTS:
                real = {0: piece(m, 1) + lin(v0[o]), 1: piece(m, 1) - lin(v0[n_]),
                        2: piece(m, -1) - lin(v0[o]), 3: piece(m, -1) + lin(v0[n_])}
                for tt, c in real.items():
                    cs, sx, _ = rect_c(O["R%d%d" % (roles[m], tt)][0], a, b)
                    good &= eq(c, cs) and eq(sx, size[roles[m]])
            for m in range(3):
                for nm, w in (("T4tile%d", vs[m] + v0[m]), ("T5b%d", vs[m] - v0[m])):
                    cs, sx, _ = rect_c(O[nm % roles[m]][0], a, b)
                    good &= eq(cc + lin(w) / 2, cs) and eq(sx, size[roles[m]])
            n += 1; ok &= good
            print("RT  L=%s roles %s (%s): lin %s, vsign %+d: %s" % (line, perm, orient(roles), k, det, "PASS" if good else "FAIL"))
    print("RT: %d cases: %s" % (n, "PASS" if ok else "FAIL"))
    return ok

def DD():
    """C1 (sizes x > y), any class and placement; C = child of C1 replacing a Ford parent of C1"""
    ok = True; n = 0; cases = set()
    for line in ("(1,0)", "(-1,0)"):
        for perm in itertools.permutations((1, 2, 3)):
            r1 = {m: perm[m] for m in range(3)}
            v1 = circle(line, r1, x, y); sz1 = {m: {1: x, 2: y, 3: 0}[r1[m]] for m in range(3)}
            for r in range(3):
                if sz1[r] == 0: continue                                     # replacing the line: not a Ford child
                A = ROTS[r]
                vC = succ(v1, r)
                szC = {0: x + y, 1: sz1[A[1]], 2: sz1[A[2]]}
                kept = [m for m in (1, 2) if szC[m] != 0][0]; lslot = [m for m in (1, 2) if szC[m] == 0][0]
                rC = {0: 1, kept: 2, lslot: 3}
                q1, q2 = x + y, szC[kept]; Q = q1 + q2; cc = Q / 2 * (1 + I)
                vsC = vi0(vC)
                lins = frame(vsC, rC, q1, q2)
                good = len(lins) == 1; big = None
                # independent re-derivation of 11.16 CL: C's stored vectors obey the law of C's class (L, orient)
                gC = G[(line, orient(rC))]; PC = p54(q1, q2)
                cl = all(eq(gC(PC[rC[m]]), vsC[m]) for m in range(3)); good &= cl
                if good:
                    lin = D4[lins[0]]
                    big = sp.simplify(sz1[r] - q2).is_positive                # replaced circle larger than kept: q1 > 2 q2
                    cases.add(bool(big))
                    # C1's slot m' circle, named from C's point of view
                    nm1 = {m: ("4" if m == r else ("2" if sz1[m] != 0 else "3")) for m in range(3)}
                    if MUT == "swap42": nm1 = {m: {"4": "2", "2": "4", "3": "3"}[c] for m, c in nm1.items()}
                    for sT, pre in ((1, "Q"), (-1, "S")):
                        base = cc + lin(w71(vC, 0, sT))                       # centre of C's T1^{sT} (C1 in C's slot 0)
                        for m in range(3):
                            for s in (1, -1):
                                name = pre + nm1[m] + ("+" if s > 0 else "-")
                                if MUT == "dropQ4m" and name == "Q4-": name = "Q4+"
                                c, sx, sy = rect_c(FB.QS[name][0], q1, q2)
                                good &= eq(base + lin(w71(v1, m, s)), c) and eq(sx, sz1[m]) and eq(sy, sz1[m])
                n += 1; ok &= good
                print("DD  C1: L=%s roles %s (%s); C replaces C1 slot %d (%s); C %s, lin %s, CL law of C's class %s: %s" % (
                    line, perm, orient(r1), r, "q1 > 2q2" if big else "q1 < 2q2", orient(rC), lins, cl, "PASS" if good else "FAIL"))
    ok &= cases == {True, False}
    print("DD: %d cases, both cases q1 > 2q2 and q1 < 2q2 covered: %s; %s" % (n, cases == {True, False}, "PASS" if ok else "FAIL"))
    return ok

def safe(f):
    try: return f()
    except Exception as e:
        print("%s raised %s: %s -> FAIL" % (f.__name__, type(e).__name__, str(e)[:60])); return False

if __name__ == "__main__":
    a_ = safe(SEQ); b_ = safe(RT); c_ = safe(DD)
    print("RESULT", "PASS" if (a_ and b_ and c_) else "FAIL", ("(mutant %s)" % MUT) if MUT else "")
