"""L26 copy of lines/L21/f1_ef4.py with memory-only changes (marked "L26"): an LRU cap on world(), no caching in the
base loop, one C0 world at a time. Logic and output are unchanged (checked: identical to L21's f1_ef4_300.log).
The original OOM-killed at K = 1500 in a 16 GB container (14 GB RSS).
"""
"""L21 f1_ef4.py (JC.md sec. 2.27): (EF-4), the partner clause of JC, on top of the (P) engine f1_omega2.py.
At the terminal state of each (P) trace (a Ford piece U with x a same-sign seam end, split children S_1, S_2 owning
s_1, s_2), with the absolute placement of U in C0's frame tracked along the descent: for each i, s_i' = the outside
square edge-adjacent to s_i at x, e = s_i' - s_i, r = side of S_i (sqrt c for Ford circles, 1 for units); the
predicted partner is the piece of circle C(S_i) translated by t_abs(S_i) + r e. (EF-4) holds at i if C0's world
(full_world of T0) contains a piece with exactly that circle and translation, owning s_i', lattice-related to S_i
(translation in the lattice, slope difference = A v). Junctions: both i; centre: at least one i.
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
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
from corner_tower import ct_predict

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); fails = []
    from collections import OrderedDict
    WCACHE = OrderedDict()
    def world(C):
        # L26 memory change: LRU cache of at most 3 worlds (was unbounded)
        if C in WCACHE: WCACHE.move_to_end(C); return WCACHE[C]
        WCACHE[C] = full_world(quads[C], (0, 0), (0, 0), 0)
        if len(WCACHE) > 3: WCACHE.popitem(last=False)
        return WCACHE[C]
    def ctype(C):
        if C[0] <= 1: return "U"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    base = []
    for _m, q in enumerate(sorted(quads.values(), key=lambda q: q.C[0])):
        if _m % 100 == 0: print("  [L26 progress, stderr] base loop circle %d, c = %d, maxrss %d MB" % (_m, q.C[0], __import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss // 1024), file=sys.stderr, flush=True)
        if fd[q.C]: continue
        W = full_world(quads[q.C], (0, 0), (0, 0), 0)  # L26 memory change: not cached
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
                base.append((kind, A["C"], gs(x, A["t"]), sq2, q.C, A["t"]))
    Omega = defaultdict(set)
    for kind, C, x, sq2, C0, tA in base: Omega[C].add((x, sq2))
    W0C = {}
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
    st[("base states", tuple(Counter(b[0] for b in base).most_common()))] += 1
    import resource
    def _rss(tag): print("  [L26 progress, stderr] %s, maxrss %d MB" % (tag, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024), file=sys.stderr, flush=True)
    _rss("base built: %d entries" % len(base))
    for _n, (kind, C, x, sq2, C0, tA) in enumerate(base):
        if _n % 200 == 0: _rss("trace %d / %d, C0 = %s" % (_n, len(base), (C0,)))
        word = ""; state = (C, x, sq2); lvl = 0; outcome = None; tabs = tA
        if C0 not in W0C: W0C.clear(); W0C[C0] = full_world(quads[C0], (0, 0), (0, 0), 0)  # L26: keep only the current C0
        W0 = W0C[C0]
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
                preds = [ct_predict(quads, units, get, q, ks[0], s) for s in sq2]
                if not all(preds) or preds[0] != preds[1] or preds[0][0][0] <= 1:
                    outcome = "FAIL generic step (squares not in one c_i>1 string tile)"; break
                Ci, j, n, t = preds[0]
                state = (Ci, gs(x, t), tuple(sorted(gs(s, t) for s in sq2))); lvl += 1; tabs = ga(tabs, t); continue
            WY = world(C)
            k1 = [i for i, p in enumerate(WY) if p["pid"] == 0]
            own = [[i for i in k1 if s in WY[i]["sq"]] for s in sq2]
            common = set(own[0]) & set(own[1])
            if common:
                S = WY[sorted(common)[0]]
                if t_ == "F" and lvl > 0: st[("Ford one-owner step below the base level",)] += 1; outcome_note = True
                state = (S["C"], gs(x, S["t"]), tuple(sorted(gs(s, S["t"]) for s in sq2))); lvl += 1; tabs = ga(tabs, S["t"]); continue
            if t_ == "D": outcome = "FAIL Diamond split"; break
            sg = sorted(WY[o[0]]["lab"][1] for o in own)
            outcome = "Ford split, same-sign labels" if sg[0] == sg[1] else "FAIL Ford split, opposite-sign labels"
            import math
            hits = []
            for m, s_ in enumerate(sq2):
                Si = WY[own[m][0]]
                xa = ga(x, tabs); sa = ga(s_, tabs)
                outs = [z for z in sqs_at(xa) if z not in [ga(z2, tabs) for z2 in sq2] and abs(z[0] - sa[0]) + abs(z[1] - sa[1]) == 1]
                so = outs[0]; e = gs(so, sa)
                r = math.isqrt(Si["C"][0]) if Si["C"][0] > 1 else 1
                tP = ga(tabs, Si["t"]); tQ = ga(tP, gk(r, e))
                Pabs = [p for p in W0 if p["C"] == Si["C"] and p["t"] == tP and sa in p["sq"]]
                Qabs = [p for p in W0 if p["C"] == Si["C"] and p["t"] == tQ and so in p["sq"]]
                ok = bool(Pabs) and bool(Qabs) and lattice_rel(Qabs[0], Pabs[0])
                hits.append(ok)
            st[(kind, "EF-4 partners actual and Lemma-0 related", tuple(hits) if kind == "centre" else all(hits))] += 1
            if kind == "junction" and not all(hits) and len(fails) < 8: fails.append(("EF-4", C0, xa, hits))
            if kind == "centre" and not any(hits) and len(fails) < 8: fails.append(("EF-4 centre", C0, xa, hits))
            break
        st[(kind, "outcome", outcome)] += 1
        st[(kind, "word", word)] += 1
        if outcome.startswith("FAIL") and len(fails) < 8: fails.append((kind, base and C, x, sq2, word, outcome))
    out = ["f1_ef4.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    out += ["  fail: %s" % (f,) for f in fails]
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "f1_ef4_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
