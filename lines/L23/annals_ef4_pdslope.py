"""L23 M73: (EF-4) SLOPE clause at POST-DIAMOND Ford splits, by the FD-ID closed-form route (REPORT 11.27).

Independent of L27's tau + AFF route (not read). Consumes:
  - FD-ID (REPORT 11.26; under referee R27): the odometer of a Ford/Diamond tile is the sec. 4 closed form (g_k of
    Lemma 4.5 / g_pq of Lemma 4.1), moved by the prescribed grid symmetry, plus a harmonic quadratic (Hessian 0 in the
    base frame, H_rho = [[1,1],[1,-1]] for rho-images) plus an affine function;
  - (S-inst) (L27 SINST, refereed R22): the members' slope offsets are the twin images of the instance offsets,
    (-i)^s rotation;
  - N23b's tile part (L24 LAP 14.9, under R25): which patterns occur, case constancy in k, positions affine in k;
  - AFF (REPORT 10.12): a Diamond chain's vectors are affine in k;
  - Lemma 5.2 / annals_odo.AC for the unit circles' A_C.

M74 extension (R25 referee_26): U = A_n is a Q copy OR the big parent D_{k-1} (c = 4 Ford tile at k = 2); both cases
are enumerated and reported separately.
Statement checked. At every post-Diamond split (Q = D_k a Diamond centre, U a Q copy or the big parent owning two squares at x, in-scope
row T4 s odd / T5 s even), with S_i the split child owning s_i (a unit, r_i = 1), e_i = s_i' - s_i and P_i the partner
(the piece of the same circle at S_i + e_i, an actual piece of the owner of s_i'):
    slope(P_i) - slope(S_i) = A_C e_i,   C = C(S_i) = C(P_i).
Slopes:
  - member M: (S-inst) offset relative to X;
  - piece Z of member M with tile circle FD (Q copy, D_{k-1}, c = 4 Ford): slope(M) + avg grad F_M(Z) - avg grad F_M(M),
    where F_M is the FD-ID function on M's placed vertex set (closed form transported + (1/2) x^T H x). The affine
    part of FD-ID cancels in the difference, and avg grad of a slope-defining odometer is Def. 9.3's slope
    (annals_odo.slope). So this is the actual hierarchy slope difference, given FD-ID;
  - a unit member: its (S-inst) slope.

All-k lift.
  - (L1) [proved, sympy] The average gradient of g_k's closed form |x0|(|x0|-1)/2 - floor((x0-x1)^2/4) over a unit
    square with lower-left corner (a, b) is EXACTLY ((a+b)/2, (a-b)/2) + (1, 0)[a <= -1], independent of the parity of
    a - b (asserted per case, M79). Its average over T_k is (k/2)(1 - i) (REPORT 9.7).
  - Positions are affine in k (N23b, AFF). Sign and parity of an affine integer function of k are constant on each
    parity class of k once its slope sign is fixed. This is checked per pattern below (SIGNGATE).
  - So the SLOPE residual is affine in k on each (pattern, parity of k) class. It vanishes at every k checked; each
    class with k >= 3 has >= 2 values (LIFTGATE). Hence it vanishes for all k >= 3; k = 2 is checked directly.
COVERAGE (M76, geometric key M79, R27 FIX 8): every post-Diamond chain terminal maps, by its geometric key (Q, kind,
s, member circles and translations relative to the centre copy, x, U), to an enumerated case; the key is injective.
Gates (exit 1 on any failure):
  - non-vacuity (splits and partners counted; every pattern class present);
  - mutant --mutant: r off by one, A_C (2 e). Must FAIL.
  - mutant --mutweakkey (M81, R27 NIT 6): the pre-M79 key on both sides. Must FAIL (decode != square geometry).
  - mutant --mutzeroT (M82, R27 NIT 7): translations zeroed in the key on both sides. Must FAIL (decode != square geometry).
Usage: python3 annals_ef4_pdslope.py K [--mutant | --mutweakkey | --mutzeroT]"""
import sys
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import sympy as sp

