"""L23 M58: (EF-4) at the c4 = 0 centre, for all q (REPORT 11.21).

Setting (L21 JC 2.27, 2.40-2.42). X is a generic circle whose fourth Descartes circle is a line: X's parents are
C1 (Ford, size n = q1 + q2) and C1's two Ford/unit parents (sizes q1 > q2 >= 1); X is the child of C1's quadruple
that replaces the line L. (By R19's argument for CL's premise, referee_20 sec. 2.2, X is generated from C1's
quadruple: X's generator is a parent whose own parents are X's other two parents, and only C1 qualifies.) The
centre x of X's tile lies between X's two C1-pieces T1+ and T1- (Def. 7.1: at +-(v_kj - i v_kj)/2 about X's
centre, v_kj = X's stored v32, since C1 sits in X's stored slot 0). Each owns two of the four squares at x.

Derivation [proved, sympy]. For each of the 12 (FE class of C1, stored placement of C1's roles) cases (11.16),
C1's stored vectors are g(p54) (FE), X's stored vectors are the successor rule (enumerate_quads: replaced slot =
the line's) applied to them, and w = v32_X - i v32_X. Pull back by h = g(-i .), the map from 11.14's canonical
frame (V0 = i p54) to the real one: w' = h^{-1}(w), a vector of linear forms in (q1, q2). In 11.14's canonical
frame (map sign eta = -1, labels PIECES: LAYOUT signed by R19's SEQ), the configuration is
    copy+ = F = [0, n)^2 with PIECES and, inside T1+-, the double decomposition Q/S (R19's DD) [the level-3 pieces of
            the larger parent; the smaller parent's level-3 pieces are not used and not modelled];
    copy- = F - w' with the same pieces; x = (n/2, n/2) - w'/2.
For each case, ratio cells over all forms (as 11.14) and, in each cell, for A = copy+ and A = copy-:
  (1) A owns exactly two squares at x, the other copy the other two;
  (2) A's two squares lie in two different PIECES of the same sign (same-sign split at x);
  (3) for each split child S_i (side r_i), with s_i' the outside square edge-adjacent to s_i and e_i = s_i' - s_i,
      [M62] e_i must be parallel to C1's line axis (v30 = (n, 0) in 11.14's frame);
      the partner S_i + r_i e_i is looked up among the modelled pieces of the other copy: the copy itself, its
      PIECES, its Q/S pieces. Recorded per i; (EF-4) at the centre asks for AT LEAST ONE i per A.
Squares and rectangle equalities are comparisons/equalities of forms, so the cell method applies (11.14 INV).
VAL [cert]: every real c4 = 0 X with c <= K: x, the two-square members and the partner outcome per i computed on the
REAL tiles (partners searched in the real hierarchy below the other copy, all depths) agree with the model's case.
Usage: python3 annals_ef4_c4z.py K"""
import sys, itertools
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp
from annals_fordframe import q1, q2, I, p54, CLASSES, ROTS, expand, eq, stored_from_vi0, vi0_from_stored, class_of
from annals_fordbase import F_, PIECES, QS, cells
from annals_ef4_sym import cells_gate

n_ = q1 + q2

def ginv(g_key):
    line, orient = g_key
    u = {("(1,0)", "cw"): I, ("(-1,0)", "cw"): -1, ("(1,0)", "mirror"): -I, ("(-1,0)", "mirror"): 1}[g_key]
    if orient == "cw": return lambda y: sp.conjugate(u) * y          # g(z) = u z
    return lambda y: u * sp.conjugate(y)                              # g(z) = u conj(z)

def form(e):
    e = sp.expand(e); P = sp.Poly(e, q1, q2)
    a = P.coeff_monomial(q1); b = P.coeff_monomial(q2); c = P.coeff_monomial(1)
    assert c == 0 and sp.expand(a * q1 + b * q2 - e) == 0, e
    return (Fr(str(a)), Fr(str(b)))

