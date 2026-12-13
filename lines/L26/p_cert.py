r"""L26: circle-wise certificate of L21's statement (P) (lines/L21/JC.md sec. 2.24), in L21's exact form
(orchestrator relay, 2026-12-13 20:03Z).

Engine: L21's f1_omega.py logic, using L27's boundary_check.world and corner_tower.ct_predict read-only, and L24's
builder. Changes are only for memory and coverage:
  * worlds are built only to the depth needed (level-1 subtiles of T0; the 7 root tiles of a circle's world);
  * per-(circle, position) results are cached;
  * a progress line is printed every 50 circles.

Omega(C), for generic C: over all generic C0 <= K, take every T0 vertex x whose 4 squares are owned by exactly three
distinct level-1 subtiles, each square by exactly one. A is the one owning 2 squares, and must be generic. Put
x_A = x - t_A. k is the UNIQUE neighbour index of T_{C_A}'s world whose tile owns the other two squares at x_A. A
non-unique k is recorded as a (W2) failure. Omega(C) = all (x_A, k) with C_A = C.

(P)(C), for each (x, k) in Omega(C) with s1, s2 the two squares of T_C at x:
  (i)  ct_predict gives the same (C_i, j, n, t) for s1 and s2, with c_i > 1;
  (ii) x_U = x - t, s'_m = s_m - t;
       generic C_i: T_{C_i} owns exactly s'_1, s'_2 at x_U; x_U is a two-tile point of T_{C_i}'s world (unique
                    k_U); and (x_U, k_U) in Omega(C_i). If C_i never occurs as an A in range: "out of Omega-range";
       Ford C_i:    s'_1, s'_2 lie in different level-1 subtiles of T_{C_i}. Also recorded: same / opposite label sign;
       Diamond C_i: s'_1, s'_2 lie in the same level-1 subtile (one-owner).
Extras requested:
  * Diamond continuation: after a one-owner Diamond step, follow the level-1 subtile V owning both squares and
    classify the next step (generic: two-tile point and membership in Omega; Ford: split; Diamond: one-owner again).
  * c4 = 0 centre towers: for every generic C0 with c4 = 0, the centre x has k = 2. With A either of the two subtiles
    owning two squares, the same data (x_A, k), and whether (x_A, k) is in Omega(C_A), are tested along with (P)'s
    step.
Additions (orchestrator, after L24's LAP 10.4, 4e06acc):
  * (B) base at every T0 junction, every kind of A: generic -> unique k (so (x, k) in Omega(C_A)); Ford -> x is a
    same-sign seam end of A; Diamond -> x is a pole (one-owner), not a tip;
  * the closure (ii) for generic C_i is reported in bands c_i <= K/4, K/2, 3K/4, K. "NOT in Omega" is a FAILURE only for
    c_i <= K/2. Above that it is reported as out of Omega-range, since Omega(C_i) is then built from few C0;
  * centres: A's kind breakdown.
Usage: python3 p_cert.py K     (needs lines/L21, lines/L24, lines/L27 next to lines/L26)
"""
import sys, os, time
from collections import Counter, defaultdict
_h = os.path.dirname(os.path.abspath(__file__))
for d in ("L27", "L24", "L21"): sys.path.insert(0, os.path.join(_h, "..", d))
from boundary_check import world, build_all, sqs_at, verts_of, ga, gs, AO
from corner_tower import ct_predict

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    print("built", len(quads), "circles, %.0fs" % (time.time() - t0), flush=True)
    st = Counter(); fails = []
    rootcache = {}
    def roots_of(C):
        """the 7 root tiles of C's world (canonical + the six left-lattice neighbours), as square sets."""
        if C not in rootcache:
            q = quads[C]
            rootcache[C] = [set(q.sq)] + [{ga(s, u) for s in q.sq} for (u, al, b) in q.nb]
        return rootcache[C]
    def world_dir(C, xY):
        R = roots_of(C)
        other = [s for s in sqs_at(xY) if s not in R[0]]
        return sorted({[j for j in range(1, 7) if s in R[j]][0] - 1 for s in other if any(s in R[j] for j in range(1, 7))})
    subcache = {}
    def level1(C):
        if C not in subcache:
            W = []; world(quads[C], (0, 0), (0, 0), 0, W, maxdepth=1)
            subcache[C] = [(p["sq"], p["lab"], p["C"], p["t"]) for p in W if p["pid"] == 0]
        return subcache[C]
    isgen = lambda C: C[0] > 1 and not fd.get(C, False)
    isford = lambda C: C[0] > 1 and fd.get(C, False) and any(p[0] == 0 for p in quads[C].P)
    # ---- Omega ----
    base = []; centres = []; fordone = []
    for n_, q in enumerate(sorted(quads.values(), key=lambda q: q.C[0])):
        if fd[q.C]: continue
        subs = level1(q.C)
        D0 = q.D
        cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i, sb in enumerate(subs) if s in sb[0]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            nid = len(set(ids))
            if nid == 2 and x == cent:
                for Ai in set(ids):
                    centres.append((q.C, x, subs[Ai], [s for s in sq4 if owners[s][0] == Ai]))
            if nid != 3: continue
            Ai = [i for i in set(ids) if ids.count(i) == 2][0]; A = subs[Ai]
            if not isgen(A[2]):
                CA = A[2]; sA = [gs(s, A[3]) for s in sq4 if owners[s][0] == Ai]
                if CA[0] <= 1: st["(B) A unit (impossible: a unit owns one square)"] += 1; continue
                subsA = level1(CA)
                own = [{i for i, sb in enumerate(subsA) if s in sb[0]} for s in sA]
                # L24 28bcd18 (B) clause, Ford and Diamond A: x_A is a two-tile point of A's world along v(line, A)
                # (Ford: the line parent's direction), and not a corner of A
                ksA = world_dir(CA, gs(x, A[3]))
                PA = quads[CA].P
                along = len(ksA) == 1 and PA[ksA[0] // 2][0] == 0
                corner = sum(1 for s in sqs_at(gs(x, A[3])) if s in quads[CA].sq) == 1
                st["(B') A %s: two-tile point along v(line, A): %s, corner of A: %s" % (
                    "Ford" if isford(CA) else "Diamond", along, corner)] += 1
                if isford(CA) and (not along or corner): fails.append(("B'", q.C, x, CA, ksA))
                if isford(CA):
                    if own[0] & own[1]:
                        st["(B) A Ford: one-owner at x (not split; the tower continues)"] += 1
                        fordone.append((CA, sA, subsA[list(own[0] & own[1])[0]]))
                    else:
                        sg = {subsA[list(own[0])[0]][1][1], subsA[list(own[1])[0]][1][1]}
                        ok = len(sg) == 1
                        st["(B) A Ford: split at x, %s-sign%s" % ("same" if ok else "opposite", "" if ok else " (FAIL)")] += 1
                        if not ok: fails.append(("B", q.C, x, CA, "opposite"))
                else:
                    ok = bool(own[0] & own[1])
                    st["(B) A Diamond: %s" % ("one-owner (pole, not a tip)" if ok else "split (a tip: FAIL)")] += 1
                    if ok: fordone.append((CA, sA, subsA[list(own[0] & own[1])[0]]))
                    if not ok: fails.append(("B", q.C, x, CA, "tip"))
                continue
            xA = gs(x, A[3])
            ks = world_dir(A[2], xA)
            if len(ks) != 1:
                st["(B) A generic: k NOT unique ((W2) FAIL)"] += 1; fails.append(("W2", q.C, x, A[2], ks)); continue
            st["(B) A generic: k unique, (x_A, k) in Omega(C_A) by definition"] += 1
            base.append((A[2], xA, ks[0], tuple(sorted(gs(s, A[3]) for s in sq4 if owners[s][0] == Ai))))
    Omega = defaultdict(set)
    for (C, xA, k, sqA) in base: Omega[C].add((xA, k, sqA))
    st["base cases"] = len(base)
    st["Omega points (distinct)"] = sum(len(v) for v in Omega.values())
    st["Omega circles"] = len(Omega)
    print("Omega built: %d base cases, %d points, %d circles, %.0fs" % (len(base), st["Omega points (distinct)"], len(Omega), time.time() - t0), flush=True)
    Ok = {C: {(x, k) for (x, k, s) in pts} for C, pts in Omega.items()}

    def step(C, x, k, sq2):
        """(P) step at (C, x, k) with T_C's two squares sq2. Returns the outcome key and continues Diamonds."""
        q = quads[C]
        preds = [ct_predict(quads, units, get, q, k, s) for s in sq2]
        if not all(preds) or len({p[3] for p in preds}) != 1 or preds[0][0] != preds[1][0]:
            return "(i) FAIL: no single string tile", None
        Ci, j, n, t = preds[0]
        if Ci[0] <= 1: return "(i) FAIL: c_i = 1", None
        xU = gs(x, t); sU = [gs(s, t) for s in sq2]
        if isgen(Ci):
            qU = quads[Ci]
            two = all(s in qU.sq for s in sU) and sum(1 for s in sqs_at(xU) if s in qU.sq) == 2
            ks = world_dir(Ci, xU)
            if not two or len(ks) != 1: return "generic: NOT a two-square two-tile point (FAIL)", None
            frac = Ci[0] / K
            band = "c_i <= K/4" if frac <= 0.25 else ("c_i <= K/2" if frac <= 0.5 else ("c_i <= 3K/4" if frac <= 0.75 else "c_i <= K"))
            if Ci not in Ok or (xU, ks[0]) not in Ok[Ci]:
                # not in Omega(C_i): a failure only well inside the range (c_i <= K/2); otherwise out of Omega-range
                if frac <= 0.5: return "generic: NOT in Omega(C_i), %s (FAIL)" % band, None
                return "generic: not in Omega(C_i), %s (out of Omega-range)" % band, None
            return "generic: in Omega(C_i), %s" % band, None
        subs = level1(Ci)
        own = [{i for i, sb in enumerate(subs) if s in sb[0]} for s in sU]
        if isford(Ci):
            if own[0] & own[1]: return "Ford: NOT split (FAIL)", None
            sg = {subs[list(own[0])[0]][1][1], subs[list(own[1])[0]][1][1]}
            return "Ford: split, %s-sign" % ("same" if len(sg) == 1 else "opposite"), None
        # Diamond
        com = own[0] & own[1]
        if not com: return "Diamond: split (FAIL: one-owner expected)", None
        return "Diamond: one-owner", (Ci, xU, sU, subs[list(com)[0]])

    def diamond_continue(Ci, xU, sU, V, depth=1):
        """follow a one-owner Diamond step into the subtile V owning both squares."""
        CV, tV = V[2], V[3]
        xV = gs(xU, tV); sV = [gs(s, tV) for s in sU]
        if CV[0] <= 1: return "unit"
        if isgen(CV):
            qV = quads[CV]
            two = all(s in qV.sq for s in sV) and sum(1 for s in sqs_at(xV) if s in qV.sq) == 2
            ks = world_dir(CV, xV)
            if not two or len(ks) != 1: return "generic V: not a two-square two-tile point"
            if CV not in Ok: return "generic V: out of Omega-range"
            return "generic V: in Omega" if (xV, ks[0]) in Ok[CV] else "generic V: NOT in Omega"
        subs = level1(CV)
        own = [{i for i, sb in enumerate(subs) if s in sb[0]} for s in sV]
        if isford(CV):
            if own[0] & own[1]: return "Ford V: not split"
            sg = {subs[list(own[0])[0]][1][1], subs[list(own[1])[0]][1][1]}
            return "Ford V: split, %s-sign" % ("same" if len(sg) == 1 else "opposite")
        com = own[0] & own[1]
        if not com: return "Diamond V: split"
        return "Diamond V -> " + diamond_continue(CV, xV, sV, subs[list(com)[0]], depth + 1)

    for (CA, sA, V) in fordone:
        # x_A is recovered from the squares: the common corner of the two squares
        xA = sorted(set(verts_of(set(sA[:1]))) & set(verts_of(set(sA[1:]))))
        xA = [v for v in xA if all(v in verts_of({s}) for s in sA)][0]
        st["(B) %s one-owner continuation: " % ("Ford" if isford(CA) else "Diamond") + diamond_continue(CA, xA, sA, V)] += 1
    done = 0
    for C in sorted(Omega, key=lambda C: C[0]):
        for (x, k, sqA) in sorted(Omega[C]):
            res, dia = step(C, x, k, list(sqA))
            st["(P) " + res] += 1
            if "FAIL" in res: fails.append(("P", C, x, k, res))
            if dia is not None:
                st["Diamond continuation: " + diamond_continue(*dia)] += 1
        done += 1
        if done % 50 == 0: print("  (P) checked %d / %d circles, %.0fs" % (done, len(Omega), time.time() - t0), flush=True)
    # ---- centres ----
    for (C0, x, A, sqs) in centres:
        CA = A[2]
        st["centre: A kind = %s" % ("generic" if isgen(CA) else ("Ford" if isford(CA) else ("unit" if CA[0] <= 1 else "Diamond")))] += 1
        if not isgen(CA):
            kind_ = "Ford" if isford(CA) else "Diamond/unit"
            st["centre: A not generic (%s)" % kind_] += 1
            if kind_ == "Ford":
                subsA = level1(CA); sA = [gs(s, A[3]) for s in sqs]
                own = [{i for i, sb in enumerate(subsA) if s in sb[0]} for s in sA]
                if own[0] & own[1]: st["centre: Ford A, NOT split at x (one-owner)"] += 1
                else:
                    sg = {subsA[list(own[0])[0]][1][1], subsA[list(own[1])[0]][1][1]}
                    st["centre: Ford A, split at x, %s-sign" % ("same" if len(sg) == 1 else "opposite")] += 1
            continue
        xA = gs(x, A[3]); ks = world_dir(CA, xA)
        if len(ks) != 1: st["centre: k not unique"] += 1; continue
        inO = CA in Ok and (xA, ks[0]) in Ok[CA]
        st["centre: (x_A, k) in Omega(C_A): %s" % inO] += 1
        res, dia = step(CA, xA, ks[0], [gs(s, A[3]) for s in sqs])
        st["centre (P)-step: " + res] += 1
        if dia is not None: st["centre Diamond continuation: " + diamond_continue(*dia)] += 1
    for k_ in sorted(st, key=str): print("  ", k_, st[k_])
    for f in fails[:20]: print("FAILURE", f)
    print("RESULT (P)", "PASS" if not fails else "FAIL", "| K =", K, "| time %.0fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
