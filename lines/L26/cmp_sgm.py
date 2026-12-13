r"""L26 test 8: SG from (M) in chain form plus SG for smaller circles (COMPARE.md sec. 9).

For generic C0 <= K and every SG configuration (x in dT0, S a subtile of T0 owning some of T0's squares at x,
exits y in N(x) \ T0), look for a chain (pieces of T0 and its six neighbours, all depths, one circle, one global
extension G') covering x and the exits (recorded: whether it covers all of Nbar(x), as (M) in chain form does) that has a member P1 in S's hierarchy (S itself included) with x in
T(P1). Then G'(y) = g(y) (y is in a member) and G_P1 = G', so
    u_S(y) = G_S(y) - G_P1(y) = sum over the levels S = Q_0 > Q_1 > ... > Q_m = P1 of (G_{Q_l} - G_{Q_{l+1}})(y),
and every level term is an SG configuration of the smaller tile Q_l (y not in T(Q_l), x in T(Q_{l+1})).
Recorded: whether such a chain exists, the depth of P1 below S, and for every level term: generic/FD tile Q_l,
one-owner/split at x, and the value (SG for smaller circles predicts 0 at generic levels, FD-SG's value at FD ones).
Usage: python3 cmp_sgm.py K [--fd]   (--fd: Ford/Diamond C0 instead of generic, as a control)
"""
import sys, os, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *
import seamend as SEm
from thick import key_of

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C] != ("--fd" in sys.argv): continue     # --fd: run on Ford/Diamond tiles only (the control)
        g = globs[q.C]
        SEm.base[0] = 0
        Ps = SEm.tree(q, (0, 0), (0, 0), 0, "T0", 99)
        for (u, al, beta) in q.nb: Ps += SEm.tree(q, u, al, beta, "nb", 99)
        byid = {p[0]: p for p in Ps}
        V = {p[0]: verts_of(p[6]) for p in Ps}
        groups = defaultdict(list)
        for p in Ps:
            if p[7] >= 1: groups[key_of(globs, p[2], p[3], p[4], p[5])].append(p)
        cover = defaultdict(set)
        for k, mem in groups.items():
            for p in mem:
                for x in V[p[0]]: cover[x].add(k)
        kof = {p[0]: key_of(globs, p[2], p[3], p[4], p[5]) for p in Ps if p[7] >= 1}
        def G(p, y):
            Gc = globs[p[2]]; return Gc(gs(y, p[3])) + dot(p[4], y) + p[5]
        def anc(p):
            a = []; cur = p
            while cur[1] is not None: cur = byid[cur[1]]; a.append(cur[0])
            return a
        inn0, bd0 = interior_boundary(q.sq)
        subs = [p for p in Ps if p[1] == 0]          # depth-1 pieces of T0 (root id 0)
        for x in bd0:
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            outs = [ga(x, e) for e in N4 if ga(x, e) not in q.h]
            if not outs: continue
            nb = [x] + [ga(x, e) for e in N4]
            full = set(cover[x])
            for z in nb: full &= cover[z]
            chains = set(cover[x])                    # relaxed: the chain needs to cover x and the exits only
            for z in outs: chains &= cover[z]
            for S in subs:
                if not any(s in S[6] for s in mine): continue
                clause = ("one-owner" if all(s in S[6] for s in mine) else "split") + ", %d exit(s) off T(S)" % len(
                    [z for z in nb[1:] if z not in V[S[0]]])
                found = None
                for k in chains:
                    for p in groups[k]:
                        if x in V[p[0]] and (p[0] == S[0] or S[0] in anc(p)):
                            if found is None or p[7] > found[7]: found = p
                if found is None:
                    roots = {p[0] for p in Ps if p[1] is None and any(s_ in p[6] for s_ in sq4)}
                    ntile = len(roots); nmine = len(mine)
                    # per-exit fallback: a chain covering x and ONE exit, with a member in S's tower at x;
                    # then F0 (sum of u_S over the two exits = 0) gives the other exit.
                    per = []
                    for y in outs:
                        okk = False
                        for k in cover[x] & cover[y]:
                            for p in groups[k]:
                                if x in V[p[0]] and (p[0] == S[0] or S[0] in anc(p)):
                                    okk = True
                                    path = [p]; cur = p
                                    while cur[0] != S[0]: cur = byid[cur[1]]; path.append(cur)
                                    tot = G(S, y) - G(p, y)
                                    st["  per-exit fallback: telescoped value %d, u_S(y) = %d" % (int(tot), int(G(S, y) - g(y)))] += 1
                                    break
                            if okk: break
                        per.append(okk)
                    st["%s: per-exit fallback: exits reached %s" % (clause, tuple(per))] += 1
                    st["%s: no covering chain with a member in S's hierarchy at x | x in %d level-0 tiles, T0 owns %d square(s)" % (
                        clause, ntile, nmine)] += 1
                    if len(ex) < 5: ex.append((q.C, x, S[2], clause))
                    continue
                path = [found]; cur = found
                while cur[0] != S[0]: cur = byid[cur[1]]; path.append(cur)
                path = path[::-1]                      # S = Q_0, ..., Q_m = P1
                st["%s: chain found, P1 depth below S = %d, chain covers all of Nbar(x): %s" % (
                    clause, len(path) - 1, kof[found[0]] in full)] += 1
                for y in outs:
                    tot = 0
                    for l in range(len(path) - 1):
                        Ql, Qn = path[l], path[l + 1]
                        term = G(Ql, y) - G(Qn, y); tot += term
                        own = [s for s in sq4 if s in Ql[6]]
                        lev = "one-owner" if all(s in Qn[6] for s in own) else "split"
                        st["  level term: tile %s, %s at x, value %d" % ("FD " if fd.get(Ql[2], False) else "gen", lev, int(term))] += 1
                    uS = G(S, y) - g(y)
                    st["  identity u_S(y) = sum of level terms: %s" % (uS == tot)] += 1
                    st["  u_S(y) = %d" % int(uS)] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("no chain", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
