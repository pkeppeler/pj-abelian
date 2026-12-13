# L24 copy of L21 r1_check.py (ae0587d) with a PROBE block (marked "PROBE (L24)"): boundary-path distances from x to
# the joints of its own direction. STEP 2 block (marked "STEP 2 (L24)"): each own-direction joint j at boundary distance 1
# from x is classified as a vertex of the parent-level tiling (X's level-1 tiling for base states and one-owner
# entries; the C_i string tiling, ct_tile_at footprints, after a generic step): owners of the 4 squares at j.
# Classification by footprints, overlaps kept (fixed after eeb18e6). STEP 3 block: j inside A's own level-1 tiling.
# Logs r1step2_300.log, r1step2_600.log (STEP2/STEP3 counts; NONEND = every joint not of END type; IRR = overlap cases). Run with L21_DIR set as in the _h line (a read-only worktree of L21 ae0587d).
"""L21 r1_check.py (JC.md sec. 2.32): direct certificate of (R1) by L27's rho/kappa construction (lines/L27/joints.py,
logic copied read-only: crossed faces of the C_i string along pi_u, rho(F) = common vertex of the three footprints).
For every GENERIC state (C, x, {s1, s2}) met on a (P) trace (base or intermediate, as in f1_omega2.py), with u the
world direction at x: check x not in the arc-end set A(C) (rho(F^0), rho(F^last) over the six directions) and x not
in J_u(C) = {rho(F) : F crossed for direction u}. Sets are computed from the string/face construction, not from the
owners of the actual squares. Also: is x a triple point of the C_i-level tiling (some rho) for ANY direction?
Base text of f1_omega2.py follows.
L21 f1_omega2.py (JC.md sec. 2.26): the full (P) engine, for certification (L26, to c = 1500).
Uses L27's builders and ct_predict read-only (lines/L27/boundary_check.py, corner_tower.py).

BASE. For every generic C0 <= K: every vertex x of T0 whose 4 squares are each owned by exactly one level-1 subtile
(full_world pid == 0), with 3 distinct owners (a k = 3 junction), and the c4 = 0 centre (x = D/2 when integral and
c4 = 0) if its 4 squares are owned by level-1 subtiles. A = each level-1 subtile owning EXACTLY 2 of the 4 squares.
State = (circle C, x, (s1, s2)) in the canonical frame of T_C (subtract A's translation t_A). Omega(C) = set of
(x, s1, s2) over base states (all circle types).

STEP from a state (C, x, (s1, s2)):
 - C generic: k = the unique neighbour index of T_C's world owning the other two squares at x (else: 'W2 fail');
   ct_predict(q_C, k, s) for s = s1, s2 must give the SAME (C_i, j, n, t) with c_i > 1 (else: 'generic FAIL');
   next state (C_i, x - t, (s1 - t, s2 - t)).                                       [clause G]
 - C Ford or Diamond: the level-1 subtiles of T_C owning s1, s2:
     same subtile S  -> one-owner, next state (C_S, x - t_S, ...)                     [clause D1 / F1]
     different       -> split (terminal); record the two subtile labels' signs.        [clause F2 / D2 = FAIL]
 - unit: stop ('unit reached' = FAIL for (P)).
(P) asserts: every trace from a base state ends in a Ford split with same-sign labels; Diamond never splits;
generic steps never fail; a Ford one-owner step occurs only at the base level (A itself); every intermediate state
whose circle occurs in Omega is in Omega (closure). The tower word (g/D/F per level) is reported; (P) predicts
words in g* D* F  union  F F (first F = A).
Usage: python3 f1_omega2.py K [--log]"""
import sys, os
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
from corner_tower import ct_predict, ct_string, ct_edges, ct_tile_at

