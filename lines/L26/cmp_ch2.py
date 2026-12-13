r"""L26 test 9: an independent certificate of CH (COMPARE.md sec. 9.1), via L25's combinatorial chain machinery.

Independent of cmp_sgm.py in the chain notion:
- cmp_sgm groups pieces by their global-extension VALUES (L24 thick.key_of);
- here chains come from L25's l25common: two pieces are linked iff they are L*-related (same circle C, centroid
  difference lam in Lambda_C \ {0}, slope difference A_C lam; Lemma 0) and their footprints meet. Chains are the
  connected components of that graph.
No odometer values are used in the search.

Pieces: L25's placed records for T0, its six neighbours (q.nb placements) and their full hierarchies (subs_of).
For every SG configuration (generic C0 <= K; x in dT0; S a subtile of T0 owning some of T0's squares at x; an exit
y in N(x) \ T0), CH asks for a chain containing a piece P1 in S's tower with x in T(P1), and a piece P2 with
y in T(P2). It also asks N_{S->P1}(x, y) = 0: no Ford level on the path S -> P1 whose squares at x lie in two
subtiles of the same sign.
Usage: python3 cmp_ch2.py K [--fd]     (needs lines/L25 and lines/L23 next to lines/L26)
"""
import sys, os, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L25"))
from l25common import *
import annals_odo as AO

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter()
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q) != ("--fd" in sys.argv): continue   # --fd: Ford/Diamond C0 only (control)
        vs, as_ = AO.vi0(q)     # the six left-lattice neighbours T0 +- v_i0, slopes +- a_i0 (Lemma 10.1)
        roots = [place(q, (0, 0), (0, 0))]
        for v, a in zip(vs, as_):
            for sg in (1, -1):
                roots.append(place(q, (sg * v[0], sg * v[1]), (sg * a[0], sg * a[1])))
        pieces = []; parent = {}; label = {}; isT0 = {}
        def rec(p, par, lab, inT0):
            i = len(pieces); pieces.append(p); parent[i] = par; label[i] = lab; isT0[i] = inT0
            for (k, lb) in subs_of(p): rec(k, i, lb, inT0)
            return i
        rids = [rec(r, None, None, j == 0) for j, r in enumerate(roots)]
        T0 = roots[0]
        at = defaultdict(list)
        for i, p in enumerate(pieces):
            if parent[i] is None: continue
            for v in p[4]: at[v].append(i)
        inn0, bd0 = interior_boundary(T0[3])
        for x in bd0:
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in T0[3]]
            outs = [ga(x, e) for e in N4 if ga(x, e) not in T0[4]]
            if not outs: continue
            # chain graph on the pieces at x and at the exits
            loc = sorted(set(at[x]) | {i for y in outs for i in at[y]})
            par = {i: i for i in loc}
            def find(a):
                while par[a] != a: par[a] = par[par[a]]; a = par[a]
                return a
            for a in range(len(loc)):
                for b in range(a + 1, len(loc)):
                    pa, pb = pieces[loc[a]], pieces[loc[b]]
                    if pa[0] != pb[0] or not (pa[4] & pb[4]): continue
                    if W.lstar(pa, pb) or (pa[1] == pb[1] and pa[2] == pb[2]):
                        par[find(loc[a])] = find(loc[b])
            Ss = [i for i in range(len(pieces)) if parent[i] == rids[0] and any(s in pieces[i][3] for s in mine)]
            for S in Ss:
                clause = "one-owner" if all(s in pieces[S][3] for s in mine) else "split"
                tower = [i for i in at[x] if i == S or S in anc(i, parent)]
                for y in outs:
                    ok = False; okN = False
                    for P1 in tower:
                        comp = find(P1)
                        if any(find(P2) == comp for P2 in at[y]):
                            ok = True
                            if nford(W, pieces, parent, label, S, P1, x) == 0: okN = True; break
                    st["%s, %d exit(s) of T0 | CH (L* chain) found: %s | with N = 0: %s" % (
                        clause, len(outs), ok, okN)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("K =", K, "time %.1fs" % (time.time() - t0))

def anc(i, parent):
    a = set(); cur = parent[i]
    while cur is not None: a.add(cur); cur = parent[cur]
    return a

def nford(W, pieces, parent, label, S, P1, x):
    """same-sign Ford split levels on the path S -> P1 (levels strictly above P1)."""
    path = []; cur = P1
    while cur != S: cur = parent[cur]; path.append(cur)
    n = 0; sq4 = sqs_at(x)
    for Q in path:
        p = pieces[Q]
        if p[0][0] <= 1 or kind_of(W, p[0]) != "ford": continue
        ks = [(k, lb) for (k, lb) in subs_of(p) if any(s in k[3] and s in p[3] for s in sq4)]
        if len(ks) == 2 and ks[0][1][1] == ks[1][1][1]: n += 1
    return n

if __name__ == "__main__":
    main()
