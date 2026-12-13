r"""L26 test 11: a static form of (DF). Does any ACTUAL piece sit in a Ford corner placement?

(DF) (lines/L25/CHAINS.md sec. 2.3) says L25's DIAG never reaches a Ford corner configuration. A stronger, static
statement, (CC):
  no two pieces (F, P) of the hierarchies of T0 and its six neighbours (generic C0 <= K, all depths) have F a Ford
  piece and P placed, relative to F, in one of the S-adjacent placements (parent i, rotation s) of F's circle whose
  9.6D S-step fails at some vertex (the 4 corner configurations per Ford circle, L25 lemma96.py).
(CC) implies (DF): every pair DIAG handles consists of actual pieces.
This script lists, for every Ford piece F, every actual piece P whose centroid and slope offsets from F match a
corner placement exactly. It reports how many such pairs exist, and whether any such P also owns a square at the
failing vertex.
Usage: python3 cmp_cc.py K     (needs lines/L25, lines/L23 next to lines/L26)
"""
import sys, os, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L25"))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of, interior_boundary
import annals_odo as AO
import cmp_df as DF

def at_x(pa, x): return pa[x]

def lca_type(W, F, P, x, par):
    """the lowest common ancestor Q of F and P (None if in different level-0 trees); x's type in Q's decomposition."""
    aF = []; c = F
    while c is not None: aF.append(c); c = par[id(c)]
    ids = {id(a) for a in aF}
    c = par[id(P)]
    while c is not None and id(c) not in ids: c = par[id(c)]
    if c is None: return "different level-0 trees"
    Q = c
    inn, bd = interior_boundary(Q[3])
    if x in bd: return "x on dQ"
    nd = [k for (k, lb) in subs_of(Q)]
    k = sum(1 for kk in nd if x in interior_boundary(kk[3])[1])
    D = Q[1]; cent = D[0] % 2 == 0 and D[1] % 2 == 0 and x == (D[0] // 2, D[1] // 2)
    dF = sum(1 for a in aF if id(a) != id(Q)) if True else 0
    lev = [a for a in aF].index(Q)
    cp = sum(1 for _ in iter(lambda: None, 0)) if False else None
    dP = 0; c = P
    while id(c) != id(Q): c = par[id(c)]; dP += 1
    return "x interior to Q, k_Q(x) = %d%s, Q %s, F %d and P %d levels below Q" % (
        k, ", x = cent Q" if cent else "", kind_of(W, Q[0]) if Q[0][0] > 1 else "unit", lev, dP)

def cj(x, here):
    for Q in here:
        inn, bd = interior_boundary(Q[3])
        if x not in inn: continue
        nd = [k for (k, lb) in subs_of(Q)]
        k = sum(1 for kk in nd if x in interior_boundary(kk[3])[1])
        D = Q[1]; cent = D[0] % 2 == 0 and D[1] % 2 == 0 and x == (D[0] // 2, D[1] // 2)
        if k >= 3 or (cent and k >= 2): return True
    return False

def so_generic(W, F, x, here, par):
    """L21's (SO) refinement: some piece X with x ∈ int X, X generic (or a level-0 tile, which is generic), x a junction
    (k >= 3) or the centre (k >= 2) of X, A a subtile of X owning two squares at x, and F on A's tower at x (F = A or a
    descendant of A owning exactly A's squares at x), with F's own decomposition splitting them."""
    sq = sqs_at(x)
    ownF = {z for z in sq if z in F[3]}
    for X in here:
        if X[0][0] <= 1 or kind_of(W, X[0]) != "gen": continue
        inn, bd = interior_boundary(X[3])
        if x not in inn: continue
        nd = [k for (k, lb) in subs_of(X)]
        k = sum(1 for kk in nd if x in interior_boundary(kk[3])[1])
        D = X[1]; cent = D[0] % 2 == 0 and D[1] % 2 == 0 and x == (D[0] // 2, D[1] // 2)
        if not (k >= 3 or (cent and k >= 2)): continue
        for A in nd:
            ownA = {z for z in sq if z in A[3]}
            if ownA != ownF: continue
            c = F
            while c is not None and (c[0], c[1], c[2]) != (A[0], A[1], A[2]): c = par[id(c)]
            if c is not None: return True
    return False

def ptype(x, tops):
    """type of x for the K2 / (M) proofs: web point (on the boundary of a level-0 tile), k = 2 non-centre point of a
    level-0 tile (a K2 point), junction / centre (k >= 3, or the centre), or interior to a level-1 subtile."""
    for (r, (inn, bd), sbd, D) in tops:
        if x in bd: return "web point (on dT of a level-0 tile)"
    for (r, (inn, bd), sbd, D) in tops:
        if x in inn:
            k = sum(1 for b in sbd if x in b)
            cent = D[0] % 2 == 0 and D[1] % 2 == 0 and x == (D[0] // 2, D[1] // 2)
            if k >= 3 or (cent and k >= 2): return "junction or centre of a level-0 tile"
            if k == 2: return "K2 point (k = 2, not the centre)"
            return "interior to a level-1 subtile (k <= 1)"
    return "outside the seven level-0 tiles"

def fallback(W, st, F, P, x, here):
    """route (ii) of CHAINS.md 2.3 at an actual corner configuration (F Ford, P its S-partner, x the vertex)."""
    sq = sqs_at(x)
    sF = [j for j in range(4) if sq[j] in F[3]]
    jP = [j for j in range(4) if sq[j] in P[3]][0]
    adj = [j for j in sF if (j - jP) % 4 in (1, 3)][0]          # F's square next to P's square
    j3 = [j for j in range(4) if j not in sF and j != jP][0]     # the fourth square
    Ep = [k for (k, lb) in subs_of(F) if sq[adj] in k[3]]
    lstar = any(W.lstar(P, k) for k in Ep)
    st["  route (ii): P is L*-related to F's sub-block next to it: %s" % lstar] += 1
    # a third member: an actual piece of P's L*-class (P itself excluded) owning the fourth square or the square
    # of F opposite P's square, sharing the vertex x
    third = [R for R in here if (R[1], R[2]) != (P[1], P[2]) and (sq[j3] in R[3] or sq[(jP + 2) % 4] in R[3])
             and R[0] == P[0] and W.lstar(P, R)]
    st["  route (ii): chain {P, sub-block} + a third L*-member closes N(x): %s" % (lstar and bool(third))] += 1
    # (Removed: an earlier "some covering chain at x" count was wrong. Q_4^- = S_4^+ is listed twice, once under
    # each of T_1^+-, and the test paired that piece with itself. cmp_cj.py shows Lap g(x) = 0 at every corner
    # configuration, so no covering chain exists there: a chain forces Lap g(x) = 1, LAP Lemma 2.)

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
        pieces = []; par = {}
        def rec(p, pr):
            pieces.append(p); par[id(p)] = pr
            for (k, lb) in subs_of(p): rec(k, p)
        for r in roots: rec(r, None)
        tops = []
        for r in roots:
            nd = [k for (k, lb) in subs_of(r)]
            tops.append((r, interior_boundary(r[3]), [interior_boundary(k[3])[1] for k in nd], r[1]))
        pieces_at = defaultdict(list)
        for p in pieces:
            for v in p[4]: pieces_at[v].append(p)
        index = defaultdict(list)
        for p in pieces: index[(p[0], p[1], p[2])].append(p)
        for F in pieces:
            if F[0][0] <= 1 or kind_of(W, F[0]) != "ford": continue
            st["Ford pieces"] += 1
            for (i, s, dD, dS, fail) in DF.placements(W, F[0]):
                key = (W.quads[F[0]].P[i], LC.ga(F[1], dD), (F[2][0] + dS[0], F[2][1] + dS[1]))
                hits = index.get(key, [])
                tag = "corner" if fail else "plain"
                st["%s placements checked" % tag] += 1
                if hits:
                    st["%s placement occupied by an actual piece" % tag] += 1
                    if fail:
                        tF = F[5]
                        xs = [LC.ga(x, tF) for x in fail]
                        for P in hits:
                            disj = not (P[3] & F[3])
                            for x in xs:
                                sq = sqs_at(x)
                                nF = sum(1 for z in sq if z in F[3]); nP = sum(1 for z in sq if z in P[3] and z not in F[3])
                                cc = disj and nF == 2 and nP == 1
                                st["corner placement occupied | partner disjoint from F: %s | at the failing vertex F owns %d, partner owns %d more | full corner configuration: %s" % (
                                    disj, nF, nP, cc)] += 1
                                if cc and len(ex) < 6: ex.append((q.C, F[0], F[1], i, s, P[0], x))
                                if cc:
                                    fallback(W, st, F, P, x, at_x(pieces_at, x))
                                    st["  corner configuration at a point of type: %s" % ptype(x, tops)] += 1
                                    st["  lca(F, P): %s" % lca_type(W, F, P, x, par)] += 1
                                    labs = [lb for (k, lb) in subs_of(F) if any(z in k[3] for z in sqs_at(x) if z in F[3])]
                                    st["  F's two subtiles at x: %s sign" % ("same" if len(labs) == 2 and labs[0][1] == labs[1][1] else "opposite")] += 1
                                    st["  (SO) generic X: x is a junction/centre of a GENERIC piece X whose two-square subtile's tower splits at F: %s" % so_generic(W, F, x, at_x(pieces_at, x), par)] += 1
                                    st["  (CJ) x is an interior junction (k >= 3) or the centre (k >= 2) of some piece: %s" % cj(x, at_x(pieces_at, x))] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("occupied corner placement", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
