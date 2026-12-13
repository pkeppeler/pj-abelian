r"""L26 test 12: same-sign Ford seam ends live only at junctions (the common form of (DF) and (N0)).

(SSJ) Let F be an actual Ford piece (generic C0 <= K; hierarchies of T0 and its six neighbours; all depths) and
x ∈ T0 a vertex of dF at which F owns exactly two squares, lying in two different subtiles of F (x is where F's own
decomposition seam meets dF). If the two subtiles have the SAME sign, then x is an interior junction (k >= 3) or the
centre (k >= 2) of some piece Q with x ∈ int Q.
Recorded for every such (F, x): the sign, the type of x (web point of the level-0 tiling, K2 point of a level-0 tile,
junction/centre of a level-0 tile, interior to a level-1 subtile), and whether (CJ) holds.
Usage: python3 cmp_ssj.py K     (needs lines/L25, lines/L23 next to lines/L26)
"""
import sys, os, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L25"))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of, interior_boundary
import annals_odo as AO
import cmp_cc as CC

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = LC.World(K)
    st = Counter(); ex = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        vs, as_ = AO.vi0(q)
        roots = [LC.place(q, (0, 0), (0, 0))]
        for v, a in zip(vs, as_):
            for sg in (1, -1): roots.append(LC.place(q, (sg * v[0], sg * v[1]), (sg * a[0], sg * a[1])))
        tops = []
        for r in roots:
            nd = [k for (k, lb) in subs_of(r)]
            tops.append((r, interior_boundary(r[3]), [interior_boundary(k[3])[1] for k in nd], r[1]))
        pieces = []
        def rec(p):
            pieces.append(p)
            for (k, lb) in subs_of(p): rec(k)
        for r in roots: rec(r)
        pieces_at = defaultdict(list)
        for p in pieces:
            for v in p[4]: pieces_at[v].append(p)
        T0v = roots[0][4]
        for F in pieces:
            if F[0][0] <= 1 or kind_of(W, F[0]) != "ford": continue
            ks = subs_of(F)
            for x in interior_boundary(F[3])[1] & T0v:
                own = [z for z in sqs_at(x) if z in F[3]]
                if len(own) != 2: continue
                labs = [lb for (k, lb) in ks if any(z in k[3] for z in own)]
                if any(all(z in k[3] for z in own) for (k, lb) in ks) or len(labs) != 2: continue
                sign = "same" if labs[0][1] == labs[1][1] else "opposite"
                typ = CC.ptype(x, tops)
                j = CC.cj(x, pieces_at[x])
                st["%s-sign Ford seam end on dF | x: %s | (CJ) interior junction/centre of a piece: %s" % (sign, typ, j)] += 1
                if sign == "same" and not j and len(ex) < 6: ex.append((q.C, F[0], F[1], x, typ))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("same-sign seam end NOT at a junction:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
