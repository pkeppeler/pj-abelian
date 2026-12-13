r"""L26 test 7: the local sign LS and a predicate that separates where it holds.

Configurations: generic C0 <= K, pieces P (depth 1..DMAX, T0, its six neighbours and their hierarchies, as in
L24 seamend.tree), x in T(P) near T0 with exactly two exits (neighbours of x not in T(P)). LS(P, x): u_P = G_P - g
is >= 0 at both exits.
Predicate phi(P, x) (COMPARE.md sec. 6): some proper ancestor Q of P that does not contain both exits is a
Ford/Diamond piece, the next piece down the chain owns only part of Q's squares at x, and an exit lies outside T(Q)
(an "FD split step"). Certified: LS fails only if phi holds. Older features (kept for the log header):
  R      = the lowest proper ancestor of P whose footprint contains both exits (None if no ancestor does);
  gap    = depth(P) - depth(R) (1 = exits inside P's parent);
  tower  = whether every piece strictly between P and R ... P's ancestors below R own all of the squares at x that
           P's parent-chain owns (no split on the way up);
  ovl    = whether some square at x lies in two pieces of the same depth (a T_1^+- overlap) on the way;
  lev0   = whether R is a level-0 tile.
Usage: python3 cmp_ls.py K [DMAX=3]
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *
import seamend as SEm

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        SEm.base[0] = 0
        Ps = SEm.tree(q, (0, 0), (0, 0), 0, "T0", dmax)
        for (u, al, beta) in q.nb: Ps += SEm.tree(q, u, al, beta, "nb", dmax)
        byid = {p[0]: p for p in Ps}
        V = {p[0]: verts_of(p[6]) for p in Ps}
        near = set(q.h)
        kids = {}
        for p in Ps: kids.setdefault(p[1], []).append(p)
        def G(p, y):
            Gc = globs[p[2]]; return Gc(gs(y, p[3])) + dot(p[4], y) + p[5]
        for p in Ps:
            if p[7] == 0: continue
            for x in V[p[0]] & near:
                outs = [ga(x, e) for e in N4 if ga(x, e) not in V[p[0]]]
                if len(outs) != 2: continue
                vals = tuple(sorted(int(G(p, z) - g(z)) for z in outs))
                ls = min(vals) >= 0
                sq4 = sqs_at(x)
                chain = []; cur = p
                while cur[1] is not None:
                    cur = byid[cur[1]]; chain.append(cur)
                R = None
                for a in chain:
                    if all(z in V[a[0]] for z in outs): R = a; break
                # phi: an FD split step on the way up. Step child c -> parent Q (Q below R, or any Q if R is None)
                # is an FD split if Q's circle is Ford/Diamond, c does not own all of Q's squares at x, and some exit
                # lies outside T(Q).
                phi = False; c = p
                for a in chain:
                    if R is not None and a[0] == R[0]: break
                    if a[2][0] > 1 and fd.get(a[2], False):
                        if {s for s in sq4 if s in a[6]} != {s for s in sq4 if s in c[6]} and any(z not in V[a[0]] for z in outs):
                            phi = True
                    c = a
                lap = lap_at(g, x)
                key = "FD split step on the tower (phi) %s | R %s | LS %s" % (
                    phi, "none (exits outside every ancestor)" if R is None else ("parent" if R[0] == p[1] else "higher"), ls)
                st[key] += 1
                st["SUMMARY phi %s | LS %s" % (phi, ls)] += 1
                if not ls and not phi and len(ex) < 6: ex.append(("LS failure without phi", q.C, "x", x, "P", p[2], p[7], "vals", vals))
                if not ls and phi and len(ex) < 3: ex.append(("LS failure with phi", q.C, "x", x, "P", p[2], p[7], "chain", [(a[2], a[7]) for a in chain], "vals", vals))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("LS failure", e)
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