def derive():
    """12 cases: (class, placement) -> w' (pair of forms) and the case data"""
    out = []
    for key, g in CLASSES.items():
        line, orient = key
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}
            if class_of(roles) != orient: continue
            P = p54(q1, q2)
            vs = [expand(g(P[roles[m]])) for m in range(3)]
            v = stored_from_vi0(vs)
            lm = [m for m in range(3) if roles[m] == 3][0]
            r = lm                                            # rotation whose slot 0 is the line's stored slot
            b21, b32, b13 = (v[r], v[(r + 1) % 3], v[(r + 2) % 3])
            nv = (b21 - I * b32, b32, b13 + I * b32)          # X's stored (v21, v32, v13); X's slot 0 = C1
            w = expand(nv[1] - I * nv[1])
            # h(z) = g(-i z) maps 11.14 canonical vectors to real ones; h^{-1}(y) = i g^{-1}(y)
            wp = expand(I * ginv(key)(w))
            re_, im_ = sp.re(wp), sp.im(wp)
            # sanity: h^{-1} of C1's real v_i0 is 11.14's V0 (eta = -1)
            V0c = {1: -q1 + I * n_, 2: -q2 - I * n_, 3: n_}
            assert all(eq(I * ginv(key)(vs[m]), V0c[roles[m]]) for m in range(3)), (key, perm)
            out.append(("class %s %s placement %s" % (line, orient, perm), (form(re_), form(im_))))
    return out

def ev(f, a, b): return f[0] * a + f[1] * b
def owns(r, s): return r[0] <= s[0] and s[0] + 1 <= r[1] and r[2] <= s[1] and s[1] + 1 <= r[3]

def model(wp, a, b):
    n = a + b; w = (ev(wp[0], a, b), ev(wp[1], a, b))
    def rc(o, t=(0, 0)): return (ev(o[1], a, b) + t[0], ev(o[2], a, b) + t[0], ev(o[3], a, b) + t[1], ev(o[4], a, b) + t[1])
    def copy(t):
        pcs = [(nm, rc(U[0], t)) for nm, U in PIECES.items() if U[0][0] == "R"]
        qs = [(nm, rc(U[0], t)) for nm, U in QS.items() if U[0][0] == "R"]
        return ((0 + t[0], n + t[0], 0 + t[1], n + t[1]), pcs, qs)
    cp = copy((0, 0)); cm = copy((-w[0], -w[1]))
    x2 = (n - w[0], n - w[1])                               # doubled x
    return cp, cm, x2

