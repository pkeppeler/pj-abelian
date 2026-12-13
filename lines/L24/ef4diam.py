# L24 (EF-4) at POST-DIAMOND Ford splits (R21 referee_22 sec. 6 question; LAP 14.9).
# For every Diamond Q (two unit parents) with c <= K, enumerate EVERY T4/T5 instance pattern of annals_succ.instance
# (all parent slots, s = 0..3; members placed exactly at the instance's centroid offsets) whose three members have a
# unique common vertex x and whose two-square member U at x is a Q COPY (a Diamond tile). For each such instance:
#   1. descend U's tower (the Def. 9.3 pieces holding both of U's squares at x) until the two squares lie in two
#      different pieces: record the split tile's circle (Lemma 10.4 predicts the c = 4 Ford tile, reached pole to pole),
#      x's type on U (pole / tip / other), and the two children's labels (same sign?);
#   2. (EF-4) partners: for i = 1, 2, s_i' = the outside square (not in U) edge-adjacent to s_i, e_i = s_i' - s_i,
#      r_i = side of S_i. The partner is the piece of circle C(S_i) at t(S_i) + r_i e_i. It must be an ACTUAL piece of the
#      hierarchy of one of the other two members (any depth) and own s_i'.
# Gates: non-vacuity (number of post-Diamond splits found > 0 and every split checked); mutant (partner circle replaced
# by the OTHER unit circle / the other child's circle) must fail somewhere. RESULT FAIL unless all gates pass.
# R25 fixes (referee_26 sec. 7.4): the two-square member may be a Q copy OR Q's big Diamond parent D_{k-1} (both
# classes reported); gates on unique tower descent and on every in-scope split being c = 4 same-sign.
# Usage: python3 ef4diam.py K [--mut-sign | --mut-rot | --mut-side]   (L23_DIR = lines/L23 at 8870f90, read-only)
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
K = int(sys.argv[1]); MUTS = set(sys.argv[2:]); sys.argv = [sys.argv[0], "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter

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
    def rot(s_, v):
        for _ in range(s_): v = gi(v)
        return v
    def tile(C, t):  # placed tile: (circle, translation, squares, label)
        return (C, t, {ga(s, t) for s in get(C).sq})
    def place(C, dcent, lab=None):
        P = get(C); t = gs(dcent, P.D); assert t[0] % 2 == 0 and t[1] % 2 == 0
        return tile(C, (t[0] // 2, t[1] // 2)) + (lab,)
    def pieces(T):   # level-1 Def. 9.3 pieces of a placed tile (units: none)
        C, t = T[0], T[1]
        if C[0] <= 1: return []
        return [(u["C"], ga(t, u["t"]), {ga(s, ga(t, u["t"])) for s in u["P"].sq}, u["lab"]) for u in get(C).subs if not u["deg"]]
    def hierarchy_has(T, C, t, s):  # is the piece of circle C at translation t (owning s) in T's hierarchy (incl. T)?
        stack = [T]
        while stack:
            X = stack.pop()
            if X[0] == C and X[1] == t and s in X[2]: return True
            if s in X[2]: stack.extend(pieces(X))
        return False
    st = Counter(); fails = []; mut_fail = 0; PROBE = Counter(); PAT = {}; TOWERFAIL = []; SPLITFAIL = []
    def role(Q, P):   # parent role in the Diamond quadruple: which unit (by slot index) or the Diamond/Ford parent
        return ("unit slot %d" % Q.P.index(P)) if P[0] == 1 else "big parent (slot %d)" % Q.P.index(P)
    def k_of(C):
        k = 1
        while 2 * k * (k + 1) < C[0]: k += 1
        return k
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdiam(Q.C): continue
        vs, _ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}
        X0 = tile(Q.C, (0, 0)) + (None,)
        insts = []
        for Pi, vi in par.items():
            if Pi[0] == 0: continue
            for s_ in range(4):
                insts.append((("T4", s_, role(Q, Pi)), [X0, tile(Q.C, rot(s_, vi)) + (None,), place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi)))))]))
                for Pj, vj in par.items():
                    if Pj == Pi or Pj[0] == 0: continue
                    insts.append((("T5", s_, role(Q, Pi), role(Q, Pj)), [X0, place(Pi, ga(Q.D, rot(s_, ga(vi, gi(vi))))), place(Pj, ga(Q.D, rot(s_, gs(vj, gi(vj)))))]))
        for kind, M in insts:
            com = verts_of(M[0][2]) & verts_of(M[1][2]) & verts_of(M[2][2])
            if len(com) != 1: continue
            (x,) = tuple(com)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [m for m in M if sum(s in m[2] for s in sq4) == 2]
            # two-square member: a Q copy, or Q's big Diamond parent D_{k-1} (R25 referee_26 sec. 7.4: 816 of the 1,760
            # chain cases at 1500 are of the second class, including every T5)
            if len(two) != 1 or not (two[0][0] == Q.C or (two[0][0] in Q.P and isdiam(two[0][0]))): continue
            mclass = "Q copy" if two[0][0] == Q.C else "big Diamond parent D_{k-1}"
            U = two[0]; others = [m for m in M if m is not U]
            s12 = [s for s in sq4 if s in U[2]]
            # descend the tower
            cur = U; depth = 0
            while True:
                ps = pieces(cur)
                own = [[p for p in ps if s in p[2]] for s in s12]
                if any(len(o) != 1 for o in own): st[("tower: not a unique owner",)] += 1; cur = None; break
                if own[0][0] is own[1][0] or (own[0][0][0] == own[1][0][0] and own[0][0][1] == own[1][0][1]):
                    cur = own[0][0]; depth += 1; continue
                break
            if cur is None: TOWERFAIL.append((Q.C, kind)); continue
            S1, S2 = own[0][0], own[1][0]
            k_split = cur[0][0]
            st[("post-Diamond split", "Q c", "12" if Q.C[0] == 12 else ">12", "kind", kind[0], "s parity", kind[1] % 2,
                "split tile c", k_split, "children same sign", S1[3][1] == S2[3][1])] += 1
            ok_all = True; mut_ok = True
            for Si, si in ((S1, s12[0]), (S2, s12[1])):
                outs = [ga(si, e) for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if ga(si, e) in sq4 and ga(si, e) not in U[2]]
                if len(outs) != 1: ok_all = False; continue
                sp = outs[0]; e = gs(sp, si)
                r = 1 if Si[0][0] == 1 else int(round(Si[0][0] ** 0.5))
                tgt_t = ga(Si[1], gk(r, e))
                # R25's partner-geometry mutants (must FAIL): --mut-sign (t - r e), --mut-rot (e rotated), --mut-side (2r)
                if "--mut-sign" in MUTS: tgt_t = gs(Si[1], gk(r, e))
                if "--mut-rot" in MUTS: tgt_t = ga(Si[1], gk(r, gi(e)))
                if "--mut-side" in MUTS: tgt_t = ga(Si[1], gk(2 * r, e))
                has = any(hierarchy_has(m, Si[0], tgt_t, sp) for m in others)
                # structure probe: which member owns s_i', its circle kind, and the depth of the partner below it
                Wl = [m for m in others if sp in m[2]]
                if len(Wl) == 1:
                    W = Wl[0]; dW = 0; curW = W
                    while curW[0] != Si[0] or curW[1] != tgt_t:
                        nx = [p for p in pieces(curW) if sp in p[2]]
                        if len(nx) != 1: dW = -1; break
                        curW = nx[0]; dW += 1
                    wk = "Q copy (D_k)" if W[0] == Q.C else ("unit" if W[0][0] == 1 else "parent D_{k-1}/Ford c=4")
                    PROBE[(kind[0], kind[1] % 2, "member owning s_i'", wk, "depth to partner", "k-1" if dW == (k_of(Q.C) - 1) else ("k" if dW == k_of(Q.C) else dW))] += 1
                ok_all &= has
                # mutant: the other child's circle at the same place (must fail when the two circles differ)
                Sother = S2 if Si is S1 else S1
                if Sother[0] != Si[0]:
                    mut_ok &= any(hierarchy_has(m, Sother[0], tgt_t, sp) for m in others)
            inscope = (kind[0] == "T4" and kind[1] % 2 == 1) or (kind[0] == "T5" and kind[1] % 2 == 0)
            if inscope:
                st[("in-scope split by two-square member class", mclass, kind[0])] += 1
                if not (k_split == 4 and S1[3][1] == S2[3][1]): SPLITFAIL.append((Q.C, kind))
            st[("scope (T4 odd s / T5 even s: the rows chains use, DT2(b))" if inscope else "OUT of scope (T4 even / T5 odd: never on a chain)",
                "split tile c = 4 and same sign", k_split == 4 and S1[3][1] == S2[3][1], "(EF-4) both partners exist", ok_all)] += 1
            if not inscope: continue
            anc = Q.C                     # chain id: follow the big (non-unit) parent down to the c = 4 Ford root
            while anc[0] != 4: anc = [p for p in quads[anc].P if p[0] > 1][0]
            chain = (anc, tuple(p[0] > 1 for p in Q.P))
            key = (chain, kind, mclass, tuple(sorted(sum(s in m[2] for s in sq4) for m in M)), M.index(U))
            PAT.setdefault(key, {})[k_of(Q.C)] = ok_all
            st[("(EF-4) both partners exist (actual pieces of the other members' hierarchies)", ok_all)] += 1
            if not mut_ok: mut_fail += 1
            if not ok_all and len(fails) < 8: fails.append((Q.C, kind, x))
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    for k_, v_ in sorted(PROBE.items(), key=str): print("  PROBE", k_, v_)
    for f in fails: print("  FAIL", f)
    nsplit = sum(v for k, v in st.items() if k[0].startswith("scope"))
    # LIFT (L23 10.12 style): every pattern must pass at every k in range, and patterns at k >= 3 must be seen at >= 2 k
    lift_ok = True
    for key, ks in sorted(PAT.items(), key=str):
        k3 = sorted(k for k in ks if k >= 3)
        okp = all(ks.values()) and (len(k3) >= 2 or not k3)
        lift_ok &= okp
        print("  PATTERN", key, "k values", sorted(ks), "all pass", all(ks.values()), "k>=3 count", len(k3))
    print("  LIFT: every pattern passes at every k, and each k>=3 pattern has >= 2 k values:", lift_ok)
    print("  GATE tower descent unique at every in-scope and out-of-scope instance: %s (%d failures)" % (not TOWERFAIL, len(TOWERFAIL)))
    print("  GATE every in-scope split is a c = 4 same-sign split: %s (%d failures)" % (not SPLITFAIL, len(SPLITFAIL)))
    gates = [nsplit > 0, mut_fail > 0, lift_ok, not TOWERFAIL, not SPLITFAIL]
    print("  GATES: non-vacuous (%d splits), mutant detected (%d): %s" % (nsplit, mut_fail, gates))
    _ok = not fails and all(gates) and st[("(EF-4) both partners exist (actual pieces of the other members' hierarchies)", True)] == nsplit
    print("RESULT", "PASS" if _ok else "FAIL")
    if not _ok: sys.exit(1)   # R25 NIT: exit 1 on FAIL

main()
