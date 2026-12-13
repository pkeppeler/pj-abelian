"""Referee 13, item 5: structure of the unknown set U for generic circles, and existence of a ONE-EXIT seam end at each
point of U (the configuration that LAP.md sec. 8.5's last paragraph and COMPARE.md sec. 3.2 use to turn SE-i into
(LB)). Uses L24's builder l24common.py (L23's literal Annals construction) only to get tiles, subtiles and odometers;
the piece tree, U, ownership and tuple search are written here.
For each generic C0 with c <= K:
  U = {x in int T0 : k(x) >= 3} u ({cent} if k(cent) >= 2), k(x) = #non-degenerate subtiles S with x in dT(S);
  (a) ownership pattern of the four squares at x by subtiles of T0 (overlap squares flagged);
  (b) a one-exit SE tuple (P, B, C, x, y, A) with pieces of depth <= DMAX: A owns exactly two adjacent squares at x
      and no other; the other two squares are in B \\ C and C \\ B for two sibling subtiles B, C of a piece P, none of
      them in A; y = far end of the edge between them; y not in T(A). Records the smallest depth of such an A, and
      dev(A) = G_A(y) - g(y) together with Lap g(x).
Usage: python3 r13_ustruct.py K [DMAX=4]"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L24"))
from l24common import *

def pieces(q, dmax):
    out = []   # (id, parent, C, t, al, b, sqset, depth)
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen" or depth > dmax: return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = len(out)
            out.append((me, pid, u["C"], t, al, b, frozenset(ga(s, T) for s in u["sq"]), depth))
            rec(u["P"], t, al, b, depth + 1, me)
    rec(q, (0, 0), (0, 0), 0, 1, None)
    return out

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        st["generic circles"] += 1
        g = globs[q.C]
        Ps = pieces(q, dmax)
        kids = {}
        for p in Ps: kids.setdefault(p[1], []).append(p)
        subs1 = kids[None]
        V = {p[0]: verts_of(p[6]) for p in Ps}
        def G(p, x): return globs[p[2]](gs(x, p[3])) + dot(p[4], x) + p[5]
        inn0, bd0 = interior_boundary(q.sq)
        def kk(x):
            n = 0
            for u in subs1:
                if x in V[u[0]] and any(s not in u[6] for s in sqs_at(x)): n += 1
            return n
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        U = [x for x in inn0 if kk(x) >= 3]
        if cent is not None and cent in inn0 and kk(cent) >= 2: U.append(cent)
        c4 = 2 * sum(P[0] for P in q.P) - q.C[0]
        for x in U:
            typ = "centre" if x == cent else "k=%d" % kk(x)
            sq4 = sqs_at(x)   # NE, NW, SW, SE (cyclic)
            own = [frozenset(u[0] for u in subs1 if s in u[6]) for s in sq4]
            ov = any(len(o) > 1 for o in own)
            pat = sorted(Counter(frozenset(o) for o in own).values(), reverse=True)
            st["%s c4%s0 overlap=%s squares-per-owner %s" % (typ, ">" if c4 > 0 else "=", ov, pat)] += 1
            best = None
            for A in Ps:
                if x not in V[A[0]]: continue
                mine = [i for i in range(4) if sq4[i] in A[6]]
                if len(mine) != 2 or (mine[1] - mine[0]) % 4 not in (1, 3): continue
                rest = [i for i in range(4) if i not in mine]
                i1, i2 = rest
                # the edge between squares i1 and i2 (adjacent, cyclic) and its far end y
                # square i in sqs_at order has corner x; edge between NE(0)&NW(1) is up, NW(1)&SW(2) left, SW(2)&SE(3) down, SE(3)&NE(0) right
                e = {frozenset((0, 1)): (0, 1), frozenset((1, 2)): (-1, 0), frozenset((2, 3)): (0, -1), frozenset((3, 0)): (1, 0)}[frozenset((i1, i2))]
                y = ga(x, e)
                if y in V[A[0]]: continue
                ok = False
                for P_ in Ps + [None]:
                    ch = kids.get(P_[0] if P_ else None, [])
                    for B in ch:
                        for C in ch:
                            if B is C: continue
                            if sq4[i1] in B[6] and sq4[i1] not in C[6] and sq4[i2] in C[6] and sq4[i2] not in B[6] \
                               and sq4[i1] not in A[6] and sq4[i2] not in A[6]:
                                ok = True; break
                        if ok: break
                    if ok: break
                if not ok: continue
                dev = G(A, y) - g(y)
                cand = (A[7], dev, A[2][0])
                if best is None or cand[0] < best[0]: best = cand
            lx = lap_at(g, x)
            if best is None:
                st["%s: NO one-exit tuple to depth %d" % (typ, dmax)] += 1
                if len(ex) < 10: ex.append((q.C, x, typ, "Lap", lx))
            else:
                st["%s: one-exit tuple, min depth of A %d" % (typ, best[0])] += 1
                st["%s: dev(A) %d, Lap g(x) %d, dev = 1 - Lap: %s" % (typ, best[1], lx, best[1] == 1 - lx)] += 1
    for k_ in sorted(st): print("  ", k_, st[k_])
    for e_ in ex: print("  example without one-exit tuple:", e_)
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