PROBE = Counter(); CTX = []; STEP2 = Counter(); STEP3 = Counter(); OTHER = []; IRR = []
def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); fails = []
    WCACHE = {}
    def world(C):
        if C not in WCACHE: WCACHE[C] = full_world(quads[C], (0, 0), (0, 0), 0)
        return WCACHE[C]
    def ctype(C):
        if C[0] <= 1: return "U"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    JA = {}
    def jsets(C):
        if C in JA: return JA[C]
        q = quads[C]
        J = {}; A = set()
        for k in range(6):
            Ci = q.P[k // 2]
            if Ci[0] == 0: continue
            u = q.nb[k][0]
            Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
            R = ct_string(quads, Ci, Dm, Dp, q.C); S = ct_string(quads, Ci, Dp, Dm, q.C)
            E2 = [gk(2, e) for e in ct_edges(quads, Ci, q.C)]
            fp = {}
            def foot(Dc):
                if Dc not in fp: fp[Dc] = ct_tile_at(get, units, Ci, Dc)[1]
                return fp[Dc]
            Rset, Sset = set(R), set(S)
            rhos = []; rl = []
            for path, other in ((R, Sset), (S, Rset)):
                for X, Y in zip(path, path[1:]):
                    Z = [ga(X, e) for e in E2 if ga(X, e) in other and gs(Y, ga(X, e)) in E2]
                    if len(Z) != 1: continue
                    cv = verts_of(foot(X)) & verts_of(foot(Y)) & verts_of(foot(Z[0]))
                    if len(cv) != 1: continue
                    r = next(iter(cv)); rhos.append(r)
                    if path is R: rl.append(r)
            J[k] = set(rhos)
            if rhos: A.add(rhos[0])
            if rl: A.add(rl[-1])
        JA[C] = (J, A); return JA[C]
    base = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = world(q.C)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        cands = []
        for x in verts_of(q.sq):
            cands.append(("junction", x))
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0 and q.D[0] % 2 == 0 and q.D[1] % 2 == 0: cands.append(("centre", (q.D[0] // 2, q.D[1] // 2)))
        for kind, x in cands:
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if kind == "junction" and len(set(ids)) != 3: continue
            if kind == "centre" and x != (q.D[0] // 2, q.D[1] // 2): continue
            for Ai in set(ids):
                if ids.count(Ai) != 2: continue
                A = W[Ai]
                sq2 = tuple(sorted(gs(s, A["t"]) for s in sq4 if owners[s][0] == Ai))
                base.append((kind, A["C"], gs(x, A["t"]), sq2))
                CTX.append((q, W, x, Ai, [owners[s][0] for s in sq4], A["t"]))
    Omega = defaultdict(set)
    for kind, C, x, sq2 in base: Omega[C].add((x, sq2))
    st[("base states", tuple(Counter(b[0] for b in base).most_common()))] += 1
    for bi, (kind, C, x, sq2) in enumerate(base):
        word = ""; state = (C, x, sq2); lvl = 0; outcome = None
        ctx_ = (CTX[bi][1], CTX[bi][3], CTX[bi][5], "base (X level-1 tiling)")
        while True:
            C, x, sq2 = state; t_ = ctype(C); word += t_
            if lvl > 0 and C in Omega:
                st[("closure: intermediate state in Omega(C)", (x, sq2) in Omega[C], "type", t_)] += 1
                if (x, sq2) not in Omega[C] and len(fails) < 8: fails.append(("closure", C, x, sq2))
            elif lvl > 0:
                st[("closure: circle of intermediate state never a base A (out of Omega-range)", "type", t_)] += 1
            if t_ == "U": outcome = "FAIL unit reached"; break
            if t_ == "g":
                q = quads[C]; WY = world(C)
                roots = [i for i, p in enumerate(WY) if p["depth"] == 0]
                other = [s for s in sqs_at(x) if s not in sq2]
                ks = sorted({roots.index(r) - 1 for s in other for r in roots if s in WY[r]["sq"]})
                if len(ks) != 1: outcome = "FAIL W2 (not a two-tile point)"; break
                J, Aset = jsets(C)
                inA = x in Aset; inJ = x in J.get(ks[0], set()); anyJ = any(x in Jk for Jk in J.values())
                st[("R1: generic state", "x in arc ends", inA, "x in J_u (own direction)", inJ, "x in some J_u'", anyJ)] += 1
                # PROBE (L24): boundary-path distances from x to the joints of its own direction and to the arc ends
                bnd = set(interior_boundary(q.sq)[1])
                tgt = J.get(ks[0], set())
                seen_ = {x: 0}; fr_ = [x]; dists = []
                while fr_ and len(dists) < 2:
                    nf_ = []
                    for v_ in fr_:
                        for d_ in N4:
                            w_ = ga(v_, d_)
                            if w_ in bnd and w_ not in seen_:
                                seen_[w_] = seen_[v_] + 1; nf_.append(w_)
                                if w_ in tgt: dists.append(seen_[w_])
                    fr_ = nf_
                PROBE[("dist to nearest two joints of own direction", tuple(sorted(dists)[:2]), "lvl", lvl)] += 1
                # STEP 2 (L24): identify each own-direction joint at boundary distance 1 from x as a vertex of the
                # parent-level tiling (ctx_ = parent world, index of the tile, its translation; set on base and
                # one-owner entries, None after a generic step).
                if ctx_ is None:
                    STEP2[("ENTRY", "via generic step (no parent-level tiling)", "lvl", lvl)] += 1
                else:
                    WX, Ai, tA, how = ctx_
                    STEP2[("ENTRY", how, "lvl", lvl)] += 1
                    xX = ga(x, tA)
                    def own1(s_):
                        o_ = [i_ for i_, p_ in enumerate(WX) if p_["depth"] == WX[Ai]["depth"] and s_ in p_["sq"]]
                        if not o_: return "out"
                        if len(o_) > 1: return "overlap"
                        return o_[0]
                    labs = lambda o_: o_ if isinstance(o_, str) else str(WX[o_]["lab"])
                    ox = [own1(s_) for s_ in sqs_at(xX)]
                    nj1 = 0
                    for d_ in N4:
                        jA = ga(x, d_)
                        if jA not in tgt: continue
                        nj1 += 1
                        j = ga(jA, tA)
                        edge_sq = [s_ for s_ in sqs_at(xX) if s_ in sqs_at(j)]
                        eo = [own1(s_) for s_ in edge_sq]
                        if Ai not in eo or len(set(eo)) != 2:
                            typ = "edge x-j not on boundary of A"; Nn = None
                        else:
                            Nn = [o_ for o_ in eo if o_ != Ai][0]
                            oj = [own1(s_) for s_ in sqs_at(j)]
                            # (fixed after eeb18e6) classify by FOOTPRINTS, overlaps kept: fpA = # squares at j in A's
                            # footprint; tiles_j = every depth-1 tile whose footprint meets a square at j.
                            ownsets = [frozenset(i_ for i_, p_ in enumerate(WX) if p_["depth"] == WX[Ai]["depth"] and s_ in p_["sq"]) for s_ in sqs_at(j)]
                            fpA = sum(Ai in o_ for o_ in ownsets)
                            tiles_j = set().union(*ownsets)
                            ovl = any(len(o_) > 1 for o_ in ownsets)
                            shapeA = {1: "T_A convex corner", 2: "T_A straight" if (Ai in ownsets[0]) != (Ai in ownsets[2]) else "T_A pinch", 3: "T_A reflex corner"}.get(fpA, "fpA=%d" % fpA)
                            ovA = sum(Ai in o_ and len(o_) > 1 for o_ in ownsets)
                            if len(tiles_j) >= 3 or any(len(o_) == 0 for o_ in ownsets): xl = "END (>= 3 tiles or outside at j)"
                            else: xl = "corner of A|N (only A, N at j)"
                            typ = "%s | %s | overlap squares at j: %d (with A: %d)" % (xl, shapeA, sum(len(o_) > 1 for o_ in ownsets), ovA)
                            if ovl and len(IRR) < 40: IRR.append((how, lvl, C, x, d_, [sorted(str(WX[i_]["lab"]) for i_ in o_) for o_ in ownsets], "A=" + str(WX[Ai]["lab"])))
                        third = [o_ for o_ in ox if o_ != Ai and o_ != Nn]
                        dd = "along A|N, away from x"
                        key = ("TYPE", typ)
                        STEP2[key] += 1
                        STEP2[("TRIPLE (A, N, third)", labs(Ai), labs(Nn) if Nn is not None else "-", labs(third[0]) if third else "-", typ)] += 1
                        if not typ.startswith("END") and len(OTHER) < 100000:
                            OTHER.append((how, lvl, C, x, d_, labs(Ai), labs(Nn) if Nn is not None else "-", typ, [labs(own1(s_)) for s_ in sqs_at(j)]))
                        # STEP 3 (L24): locate j inside A's OWN level-1 tiling (frame of T_C, C = A's circle).
                        WA = world(C); subA = [i_ for i_, p_ in enumerate(WA) if p_["pid"] == 0]
                        SA = set(quads[C].sq)
                        osub = lambda s_: [i_ for i_ in subA if s_ in WA[i_]["sq"]]
                        jsq = [s_ for s_ in sqs_at(jA) if s_ in SA]
                        oj_ = [osub(s_) for s_ in jsq]
                        ox_ = [osub(s_) for s_ in sq2]
                        if any(len(o_) != 1 for o_ in oj_ + ox_):
                            g3 = ("irregular: A-square at j or x not owned by exactly one subtile of A", [len(o_) for o_ in oj_ + ox_])
                        else:
                            SJs = sorted({o_[0] for o_ in oj_}); SJ = SJs[0]; SX = sorted({o_[0] for o_ in ox_})
                            # seam ends of A's level-1 tiling on dT_A: boundary vertices whose T_A squares have >= 2 owners
                            def seam_end(v_):
                                ins_ = [s2_ for s2_ in sqs_at(v_) if s2_ in SA]
                                return 0 < len(ins_) < 4 and len({osub(s2_)[0] if len(osub(s2_)) == 1 else -1 for s2_ in ins_}) >= 2
                            # walk along dT_A from j AWAY from x, and from x away from j, to the nearest seam end
                            bndA = set(interior_boundary(quads[C].sq)[1])
                            def walk(v0_, prev_, cap_=12):
                                seen2 = {prev_, v0_}; fr2 = [v0_]; dd2 = 0
                                while fr2 and dd2 <= cap_:
                                    if any(seam_end(v_) for v_ in fr2): return dd2
                                    nf2 = []
                                    for v_ in fr2:
                                        for e_ in N4:
                                            w_ = ga(v_, e_)
                                            if w_ in bndA and w_ not in seen2 and sum(s2_ in SA for s2_ in sqs_at(v_) if s2_ in sqs_at(w_)) == 1:
                                                seen2.add(w_); nf2.append(w_)
                                    fr2 = nf2; dd2 += 1
                                return ">%d" % cap_
                            persist = (len(SJs) == 1 and SX == SJs)
                            g3 = (ctype(C), "A has %d square(s) at j; j-subtile(s) " % len(jsq) + ",".join(str(WA[i_]["lab"]) + ":" + ctype(WA[i_]["C"]) for i_ in SJs),
                                  "x-squares in j's subtile" if persist else ("x-squares split" if len(SX) == 2 else "x-squares in subtile " + str(WA[SX[0]]["lab"]) + (" (one of j's, owning %d of A's squares at j)" % sum(o_[0] == SX[0] for o_ in oj_) if SX[0] in SJs else " (not j's)")),
                                  "dist j->seam end (beyond j)", walk(jA, x), "dist x->seam end (beyond x)", walk(x, jA))
                        STEP3[(typ.split(" | ")[0][:6], typ.split(" | ")[1] if " | " in typ else "") + tuple(map(str, g3))] += 1
                        STEP3[("SUMMARY", typ.split(" | ")[0][:6], typ.split(" | ")[1] if " | " in typ else "", str(g3[0]), str(g3[2]) if len(g3) > 2 else "")] += 1
                    STEP2[("number of distance-1 own-direction joints", nj1)] += 1
                if (inA or inJ) and len(fails) < 8: fails.append(("R1", C, x, inA, inJ))
                preds = [ct_predict(quads, units, get, q, ks[0], s) for s in sq2]
                if not all(preds) or preds[0] != preds[1] or preds[0][0][0] <= 1:
                    outcome = "FAIL generic step (squares not in one c_i>1 string tile)"; break
                Ci, j, n, t = preds[0]
                # L24 step 2: parent-level tiling after a generic step = the C_i lattice tiles along and next to the
                # string (footprints by ct_tile_at, in T_Y's frame); A = the string tile P_j holding s1, s2.
                u_ = q.nb[ks[0]][0]
                Dm_ = ga(q.D, gs(u_, gi(u_))); Dp_ = ga(q.D, ga(u_, gi(u_)))
                path_ = ct_string(quads, Ci, Dm_, Dp_, q.C)
                E2_ = [gk(2, e) for e in ct_edges(quads, Ci, q.C)]
                Dcs_ = list(path_) + sorted({ga(P_, e_) for P_ in path_ for e_ in E2_} - set(path_))
                WS = []
                for ii_, Dc_ in enumerate(Dcs_):
                    tt_, fp_ = ct_tile_at(get, units, Ci, Dc_)
                    if fp_ is None: continue
                    WS.append({"sq": fp_, "depth": 1, "lab": ("string P%d" % ii_) if ii_ < len(path_) else "off-string", "t": tt_})
                Ai_ = [ii_ for ii_, p_ in enumerate(WS) if p_["t"] == t and all(s_ in p_["sq"] for s_ in sq2)]
                ctx_ = (WS, Ai_[0], t, "generic step (C_i string tiling)") if len(Ai_) == 1 else None
                if ctx_ is None: STEP2[("generic-step entry: string tile of s1,s2 not identified",)] += 1
                state = (Ci, gs(x, t), tuple(sorted(gs(s, t) for s in sq2))); lvl += 1; continue
            WY = world(C)
            k1 = [i for i, p in enumerate(WY) if p["pid"] == 0]
            own = [[i for i in k1 if s in WY[i]["sq"]] for s in sq2]
            common = set(own[0]) & set(own[1])
            if common:
                S = WY[sorted(common)[0]]
                if t_ == "F" and lvl > 0: st[("Ford one-owner step below the base level",)] += 1; outcome_note = True
                ctx_ = (WY, sorted(common)[0], S["t"], "one-owner step from " + t_)
                state = (S["C"], gs(x, S["t"]), tuple(sorted(gs(s, S["t"]) for s in sq2))); lvl += 1; continue
            if t_ == "D": outcome = "FAIL Diamond split"; break
            sg = sorted(WY[o[0]]["lab"][1] for o in own)
            outcome = "Ford split, same-sign labels" if sg[0] == sg[1] else "FAIL Ford split, opposite-sign labels"
            break
        st[(kind, "outcome", outcome)] += 1
        st[(kind, "word", word)] += 1
        if outcome.startswith("FAIL") and len(fails) < 8: fails.append((kind, base and C, x, sq2, word, outcome))
    out = ["r1_check.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    out += ["  fail: %s" % (f,) for f in fails]
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "r1_check_%d.log" % K), "w").write("\n".join(out) + "\n")

def _p():
    for k_, v_ in sorted(PROBE.items(), key=str): print("PROBE", v_, k_)
    for k_, v_ in sorted(STEP2.items(), key=str): print("STEP2", v_, k_)
    for k_, v_ in sorted(STEP3.items(), key=str): print("STEP3", v_, k_)
    for o_ in IRR: print("IRR", o_)
    for o_ in OTHER: print("NONEND", o_)
import atexit; atexit.register(_p)
if __name__ == "__main__":
    main()
