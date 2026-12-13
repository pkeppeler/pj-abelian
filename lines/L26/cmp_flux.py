r"""L26 test 3: the boundary-flux identity at seam ends and at SG configurations.

Identity (COMPARE.md Lemma F0) [proved]: let A be a piece, u_A = G_A - g, x in dT(A) (so Lap G_A(x) = 1 by W for C_A).
Since u_A = 0 on T(A),   sum_{z in N(x) \ T(A)} u_A(z) = 1 - Lap g(x).
So at a seam end (P, B, C, x, y, A) with N(x) \ T(A) = {y}:  dev = 1 - Lap g(x).
This script enumerates exactly the seam ends of L24's seamend.py (pieces to depth DMAX around T0, generic C0) and
tabulates: n_out = |N(x) \ T(A)|, Lap g(x), whether x is in U + Lambda (the unknown points), dev, and the identity.
Then the SG configurations of L24's sginherit.py: x in dT0, y in N(x) \ T0, S a subtile owning T0's squares at x
(or some of them: split), tabulated by n_out = |N(x) \ T(S)| and the values of u_S there.
Usage: python3 cmp_flux.py K [DMAX=3]
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *
def tree(q, T, AL, B, name, dmax):
    out = []   # (id, parent_id, C, t, al, b, sq, depth)
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen" or depth > dmax: return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = len(out) + base[0]
            out.append((me, pid, u["C"], t, al, b, {ga(s, T) for s in u["sq"]}, depth))
            rec(u["P"], t, al, b, depth + 1, me)
    root = base[0]; base[0] += 1
    rootrec = (root, None, q.C, T, AL, B, {ga(s, T) for s in q.sq}, 0)
    base[0] += 0
    rec(q, T, AL, B, 1, root)
    base[0] += len(out)
    return [rootrec] + out
base = [0]

def doubled_cent(p):
    """doubled centroid of a placed piece (sum of doubled square centres / area)."""
    sq = p[6]; n = len(sq)
    sx = sum(2 * a + 1 for (a, b) in sq); sy = sum(2 * b + 1 for (a, b) in sq)
    assert sx % n == 0 and sy % n == 0
    return (sx // n, sy // n)

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        inn0, bd0 = interior_boundary(q.sq)
        nd = [u for u in q.subs if not u["deg"]]
        SBd = [(u, interior_boundary(u["sq"])[1]) for u in nd]
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        kk = {x: sum(1 for (u, bd) in SBd if x in bd) for x in inn0}
        U = {x for x in inn0 if kk[x] >= 3 or (x == cent and kk[x] >= 2)}
        def key(x):
            a_, b_ = g.coords(x); return (a_ - floorfr(a_), b_ - floorfr(b_))
        Ukeys = {key(x) for x in U}
        base[0] = 0
        Ps = tree(q, (0, 0), (0, 0), 0, "T0", dmax)
        for (u, al, beta) in q.nb: Ps += tree(q, u, al, beta, "nb", dmax)
        kids = {}
        for p in Ps:
            if p[1] is not None: kids.setdefault(p[1], []).append(p)
        V = {p[0]: verts_of(p[6]) for p in Ps}
        byid = {p[0]: p for p in Ps}
        def ancestors(p):
            a = set(); cur = p[1]
            while cur is not None: a.add(cur); cur = byid[cur][1]
            return a
        def cent_of(p):
            sq = p[6]; n = len(sq)
            sx = sum(2 * a + 1 for (a, b) in sq); sy = sum(2 * b + 1 for (a, b) in sq)
            if sx % (2 * n) or sy % (2 * n): return None
            return (sx // (2 * n), sy // (2 * n))
        def G(p, x):
            Gc = globs[p[2]]; return Gc(gs(x, p[3])) + dot(p[4], x) + p[5]
        near = set(q.h)
        ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
        at = {}
        for p in Ps:
            for x in V[p[0]] & near: at.setdefault(x, []).append(p)
        for P_ in Ps:
            ks = kids.get(P_[0], [])
            for i in range(len(ks)):
                for j in range(len(ks)):
                    if i == j: continue
                    Bp, Cp = ks[i], ks[j]
                    for x in V[Bp[0]] & V[Cp[0]] & near:
                        sq4 = sqs_at(x)
                        for (d, (a_, b_)) in ESQ:
                            if not (sq4[a_] in Bp[6] and sq4[b_] in Cp[6]): continue
                            if sq4[a_] in Cp[6] or sq4[b_] in Bp[6]: continue
                            y = ga(x, d)
                            rest = [s for s in sq4 if s not in Bp[6] and s not in Cp[6]]
                            if not rest: continue
                            for A in at.get(x, []):
                                if y in V[A[0]] or not all(s in A[6] for s in rest): continue
                                if any(s in A[6] for s in sq4 if s not in rest): continue
                                dev = G(A, y) - g(y)
                                outs = [ga(x, e) for e in N4 if ga(x, e) not in V[A[0]]]
                                lg = lap_at(g, x)
                                lGA = lap_at(lambda z: G(A, z), x)
                                uo = [G(A, z) - g(z) for z in outs]
                                st["SE identity sum_out u_A = 1 - Lap g(x): %s" % (sum(uo) == 1 - lg and lGA == 1)] += 1
                                xu = "x in U+L" if key(x) in Ukeys else "x not in U+L"
                                if A[1] == P_[0]: cls = "A subtile of P"
                                elif A[0] != P_[0] and P_[0] not in ancestors(A):
                                    cls = "A outside P" + (", overlaps P" if A[6] & P_[6] else "")
                                else: cls = "A deeper in P"
                                if any(x == cent_of(Qp) and x in interior_boundary(Qp[6])[0] for Qp in at.get(x, [])):
                                    cls += ", x a piece centre"
                                dev = int(dev); lg = int(lg)
                                if len(outs) == 1:
                                    st["SE n_out=1 | %s | Lap g(x)=%d | dev=%d | %s" % (xu, lg, dev, cls)] += 1
                                else:
                                    others = tuple(sorted(int(G(A, z) - g(z)) for z in outs if z != y))
                                    mt0 = A[1] == 0 and all(z in near for z in outs)
                                    st["SE n_out=%d | %s | Lap g(x)=%d | dev=%d, other=%s | MT0 sign %s | %s" % (
                                        len(outs), xu, lg, dev, others, "available" if mt0 else "NOT available", cls)] += 1
        # SG
        for x in bd0:
            mine = [s_ for s_ in sqs_at(x) if s_ in q.sq]
            owners = [frozenset(u["lab"] for u in nd if s_ in u["sq"]) for s_ in mine]
            allown = set().union(*owners)
            single = [u for u in nd if all(u["lab"] in o for o in owners)]
            out0 = [ga(x, e) for e in N4 if ga(x, e) not in q.h]
            if not out0: continue
            cand = single if single else [u for u in nd if u["lab"] in allown]
            for u in cand:
                GS = sub_glob(globs, u); VS = verts_of(u["sq"])
                outs = [ga(x, e) for e in N4 if ga(x, e) not in VS]
                uo = [int(GS(z) - g(z)) for z in outs]
                ok = sum(uo) == 0 and lap_at(g, x) == 1 and lap_at(GS, x) == 1
                st["SG identity sum = 0: %s" % ok] += 1
                kind = "single" if single else "split"
                inT0 = tuple(sorted(int(GS(z) - g(z)) for z in outs if z in q.h))
                outT0 = tuple(sorted(int(GS(z) - g(z)) for z in outs if z not in q.h))
                st["SG %s: n_out(T(S))=%d, n_out(T0)=%d, u_S in T0 %s, u_S outside T0 %s" % (kind, len(outs), len(out0), inT0, outT0)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
