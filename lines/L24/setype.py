"""L24 test 13: finite-type exploration for the seam-end lemma SE (orchestrator's request).
For every seam end (P, B, C, x, y, A) as in seamend.py (generic C0, pieces = T0, its six neighbours and their
hierarchies to depth DMAX), define its TYPE at window w:
  - the relation class (A first-level subtile of P / A outside P / A strictly inside P), overlap flag (A, P share a
    square), centre flag (x the centre of a piece containing x in its interior);
  - the label paths from Q = lca(A, P) down to A, P, B, C (labels (i, sign) of Def. 9.3; a level-0 tile other than T0
    is labelled by its lattice offset index), and for Q's quadruple the flags (c2 > c3, c4 = 0, which c_i = 1);
  - for each level l = 1..w below Q: the ownership pattern of the four squares at x by level-l pieces under Q
    (as label paths), with x's edge to y marked;
  all modulo the central symmetry (180 degrees, which maps T_i^+ to T_i^-).
Measures: (a) is dev a function of the type? (number of types with both dev values); (b) number of distinct types
per curvature band.  Usage: python3 setype.py K [DMAX=3] [w=2]"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def tree(q, T, AL, B, rootlab, dmax, out):
    def add(rec): out.append(rec); return len(out) - 1
    root = add(dict(pid=None, C=q.C, t=T, al=AL, b=B, sq={ga(s, T) for s in q.sq}, depth=0, lab=rootlab, q=q))
    def rec(qq, T, AL, B, depth, pid):
        if qq.kind != "gen" or depth > dmax: return
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            me = add(dict(pid=pid, C=u["C"], t=t, al=al, b=b, sq={ga(s, T) for s in u["sq"]}, depth=depth,
                          lab=u["lab"], q=u["P"]))
            rec(u["P"], t, al, b, depth + 1, me)
    rec(q, T, AL, B, 1, root)

def qflags(qq):
    if qq is None or qq.kind != "gen": return ("unit",)
    cs = [p[0] for p in qq.P]
    c4 = 2 * sum(cs) - qq.C[0]
    return (cs[1] > cs[2], c4 == 0, tuple(c == 1 for c in cs), tuple(c == 0 for c in cs))

FLIP = {"+": "-", "-": "+"}
def flipped(lab):
    return (lab[0], FLIP[lab[1]]) if isinstance(lab, tuple) and len(lab) == 2 and lab[1] in FLIP else lab

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    w = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    types = defaultdict(Counter); firstband = {}
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]; out = []
        tree(q, (0, 0), (0, 0), 0, "T0", dmax, out)
        vs, as_ = AO.vi0(q)
        for (u, al, beta) in q.nb:
            idx = None
            for i, v in enumerate(vs):
                if u == v: idx = "+%d" % (i + 1)
                if u == gk(-1, v): idx = "-%d" % (i + 1)
            tree(q, u, al, beta, "nb" + str(idx), dmax, out)
        n = len(out)
        V = [verts_of(p["sq"]) for p in out]
        kids = defaultdict(list)
        for i, p in enumerate(out): kids[p["pid"]].append(i)
        def ancs(i):
            a = []; cur = out[i]["pid"]
            while cur is not None: a.append(cur); cur = out[cur]["pid"]
            return a
        def path(frm, to):
            """labels from frm (exclusive) down to to (inclusive); frm None = top level"""
            seq = []; cur = to
            while cur is not None and cur != frm: seq.append(out[cur]["lab"]); cur = out[cur]["pid"]
            return tuple(reversed(seq))
        near = set(q.h)
        at = defaultdict(list)
        for i in range(n):
            for x in V[i] & near: at[x].append(i)
        cents = set()
        for i, p in enumerate(out):
            sq = p["sq"]; m = len(sq)
            sx = sum(2 * a + 1 for (a, b) in sq); sy = sum(2 * b + 1 for (a, b) in sq)
            if sx % (2 * m) == 0 and sy % (2 * m) == 0:
                c_ = (sx // (2 * m), sy // (2 * m))
                if c_ in interior_boundary(sq)[0]: cents.add(c_)
        def G(i, x):
            p = out[i]; Gc = globs[p["C"]]; return Gc(gs(x, p["t"])) + dot(p["al"], x) + p["b"]
        for Pi in range(n):
            ks = kids.get(Pi, [])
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
                                dev = G(Ai, y) - g(y)
                                aA = ancs(Ai); aP = ancs(Pi)
                                if A["pid"] == Pi: cls = "sub"
                                elif Pi in aA: cls = "deep"
                                elif Ai == Pi or Ai in aP: continue
                                else: cls = "out"
                                # lca
                                setA = set(aA) | {Ai}; Q = Pi
                                while Q is not None and Q not in setA: Q = out[Q]["pid"]
                                ov = bool(A["sq"] & out[Pi]["sq"])
                                ce = x in cents
                                def pat(level):
                                    res = []
                                    for s in sq4:
                                        lab = None
                                        for j in at[x]:
                                            if s in out[j]["sq"]:
                                                pj = path(Q, j)
                                                if len(pj) == level and (Q is None or Q in ancs(j)):
                                                    lab = (lab or ()) + (pj,)
                                        res.append(lab)
                                    return tuple(res) + (d,)
                                qq = out[Q]["q"] if Q is not None else None
                                key = (cls, ov, ce, qflags(qq), path(Q, Ai), path(Q, Pi), path(Q, bi), path(Q, ci),
                                       tuple(pat(l) for l in range(1, w + 1)))
                                # 180-degree symmetry: flip all signs, rotate pattern by 2 and reverse d
                                def flipkey(kk):
                                    def fp(pth): return tuple(flipped(l) for l in pth)
                                    pats = []
                                    for pt in kk[8]:
                                        sqs = pt[:4]; dd = pt[4]
                                        rot = (sqs[2], sqs[3], sqs[0], sqs[1])
                                        rot = tuple(None if s is None else tuple(fp(p) for p in s) for s in rot)
                                        pats.append(rot + ((-dd[0], -dd[1]),))
                                    return kk[:4] + (fp(kk[4]), fp(kk[5]), fp(kk[6]), fp(kk[7]), tuple(pats))
                                key = min(key, flipkey(key), key=repr)
                                types[key][dev] += 1
                                band = (q.C[0] - 1) // 50
                                if key not in firstband: firstband[key] = band
    conflict = [k for k, c in types.items() if len(c) > 1]
    print("types:", len(types), " types with both dev values:", len(conflict))
    nb = Counter(firstband.values())
    print("new types per band of 50:", [nb[b] for b in range(max(nb) + 1)])
    for k in conflict[:5]: print("conflict", k, dict(types[k]))
    print("K =", K, "DMAX =", dmax, "w =", w, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