MUT = "--mutant" in sys.argv
MUTZERO = "--mutzeroT" in sys.argv     # M82 (R27 NIT 7): translations zeroed in the key on both sides; must FAIL
MUTWEAK = "--mutweakkey" in sys.argv   # M81 (R27 NIT 6): the pre-M79 key on both sides; the injectivity gate must FAIL

def lemma_L1():
    a, b = sp.symbols('a b', integer=True)
    ok = True
    for sgn in (1, -1):
        for par in (0, 1):
            def g(x0, x1):
                ax = x0 if sgn == 1 else -x0
                u = x0 - x1
                # floor(u^2/4) = u^2/4 if u even, (u^2 - 1)/4 if u odd; u = a - b + d with d in {-1, 0, 1}
                return ax * (ax - 1) / 2 - (u ** 2 - ((u - (a - b)) + par) % 2) / 4
            def gg(x0, x1, d):
                ax = x0 if sgn == 1 else -x0
                u = x0 - x1
                odd = (par + d) % 2
                return ax * (ax - 1) / 2 - (u ** 2 - odd) / 4
            # vertices (a,b),(a+1,b),(a,b+1),(a+1,b+1); u - (a-b) = 0, 1, -1, 0
            v00 = gg(a, b, 0); v10 = gg(a + 1, b, 1); v01 = gg(a, b + 1, 1); v11 = gg(a + 1, b + 1, 0)
            gx = sp.expand((v10 - v00 + v11 - v01) / 2); gy = sp.expand((v01 - v00 + v11 - v10) / 2)
            deg = max(sp.Poly(gx, a, b).total_degree(), sp.Poly(gy, a, b).total_degree())
            # M79 (R27): assert the actual formula, not only the degree
            want = ((a + b) / 2 + (0 if sgn == 1 else 1), (a - b) / 2)
            exact = sp.simplify(gx - want[0]) == 0 and sp.simplify(gy - want[1]) == 0
            print("   exact formula ((a+b)/2, (a-b)/2) + (1,0)[a <= -1]:", exact)
            ok &= exact
            print("L1 case a %s, a-b %s: avg grad = (%s, %s), degree %d" % (">=0" if sgn == 1 else "<=-1", "even" if par == 0 else "odd", gx, gy, deg))
            ok &= deg <= 1
    print("L1:", "PASS" if ok else "FAIL")
    return ok

