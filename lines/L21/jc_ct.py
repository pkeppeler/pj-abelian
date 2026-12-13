"""L21 jc_ct.py (JC.md sec. 2.21): L27's Lemma CT (CORNER.md sec. 6) closed-form corner tower, compared position by
position with the JC partner Q_i at every T0 junction (generic C0 <= K).
Uses L27's builders read-only (lines/L27/boundary_check.py: build_all, full_world; L24 l24common via it). The
functions string() and tile_at() and the level step are COPIED from lines/L27/corner_tower.py (nested there, not
importable); the only change is that the level step returns its predicted piece (circle, translation) instead of
only counting. For each junction x (A owns two squares, B and C one each) and each of B, C (call it B, square s0):
  - P = the split child of A's tower at x owning the square of A edge-adjacent to s0;
  - Q = the piece of B's hierarchy owning s0 that is lattice-related (Lemma 0 / Lemma 10.1 slope) to P;
  - CT chain for B: run the level step from B's canonical frame (x - t_B), accumulating translations, until a
    unit / Ford / Diamond circle; predicted pieces (circle, absolute translation);
  - check: (Q.C, Q.t) is on the predicted chain (or Q = B).
Usage: python3 jc_ct.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

UNIT_E = [(1, 0), (0, 1), (1, 1)]

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    # ---- copied from L27 corner_tower.py (read-only reuse) ----
    def canon(C):
        return get(C) if C[0] > 1 else (units.get(C) or AO.unit_quad(C))
    def edges(C):
        if C[0] == 1: base = UNIT_E
        else: base = list(AO.vi0(quads[C])[0])
        return base + [gk(-1, e) for e in base]
    def cr(u, v): return u[0] * v[1] - u[1] * v[0]
    def string(C, Am, Ap):
        d = gs(Ap, Am)
        E2 = [gk(2, e) for e in edges(C)]
        m = max(cr(d, e) for e in E2)
        es = [e for e in E2 if cr(d, e) == m][0]
        def D(P): return cr(d, gs(P, Am))
        def adm(P): return D(P) >= 0 and any(D(ga(P, e)) < 0 for e in E2)
        w = lambda P: cr(gs(P, Am), es)
        lo, hi = 0, w(Ap)
        seen = {Am}; stack = [Am]
        while stack:
            P = stack.pop()
            for e in E2:
                Q_ = ga(P, e)
                if Q_ in seen or not adm(Q_) or not (lo <= w(Q_) <= hi): continue
                seen.add(Q_); stack.append(Q_)
        path = sorted(seen, key=w)
        assert path[0] == Am and path[-1] == Ap
        return path
    def tile_at(C, Dc):
        qc = canon(C)
        dd = gs(Dc, qc.D)
        if dd[0] % 2 or dd[1] % 2: return None, None
        t = (dd[0] // 2, dd[1] // 2)
        return t, {ga(s, t) for s in qc.sq}
    def level(q, x, s0):
        W = full_world(q, (0, 0), (0, 0), 0)
        roots = [i for i, p in enumerate(W) if p["depth"] == 0]
        sq4 = sqs_at(x)
        own = {s: [r for r in roots if s in W[r]["sq"]][0] for s in sq4}
        adjsq = [s for s in sq4 if s != s0 and abs(s[0] - s0[0]) + abs(s[1] - s0[1]) == 1]
        dirs = sorted({roots.index(own[s]) - 1 for s in adjsq})
        preds = []
        for k in dirs:
            i = k // 2; Ci = q.P[i]
            if Ci[0] == 0: continue
            u = q.nb[k][0]
            Am = ga(q.D, gs(u, gi(u))); Ap = ga(q.D, ga(u, gi(u)))
            try: path = string(Ci, Am, Ap)
            except AssertionError: continue
            hit = [(j, t) for j, Dc in enumerate(path[1:-1], 1) for t, sqs in [tile_at(Ci, Dc)] if sqs and s0 in sqs]
            if len(hit) == 1: preds.append((Ci, hit[0][1]))
        return preds
    # ---- end of copied part ----
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        def desc(i):
            out = [i]
            for k in kids[i]: out += desc(k)
            return out
        subs = kids[0]
        def lattice_rel(p, r):
            if p["C"] != r["C"]: return False
            v = gs(p["t"], r["t"]); da = gs(p["al"], r["al"]); C = p["C"]
            if C[0] == 1:
                zr, zi = globs[C].unit; A_ = (1 + zr, zi, -zr)
            else:
                Gl = globs[C]; A_ = Gl.A
                a_, b_ = Gl.coords(v)
                if a_.denominator != 1 or b_.denominator != 1: return False
            Av = (A_[0] * v[0] + A_[1] * v[1], A_[1] * v[0] + A_[2] * v[1])
            return Av[0] == da[0] and Av[1] == da[1]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if len(set(ids)) != 3: continue
            Ai = [i for i in set(ids) if ids.count(i) == 2][0]
            sqA = [s for s in sq4 if owners[s][0] == Ai]
            DA = desc(Ai)
            split = [i for i in DA if W[i]["pid"] is not None and sum(s in W[i]["sq"] for s in sqA) == 1
                     and sum(s in W[W[i]["pid"]]["sq"] for s in sqA) == 2]
            for Bi in set(ids) - {Ai}:
                s0 = [s for s in sq4 if owners[s][0] == Bi][0]
                sA = [s for s in sqA if abs(s[0] - s0[0]) + abs(s[1] - s0[1]) == 1][0]
                P = [i for i in split if sA in W[i]["sq"]]
                if len(P) != 1: st[("split child count", len(P))] += 1; continue
                P = P[0]
                Qs = [i for i in desc(Bi) if s0 in W[i]["sq"] and lattice_rel(W[i], W[P])]
                if not Qs: st["no Q (JC partner) found"] += 1; ex.append((q.C, x, "noQ")); continue
                Q = W[Qs[0]]
                B = W[Bi]
                if Qs[0] == Bi: st["Q = B (no CT step needed)"] += 1; continue
                if B["C"][0] <= 1 or fd.get(B["C"], False):
                    anch = x in verts_of(Q["sq"]) and sum(1 for s in sqs_at(x) if s in Q["sq"]) == 1
                    st[("B not generic: CT n/a", "unit" if B["C"][0] <= 1 else ("Ford" if B["C"] in fd and any(c[0] == 0 for c in quads[B["C"]].P) else "FD"), "Q anchored at x (Fact 1 shape)", anch)] += 1; continue
                # CT chain from B's canonical frame
                qB = quads[B["C"]]; xB = gs(x, B["t"]); sB = gs(s0, B["t"]); tacc = B["t"]
                chain = []; cur = (qB, xB, sB)
                for _ in range(20):
                    preds = level(*cur)
                    if not preds: break
                    Ci, t = preds[0]
                    chain.append((Ci, ga(tacc, t)))
                    if Ci[0] == 1 or fd.get(Ci, False): break
                    tacc = ga(tacc, t); cur = (quads[Ci], gs(cur[1], t), gs(cur[2], t))
                DB = desc(Bi)
                actual = [[i for i in DB if W[i]["C"] == c and W[i]["t"] == t and s0 in W[i]["sq"]] for (c, t) in chain]
                st[("CT2: every predicted piece is an actual piece of B owning s0", all(actual))] += 1
                on = (Q["C"], Q["t"]) in chain
                pos = [k for k, c in enumerate(chain) if c == (Q["C"], Q["t"])]
                if on:
                    st[("Q on CT-predicted chain of B", "at CT level", pos[0] + 1, "chain length", len(chain))] += 1
                    continue
                last = chain[-1] if chain else None
                lastfd = last is not None and (last[0][0] == 1 or fd.get(last[0], False))
                below = bool(actual and actual[-1]) and Qs[0] in desc(actual[-1][0])
                # Fact 1 shape: Q is a square anchored at x (x a corner of Q)
                anch = x in verts_of(Q["sq"]) and sum(1 for s in sqs_at(x) if s in Q["sq"]) == 1
                st[("Q below the CT terminal piece", below, "terminal is unit/FD", lastfd, "Q anchored at x (Fact 1 shape)", anch)] += 1
                if not (below and lastfd) and len(ex) < 6: ex.append((q.C, x, B["C"], (Q["C"], Q["t"]), chain))
    out = ["jc_ct.py: K = %d, generic C0, T0 junctions" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    out += ["  mismatch: %s" % (e,) for e in ex]
    out.append("RESULT: " + ("PASS" if not ex else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "jc_ct_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
