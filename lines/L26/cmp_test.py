"""L26 test 1: the simplest comparison / maximum-principle arguments, tested on the real odometers.

Uses L24's builder (lines/L24/l24common.py, on L23's literal Annals construction) for g = g_{C0} and the subtile
global extensions G_S. Generic C0 only (FD circles are base cases). Notation as in lines/L24/LAP.md sec. 1.
U = the unknown points of T0 (k >= 3, and the centre when it lies in W); U + Lambda = their lattice translates.

Tests (all counts are per (C0, S) or per point):
  N1 SUPERHARM  D_S = G_S - g. Sign of Lap D_S on int T0 minus T(S).  (Is D_S superharmonic there?)
  N2 RECUR      burning test for s = 2 + Lap f on a box:
                 (a) f = g_C for every circle C <= K (the pattern P_C), box = T_C grown by its diameter;
                 (b) f = g on int T0 minus U, and on int T0 (incl. U).
  N3 MT0-RED    the max-principle reduction of MT0: values of D_S on dT0 and at U; max D_S on T0.
  N4 SUPERLEVEL at each junction x (k = 3; A = the subtile owning two squares, y the neighbour outside T(A)),
                u = G_A - g. The 4-connected component Y of y in {u >= 1} inside a box of margin MARG around T0:
                finite (does not reach the box edge)?, which U + Lambda points it contains, |Y|.
                Lemma C (lines/L16/NOTES.md sec. 4.4) predicts: every finite component of {u >= 1} that avoids
                U + Lambda would contradict recurrence of G_A + Lap g <= 1, so none exists.
Usage: python3 cmp_test.py K [MARG=6]
"""
import sys, os, time
from collections import Counter, deque
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *

def burn(Y, s):
    """burning algorithm on finite Y (sink = complement). Returns the unburnt set (a forbidden subconfiguration if
    nonempty: every p in it has s(p) < number of its neighbours in it)."""
    Y = set(Y)
    deg = {p: sum(1 for d in N4 if ga(p, d) in Y) for p in Y}
    q = deque(p for p in Y if s[p] >= deg[p])
    inq = set(q)
    while q:
        p = q.popleft()
        if p not in Y: continue
        Y.discard(p)
        for d in N4:
            r = ga(p, d)
            if r in Y:
                deg[r] -= 1
                if r not in inq and s[r] >= deg[r]: q.append(r); inq.add(r)
    return Y

def bbox(pts, m):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs) - m, max(xs) + m, min(ys) - m, max(ys) + m

def main():
    K = int(sys.argv[1]); MARG = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    # N2a: recurrence of every pattern P_C
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        G = globs[q.C]
        x0, x1, y0, y1 = bbox(list(q.h), 0)
        d = max(x1 - x0, y1 - y0)
        box = [(a, b) for a in range(x0 - d, x1 + d + 1) for b in range(y0 - d, y1 + d + 1)]
        val = {p: G(p) for p in box}
        s = {}
        for p in box:
            nb = [ga(p, e) for e in N4]
            if all(r in val for r in nb): s[p] = 2 + sum(val[r] for r in nb) - 4 * val[p]
        Y = set(s)
        left = burn(Y, s)
        st["N2a pattern recurrent on box: %s (%s)" % (not left, "FD" if fd[q.C] else "gen")] += 1
        if left and len(ex) < 6: ex.append(("N2a forbidden", q.C, sorted(left)[:6]))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        SB = [(u, sub_glob(globs, u), verts_of(u["sq"]), interior_boundary(u["sq"])[1]) for u in nd]
        kk = {x: sum(1 for (u, G, V, bd) in SB if x in bd) for x in inn0}
        U = {x for x in inn0 if kk[x] >= 3 or (x == cent and kk[x] >= 2)}
        def key(x):
            a_, b_ = g.coords(x); return (a_ - floorfr(a_), b_ - floorfr(b_))
        Ukeys = {key(x) for x in U}
        x0, x1, y0, y1 = bbox(list(q.h), MARG)
        box = [(a, b) for a in range(x0, x1 + 1) for b in range(y0, y1 + 1)]
        gv = {p: g(p) for p in box}
        inU = {p for p in box if key(p) in Ukeys}
        def lapv(f, p): return sum(f[ga(p, e)] for e in N4) - 4 * f[p]
        # N2b
        s0 = {p: 2 + lapv(gv, p) for p in inn0}
        st["N2b g recurrent on int T0 \\ U: %s" % (not burn(inn0 - U, s0))] += 1
        st["N2b g recurrent on int T0: %s" % (not burn(inn0, s0))] += 1
        for (u, G, V, bdS) in SB:
            Dv = {p: G(p) - gv[p] for p in box}
            # N1
            for p in inn0 - V:
                l = lapv(Dv, p)
                st["N1 Lap D_S on int T0 \\ T(S): %s" % ("<0" if l < 0 else ("=0" if l == 0 else ">0"))] += 1
            # N3
            onb = [Dv[p] for p in bd0]
            st["N3 min D_S on dT0 >= 0: %s" % (min(onb) >= 0)] += 1
            st["N3 min D_S at U >= 0: %s" % (min(Dv[p] for p in U) >= 0)] += 1
            mx = max(Dv[p] for p in q.h)
            st["N3 max D_S on T0 / c0 bucket %s" % min(5, (5 * mx) // q.C[0])] += 1
            # one step outside T0: min of D_S
            out1 = {ga(p, e) for p in bd0 for e in N4} - set(q.h)
            st["N3 min D_S one step outside T0 < 0: %s" % (min(Dv[p] for p in out1) < 0)] += 1
        # N4 at the junctions (k = 3)
        for x in U:
            if kk[x] != 3: continue
            sq4 = sqs_at(x)
            own = [[u for (u, G, V, bd) in SB if s_ in u["sq"]] for s_ in sq4]
            if any(len(o) != 1 for o in own): st["N4 junction with overlap square (skipped)"] += 1; continue
            labs = [o[0]["lab"] for o in own]
            A = [l for l in set(labs) if labs.count(l) == 2]
            if len(A) != 1: st["N4 junction not of type S,S,S1,S2"] += 1; continue
            uA = [t for t in SB if t[0]["lab"] == A[0]][0]
            VA = uA[2]
            ys = [ga(x, e) for e in N4 if ga(x, e) not in VA]
            assert len(ys) == 1
            y = ys[0]
            Dv = {p: uA[1](p) - gv[p] for p in box}
            dev = Dv[y]
            st["N4 dev at junction = %d" % dev] += 1
            for lev in (1, 2):
                if Dv[y] < lev: continue
                comp = {y}; dq = deque([y]); edge = False
                while dq:
                    p = dq.popleft()
                    for e in N4:
                        r = ga(p, e)
                        if r not in Dv: edge = True; continue
                        if r not in comp and Dv[r] >= lev: comp.add(r); dq.append(r)
                cu = comp & inU
                tag = "N4 {u >= %d} comp of y: %s, U-pts %s" % (lev, "INFINITE(reaches box edge)" if edge else "finite",
                                                              "none" if not cu else ("own T0 U" if cu & U else "other U+L"))
                st[tag] += 1
                st["N4 {u>=%d} comp size bucket %s" % (lev, min(len(comp), 50) // 10 * 10)] += 1
                if not edge and not cu and len(ex) < 12: ex.append(("N4 finite U-free comp", q.C, x, y, len(comp)))
                if len(ex) < 12 and not edge and cu: ex.append(("N4 comp", q.C, "x", x, "y", y, "size", len(comp), "U pts", sorted(cu)[:4]))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("example", e)
    print("K =", K, "MARG =", MARG, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