def main():
    K = int(sys.argv[1])
    okL1 = lemma_L1()
    import annals_odo as AO
    import annals_fd as FD
    from annals_odo import ga, gs, gi, gk, verts_of, AC, Av
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isford = lambda C: C in quads and any(p[0] == 0 for p in quads[C].P)
    isdiam = lambda C: C in quads and not isford(C) and sum(1 for p in quads[C].P if p[0] == 1) >= 2
    def mi(v): return (v[1], -v[0])
    def rotv(s, v, f):
        for _ in range(s): v = f(v)
        return v
    def half(v): return (Fr(v[0], 2), Fr(v[1], 2))
    def F2(v): return (Fr(v[0]), Fr(v[1]))
    # ---- FD-ID functions
    def diamond_sq(k):
        def inT(x): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
        Tk = [(a_, b_) for a_ in range(-k - 1, k + 2) for b_ in range(-2, 2 * k + 3) if inT((a_, b_))]
        return {x: abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4 for x in Tk}
    def gstar(Cs):
        c, (w1, w2) = Cs; r = int(round(c ** 0.5))
        if r * r == c and w1 == 1 and w2 % (2 * r) == 0: return dict(FD.ford_square(w2 // (2 * r), r))
        ks = [k for k in range(1, 400) if 2 * k * (k + 1) == c]
        if ks and (w1, w2) == (2 * ks[0] ** 2 - 1, 2 * ks[0] * (ks[0] + 1)): return diamond_sq(ks[0])
        return None
    FCACHE = {}
    def Ffun(C, t):
        """FD-ID function on the placed tile of circle C at translation t (vertex dict), up to affine"""
        key = (C, t)
        if key in FCACHE: return FCACHE[key]
        V = {ga(x, t) for x in get(C).h}
        g = gstar(C); S = FD.SYM[0]; H = (0, 0, 0)
        if g is None:
            c, (w1, w2) = C; g = gstar((c, (2 * c - w1, 2 * c - w2))); S = FD.SYM[1]; H = (1, 1, -1)
        G = {S(x): v for x, v in g.items()}
        mg = (min(x[0] for x in G), min(x[1] for x in G)); mv = (min(x[0] for x in V), min(x[1] for x in V))
        G = {(x[0] - mg[0] + mv[0], x[1] - mg[1] + mv[1]): v for x, v in G.items()}
        assert set(G) == V, ("FD-ID vertex sets", C)
        F = {x: Fr(v) + Fr(H[0] * x[0] * x[0] + 2 * H[1] * x[0] * x[1] + H[2] * x[1] * x[1], 2) for x, v in G.items()}
        Sinv = {S(y): y for y in g}           # placed vertex -> closed-form frame vertex
        back = lambda z: Sinv[(z[0] + mg[0] - mv[0], z[1] + mg[1] - mv[1])]
        FCACHE[key] = (F, back); return FCACHE[key]
    def frame_a(Fb, sq):
        """x0-coordinate of the square's lower-left corner in the closed form's own frame (the L1 sign case variable)"""
        back = Fb[1]; pts = [back((sq[0] + d0, sq[1] + d1)) for d0 in (0, 1) for d1 in (0, 1)]
        return min(p_[0] for p_ in pts)
    def avg_grad(F, sqs):
        sx = sy = Fr(0)
        for (a_, b_) in sqs:
            sx += (F[(a_ + 1, b_)] - F[(a_, b_)] + F[(a_ + 1, b_ + 1)] - F[(a_, b_ + 1)]) / 2
            sy += (F[(a_, b_ + 1)] - F[(a_, b_)] + F[(a_ + 1, b_ + 1)] - F[(a_ + 1, b_)]) / 2
        return (sx / len(sqs), sy / len(sqs))
    def tile(C, t, sl, kind): return {"C": C, "t": t, "sq": {ga(s, t) for s in get(C).sq}, "sl": sl, "kind": kind}
    def pieces(T):
        C, t = T["C"], T["t"]
        if C[0] <= 1: return []
        return [{"C": u["C"], "t": ga(t, u["t"]), "sq": {ga(s, ga(t, u["t"])) for s in u["P"].sq}, "lab": u["lab"]}
                for u in get(C).subs if not u["deg"]]
    def k_of(C):
        k = 1
        while 2 * k * (k + 1) < C[0]: k += 1
        return k
    def decode(key):
        """M81 (R27 NIT 6): the fixed left inverse of the geometric key: reads (members {(circle, translation)}, x, (U circle,
        U translation)) back off the key; M82: compared with the KEY-INDEPENDENT square geometry (sq_geometry),
        not merely on the data (the pre-M79 key is injective on the data to c <= 1500, R27 sec. 8.3, but has no left
        inverse: it drops the translations, x and the T5 parent order)."""
        try:
            mem, x_, U_ = key[3], key[4], key[5]
            ok_ = isinstance(mem, frozenset) and all(len(e) == 2 and len(e[1]) == 2 for e in mem) and len(x_) == 2 and len(U_) == 2
            return (mem, x_, U_) if ok_ else None
        except Exception:
            return None
    # M82 (R27 NIT 7): KEY-INDEPENDENT geometry of an instance, from its square sets (circles: the pieces own records, shape-checked).
    #  - circle of a piece: squares do NOT determine it (every tile shape to c <= 1500 is shared by >= 2 circles of the
    #    same c; printed below), so the circle is the piece's OWN record (enumerated tile / META of the chain config),
    #    never read from the key, and it is checked against the squares: the squares must be that circle's tile shape;
    #    a one-square piece must be recorded as a unit (which unit is not checked: REPORT 9.6's a - b parity rule holds
    #    in each Diamond's own sec. 4 frame and reverses for placements with t1 + t2 odd; Ford units are outside it;
    #    R27 sec. 13. Labels here come from the forest records);
    #  - translation: (min square of the piece) - (min square of the circle's tile at translation 0), taken relative
    #    to the centre copy X;
    #  - x: the unique common vertex of the three square sets; U: the piece with exactly 2 of the 4 squares at x.
    SHAPE = {}
    def _norm(sq):
        m = min(sq); return frozenset((a - m[0], b - m[1]) for a, b in sq), m
    for C_ in list(quads):
        if C_[0] <= 1: continue
        sh, m = _norm(get(C_).sq); SHAPE.setdefault(sh, []).append((C_, m))
    st0 = Counter(len(v) for v in SHAPE.values())
    print("# NIT7 shape table (c > 1): %d tile shapes, %d of them shared by two or more circles (so squares alone do not"
          " name the circle)" % (len(SHAPE), sum(1 for v in SHAPE.values() if len(v) > 1)))
    def sq_circle(sq, C_):
        sh, m = _norm(sq)
        if len(sq) == 1:
            if C_[0] != 1: return None                   # a one-square piece must be recorded as a unit
        elif C_ not in [c_ for c_, _ in SHAPE.get(sh, [])]: return None                  # squares = C's tile shape
        m0 = min(get(C_).sq); return C_, (m[0] - m0[0], m[1] - m0[1])                    # translation from squares
    def sq_geometry(sqsets, circs, ix):
        ids = [sq_circle(frozenset(q_), c_) for q_, c_ in zip(sqsets, circs)]
        if any(i_ is None for i_ in ids): return None
        tX = ids[ix][1]; rel = lambda t_: (t_[0] - tX[0], t_[1] - tX[1])
        com = set.intersection(*[verts_of(set(q_)) for q_ in sqsets])
        if len(com) != 1: return None
        (x_,) = tuple(com)
        sq4 = ((x_[0], x_[1]), (x_[0] - 1, x_[1]), (x_[0] - 1, x_[1] - 1), (x_[0], x_[1] - 1))
        two_ = [n for n, q_ in enumerate(sqsets) if sum(s_ in q_ for s_ in sq4) == 2]
        if len(two_) != 1: return None
        return (frozenset((C_, rel(t_)) for C_, t_ in ids), rel(x_), (ids[two_[0]][0], rel(ids[two_[0]][1])))
    def zeroT(key):
        return key[:3] + (frozenset((c_, (0, 0)) for c_, _ in key[3]), key[4], (key[5][0], (0, 0)))
    st = Counter(); fails = []; CLS = defaultdict(dict); SIGN = defaultdict(dict); ENUM = {}; GEO = {}
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdiam(Q.C): continue
        k = k_of(Q.C)
        vs, as_ = AO.vi0(Q); par = {P: (vs[m], as_[m]) for m, P in enumerate(Q.P)}
        def place(P, d2, sl):
            T = get(P); t = gs(ga(Q.D, d2), T.D); assert t[0] % 2 == 0 and t[1] % 2 == 0
            return tile(P, (t[0] // 2, t[1] // 2), sl, "unit" if P[0] == 1 else ("Q copy" if P == Q.C else "big parent"))
        X = tile(Q.C, (0, 0), (Fr(0), Fr(0)), "Q copy")
        insts = []
        for Pi, (vi, ai) in par.items():
            if Pi[0] == 0: continue
            for s in range(4):
                Y = tile(Q.C, rotv(s, vi, gi), F2(rotv(s, ai, mi)), "Q copy")
                Z = place(Pi, rotv(s, ga(vi, gi(vi)), gi), half(rotv(s, ga(ai, mi(ai)), mi)))
                insts.append((("T4", s, Q.P.index(Pi)), [X, Y, Z]))
                for Pj, (vj, aj) in par.items():
                    if Pj == Pi or Pj[0] == 0: continue
                    Yp = place(Pi, rotv(s, ga(vi, gi(vi)), gi), half(rotv(s, ga(ai, mi(ai)), mi)))
                    Zp = place(Pj, rotv(s, gs(vj, gi(vj)), gi), half(rotv(s, gs(aj, mi(aj)), mi)))
                    insts.append((("T5", s, Q.P.index(Pi), Q.P.index(Pj)), [X, Yp, Zp]))
        for kind, M in insts:
            inscope = (kind[0] == "T4" and kind[1] % 2 == 1) or (kind[0] == "T5" and kind[1] % 2 == 0)
            if not inscope: continue
            com = verts_of(M[0]["sq"]) & verts_of(M[1]["sq"]) & verts_of(M[2]["sq"])
            if len(com) != 1: continue
            (x,) = tuple(com)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [m for m in M if sum(s_ in m["sq"] for s_ in sq4) == 2]
            if len(two) != 1 or two[0]["C"][0] <= 1: continue
            ucase = "Q copy" if two[0]["C"] == Q.C else "big parent"
            # M79 (R27 FIX 8): GEOMETRIC key: (Q, kind, s, members {(circle, translation rel. to X)}, x rel. to X,
            # U (circle, translation)); X is the centre copy at translation (0, 0) here
            gkey = (Q.C, kind[0], kind[1], frozenset((m["C"], m["t"]) for m in M), x, (two[0]["C"], two[0]["t"]))
            geo = sq_geometry([m["sq"] for m in M], [m["C"] for m in M], 0)                     # M82: from the squares alone (X = M[0])
            if geo is None: st["NIT7 GEOMETRY NOT RECOVERABLE FROM SQUARES (!)"] += 1; fails.append(("no sq geometry", gkey))
            if MUTZERO: gkey = zeroT(gkey)
            if MUTWEAK: gkey = (Q.C, kind[0], kind[1], tuple(sorted(m["C"] for m in M)), two[0]["C"])
            # M81 (R27 NIT 6): ANY key seen twice is a failure, whatever its label
            if gkey in ENUM: st["COVERAGE KEY NOT INJECTIVE (!)"] += 1; fails.append(("dup key", gkey))
            if decode(gkey) != geo: st["COVERAGE KEY DOES NOT CARRY THE GEOMETRY (!)"] += 1; fails.append(("no left inverse", gkey))
            ENUM[gkey] = kind; GEO[gkey] = geo
            U = two[0]; others = [m for m in M if m is not U]
            s12 = [s_ for s_ in sq4 if s_ in U["sq"]]
            cur = U
            while True:
                own = [[p for p in pieces(cur) if s_ in p["sq"]] for s_ in s12]
                if any(len(o) != 1 for o in own): cur = None; break
                if own[0][0]["C"] == own[1][0]["C"] and own[0][0]["t"] == own[1][0]["t"]: cur = own[0][0]; continue
                break
            if cur is None: st["tower: no unique owner (!)"] += 1; fails.append((Q.C, kind)); continue
            st["post-Diamond splits checked"] += 1; st["splits, U = %s" % ucase] += 1
            FbU = Ffun(U["C"], U["t"]); FU = FbU[0]; gU = avg_grad(FU, sorted(U["sq"]))
            for i_, si in enumerate(s12):
                Si = own[i_][0]
                assert Si["C"][0] == 1
                outs = [ga(si, e) for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if ga(si, e) in sq4 and ga(si, e) not in U["sq"]]
                sp_ = outs[0]; e = gs(sp_, si); r = 2 if MUT else 1
                gS = avg_grad(FU, [si])
                slS = (U["sl"][0] + gS[0] - gU[0], U["sl"][1] + gS[1] - gU[1])
                W = [m for m in others if sp_ in m["sq"]][0]
                tgt_t = ga(Si["t"], e)
                if W["C"] == Si["C"] and W["t"] == tgt_t:
                    slP = W["sl"]; how = "unit member itself"; aP = []
                else:
                    pl = [p for p in pieces(W) if p["C"] == Si["C"] and p["t"] == tgt_t and sp_ in p["sq"]]
                    if not pl: st["partner not at depth <= 1 (!) [%s]" % ucase] += 1; fails.append((Q.C, kind, x)); continue
                    FbW = Ffun(W["C"], W["t"]); FW = FbW[0]; gW = avg_grad(FW, sorted(W["sq"]))
                    aP = [frame_a(FbW, q_) for q_ in sorted(pl[0]["sq"])]; gP = avg_grad(FW, sorted(pl[0]["sq"]))
                    slP = (W["sl"][0] + gP[0] - gW[0], W["sl"][1] + gP[1] - gW[1]); how = "level-1 unit piece of a %s" % W["kind"]
                want = Av(AC(Si["C"]), (r * e[0], r * e[1]))
                res = (slP[0] - slS[0] - want[0], slP[1] - slS[1] - want[1])
                good = res == (0, 0)
                st["U %s | SLOPE %s (%s): %s" % (ucase, kind[0] + (" s odd" if kind[1] % 2 else " s even"), how, "PASS" if good else "FAIL (!)")] += 1
                if not good: fails.append((Q.C, kind, x, res))
                anc = Q.C
                while anc[0] != 4: anc = [p for p in quads[anc].P if p[0] > 1][0]
                cls = (anc, kind, M.index(U), i_, k % 2, ucase)
                CLS[cls][k] = good
                SIGN[cls][k] = tuple([frame_a(FbU, si)] + aP)   # L1 sign-case variables (Annals-frame a) of S_i and P
    for kk, v in sorted(st.items()): print("#", kk, v)
    lift_ok = True; ncls = 0
    for cls, ks in sorted(CLS.items(), key=str):
        k3 = sorted(k for k in ks if k >= 3)
        okc = all(ks.values()) and (len(k3) >= 2 or not k3)
        ncls += 1; lift_ok &= okc
    print("# LIFTGATE: %d (pattern, child, parity) classes; each passes at every k and has >= 2 values k >= 3: %s" % (ncls, lift_ok))
    # SIGNGATE: per class, each L1 sign variable a(k) (k >= 3) is an affine function verified at every k, and its sign
    # case (a >= 0 or a <= -1) is constant for ALL k >= 3 (a(3) and the slope agree in sign)
    sign_ok = True
    for cls, d in SIGN.items():
        ks = sorted(k for k in d if k >= 3)
        if len(ks) < 2: continue
        for j in range(len(d[ks[0]])):
            k0, k1 = ks[0], ks[1]; b_ = Fr(d[k1][j] - d[k0][j], k1 - k0); a0 = d[k0][j] - b_ * k0
            if any(d[k][j] != a0 + b_ * k for k in ks): sign_ok = False; continue
            v3 = a0 + 3 * b_
            if not ((v3 >= 0 and b_ >= 0) or (v3 <= -1 and b_ <= 0)): sign_ok = False
    print("# SIGNGATE: every L1 sign variable affine in k and sign-stable for all k >= 3:", sign_ok)
    lift_ok &= sign_ok
    # COVERAGE (M76, orchestrator): every post-Diamond terminal that the junction chains produce (annals_ef4_trace's
    # chains, counted with multiplicity) is one of the enumerated (Q, kind, s, member circles, U circle) cases.
    import annals_ef4_trace as TR
    import annals_succ as S
    cov = Counter(); miss = Counter(); keyclash = set(); noinv = set(); nogeo = set()
    for q in TR.quads.values():
        if not (S.generic(q) or S.mirror(q)): continue
        for face in TR.bases(q):
            cur = (q.C, face)
            while True:
                combo, nxt, err = TR.info(*cur)
                if err or combo: break
                cur = nxt
            if not combo or combo[0] != "Diamond" or combo[5] != "U Diamond": continue
            qq = TR.quads[cur[0]]; Tm, META = TR.cfg(qq); src = dict(S.faces(qq))[cur[1]]
            def piece(n): C_, P_, t_ = META[n]; return (C_, (P_.D[0] + 2 * t_[0], P_.D[1] + 2 * t_[1]))
            (xx,) = tuple(set.intersection(*[verts_of(Tm[n]) for n in src]))
            kd, ix, D0, s_ = S.instance([piece(n) for n in src], TR.quads)
            sq4 = [(xx[0], xx[1]), (xx[0] - 1, xx[1]), (xx[0] - 1, xx[1] - 1), (xx[0], xx[1] - 1)]
            twoC = [META[n][0] for n in src if sum(s2 in Tm[n] for s2 in sq4) == 2][0]
            tX = META[src[ix]][2]
            rel = lambda t_: (t_[0] - tX[0], t_[1] - tX[1])
            twoN = [n for n in src if sum(s2 in Tm[n] for s2 in sq4) == 2][0]
            key = (D0, kd, s_, frozenset((META[n][0], rel(META[n][2])) for n in src), rel(xx), (META[twoN][0], rel(META[twoN][2])))
            geo_c = sq_geometry([Tm[n] for n in src], [META[n][0] for n in src], ix)                  # M82: from the squares alone
            if geo_c is None: nogeo.add((D0, cur)); continue
            if MUTZERO: key = zeroT(key)
            if MUTWEAK: key = (D0, kd, s_, tuple(sorted(META[n][0] for n in src)), twoC)
            if decode(key) != geo_c: noinv.add(key)
            # M81 (R27 NIT 6): the matched enumerated case must have the chain terminal's geometry (key -> geometry is a
            # function on BOTH sides), else one key stands for two geometries
            if key in ENUM and GEO[key] != geo_c: keyclash.add((key, geo_c)); continue
            role = "Q copy" if twoC == D0 else "big parent"
            (cov if key in ENUM else miss)["chain post-Diamond terminals, U = %s" % role] += 1
    for k_, v_ in sorted(cov.items()): print("# COVERAGE covered:", k_, v_)
    for k_, v_ in sorted(miss.items()): print("# COVERAGE NOT COVERED (!):", k_, v_)
    # injectivity of the key on the enumerated geometries: distinct geometries (member sets with positions) <-> keys
    # M81 (R27 NIT 6): injectivity holds by construction (the key carries the full relative geometry); the gate checks it:
    # one key per enumerated split (len(ENUM) == splits checked) and no key seen twice, whatever its label.
    geoms = {(k_[0], k_[3]) for k_ in ENUM}
    ndup = st.get("COVERAGE KEY NOT INJECTIVE (!)", 0)
    nninv = st.get("COVERAGE KEY DOES NOT CARRY THE GEOMETRY (!)", 0) + len(noinv)
    print("# COVERAGE key left inverse: decode(key) = (members with translations, x, U with translation) on every enumerated"
          " split and every chain terminal: %s (%d failures)" % (nninv == 0, nninv))
    nng = st.get("NIT7 GEOMETRY NOT RECOVERABLE FROM SQUARES (!)", 0) + len(nogeo)
    print("# NIT7 square geometry recovered on every enumerated split and chain terminal: %s (%d failures)" % (nng == 0, nng))
    inj = len(ENUM) == st["post-Diamond splits checked"] and ndup == 0 and not keyclash and nninv == 0 and nng == 0
    print("# COVERAGE key injective: %s (%d keys = %d splits checked required; %d keys seen twice; %d chain geometries"
          " matched to a key of another geometry; %d distinct (Q, member-geometry) pairs)"
          % (inj, len(ENUM), st["post-Diamond splits checked"], ndup, len(keyclash), len(geoms)))
    cov_ok = not miss and sum(cov.values()) > 0 and inj
    print("# COVERAGE: %d chain terminals (with multiplicity) map to %d distinct enumerated cases: %s" % (
        sum(cov.values()), len(ENUM), "PASS" if cov_ok else "FAIL"))
    nonvac = st["post-Diamond splits checked"] > 0 and ncls > 0 and cov_ok
    print("# non-vacuity:", nonvac, "(splits %d, classes %d)" % (st["post-Diamond splits checked"], ncls))
    ok = okL1 and lift_ok and nonvac and not fails
    print("# RESULT", "PASS" if ok else "FAIL (%d)" % len(fails))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
