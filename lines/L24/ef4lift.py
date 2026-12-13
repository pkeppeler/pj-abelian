# L24 LAP 14.9: the all-k lift of post-Diamond (EF-4), by z3 over k (SEP-style margins in closed form).
# Inputs [proved/cited]: along a Diamond chain every member placement is affine in k (L23 10.12 AFF + linear instance
# offsets); a Diamond tile D_m is the odd L1 ball of radius m about its centroid vertex (L23 9.7/10.12 SHAPE; checked
# here for every Diamond to K: `shape` gate); units are single squares.
# For every in-scope pattern (T4 odd s / T5 even s, U a Q copy; key as in ef4diam.py) seen at k = 3..kmax:
#   1. fit every member's centre (doubled) / unit square, x, U's two squares, and both partners' squares as affine
#      functions of k from k = 3, 4 and VERIFY the fit at every k in range (else FAIL);
#   (A1) all positions are taken RELATIVE TO Q's centroid (AFF's statement); C1-C3 are translation-invariant.
#   2. z3, for all integers k >= 3:
#      (C1) ownership at x(k): for each of the 4 squares at x(k) and each member, membership equals the pattern's
#           recorded bit (U owns s_1, s_2; the others one each);
#      (C2) uniqueness: no vertex p != x(k) is a vertex of all three members;
#      (C3) [A2: sent to z3] the partner OBJECT (a fixed unit member, or a fixed-label depth-1 unit piece of a fixed
#           member, looked up by label at every k and fitted independently of s_i') has square = s_i'(k); s_i' is
#           edge-adjacent to s_i; s_i in U, s_i' not in U; s_i' in the partner's member. Mutant: partner shifted -> sat;
#   3. gates: non-vacuity (each encoding without the negated claim is SAT at some k >= 3); MUTANT: x shifted by one unit
#      -> (C1) must become SAT (fail) for every pattern. RESULT FAIL unless every check passes.
# Circle labels: S_i's circles come from Lemma 10.4's pole-to-pole descent (fixed T_1 layout, constant along the
# chain) and the partner's circle is a fixed slot/label; both are recorded per pattern and checked constant over k.
# R25 (referee_26 sec. 7.4): both two-square member classes, a Q copy and Q's big Diamond parent D_{k-1}.
# Usage: python3 ef4lift.py K   (L23_DIR = lines/L23 at 8870f90)
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
K = int(sys.argv[1]); sys.argv = [sys.argv[0], "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter, defaultdict
import z3

def main():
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
    def k_of(C):
        k = 1
        while 2 * k * (k + 1) < C[0]: k += 1
        return k
    def rot(s_, v):
        for _ in range(s_): v = gi(v)
        return v
    st = Counter()
    # shape gate: every Diamond (and c = 4) tile is the odd L1 ball of radius k about D/2
    for Q in quads.values():
        if not (isdiam(Q.C) or Q.C[0] == 4): continue
        k = k_of(Q.C); c = Q.D
        B = {(x, y) for x in range(c[0] // 2 - k - 1, c[0] // 2 + k + 1) for y in range(c[1] // 2 - k - 1, c[1] // 2 + k + 1)
             if abs(2 * x + 1 - c[0]) + abs(2 * y + 1 - c[1]) <= 2 * k}
        st[("shape gate: tile = odd L1 ball(k) about D/2", B == set(Q.sq) and c[0] % 2 == 0 and c[1] % 2 == 0)] += 1
    def tile(C, t): return (C, t, {ga(s, t) for s in get(C).sq})
    def place(C, dc):
        P = get(C); t = gs(dc, P.D); return tile(C, (t[0] // 2, t[1] // 2))
    def desc(T):    # ("D", r, doubled centre) or ("U", square)
        C, t, S = T
        if C[0] == 1: return ("U", next(iter(S)))
        P = get(C); return ("D", k_of(C), (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    def pieces(T):
        C, t, S = T[0], T[1], T[2]
        if C[0] <= 1: return []
        return [(u["C"], ga(t, u["t"]), {ga(s, ga(t, u["t"])) for s in u["P"].sq}, u["lab"]) for u in get(C).subs if not u["deg"]]
    REC = defaultdict(dict)
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdiam(Q.C): continue
        k = k_of(Q.C)
        if k < 3: continue
        vs, _ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}
        role = lambda P: ("unit slot %d" % Q.P.index(P)) if P[0] == 1 else "big parent (slot %d)" % Q.P.index(P)
        X0 = tile(Q.C, (0, 0)); insts = []
        for Pi, vi in par.items():
            for s_ in range(4):
                if s_ % 2 == 1:
                    insts.append((("T4", s_, role(Pi)), [X0, tile(Q.C, rot(s_, vi)), place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi)))))]))
                else:
                    for Pj, vj in par.items():
                        if Pj == Pi: continue
                        insts.append((("T5", s_, role(Pi), role(Pj)), [X0, place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi))))), place(Pj, ga(Q.D, rot(s_, gs(vj, gi(vj)))))]))
        anc = Q.C
        while anc[0] != 4: anc = [p for p in quads[anc].P if p[0] > 1][0]
        chain = (anc, tuple(p[0] > 1 for p in Q.P))
        for kind, M in insts:
            com = verts_of(M[0][2]) & verts_of(M[1][2]) & verts_of(M[2][2])
            if len(com) != 1: continue
            (x,) = tuple(com)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [i for i, m in enumerate(M) if sum(s in m[2] for s in sq4) == 2]
            if len(two) != 1 or not (M[two[0]][0] == Q.C or (M[two[0]][0] in Q.P and isdiam(M[two[0]][0]))): continue
            mclass = "Q copy" if M[two[0]][0] == Q.C else "big Diamond parent D_{k-1}"
            ui = two[0]; U = M[ui]
            bits = tuple(tuple(s in m[2] for s in sq4) for m in M)
            s12 = [s for s in sq4 if s in U[2]]
            # tower to the split (Lemma 10.4) and partners
            cur = U
            while True:
                ps = pieces(cur); own = [[p for p in ps if s in p[2]] for s in s12]
                if any(len(o) != 1 for o in own): break
                if own[0][0][0] == own[1][0][0] and own[0][0][1] == own[1][0][1]: cur = own[0][0]; continue
                break
            S1, S2 = own[0][0], own[1][0]
            parts = []
            for Si, si in ((S1, s12[0]), (S2, s12[1])):
                sp = [ga(si, e) for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if ga(si, e) in sq4 and ga(si, e) not in U[2]][0]
                found = None
                for mi, m in enumerate(M):
                    if mi == ui: continue
                    if m[0] == Si[0] and sp in m[2]: found = ("member", mi, Si[0]); break
                    for p in pieces(m):
                        if p[0] == Si[0] and sp in p[2]: found = ("depth-1 piece of member", mi, Si[0], p[3]); break
                    if found: break
                parts.append((si, sp, found))
            key = (chain, kind, mclass, ui, bits)
            # A1 (R25 referee_26 8.1): record every position RELATIVE TO Q's centroid cQ = Q.D/2 (even, shape gate); AFF gives
            # exactly these relative positions as affine in k, and C1/C2/C3 are translation-invariant.
            cQ = (Q.D[0] // 2, Q.D[1] // 2)
            rel = lambda p: (p[0] - cQ[0], p[1] - cQ[1])
            def rdesc(T):
                d_ = desc(T)
                return ("U", rel(d_[1])) if d_[0] == "U" else ("D", d_[1], (d_[2][0] - Q.D[0], d_[2][1] - Q.D[1]))
            # A2: each member's depth-1 UNIT pieces, keyed by (circle, label), positions relative to cQ: the partner object is
            # looked up by its label at every k, independently of s_i'
            upcs = [{(p[0], p[3]): rel(next(iter(p[2]))) for p in pieces(m) if p[0][0] == 1} for m in M]
            REC[key][k] = dict(members=[rdesc(m) for m in M], x=rel(x), s12=[rel(q) for q in s12],
                               parts=[(rel(a_), rel(b_), f_) for (a_, b_, f_) in parts], upcs=upcs,
                               labels=(S1[0], S2[0], S1[3], S2[3]))
    # ---- lift ----
    kv = z3.Int("k")
    def aff(vals):   # vals: {k: int} -> (a, b) with v = a + b k, verified on all k, else None
        ks = sorted(vals); k0, k1 = ks[0], ks[1]
        b = vals[k1] - vals[k0]
        if b % (k1 - k0): return None
        b //= (k1 - k0); a = vals[k0] - b * k0
        return (a, b) if all(vals[k] == a + b * k for k in ks) else None
    def A(ab): return ab[0] + ab[1] * kv
    allok = True; mut_all = True; nonvac_all = True; npat = 0; mut3_all = True
    for key, byk in sorted(REC.items(), key=str):
        ks = sorted(byk)
        if len(ks) < 3: st[("pattern with < 3 values of k >= 3 (cannot fit and verify)",)] += 1; allok = False; continue
        npat += 1
        r0 = byk[ks[0]]
        # constancy of discrete data
        const = all(byk[k]["labels"][:2] == r0["labels"][:2] and [m[0] for m in byk[k]["members"]] == [m[0] for m in r0["members"]]
                    and [p[2] for p in byk[k]["parts"]] == [p[2] for p in r0["parts"]] for k in ks)
        st[("discrete data constant over k (circle labels of S_i, partner identity, member kinds)", const)] += 1
        allok &= const
        # affine fits
        fits = {}; okfit = True
        def fit(name, f):
            nonlocal okfit
            for c in (0, 1):
                ab = aff({k: f(byk[k])[c] for k in ks})
                if ab is None: okfit = False; return
                fits[(name, c)] = ab
        fit("x", lambda R: R["x"])
        for j in range(3):
            if r0["members"][j][0] == "D":
                fit("m%d" % j, lambda R, j=j: R["members"][j][2])
                rr = aff({k: byk[k]["members"][j][1] for k in ks}); okfit &= rr is not None; fits[("r%d" % j,)] = rr
            else:
                fit("m%d" % j, lambda R, j=j: R["members"][j][1])
        for i in (0, 1):
            fit("s%d" % i, lambda R, i=i: R["s12"][i]); fit("sp%d" % i, lambda R, i=i: R["parts"][i][1])
        st[("affine fits verified at every k in range", okfit)] += 1
        if not okfit: allok = False; continue
        X = (A(fits[("x", 0)]), A(fits[("x", 1)]))
        def inmem(j, a, b):   # square (a, b) in member j (z3 expr)
            if r0["members"][j][0] == "D":
                c0, c1 = A(fits[("m%d" % j, 0)]), A(fits[("m%d" % j, 1)]); r = A(fits[("r%d" % j,)])
                d0, d1 = 2 * a + 1 - c0, 2 * b + 1 - c1
                return z3.If(d0 >= 0, d0, -d0) + z3.If(d1 >= 0, d1, -d1) <= 2 * r
            return z3.And(a == A(fits[("m%d" % j, 0)]), b == A(fits[("m%d" % j, 1)]))
        def sq4(p): return [(p[0], p[1]), (p[0] - 1, p[1]), (p[0] - 1, p[1] - 1), (p[0], p[1] - 1)]
        bits = key[4]
        C1 = z3.And([inmem(j, s[0], s[1]) == bits[j][i] for j in range(3) for i, s in enumerate(sq4(X))])
        px, py = z3.Ints("px py")
        isv = lambda j: z3.Or([inmem(j, s[0], s[1]) for s in sq4((px, py))])
        C2 = z3.Not(z3.And(z3.Or(px != X[0], py != X[1]), isv(0), isv(1), isv(2)))
        # C3 (A2, sent to z3): for i = 1, 2 the PARTNER OBJECT's square P_i(k) (the fixed member unit, or the fixed-label
        # depth-1 unit piece of the fixed member, looked up by label at every k and fitted independently) equals s_i'(k),
        # s_i' is edge-adjacent to s_i, s_i is in U and s_i' is not, and s_i' lies in the partner's member.
        C3l = []; Pf = {}
        for i in (0, 1):
            f_ = r0["parts"][i][2]
            if f_ is None: okfit = False; break
            if f_[0] == "member":
                Pf[i] = (A(fits[("m%d" % f_[1], 0)]), A(fits[("m%d" % f_[1], 1)]))
            else:
                lab_ = (f_[2], f_[3])
                if not all(lab_ in byk[k]["upcs"][f_[1]] for k in ks): okfit = False; break
                for c in (0, 1):
                    ab = aff({k: byk[k]["upcs"][f_[1]][lab_][c] for k in ks})
                    if ab is None: okfit = False; break
                    fits[("P%d" % i, c)] = ab
                Pf[i] = (A(fits[("P%d" % i, 0)]), A(fits[("P%d" % i, 1)]))
            sp_ = (A(fits[("sp%d" % i, 0)]), A(fits[("sp%d" % i, 1)])); si_ = (A(fits[("s%d" % i, 0)]), A(fits[("s%d" % i, 1)]))
            dx_, dy_ = sp_[0] - si_[0], sp_[1] - si_[1]
            C3l.append(z3.And(Pf[i][0] == sp_[0], Pf[i][1] == sp_[1],
                              z3.If(dx_ >= 0, dx_, -dx_) + z3.If(dy_ >= 0, dy_, -dy_) == 1,
                              inmem(key[3], si_[0], si_[1]), z3.Not(inmem(key[3], sp_[0], sp_[1])), inmem(f_[1], sp_[0], sp_[1])))
        if not okfit or len(C3l) != 2: st[("C3 partner fit failed",)] += 1; allok = False; continue
        C3 = z3.And(C3l)
        res = []
        for nm, cl in (("C1", C1), ("C2", C2), ("C3", C3)):
            sv = z3.Solver(); sv.add(kv >= 3); sv.add(z3.Not(cl))
            r_ = sv.check(); res.append(r_ == z3.unsat)
            sv2 = z3.Solver(); sv2.add(kv >= 3); sv2.add(cl); nonvac = sv2.check() == z3.sat; nonvac_all &= nonvac
        # C2 is universally quantified over (px, py): unsat of (k >= 3, not C2) proves it for all p and k
        st[("pattern", key[2], "C1 ownership at x(k) for all k >= 3", res[0], "C2 x(k) unique common vertex for all k >= 3", res[1], "C3 partner object owns s_i' for all k >= 3", res[2])] += 1
        # MUTANT for C3: partner object shifted by (1, 0) -> must be sat
        C3m = z3.And([z3.And(Pf[i][0] + 1 == A(fits[("sp%d" % i, 0)]), Pf[i][1] == A(fits[("sp%d" % i, 1)])) for i in (0, 1)])
        sv = z3.Solver(); sv.add(kv >= 3); sv.add(z3.Not(C3m)); mut3_all &= sv.check() == z3.sat
        allok &= all(res)
        # MUTANT: x shifted by (1, 0): C1 must fail (sat)
        Xm = (X[0] + 1, X[1])
        C1m = z3.And([inmem(j, s[0], s[1]) == bits[j][i] for j in range(3) for i, s in enumerate(sq4(Xm))])
        sv = z3.Solver(); sv.add(kv >= 3); sv.add(z3.Not(C1m)); mut = sv.check() == z3.sat
        mut_all &= mut
    for k_, v_ in sorted(st.items(), key=str): print(" ", k_, v_)
    shape_ok = all(k_[1] for k_ in st if k_[0].startswith("shape gate"))
    print("  GATES: patterns %d; shape %s; non-vacuity %s; mutant (x shifted) detected in every pattern %s; C3 mutant (partner shifted) detected in every pattern %s" % (npat, shape_ok, nonvac_all, mut_all, mut3_all))
    _ok = allok and npat > 0 and shape_ok and nonvac_all and mut_all and mut3_all
    print("RESULT", "PASS" if _ok else "FAIL")
    if not _ok: sys.exit(1)   # R25 NIT: exit 1 on FAIL

main()
