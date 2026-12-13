# L24 (R1-base) step 2b. Are all joints rho(F) and arc ends of a generic C corners of T_C?
# For every generic C <= K (fd[C] False, c > 1), compute J_u(C) (six directions) and A(C) exactly as in L21 r1_check.py
# (ae0587d; jsets copied verbatim from the L24 copy r1probe.py), and classify each point r by the pattern of
# T_C-membership of its four squares: 0, 1, 2-adjacent ("straight boundary point"), 2-diagonal, 3, 4.
# Claim tested: no point of J_u(C) or A(C) is a straight boundary point. A base junction x (A owns exactly 2 of the
# 4 squares, the other two by two distinct subtiles) is a straight boundary point of T_A whenever A's two squares
# are adjacent; the base states are classified too.
# Run with L21_DIR set (read-only worktree of L21 ae0587d). Usage: python3 jcorner.py K
import sys, os
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from corner_tower import ct_predict, ct_string, ct_edges, ct_tile_at
from collections import Counter

def pattern(r, S):
    m = [s in S for s in sqs_at(r)]          # NE, NW, SW, SE
    n = sum(m)
    if n == 2: return "2-adjacent (straight)" if m[0] == m[1] or m[1] == m[2] else "2-diagonal"
    return str(n)

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); bad = []
    for C, q in sorted(quads.items()):
        if C[0] <= 1 or fd.get(C, False): continue
        S = set(q.sq)
        J = {}; A = set()
        for k in range(6):
            Ci = q.P[k // 2]
            if Ci[0] == 0: continue
            u = q.nb[k][0]
            Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
            R = ct_string(quads, Ci, Dm, Dp, q.C); Sg = ct_string(quads, Ci, Dp, Dm, q.C)
            E2 = [gk(2, e) for e in ct_edges(quads, Ci, q.C)]
            fp = {}
            def foot(Dc):
                if Dc not in fp: fp[Dc] = ct_tile_at(get, units, Ci, Dc)[1]
                return fp[Dc]
            Rset, Sset = set(R), set(Sg)
            rhos = []; rl = []
            for path, other in ((R, Sset), (Sg, Rset)):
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
        st[("generic circles",)] += 1
        for k, Jk in J.items():
            for r in Jk:
                p = pattern(r, S); st[("joint", p)] += 1
                if p.startswith("2-adj") and len(bad) < 20: bad.append(("joint", C, k, r))
        # adjacency test: straight boundary neighbours of a convex-corner joint of direction k, in J_k or not
        for k, Jk in J.items():
            for r in Jk:
                if pattern(r, S) != "1": continue
                for d in N4:
                    w = ga(r, d)
                    es = [s for s in sqs_at(r) if s in sqs_at(w)]
                    if sum(s in S for s in es) != 1: continue          # edge r-w not on the boundary of T_C
                    pw = pattern(w, S)
                    st[("nbr of convex-corner joint along boundary", pw, "in same J_k", w in Jk, "in A(C)", w in A)] += 1
        # intrinsic test: every straight boundary point w whose two outside squares lie in ONE world neighbour k(w):
        # is w in J_{k(w)}?  (R1-base would follow from "never" plus x being such a point, W2 being already checked.)
        WY = full_world(q, (0, 0), (0, 0), 0)
        roots = [i for i, p in enumerate(WY) if p["depth"] == 0]
        bpts = set(v for s_ in S for v in verts_of([s_]))
        subC = [i_ for i_, p_ in enumerate(WY) if p_["pid"] == 0]
        osub = lambda s_: [i_ for i_ in subC if s_ in WY[i_]["sq"]]
        def seam_end(v_):
            ins_ = [s2_ for s2_ in sqs_at(v_) if s2_ in S]
            return len({tuple(osub(s2_)) for s2_ in ins_}) >= 2
        for w in bpts:
            if pattern(w, S) != "2-adjacent (straight)": continue
            out = [s_ for s_ in sqs_at(w) if s_ not in S]
            kw = sorted({roots.index(r_) - 1 for s_ in out for r_ in roots if s_ in WY[r_]["sq"]})
            if len(kw) != 1: st[("straight point, outside squares not in one neighbour", len(kw))] += 1; continue
            st[("straight two-tile point w: w in J_{k(w)}", w in J.get(kw[0], set()), "w in A(C)", w in A)] += 1
            Jw = J.get(kw[0], set())
            cc = [ga(w, d) for d in N4 if pattern(ga(w, d), S) == "1" and sum(s_ in S for s_ in sqs_at(w) if s_ in sqs_at(ga(w, d))) == 1]
            st[("straight two-tile w, #adjacent convex corners", len(cc), "#of them in J_{k(w)}", sum(c_ in Jw for c_ in cc), "w in J_{k(w)}", w in Jw)] += 1
            # germ test (step 3): w straight, c an adjacent convex corner in J_{k(w)}, neither w nor c a seam end of
            # T_C's level-1 tiling (and c's square in the subtile holding w's two squares).
            for c_ in cc:
                if c_ not in Jw: continue
                sub_c = osub([s_ for s_ in sqs_at(c_) if s_ in S][0]); sub_w = {tuple(osub(s_)) for s_ in sqs_at(w) if s_ in S}
                same = len(sub_w) == 1 and tuple(sub_c) in sub_w
                st[("GERM: convex-corner joint c in J_{k(w)}, straight nbr w", "w seam end", seam_end(w), "c seam end", seam_end(c_), "c,w squares in one subtile", same, "w in J_{k(w)}", w in Jw)] += 1

        for r in A:
            p = pattern(r, S); st[("arc end", p)] += 1
            if p.startswith("2-adj") and len(bad) < 20: bad.append(("arc end", C, r))
    for k, v in sorted(st.items(), key=str): print(" ", k, v)
    for b in bad: print("  straight:", b)
    print("RESULT (candidate claim: no joint or arc end is a straight boundary point):", "holds" if not bad else "REFUTED (expected; see LAP 14.1)")

main()