def check_case(wp, a, b):
    cp, cm, x2 = model(wp, a, b)
    if x2[0] % 2 or x2[1] % 2: return ["x not a lattice point"]
    x = (x2[0] // 2, x2[1] // 2)
    sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    res = []
    for nmA, A, B in (("copy+", cp, cm), ("copy-", cm, cp)):
        sA = [s for s in sqs if owns(A[0], s)]; sB = [s for s in sqs if owns(B[0], s)]
        if len(sA) != 2 or len(sB) != 2: res.append("%s: NOT 2+2 (%d, %d)" % (nmA, len(sA), len(sB))); continue
        own = {s: [(nm, r) for nm, r in A[1] if owns(r, s)][0] for s in sA}
        (na, _), (nb, _) = own[sA[0]], own[sA[1]]
        if na == nb: res.append("%s: NO SPLIT" % nmA); continue
        if na[-1] != nb[-1]: res.append("%s: OPPOSITE-SIGN split" % nmA); continue
        parts = []
        for s in sA:
            nm, S = own[s]
            sp_ = [t for t in sqs if not owns(A[0], t) and abs(t[0] - s[0]) + abs(t[1] - s[1]) == 1][0]
            e = (sp_[0] - s[0], sp_[1] - s[1]); r = S[1] - S[0]
            part = (S[0] + r * e[0], S[1] + r * e[0], S[2] + r * e[1], S[3] + r * e[1])
            hit = ("the other copy itself" if part == B[0] else
                   next(("other copy's %s" % n2 for n2, R2 in B[1] if R2 == part), None) or
                   next(("other copy's level-3 %s" % n2 for n2, R2 in B[2] if R2 == part), None) or "none modelled")
            if e[1] != 0: hit += " / e NOT parallel to the line axis (NOT)"   # M62: e || C1's v30 = (n, 0)
            parts.append("%s->%s" % (nm, hit))
        found = sum("none" not in p for p in parts)
        res.append("%s: same-sign split, partners found %d: %s" % (nmA, found, sorted(parts)))
    return res

def VAL(K, cases):
    import annals_odo as AO
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    def isford(C): return C in quads and any(p[0] == 0 for p in quads[C].P)
    st = Counter()
    def hier(T, t, al=(0, 0)):
        """all pieces (circle, square set, hierarchy slope) of tile T translated by t with accumulated Def. 9.3
        linear term al (slope = T.S + al), T itself included, down to units"""
        out = [(T.C, frozenset((x + t[0], y + t[1]) for (x, y) in T.sq), (T.S[0] + al[0], T.S[1] + al[1]))]
        if T.C[0] == 1 or not getattr(T, "subs", None): return out
        for u in T.subs:
            if u["deg"]: continue
            out += hier(u["P"], (t[0] + u["t"][0], t[1] + u["t"][1]), (al[0] + u["al"][0], al[1] + u["al"][1]))
        return out
    def lat(C):
        if C[0] == 1: return ((1, 0), (0, 1))
        vs_, _ = AO.vi0(quads[C]); return (vs_[0], vs_[1])
    def inL(C, v):
        L = lat(C); det = L[0][0] * L[1][1] - L[0][1] * L[1][0]
        return (v[0] * L[1][1] - v[1] * L[1][0]) % det == 0 and (L[0][0] * v[1] - L[0][1] * v[0]) % det == 0
    for X in quads.values():
        if any(p[0] == 0 for p in X.P) or sum(1 for p in X.P if p[0] == 1) >= 2: continue
        C1 = X.P[0]
        if not isford(C1): continue
        Pc = quads[C1].P
        if not (set(X.P) - {C1}) <= set(Pc): continue           # c4(X) = 0: X's other parents are C1's parents
        if X.D[0] % 2 or X.D[1] % 2: st["real: x not integral (!)"] += 1; continue
        x = (X.D[0] // 2, X.D[1] // 2)
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        cps = [u for u in X.subs if not u["deg"] and u["C"] == C1]
        Tsets = {u["lab"]: {(a + u["t"][0], b + u["t"][1]) for (a, b) in u["P"].sq} for u in cps}
        outc = []
        for ua in cps:
            ub = [u for u in cps if u is not ua][0]
            A = Tsets[ua["lab"]]; sA = [s for s in sqs if s in A]
            if len(sA) != 2: outc.append("NOT 2"); continue
            kids = {}; kslope = {}
            for u in ua["P"].subs:
                if u["deg"]: continue
                kids[(u["lab"])] = {(a + u["t"][0] + ua["t"][0], b + u["t"][1] + ua["t"][1]) for (a, b) in u["P"].sq}
                kslope[u["lab"]] = (u["C"], (u["P"].S[0] + u["al"][0] + ua["al"][0], u["P"].S[1] + u["al"][1] + ua["al"][1]))
            own = {s: [l for l, S in kids.items() if s in S][0] for s in sA}
            if own[sA[0]] == own[sA[1]] or own[sA[0]][1] != own[sA[1]][1]: outc.append("no same-sign split"); continue
            Hb = hier(ua["P"], ub["t"], ub["al"])
            f = 0
            for s in sA:
                S = kids[own[s]]
                sp_ = [t for t in sqs if t not in A and abs(t[0] - s[0]) + abs(t[1] - s[1]) == 1][0]
                e = (sp_[0] - s[0], sp_[1] - s[1]); r = int(round(len(S) ** 0.5))
                part = frozenset((a + r * e[0], b + r * e[1]) for (a, b) in S)
                hit = [h for h in Hb if h[1] == part]
                f += bool(hit)
                if hit:
                    Cs, sS = kslope[own[s]]; Cp, _, sP = hit[0]; re_ = (r * e[0], r * e[1])
                    A_ = AO.AC(Cs)
                    st["real c4 = 0 centre partner: LAT %s, SLOPE %s" % (
                        "PASS" if (Cp == Cs and inL(Cs, re_)) else "FAIL (!)",
                        "PASS" if (sP[0] - sS[0], sP[1] - sS[1]) == AO.Av(A_, re_) else "FAIL (!)")] += 1
            outc.append("same-sign split, partners found in the other copy's hierarchy: %d" % f)
        st["real c4 = 0 centre: %s" % sorted(outc)] += 1
    return st

def main():
    K = int(sys.argv[1])
    cases = derive()
    # forms: every piece coordinate, of both copies, plus partner rectangles: generated generically below
    def allforms():
        X, Y = set(), set()
        for nm, wp in cases:
            for U in list(PIECES.values()) + list(QS.values()) + [[("R", F_(0, 0), F_(1, 1), F_(0, 0), F_(1, 1))]]:
                o = U[0]
                if o[0] != "R": continue
                for sgn in (0, -1):
                    tx = (sgn * wp[0][0], sgn * wp[0][1]); ty = (sgn * wp[1][0], sgn * wp[1][1])
                    x0, x1 = (o[1][0] + tx[0], o[1][1] + tx[1]), (o[2][0] + tx[0], o[2][1] + tx[1])
                    y0, y1 = (o[3][0] + ty[0], o[3][1] + ty[1]), (o[4][0] + ty[0], o[4][1] + ty[1])
                    side = (x1[0] - x0[0], x1[1] - x0[1])
                    for k in (-1, 0, 1):
                        X.update({(x0[0] + k * side[0], x0[1] + k * side[1]), (x1[0] + k * side[0], x1[1] + k * side[1])})
                        Y.update({(y0[0] + k * side[0], y0[1] + k * side[1]), (y1[0] + k * side[0], y1[1] + k * side[1])})
            X.add((Fr(1, 2) * (1 - wp[0][0]), Fr(1, 2) * (1 - wp[0][1]))); Y.add((Fr(1, 2) * (1 - wp[1][0]), Fr(1, 2) * (1 - wp[1][1])))
        return X, Y
    X, Y = allforms()
    bps, reps = cells(X, Y)
    print("# breakpoints r = q1/q2:", sorted(bps), "; cells:", len(reps))
    gb = cells_gate(bps, reps, X, Y)
    print("# GATE (cells non-empty with integer witnesses, covering r in (1, oo) without gaps; every pairwise root a breakpoint):", "PASS" if not gb else "FAIL %s" % gb)
    print("# witnesses (evaluated at 2x for integral x):", [(n, a, b) for n, r, a, b in reps])
    tot = Counter(); percase = {}
    for nm, wp in cases:
        print("# %s: w' = (%s q1 + %s q2, %s q1 + %s q2)" % (nm, wp[0][0], wp[0][1], wp[1][0], wp[1][1]))
        seen = set()
        for cname, r, a, b in reps:
            a2, b2 = 2 * a, 2 * b                      # even representative: x = (n - w')/2 integral
            res = tuple(check_case(wp, a2, b2))
            seen.add(res)
            for t in res: tot[t.split(":")[0] + ":" + t.split(":")[1][:60]] += 1
        percase[nm] = seen
        for s in sorted(seen): print("    ", list(s))
        print("    cells agree:", len(seen) == 1)
    st = VAL(K, cases)
    for k, v in sorted(st.items()): print("# VAL", k, v)
    bad = any("NOT" in str(s) or "NO SPLIT" in str(s) or "OPPOSITE" in str(s) or "found 0" in str(s) or "lattice" in str(s)
              for s in percase.values()) or any(len(s) != 1 for s in percase.values()) \
          or bool(gb) or any("found in the other copy's hierarchy: 0" in k or "NOT" in k or "no same" in k or "(!)" in k for k in st)
    print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
