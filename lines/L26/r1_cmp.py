r"""L26: independent second check of L21's (R1) avoidance clause (lines/L21/JC.md secs. 2.31, 2.32), as stated there:

  for every generic state (C, x, u) on a (P) trace (the base A and every intermediate generic level),
      x not in A(C)          (the arc-end set, 12 points),
      x not in J_u(C)        (the joint set of u, the direction at x),
      x not in J_u'(C)       for any of the six directions u'.

Independence. L21's r1_check builds A(C) and J_u(C) from L27's string/face construction (footprints of the C_i
string, rho = the common vertex of three footprints). This script does NOT use footprints, faces, rho or kappa for
these sets. It builds them from the ACTUAL owners, through L27's two characterisations (JOINTS.md secs. 2, 3):
  (b) A(C) = the vertices of dT at which >= 3 of the 7 root tiles of C's world (T and its six neighbours) meet;
  (a) J_u(C) = the vertices of pi_u = T cap (T + u) at which T's squares, or T+u's squares, lie in >= 2 distinct
      C_i pieces of the Def. 9.3 hierarchy (C_i = the parent of direction u), plus pi_u's two endpoints.
The owners are read from the subtile hierarchy (l24common's q.subs, descended only where it meets dT), at every
depth. So the check holds the trace points against owner data, not against the kappa tables, and it relies on
L27 (a), (b) [proved given L25 Lemma S / UPRIME / (PA)] for the identification with L21's sets.

Traces. They are generated as in p_cert.py (L21's (P), sec. 2.24, with ct_predict for the level step), but each
tower is followed to its end:
  * base: every T0 junction (three level-1 subtiles, one square each, A owns two) for generic C0 <= K;
  * generic level (C, x, k): ct_predict -> U = (C_i, t). Generic C_i: the next state is (C_i, x - t, k_U).
    Ford C_i: a split ends the tower. Diamond C_i (or a Ford one-owner): continue into the level-1 subtile V
    owning both squares;
  * non-generic A (Ford one-owner, Diamond pole) and the c4 = 0 centres are continued the same way.
Each generic state met is tested; counts are given with multiplicity (one per trace visit) and distinct.

Extra checks:
  * the C_i piece of the hierarchy owning x's two squares equals ct_predict's U (circle and translation);
  * |A(C)| and the two endpoints of each pi_u (sanity);
  * non-vacuity control: on the same circles, the two-square two-tile boundary vertices that DO lie in J_u.
Usage: python3 p_cert-style, from a tree with lines/L21, L24, L27 next to lines/L26:  python3 r1_cmp.py K
"""
import sys, os, time
from collections import Counter, defaultdict
_h = os.path.dirname(os.path.abspath(__file__))
for d in ("L27", "L24", "L21"): sys.path.insert(0, os.path.join(_h, "..", d))
from boundary_check import world, build_all, sqs_at, verts_of, ga, gs
from corner_tower import ct_predict


