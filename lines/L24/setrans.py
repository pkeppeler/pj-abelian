"""L24 test 16: is the ghost-matrix recursion a finite table?
For generic C0 and x in int T0, follow the tower of T0's hierarchy at x. At level l (l = 1, 2, ...), each square q at x
has its owners O_l(q) (pieces of depth l containing q; a unit piece is kept once reached). State:
  labels L_l: for each q, the sorted Def. 9.3 labels of O_l(q), and which squares share each owner and each parent;
  ghost matrix M_l: for each q and each owner p, the vector (G_p(y) - g(y))_{y in N(x)} (0 where y in T(p)).
Transition key: (L_l, M_l, L_{l+1}) -> M_{l+1}. Reports the number of keys, the number of keys with two different
outcomes (a conflict kills the finite-table route), the range of matrix entries, and new keys per band.
Usage: python3 setrans.py K"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    table = defaultdict(Counter); first = {}; entries = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        out = []
        def rec(qq, T, AL, B, depth, pid):
            if qq.kind != "gen": return
            for u in qq.subs:
                if u["deg"]: continue
                t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
                out.append(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]},
                                depth=depth, lab=u["lab"], unit=u["C"][0] == 1))
                rec(u["P"], t, al, b, depth + 1, len(out) - 1)
        rec(q, (0, 0), (0, 0), 0, 1, None)
        bysq = defaultdict(list)
        for i, p in enumerate(out):
            for s in p["sq"]: bysq[s].append(i)
        def G(i, y):
            p = out[i]; Gc = globs[p["C"]]; return Gc(gs(y, p["t"])) + dot(p["al"], y) + p["b"]
        inn0, bd0 = interior_boundary(q.sq)
        for x in inn0:
            sq4 = sqs_at(x); nb = [ga(x, d) for d in N4]
            maxd = max(out[i]["depth"] for s in sq4 for i in bysq[s])
            prev = None
            for l in range(1, maxd + 1):
                own = []
                for s in sq4:
                    cand = [i for i in bysq[s] if out[i]["depth"] == l]
                    if not cand:   # tower ended: keep the deepest piece (a unit)
                        cand = [max((i for i in bysq[s] if out[i]["depth"] < l), key=lambda i: out[i]["depth"])]
                    own.append(tuple(sorted(cand)))
                ids = sorted(set(i for o in own for i in o))
                pids = sorted(set(out[i]["pid"] for i in ids), key=lambda v: -1 if v is None else v)
                L = tuple((tuple(sorted(out[i]["lab"] for i in o)), tuple(ids.index(i) for i in o),
                           tuple(pids.index(out[i]["pid"]) for i in o)) for o in own)
                L = L + (tuple(out[i]["unit"] for i in ids),)
                M = tuple(tuple(tuple(0 if y in verts_of(out[i]["sq"]) else G(i, y) - g(y) for y in nb) for i in o)
                          for o in own)
                for row in M:
                    for v in row:
                        for e in v: entries[e] += 1
                if prev is not None:
                    key = (prev[0], prev[1], L)
                    table[key][M] += 1
                    if key not in first: first[key] = (q.C[0] - 1) // 100
                prev = (L, M)
    conf = [k for k, c in table.items() if len(c) > 1]
    print("transition keys:", len(table), " keys with two outcomes:", len(conf))
    print("matrix entry range:", dict(sorted(entries.items())))
    nb_ = Counter(first.values())
    print("new keys per band of 100:", [nb_[b] for b in range(max(nb_) + 1)] if nb_ else [])
    for k in conf[:3]: print("conflict:", k, dict(table[k]))
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
