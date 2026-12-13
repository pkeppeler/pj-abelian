"""L24 test 15 (sestep): one-level descent of SE (also re-does the unit test). For every seam end (P, B, C, x, y, A) (generic C0, pieces to depth DMAX
for P, B, C, A; full depth for the unit pieces), let U_A be a unit piece (circle of curvature 1) of A's hierarchy
owning one of A's squares at x. dev = G_A(y) - g(y), dev_unit = G_{U_A}(y) - g(y).
Test: dev == dev_unit (iterated ghost inheritance down A's tower). If so, SE is a statement about the explicit
quadratic odometers of unit pieces at x. Also tabulates dev_unit against the unit data
(circle of U_A, circle of the unit piece U_y of B or C containing the edge square, slope difference).
Usage: python3 seunit.py K [DMAX=3]"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def tree(q, T, AL, B, out, dmax):
    def add(rec): out.append(rec); return len(out) - 1
    root = add(dict(pid=None, C=q.C, t=T, al=AL, b=B, sq={ga(s, T) for s in q.sq}, depth=0))
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen": return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = add(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]}, depth=depth))
            rec(u["P"], t, al, b, depth + 1, me)
    rec(q, T, AL, B, 1, root)

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); tab = defaultdict(Counter); ex = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]; out = []
        tree(q, (0, 0), (0, 0), 0, out, dmax)
        for (u, al, beta) in q.nb: tree(q, u, al, beta, out, dmax)
        n = len(out)
        V = [verts_of(p["sq"]) for p in out]
        kids = defaultdict(list)
        for i, p in enumerate(out): kids[p["pid"]].append(i)
        def ancs(i):
            a = set(); cur = out[i]["pid"]
            while cur is not None: a.add(cur); cur = out[cur]["pid"]
            return a
        AN = [ancs(i) for i in range(n)]
        near = set(q.h)
        at = defaultdict(list)
        for i in range(n):
            if out[i]["depth"] <= dmax:
                for x in V[i] & near: at[x].append(i)
        unit_of = {}   # square -> list of unit piece ids
        for i, p in enumerate(out):
            if p["C"][0] == 1:
                for s in p["sq"]: unit_of.setdefault(s, []).append(i)
        def G(i, x):
            p = out[i]; Gc = globs[p["C"]]; return Gc(gs(x, p["t"])) + dot(p["al"], x) + p["b"]
        for Pi in range(n):
            if out[Pi]["depth"] > dmax: continue
            ks = [k for k in kids.get(Pi, []) if out[k]["depth"] <= dmax]
            for bi in ks:
                for ci in ks:
                    if bi == ci: continue
                    Bp, Cp = out[bi], out[ci]
                    for x in V[bi] & V[ci] & near:
                        sq4 = sqs_at(x)
                        for (d, (a_, b_)) in ESQ:
                            if not (sq4[a_] in Bp["sq"] and sq4[b_] in Cp["sq"]): continue
                            if sq4[a_] in Cp["sq"] or sq4[b_] in Bp["sq"]: continue
                            y = ga(x, d)
                            rest = [s for s in sq4 if s not in Bp["sq"] and s not in Cp["sq"]]
                            if not rest: continue
                            for Ai in at[x]:
                                A = out[Ai]
                                if y in V[Ai] or not all(s in A["sq"] for s in rest): continue
                                if any(s in A["sq"] for s in sq4 if s not in rest): continue
                                if Ai == Pi or Ai in AN[Pi]: continue
                                dev = G(Ai, y) - g(y)
                                subA = [k for k in kids.get(Ai, []) if any(s_ in out[k]["sq"] for s_ in rest)]
                                one = [k for k in subA if all(s_ in out[k]["sq"] for s_ in rest)]
                                if one:
                                    d1 = G(one[0], y) - g(y)
                                    st["one level down, A' owns all of A's squares at x: (dev A, dev A') = (%s, %s)" % (dev, d1)] += 1
                                elif subA:
                                    d1 = sorted(set(G(k, y) - g(y) for k in subA))
                                    st["one level down, A's squares at x split (x on a seam of A): dev A = %s, dev A' in %s" % (dev, d1)] += 1
                                us = [w for s in rest for w in unit_of.get(s, []) if Ai in AN[w] or w == Ai]
                                if not us: st["no unit piece found"] += 1; continue
                                du = set(G(w, y) - g(y) for w in us)
                                same = du == {dev}
                                st["dev == dev_unit for every unit piece of A at x: %s" % same] += 1
                                if not same and len(ex) < 5: ex.append((q.C, x, y, out[Ai]["C"], dev, sorted(du)))
                                for w in us:
                                    ub = [v for v in unit_of.get(sq4[a_], []) if bi in AN[v] or v == bi]
                                    for v in ub:
                                        dal = gs(out[w]["al"], out[v]["al"])
                                        tab[(out[w]["C"][1][0] % 4, out[v]["C"][1][0] % 4, d)][G(w, y) - g(y)] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("differs:", e)
    amb = [k for k, c in tab.items() if len(c) > 1]
    print("unit-data classes:", len(tab), " ambiguous (both dev values):", len(amb))
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
