"""L27: certificate for CH (COMPARE.md 9.1) that follows the proof in CH.md step by step.

For every generic C0 <= K, every SG configuration (x in dT, T = T0, S a subtile owning some of T's squares at x,
exit y in N(x) \\ T(T)) we:
 1. classify x by the level-0 tiles owning its four squares: TWO tiles (T and T + v, direction i) or a TRIPLE point;
 2. pick the direction(s) the proof uses (CH.md sec. 2) and, for the relevant squares at x, the pieces of circle C_i
    (the parent of C0 in that direction) owning them: on T's side pieces of T, on the other side pieces of the
    neighbour. ASSERT: each relevant square has exactly one such piece; they are pairwise L* (same circle, lattice
    translation, Lemma 10.1 slope; units: a = A v);
 3. P1 = the piece owning a square of S at x: ASSERT it is in S's hierarchy; P2 = a piece containing y: ASSERT exists;
 4. ASSERT N_{S->P1}(x, y) = 0 (no same-sign Ford seam end of a level strictly above P1 on S's tower);
 5. sanity: G_{P1}(y) = G_{P2}(y) = g(y).
Relevant squares: direction with c_i > 1 -> all squares of the two tiles involved at x (Lemma S / 4.4 of L25);
c_i = 1 -> the squares bordering the seam path pi between the two tiles at x ((U') of L25).
Usage: python3 ch_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    st = Counter(); fails = []
    def Lstar(p, r):
        if p["C"] != r["C"]: return False
        v = gs(p["t"], r["t"]); da = gs(p["al"], r["al"])
        Gl = globs[p["C"]]
        if p["C"][0] == 1:
            zr, zi = Gl.unit; A = (1 + zr, zi, -zr)
        else:
            A = Gl.A; a_, b_ = Gl.coords(v)
            if a_.denominator != 1 or b_.denominator != 1: return False
        return (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1]) == (da[0], da[1])
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        W = full_world(q, (0, 0), (0, 0), 0)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        roots = [i for i, p in enumerate(W) if p["depth"] == 0]      # roots[0] = T, roots[1+k] = neighbour k
        top = {}
        for r in roots:
            stack = [r]
            while stack:
                i = stack.pop(); top[i] = r; stack += kids[i]
        def anc_chain(i):
            c = [i]
            while W[c[-1]]["pid"] is not None: c.append(W[c[-1]]["pid"])
            return c
        def Ncount(Si, Pi, x):
            ch = anc_chain(Pi)
            assert Si in ch
            levels = ch[ch.index(Si):0:-1] if False else ch[1:ch.index(Si) + 1]   # strict ancestors of P1 up to S
            cnt = 0
            for lvl in levels:
                p = W[lvl]
                if p["C"][0] <= 1 or not isford.get(p["C"], False): continue
                sq4 = [s for s in sqs_at(x) if s in p["sq"]]
                own = [frozenset(k for k in kids[lvl] if s in W[k]["sq"]) for s in sq4]
                labs = set().union(*own) if own else set()
                if len(labs) == 2 and all(len(o) == 1 for o in own):
                    if len({W[k]["lab"][1] for k in labs}) == 1: cnt += 1
            return cnt
        def owner_piece(root, s, C):
            c = [i for i, p in enumerate(W) if top[i] == root and p["C"] == C and s in p["sq"]]
            return c
        Vt = verts_of(q.sq)
        for x in Vt:
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            ys = [ga(x, d) for d in N4 if ga(x, d) not in Vt]
            if not ys or len(mine) == 4: continue
            lvl0 = {s: [r for r in roots if s in W[r]["sq"]] for s in sq4}
            assert all(len(v) == 1 for v in lvl0.values())
            lvl0 = {s: v[0] for s, v in lvl0.items()}
            others = sorted({lvl0[s] for s in sq4} - {roots[0]})
            kind = "two-tile %d-%d" % (len(mine), 4 - len(mine)) if len(others) == 1 else "triple, T owns %d" % len(mine)
            def direction(r): return roots.index(r) - 1
            def seam_squares(r):
                """squares at x bordering an edge at x that separates a T square from an r square"""
                out = set()
                for k in range(4):
                    a_, b_ = sq4[k], sq4[(k + 1) % 4]     # consecutive squares share an edge at x
                    if {lvl0[a_], lvl0[b_]} == {roots[0], r}: out |= {a_, b_}
                return out
            def try_dir(r, y):
                """chain from direction (T, r); returns (P1-candidates by square, piece containing y) or failure reason"""
                i = direction(r) // 2; Ci = q.P[i]
                if Ci[0] == 0: return None, "line direction"
                rel = [s for s in sq4 if lvl0[s] in (roots[0], r)] if Ci[0] > 1 else sorted(seam_squares(r))
                pcs = {}
                for s in rel:
                    o = owner_piece(lvl0[s], s, Ci)
                    if len(o) != 1: return None, "square without unique C_i piece"
                    pcs[s] = o[0]
                ids = list(set(pcs.values()))
                if not all(Lstar(W[a], W[b]) for a in ids for b in ids if a != b): return None, "not one L* class"
                P2 = [j for j in ids if y in verts_of(W[j]["sq"])]
                if not P2: return None, "y not covered"
                return (pcs, P2[0], Ci[0] > 1), "ok"
            for Si in kids[roots[0]]:
                S = W[Si]
                Ss = [s for s in mine if s in S["sq"]]
                if not Ss: continue
                for y in ys:
                    cands = others if len(others) == 1 else [r for r in others]
                    res = None; why = []
                    # proof order: two-tile: the one direction; triple: T owns 2 -> the non-unit direction among
                    # (T, r); T owns 1 -> a direction (T, r) whose chain covers y (CH.md sec. 2.3)
                    order = sorted(cands, key=lambda r: -q.P[direction(r) // 2][0])
                    for r in order:
                        out, w = try_dir(r, y)
                        why.append(w)
                        if out:
                            pcs, P2, nonunit = out
                            P1s = [pcs[s] for s in Ss if s in pcs]
                            P1s = [p for p in P1s if Si in anc_chain(p)]
                            if not P1s: why.append("P1 not in S's hierarchy"); continue
                            P1 = P1s[0]
                            Nn = Ncount(Si, P1, x)
                            ch_ = anc_chain(P1); lv = ch_[1:ch_.index(Si) + 1]
                            nF = sum(1 for l_ in lv if W[l_]["C"][0] > 1 and isford.get(W[l_]["C"], False))
                            nFs = 0
                            for l_ in lv:
                                if W[l_]["C"][0] > 1 and isford.get(W[l_]["C"], False):
                                    ow = {k for k in kids[l_] for s4 in sq4 if s4 in W[k]["sq"]}
                                    if len(ow) >= 2: nFs += 1
                            st[("N0 audit: Ford levels above P1", nF, "of them split at x", nFs, "depth of P1 below S", W[P1]["depth"] - S["depth"])] += 1
                            if Nn != 0: why.append("N = %d" % Nn); continue
                            assert Gp(globs, W[P1], y) == Gp(globs, W[P2], y) == g(y)
                            res = ("direction c_i %s" % (">1" if nonunit else "=1"), "first tried" if r == order[0] else "second")
                            if len(others) == 2:
                                nr = sum(1 for s4 in sq4 if lvl0[s4] == r)
                                ysq = [lvl0[s4] for s4 in sq4 if y in verts_of({s4})]
                                res += ("partner owns %d" % nr, "y between %s" % ("partner's squares" if all(o == r for o in ysq)
                                        else "partner and the third tile" if r in ysq else "the other two"), "failed first: %s" % why[0] if r != order[0] else "")
                            break
                    st[(kind, "CH via proof", res is not None) + (res or tuple(why))] += 1
                    if res is None and len(fails) < 8: fails.append((q.C, x, S["lab"], y, kind, why))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails: print("FAIL", f)
    print("configurations (S, y):", sum(v for k, v in st.items() if k[1] == "CH via proof"),
          "failures:", sum(v for k, v in st.items() if k[1] == "CH via proof" and k[2] is False))
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
