r"""L24 test 18: the Unit Lemma (UL), LAP.md sec. 8.6.
Pieces: T0, its six neighbours and their FULL hierarchies (down to unit pieces). For a chain of pieces
T = T^0 ⊃ T^1 ⊃ ... ⊃ T^m = U (each a subtile of the previous) through x, with y ∉ T, let
   N_{T->U}(x, y) = #{l < m : T^l is a Ford tile and T^l's squares at x lie in exactly two of its subtiles, of the
                     SAME sign}   (the same-sign Ford seam ends of FD-SG, LAP 8.5).
UL1 (tower): for every piece T, x ∈ ∂T, y ∈ N(x) \ T, and every unit piece U in T's hierarchy with x ∈ T(U):
   G_T(y) - G_U(y) = N_{T->U}(x, y).
UL2 (units): for every seam end (P, B, C, x, y, A) (as in seamend.py), every unit piece U in A's hierarchy owning one of
   A's squares at x, and every unit piece V owning a square of B or C along the edge xy:
   G_U(y) - G_V(y) + N_{A->U}(x, y) ∈ {0, 1}.
UL1 is checked for T = every piece of depth <= DT; UL2 for seam ends with P, B, C, A of depth <= 3.
Generic C0 only (FD tiles appear as pieces).  Usage: python3 ulcheck.py K [DT=2]"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def build(q, T, AL, B, out):
    def add(rec): out.append(rec); return len(out) - 1
    root = add(dict(pid=None, C=q.C, t=T, al=AL, b=B, sq={ga(s, T) for s in q.sq}, depth=0, lab=None))
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen": return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = add(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]}, depth=depth, lab=u["lab"]))
            rec(u["P"], t, al, b, depth + 1, me)
    rec(q, T, AL, B, 1, root)

def main():
    K = int(sys.argv[1]); DT = int(sys.argv[2]) if len(sys.argv) > 2 else 2; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {}
    for C, qq in quads.items(): isford[C] = any(p[0] == 0 for p in qq.P)
    st = Counter(); ex = []
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]; out = []
        build(q, (0, 0), (0, 0), 0, out)
        for (u, al, beta) in q.nb: build(q, u, al, beta, out)
        n = len(out)
        kids = defaultdict(list)
        for i, p in enumerate(out): kids[p["pid"]].append(i)
        V = [verts_of(p["sq"]) for p in out]
        unit_at = defaultdict(list)    # vertex -> unit piece ids
        for i, p in enumerate(out):
            if p["C"][0] == 1:
                for v in V[i]: unit_at[v].append(i)
        def G(i, z):
            p = out[i]; Gc = globs[p["C"]]; return Gc(gs(z, p["t"])) + dot(p["al"], z) + p["b"]
        def chain(top, u):
            c = []; cur = u
            while cur is not None and cur != top: c.append(cur); cur = out[cur]["pid"]
            return list(reversed(c)) if cur == top else None
        def Ncount(top, u, x):
            ch = chain(top, u)
            if ch is None: return None
            cnt = 0
            for lvl in [top] + ch[:-1]:
                p = out[lvl]
                if p["C"][0] <= 1 or not isford.get(p["C"], False): continue
                sq4 = [s for s in sqs_at(x) if s in p["sq"]]
                own = [frozenset(k for k in kids.get(lvl, []) if s in out[k]["sq"]) for s in sq4]
                labs = set().union(*own) if own else set()
                if len(labs) == 2 and all(len(o) == 1 for o in own):
                    signs = {out[k]["lab"][1] for k in labs}
                    if len(signs) == 1: cnt += 1
            return cnt
        near = set(q.h)
        # UL1
        for Ti, Tp in enumerate(out):
            if Tp["depth"] > DT or Tp["C"][0] <= 1: continue
            inn, bd = interior_boundary(Tp["sq"])
            for x in bd & near:
                ys = [ga(x, d) for d in N4 if ga(x, d) not in V[Ti]]
                for u in unit_at[x]:
                    if chain(Ti, u) is None: continue
                    Nn = Ncount(Ti, u, x)
                    for y in ys:
                        ok = G(Ti, y) - G(u, y) == Nn
                        st["UL1 %s" % ("ok" if ok else "FAIL")] += 1
                        st["UL1 N = %d" % Nn] += 1
                        if not ok and len(ex) < 6: ex.append(("UL1", q.C, x, y, Tp["C"], Tp["depth"], int(G(Ti, y) - G(u, y)), Nn))
        # UL2
        AN = {}
        def anc(i):
            if i not in AN:
                a = set(); cur = out[i]["pid"]
                while cur is not None: a.add(cur); cur = out[cur]["pid"]
                AN[i] = a
            return AN[i]
        at = defaultdict(list)
        for i in range(n):
            if out[i]["depth"] <= 3:
                for v in V[i] & near: at[v].append(i)
        for Pi in range(n):
            if out[Pi]["depth"] > 3: continue
            ks = [k for k in kids.get(Pi, []) if out[k]["depth"] <= 3]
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
                                if Ai == Pi or Ai in anc(Pi): continue
                                Us = [u for u in unit_at[x] if (u == Ai or Ai in anc(u)) and any(s in out[u]["sq"] for s in rest)]
                                Vs = [v for v in unit_at[x] if y in V[v] and (sq4[a_] in out[v]["sq"] or sq4[b_] in out[v]["sq"])]
                                for u in Us:
                                    Nn = Ncount(Ai, u, x)
                                    for v in Vs:
                                        val = G(u, y) - G(v, y) + Nn
                                        ok = val in (0, 1)
                                        st["UL2 %s" % ("ok" if ok else "FAIL")] += 1
                                        st["UL2 value %d (dev A = %d)" % (val, int(G(Ai, y) - g(y)))] += 1
                                        if not ok and len(ex) < 12: ex.append(("UL2", q.C, x, y, int(val)))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("failure", e)
    print("K =", K, "DT =", DT, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