def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    print("built", len(quads), "circles, %.0fs" % (time.time() - t0), flush=True)
    st = Counter(); fails = []
    isgen = lambda C: C[0] > 1 and not fd.get(C, False)
    isford = lambda C: C[0] > 1 and fd.get(C, False) and any(p[0] == 0 for p in quads[C].P)

    rootcache = {}
    def roots_of(C):
        if C not in rootcache:
            q = quads[C]
            rootcache[C] = [set(q.sq)] + [{ga(s, u) for s in q.sq} for (u, al, b) in q.nb]
        return rootcache[C]
    def root_of(C, s):
        R = roots_of(C)
        r = [j for j in range(7) if s in R[j]]
        return r[0] if len(r) == 1 else None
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

    # ---------- owner-based sets (independent of footprints / rho / kappa) ----------
    setcache = {}
    def owner_sets(C):
        """returns (Aset, J, ends, chains) for generic C in T_C's frame. J[k] = owner-based joint set of direction k."""
        if C in setcache: return setcache[C]
        q = quads[C]; T = set(q.sq)
        bverts = {x for s in T for x in verts_of({s}) if not all(z in T for z in sqs_at(x))}
        bsq = {s for x in bverts for s in sqs_at(x) if s in T}
        chains = {s: [] for s in bsq}            # s -> [(circle, translation), ...] outermost first
        def rec(qq, Tr):
            if qq.kind != "gen": return
            for u in qq.subs:
                if u["deg"]: continue
                t = ga(Tr, u["t"])
                # u["sq"] is the subtile's footprint in the parent's frame; absolute = + Tr (as in world())
                hit = [s for s in bsq if gs(s, Tr) in u["sq"]] if len(u["sq"]) > len(bsq) else \
                      [ga(s, Tr) for s in u["sq"] if ga(s, Tr) in bsq]
                if not hit: continue
                for s in hit: chains[s].append((u["C"], t))
                rec(u["P"], t)
        rec(q, (0, 0))
        Aset = set()
        for x in bverts:
            rs = [root_of(C, s) for s in sqs_at(x)]
            if None in rs: st["SANITY: square at dT not in exactly one root tile"] += 1; continue
            if len(set(rs)) >= 3: Aset.add(x)
        J = {}; ends = {}
        for k in range(6):
            u = q.nb[k][0]; Ci = q.P[k // 2]
            Tn = roots_of(C)[k + 1]
            pi = sorted(x for x in bverts if any(s in Tn for s in sqs_at(x)))
            def own(s, side):
                s0 = s if side == 0 else gs(s, u)
                if Ci[0] == 1:
                    # unit strings: every string tile is one unit square (PA_1), so the owner is the square itself
                    st["owner (c_i = 1): unit piece %s in the hierarchy chain" % (
                        "present" if any(p[0][0] == 1 for p in chains.get(s0, [])) else "absent")] += 1
                    return ("unit", s)
                c = [p for p in chains.get(s0, []) if p[0] == Ci]
                if not c: return None
                return c[0] if side == 0 else (c[0][0], ga(c[0][1], u))
            Jk = set(); e = [x for x in pi if x in Aset]
            for x in pi:
                oT = {own(s, 0) for s in sqs_at(x) if s in T}
                oN = {own(s, 1) for s in sqs_at(x) if s in Tn}
                if None in oT or None in oN:
                    st["owner: a square of pi_u has no C_i piece (c_i = %s)" % ("1" if Ci[0] == 1 else ">1")] += 1
                    oT.discard(None); oN.discard(None)
                if len(oT) >= 2 or len(oN) >= 2: Jk.add(x)
            Jk |= set(e)
            J[k] = Jk; ends[k] = e
        setcache[C] = (Aset, J, ends, chains)
        st["SANITY: |A(C)| = %d" % len(Aset)] += 1
        for k in range(6): st["SANITY: pi_u has %d endpoints (triple points)" % len(ends[k])] += 1
        return setcache[C]

    # ---------- traces ----------
    seen = Counter()
    def test_state(C, x, k, sq2, via):
        Aset, J, ends, chains = owner_sets(C)
        inA = x in Aset; inJ = x in J[k]; inAny = any(x in J[kk] for kk in range(6))
        st["(R1) state [%s]" % via] += 1
        seen[(C, x, k)] += 1
        if inA: st["(R1) FAIL: x in A(C)"] += 1; fails.append(("A", C, x, k))
        if inJ: st["(R1) FAIL: x in J_u(C), own direction"] += 1; fails.append(("J", C, x, k))
        if inAny and not inJ: st["(R1) FAIL: x in J_u'(C), other direction"] += 1; fails.append(("J'", C, x, k))
        return chains

    def gen_level(C, x, k, sq2, via, depth):
        chains = test_state(C, x, k, sq2, via)
        q = quads[C]
        preds = [ct_predict(quads, units, get, q, k, s) for s in sq2]
        if not all(preds) or len({p[3] for p in preds}) != 1 or preds[0][0] != preds[1][0]:
            st["trace end: (i) FAIL, no single string tile"] += 1; fails.append(("i", C, x, k)); return
        Ci, j, n, t = preds[0]
        # cross-check: the C_i piece of the hierarchy owning both squares is ct_predict's U
        hc = [{p for p in chains.get(s, []) if p[0] == Ci} for s in sq2]
        if hc[0] == hc[1] == {(Ci, t)}: st["xcheck: hierarchy C_i piece at x = ct_predict U"] += 1
        else: st["xcheck: hierarchy C_i piece at x != ct_predict U (FAIL)"] += 1; fails.append(("U", C, x, k, hc, t))
        if Ci[0] <= 1: st["trace end: c_i = 1 (FAIL)"] += 1; fails.append(("c1", C, x, k)); return
        xU = gs(x, t); sU = [gs(s, t) for s in sq2]
        enter(Ci, xU, sU, "generic level", depth + 1)

    def enter(C, x, s2, via, depth):
        """T_C owns s2 (two squares at x). Dispatch on C's kind."""
        if C[0] <= 1: st["trace end: unit"] += 1; return
        if isgen(C):
            qC = quads[C]
            two = all(s in qC.sq for s in s2) and sum(1 for s in sqs_at(x) if s in qC.sq) == 2
            ks = world_dir(C, x)
            if not two or len(ks) != 1:
                st["trace end: generic, not a two-square two-tile point (FAIL)"] += 1; fails.append(("W2", C, x)); return
            st["generic depth %d" % depth] += 1
            gen_level(C, x, ks[0], s2, via, depth); return
        subs = level1(C)
        own = [{i for i, sb in enumerate(subs) if s in sb[0]} for s in s2]
        com = own[0] & own[1]
        if isford(C) and not com: st["trace end: Ford split"] += 1; return
        if not com: st["trace end: Diamond split (FAIL)"] += 1; fails.append(("D", C, x)); return
        V = subs[list(com)[0]]
        enter(V[2], gs(x, V[3]), [gs(s, V[3]) for s in s2],
              "after %s one-owner" % ("Ford" if isford(C) else "Diamond"), depth + 1)

    n0 = 0
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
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
                    A = subs[Ai]; st["base: c4 = 0 centre, A %s" % ("generic" if isgen(A[2]) else "non-generic")] += 1
                    enter(A[2], gs(x, A[3]), [gs(s, A[3]) for s in sq4 if owners[s][0] == Ai], "base (centre)", 0)
            if nid != 3: continue
            Ai = [i for i in set(ids) if ids.count(i) == 2][0]; A = subs[Ai]
            st["base: T0 junction, A %s" % ("generic" if isgen(A[2]) else "non-generic")] += 1
            enter(A[2], gs(x, A[3]), [gs(s, A[3]) for s in sq4 if owners[s][0] == Ai],
                  "base A" if isgen(A[2]) else "base, after non-generic A", 0)
        n0 += 1
        if n0 % 100 == 0: print("  traced %d C0, %d circles with sets, %.0fs" % (n0, len(setcache), time.time() - t0), flush=True)

    # ---------- non-vacuity control on the same circles ----------
    for C, (Aset, J, ends, chains) in setcache.items():
        q = quads[C]
        for k in range(6):
            Tn = roots_of(C)[k + 1]
            for x in J[k]:
                if x in Aset: continue
                if sum(1 for s in sqs_at(x) if s in q.sq) == 2 and len(world_dir(C, x)) == 1:
                    st["control: two-square two-tile vertex of dT in J_u (a joint)"] += 1
    st["(R1) generic states, distinct (C, x, u)"] = len(seen)
    st["circles with owner-based sets"] = len(setcache)
    for key in sorted(st): print("  ", key, st[key])
    for f in fails[:20]: print("   FAIL", f)
    print("RESULT (R1) %s | K = %d | states %d (distinct %d) | time %.0fs" % (
        "PASS" if not fails else "FAIL (%d)" % len(fails), K, sum(seen.values()), len(seen), time.time() - t0))


if __name__ == "__main__":
    main()
