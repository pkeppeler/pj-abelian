"""L24 test 20 (A2, junit_tc): unit data at the junctions + the tower-chain test.
For generic C0 and each junction x of T0 (k = 3, no overlap square at x), plus the centre when c4 = 0: A = the
subtile owning two squares, y = the neighbour across the seam between the other two, e = y - x. U = a unit piece in
A's hierarchy containing x and x - e; V = a unit piece (in B's or C's hierarchy) containing x and y.
Records: depths of U and V below T0 (branch lengths below lca(U, V) = T0), the unit circles z_U, z_V, the corners
c = x - t, the slope difference (alpha_U - alpha_V).e, N_{A->U}, and dev(U) = G_U(y) - G_V(y), split as
   dev(U) = h(z_U, c_U, e) - h(z_V, c_V, e) + (alpha_U - alpha_V).e      [h = unit-quadratic increment, explicit]
Checks the split, and whether dev(U) is a function of (z_U, z_V, c_U, c_V, e) alone or needs the slope difference.
Usage: python3 junit.py K"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def build(q, out):
    def rec(qq, T, AL, B, depth, pid, top):
        if qq.kind != "gen": return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            out.append(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]}, depth=depth,
                            lab=u["lab"], top=top if top else u["lab"]))
            rec(u["P"], t, al, b, depth + 1, len(out) - 1, top if top else u["lab"])
    rec(q, (0, 0), (0, 0), 0, 1, None, None)

def unit_incr(C, c, e):
    """g_unit(c + e) - g_unit(c) for the canonical unit odometer of circle C = (1, 1 + 2z)."""
    zr, zi = (C[1][0] - 1) // 2, C[1][1] // 2
    def gu(z): return Fr((1 + zr) * (z[0] * z[0] - z[0]) - zr * (z[1] * z[1] - z[1]), 2) + zi * z[0] * z[1]
    return gu(ga(c, e)) - gu(c)

where = []
def main():
    global where
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    st = Counter(); func = defaultdict(Counter); depths = Counter(); slopes = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]; out = []; build(q, out)
        kids = defaultdict(list)
        for i, p in enumerate(out): kids[p["pid"]].append(i)
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        unitsat = defaultdict(list)
        for i, p in enumerate(out):
            if p["C"][0] == 1:
                for v in verts_of(p["sq"]): unitsat[v].append(i)
        def G(i, z):
            p = out[i]; Gc = globs[p["C"]]; return Gc(gs(z, p["t"])) + dot(p["al"], z) + p["b"]
        def Ncount(topi_lab, u, x):
            # count same-sign Ford seam ends at x along the chain from the level-1 subtile to u (exclusive of u)
            ch = []; cur = out[u]["pid"]
            while cur is not None: ch.append(cur); cur = out[cur]["pid"]
            cnt = 0
            for lvl in ch:
                p = out[lvl]
                if not isford.get(p["C"], False): continue
                sq4 = [s for s in sqs_at(x) if s in p["sq"]]
                own = [frozenset(k for k in kids.get(lvl, []) if s in out[k]["sq"]) for s in sq4]
                labs = set().union(*own) if own else set()
                if len(labs) == 2 and all(len(o) == 1 for o in own) and len({out[k]["lab"][1] for k in labs}) == 1:
                    cnt += 1
                    below = [k for k in labs]
                    where.append((p["depth"], p["C"][0], tuple(sorted(out[k]["C"][0] == 1 for k in labs))))
            return cnt
        for x in inn0:
            at = [u for u in nd if x in interior_boundary(u["sq"])[1]]
            sq4 = sqs_at(x)
            own = [[u for u in nd if s in u["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            if not (len(at) == 3 or (x == cent and len(at) == 2)): continue
            cnt = Counter(o[0]["lab"] for o in own)
            if len(at) == 3:
                A = [u for u in at if cnt[u["lab"]] == 2][0]
                tag = "junction"
            else:
                A = at[0]; tag = "centre"
            ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
            for (d, (a_, b_)) in ESQ:
                y = ga(x, d)
                if y in verts_of(A["sq"]): continue
                e = d; xm = gs(x, e)
                Us = [u for u in unitsat[x] if out[u]["top"] == A["lab"] and xm in verts_of(out[u]["sq"])]
                Vs = [v for v in unitsat[x] if y in verts_of(out[v]["sq"]) and out[v]["top"] != A["lab"]]
                anysame = any(out[u]["C"] == out[v]["C"] and all(G(u, z) == G(v, z) for z in ((0, 0), (1, 0), (0, 1), (5, 3)))
                              for u in Us for v in Vs)
                if Us and Vs: st["%s (x, y): SOME choice of U, V is a chain pair: %s" % (tag, anysame)] += 1
                # tower chain test: a piece P strictly below A on A's tower at x (x, x - e in P, y not in P), and a piece Q
                # containing x and y, with identical global extensions
                Ps_ = [i for i, p in enumerate(out) if p["top"] == A["lab"] and p["depth"] >= 2 and x in verts_of(p["sq"])
                       and xm in verts_of(p["sq"]) and y not in verts_of(p["sq"])]
                Qs_ = [i for i, p in enumerate(out) if x in verts_of(p["sq"]) and y in verts_of(p["sq"]) and p["top"] != A["lab"]]
                def same_glob(i, j):
                    return out[i]["C"] == out[j]["C"] and all(G(i, z) == G(j, z) for z in ((0, 0), (1, 0), (0, 1), (5, 3)))
                tc = any(same_glob(i, j) for i in Ps_ for j in Qs_)
                st["%s (x, y): a piece P on A's tower below A is chained with a piece containing x, y: %s" % (tag, tc)] += 1
                for u in Us:
                    for v in Vs:
                        dev = G(u, y) - G(v, y)
                        cu = gs(x, out[u]["t"]); cv = gs(x, out[v]["t"])
                        hdiff = unit_incr(out[u]["C"], cu, e) - unit_incr(out[v]["C"], cv, e)
                        dal = dot(gs(out[u]["al"], out[v]["al"]), e)
                        st["split identity holds: %s" % (dev == hdiff + dal)] += 1
                        where = []
                        Nn = Ncount(A["lab"], u, x)
                        for (dpt, cc, unitflags) in where:
                            st["%s: the counted Ford level: its two subtiles at x are unit pieces %s; Ford circle is the parent of U: %s" % (
                                tag, unitflags, out[u]["pid"] is not None and out[out[u]["pid"]]["C"][0] == cc and out[out[u]["pid"]]["depth"] == dpt)] += 1
                        st["%s: dev(U) = %d, N = %d, dev(A) = %d" % (tag, int(dev), Nn, int(G(u, y) + Nn - g(y)) if False else int(dev + Nn))] += 1
                        depths[(tag, out[u]["depth"], out[v]["depth"])] += 1
                        slopes[int(dal)] += 1
                        same = out[u]["C"] == out[v]["C"] and all(G(u, z) == G(v, z) for z in ((0, 0), (1, 0), (0, 1), (5, 3)))
                        st["%s: U and V in one chain (same unit circle, identical global extension): %s" % (tag, same)] += 1
                        key = (out[u]["C"], out[v]["C"], cu, cv, e)
                        func[key][int(dev)] += 1
    amb = sum(1 for c in func.values() if len(c) > 1)
    for k in sorted(st): print("  ", k, st[k])
    print("dev(U) a function of (z_U, z_V, c_U, c_V, e)? keys %d, ambiguous %d" % (len(func), amb))
    print("slope difference (alpha_U - alpha_V).e: min %d max %d, distinct %d" % (min(slopes), max(slopes), len(slopes)))
    md = Counter()
    for (tag, du, dv), n in depths.items(): md[(tag, max(du, dv))] += n
    print("max branch depth below T0 (junction/centre): ", dict(sorted(md.items())))
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
