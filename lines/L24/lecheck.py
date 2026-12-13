r"""L24 (LE) test 1: at every actual Ford corner configuration (F, P, x) of L26's cmp_cc / cmp_cj (generic C0 <= K, all
depths of the hierarchies of T0 and its six neighbours), identify
  - E' = F's sub-block owning the square at x edge-adjacent to P's square, with its Def. 9.3 label;
  - P's S-adjacent placement (parent i of F, rotation s) as in L26 cmp_df.placements;
  - lam = (D(E') - D(P))/2 (D = doubled centroid), and the slope difference;
and test whether P L* E' is ONE left-lattice step along F's line parent: P and E' have the same circle C,
lam = +-v(Lpar, C) and slope difference = +-a(Lpar, C) (same sign), where Lpar is the line (c = 0) among C's parents.
It also records W.lstar (the L* relation of L25/L26) and whether lam is a step along any other parent of C.
Read-only imports of L25 (l25common), L26 (cmp_df), L23 (annals_odo, annals_web) from a directory LIBDIR holding
L23/, L25/, L26/ copies (git show of origin/claude/line-L23-annals, -L25-chains, -L26-comparison).
Also tallies the c(F) = 4 configurations separately (the finite case outside R14 sec. 10's c > 4 identities).
Usage: python3 lecheck.py K LIBDIR"""
import sys, os, time
from collections import Counter
K = int(sys.argv[1]); LIB = sys.argv[2]
for d in ("L23", "L25", "L26"): sys.path.insert(0, os.path.join(LIB, d))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of
import cmp_df as DF
from fractions import Fraction as Fr

def main():
    t0 = time.time()
    W = LC.World(K)
    st = Counter(); ex = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        import annals_odo as AO
        vs, as_ = AO.vi0(q)
        roots = [LC.place(q, (0, 0), (0, 0))]
        for v, a in zip(vs, as_):
            for sg in (1, -1): roots.append(LC.place(q, (sg * v[0], sg * v[1]), (sg * a[0], sg * a[1])))
        pieces = []
        def rec(p):
            pieces.append(p)
            for (k, lb) in subs_of(p): rec(k)
        for r in roots: rec(r)
        index = {}
        for p in pieces: index.setdefault((p[0], p[1], p[2]), []).append(p)
        for F in pieces:
            if F[0][0] <= 1 or kind_of(W, F[0]) != "ford": continue
            qF = W.quads[F[0]]
            line = [Pp for Pp in qF.P if Pp[0] == 0][0]
            for (i, s, dD, dS, fail) in DF.placements(W, F[0]):
                if not fail: continue
                key = (qF.P[i], LC.ga(F[1], dD), (F[2][0] + dS[0], F[2][1] + dS[1]))
                for P in index.get(key, []):
                    if P[3] & F[3]: continue
                    for xr in fail:
                        x = LC.ga(xr, F[5]); sq = sqs_at(x)
                        if sum(1 for z in sq if z in F[3]) != 2 or sum(1 for z in sq if z in P[3]) != 1: continue
                        jP = [j for j in range(4) if sq[j] in P[3]][0]
                        adj = [j for j in range(4) if sq[j] in F[3] and (j - jP) % 4 in (1, 3)][0]
                        (Ep, lb), = [(k, lb) for (k, lb) in subs_of(F) if sq[adj] in k[3]]
                        st["configurations"] += 1
                        same = Ep[0] == P[0]
                        st["P and E' have the same circle: %s" % same] += 1
                        if not same: continue
                        C = P[0]
                        dDD = LC.gs(Ep[1], P[1]); lam = (Fr(dDD[0], 2), Fr(dDD[1], 2))
                        dSS = (Ep[2][0] - P[2][0], Ep[2][1] - P[2][1])
                        steps = []
                        for (Par, Cc), prs in W.V.items():
                            if Cc != C: continue
                            for (v, a) in prs:
                                for sg in (1, -1):
                                    if lam == (sg * v[0], sg * v[1]) and dSS == (Fr(sg * a[0]), Fr(sg * a[1])):
                                        steps.append("line" if Par[0] == 0 else ("unit" if Par[0] == 1 else "circle"))
                        ls = W.lstar(P, Ep)
                        one_line = "line" in steps
                        st["P L* E' (W.lstar): %s" % ls] += 1
                        st["lam = +-v(line, C), slope +-a(line, C), one step: %s" % one_line] += 1
                        if one_line:
                            Lp = [Par for (Par, Cc) in W.V if Cc == C and Par[0] == 0]
                            st["   the line is F's own line parent: %s" % (line in Lp)] += 1
                        if F[0][0] == 4:
                            st["c(F) = 4 (q = 2, both parents units): configurations, all one line step: %s" % one_line] += 1
                        st["class: E' label %s, P placement (i=%d, s=%d), circle %s | one line step %s" % (
                            lb, i, s, "unit" if C[0] == 1 else "Ford", one_line)] += 1
                        if not one_line and len(ex) < 5: ex.append((q.C, F[0], F[1], P[1], Ep[1], lb, i, s, steps, ls))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("  NOT one line step:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
