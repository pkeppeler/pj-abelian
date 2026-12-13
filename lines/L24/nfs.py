r"""L24 (N1) reduction certificate: the tower of A at every junction (and c4 = 0 centre) of a generic T0.
A = the level-1 subtile owning two squares s1, s2 at x (at the centre, each of the two). The tower is A = Y_0 ⊃ Y_1 ⊃ ...,
Y_{l+1} the subtile of Y_l owning both s1 and s2, until the first Y_m whose children separate s1, s2 (the SPLIT level).
Records, for every Y_l (l <= m):
  TT   whether x is a two-tile point of Y_l's world (one lattice translate Y_l + lam owns the other two squares at x),
       and lam = +-v(P, C_l) for which parent P of C_l (the INTERFACE parent; 'line' if P is a line);
  TR   the transition P_l -> P_{l+1}: kept (child circle != P_l and P_{l+1} = P_l), or entered (child circle = P_l and
       P_{l+1} = a parent of P_l that is not a parent of C_l), or other;
  SP   the kind of the split level (generic / Diamond / Ford), its interface parent, and whether the split is a same-sign
       seam end of Y_m (both children of the same sign);
  POS  the distance (along the interface path Y_l ∩ (Y_l + lam)) from x to the nearer end of the interface.
Usage: python3 nfs.py K"""
import sys, time
from collections import Counter
from l24common import *
import annals_odo as AO

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    def kind(C):
        if C[0] <= 1: return "unit"
        q = quads[C]
        if any(p[0] == 0 for p in q.P): return "Ford"
        if sum(1 for p in q.P if p[0] == 1) >= 2: return "Diamond"
        return "generic"
    st = Counter(); pos = Counter(); seqs = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn0:
            at = [u for u in nd if x in interior_boundary(u["sq"])[1]]
            sq4 = sqs_at(x)
            own = [[u for u in nd if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            cnt = Counter(o[0]["lab"] for o in own)
            if len(at) == 3: As = [u for u in at if cnt[u["lab"]] == 2]; tag = "junction"
            elif x == cent and len(at) == 2: As = at; tag = "centre"
            else: continue
            for A in As:
                mine = [s for s in sq4 if s in A["sq"]]
                C, t, sq, P = A["C"], A["t"], A["sq"], A["P"]
                Pprev = None; seq = []; ok_tt = True
                while True:
                    others = [s for s in sq4 if s not in sq]
                    vs, _ = AO.vi0(quads[C]); par = quads[C].P
                    hits = set()
                    for s in others:
                        for i in range(3):
                            for sg in (1, -1):
                                if (s[0] - sg * vs[i][0], s[1] - sg * vs[i][1]) in sq: hits.add((i, sg))
                    tt = len(hits) == 1 and all(any((s[0] - sg * vs[i][0], s[1] - sg * vs[i][1]) in sq for (i, sg) in hits) for s in others)
                    Pc = par[next(iter(hits))[0]] if tt else None
                    if not tt: ok_tt = False
                    if tt:
                        i0, sg0 = next(iter(hits)); lam = (sg0 * vs[i0][0], sg0 * vs[i0][1])
                        N = {(a + lam[0], b + lam[1]) for (a, b) in sq}
                        iface = verts_of(sq) & verts_of(N)
                        deg = {v: sum(1 for d in N4 if ga(v, d) in iface) for v in iface}
                        ends = [v for v in iface if deg[v] <= 1]
                        seen = {x: 0}; fr = [x]
                        while fr:
                            nf = []
                            for v in fr:
                                for d in N4:
                                    w = ga(v, d)
                                    if w in iface and w not in seen: seen[w] = seen[v] + 1; nf.append(w)
                            fr = nf
                        if len(ends) == 2: pos[(kind(C), min(seen.get(e, 999) for e in ends))] += 1
                    if Pprev is not None:
                        prevC, prevP, prevpar = Pprev
                        if C != prevP: st["TR child circle != P: P kept: %s" % (Pc == prevP)] += 1
                        else:
                            st["TR child circle = P (entered): new P is a parent of P not among C_prev's parents: %s" % (
                                Pc is not None and Pc not in prevpar)] += 1
                            if kind(C) == "Ford": st["TR entering a Ford piece: new P is the line: %s" % (Pc is not None and Pc[0] == 0)] += 1
                    kids = [u for u in P.subs if not u["deg"]] if P.kind == "gen" else None
                    ch = [u for u in kids if all(gs(s, t) in u["sq"] for s in mine)] if kids is not None else []
                    seq.append(kind(C))
                    if not ch:
                        # split level (or an FD tile whose subtiles are not built as 'gen' subs)
                        if kids is None:
                            st["%s: tower reaches a non-generic quad record (%s) without split data" % (tag, kind(C))] += 1
                            break
                        labs = [frozenset(u["lab"] for u in kids if gs(s, t) in u["sq"]) for s in mine]
                        same = len({l[1] for L_ in labs for l in L_}) == 1
                        st["%s SP: split at %s, interface parent %s, same-sign %s" % (tag, kind(C),
                            "line" if (Pc is not None and Pc[0] == 0) else ("none (not two-tile)" if Pc is None else "circle"), same)] += 1
                        break
                    Pprev = (C, Pc, par)
                    u = ch[0]; C, t, sq, P = u["C"], ga(t, u["t"]), {ga(s, t) for s in u["sq"]}, u["P"]
                st["%s TT: x is a two-tile point of every tower level's world: %s" % (tag, ok_tt)] += 1
                seqs[tuple(seq)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("tower kind sequences (A down to the split level): %d distinct; longest %d" % (len(seqs), max(len(s) for s in seqs)))
    for s_, n in seqs.most_common(8): print("    ", n, s_)
    print("POS: min distance from x to an interface end, by kind:", dict(sorted(pos.items(), key=str)))
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
