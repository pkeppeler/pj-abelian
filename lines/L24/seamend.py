"""L24 test 10: the seam-end lemma (SE), across hierarchy levels.
Pieces: T0, its six left-lattice neighbours, and their full hierarchies down to depth DMAX, each with global
extension G (g = the C0 global). For every piece P with two distinct non-degenerate subtiles B, C, every
x in T(B) n T(C) and y in N(x) such that the edge xy has one square in B and the other in C (a seam of P's
decomposition through x), and every piece A with x in T(A), y not in T(A), and A owning EVERY square at x that is
not in B u C (and at least one such square, none of them shared with B or C):
   SE predicts  G_A(y) - g(y) = 1 if A is a subtile of P (an interior junction of P),
                G_A(y) - g(y) = 0 if A is not inside P (x on dP: a boundary junction).
Other cases (A deeper inside P) are recorded separately. Generic C0 only.
REFINED SE (LAP.md sec. 8): dev = 1 iff A is a subtile of P, or A and P share squares, or x is the centre of a piece
containing x in its interior; dev = 0 otherwise. The per-class lines use the naive prediction (FAIL = naive fails).
Usage: python3 seamend.py K [DMAX=3]"""
import sys, time
from collections import Counter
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
        base[0] = 0
        Ps = tree(q, (0, 0), (0, 0), 0, "T0", dmax)
        for (u, al, beta) in q.nb: Ps += tree(q, u, al, beta, "nb", dmax)
        byid = {p[0]: p for p in Ps}
        kids = {}
        for p in Ps:
            if p[1] is not None: kids.setdefault(p[1], []).append(p)
        anc = {}
        def ancestors(p):
            a = set(); cur = p[1]
            while cur is not None: a.add(cur); cur = byid[cur][1]
            return a
        V = {p[0]: verts_of(p[6]) for p in Ps}
        def G(p, x):
            Gc = globs[p[2]]; return Gc(gs(x, p[3])) + dot(p[4], x) + p[5]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        near = set(q.h)   # only x in T0's vertex set (as in the brief: around T0)
        ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
        # index pieces by vertex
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
                                if A[1] == P_[0]: cls, pred = "A sibling of B, C", 1
                                elif P_[0] not in ancestors(A) and A[0] != P_[0]:
                                    sib = A[1] == P_[1] and A[1] is not None
                                    ovl = bool(A[6] & P_[6])
                                    cls, pred = "A outside P%s%s" % (", A sibling of P" if sib else "", ", A overlaps P" if ovl else ""), 0
                                else: cls, pred = "A deeper inside P", None
                                # lowest common ancestor of A and P; is x its centre?
                                ancA = ancestors(A) | {A[0]}; cur = P_[0]
                                while cur is not None and cur not in ancA: cur = byid[cur][1]
                                if cur is not None:
                                    Qp = byid[cur]; DQ = doubled_cent(Qp)
                                    if DQ[0] % 2 == 0 and DQ[1] % 2 == 0 and (DQ[0] // 2, DQ[1] // 2) == x: cls += " [x = centre of lca(A, P)]"
                                if "centre" not in cls:
                                    for Qp in at.get(x, []):
                                        DQ = doubled_cent(Qp)
                                        if (DQ[0] % 2 == 0 and DQ[1] % 2 == 0 and (DQ[0] // 2, DQ[1] // 2) == x
                                                and x in interior_boundary(Qp[6])[0]):
                                            cls += " [x = centre of a piece containing x inside]"; break
                                ok = "n/a" if pred is None else ("OK" if dev == pred else "FAIL")
                                st["%s: dev %s %s" % (cls, dev, ok)] += 1
                                if pred is not None:
                                    ref = 1 if (pred == 1 or "overlaps" in cls or "centre" in cls) else 0
                                    st["REFINED SE " + ("ok" if dev == ref else "FAIL")] += 1
                                st["dev in {0,1}: %s" % (dev in (0, 1))] += 1
                                if ok == "FAIL" and "overlaps" not in cls and "centre" not in cls and len(ex) < 8: ex.append((cls, q.C, "x", x, "y", y, "P", P_[2], P_[7], "B", Bp[2], "C", Cp[2], "A", A[2], A[7], "dev", dev))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("SE failure", e)
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
