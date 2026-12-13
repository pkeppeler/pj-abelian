"""L27 (T7-D), family Dgg (parents D_k and two generic circles): witnesses at depth <= 3.
At every level-1 junction x of a Dgg circle whose two-square subtile A is a Diamond, follow B's (C's) tower at its
square of x down to the first Diamond, unit or Ford piece (depth <= DEP). Record the depth, the kind, and check the
encoding cell for cell: Diamond = odd L1 ball about its centroid; unit = one square; Ford = an axis-parallel q x q
square. Usage: python3 dgg_w3.py K [DEP=3]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1]); DEP = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    rad = lambda C: [m for m in range(1, 400) if 2 * m * (m + 1) == C[0]][0]
    st = Counter(); fails = []
    def ball(cen, m):
        out = set()
        for a in range(-m - 1, m + 1):
            for b in range(-m - 1, m + 1):
                s = ((cen[0] // 2) + a, (cen[1] // 2) + b)
                if abs(2 * s[0] + 1 - cen[0]) + abs(2 * s[1] + 1 - cen[1]) <= 2 * m: out.add(s)
        return out
    def enc_ok(p):
        kd = kind(p["C"]); sq = p["sq"]
        if kd == "U": return len(sq) == 1
        if kd == "F":
            xs = [a for a, b in sq]; ys = [b for a, b in sq]; w = max(xs) - min(xs) + 1
            return max(ys) - min(ys) + 1 == w and len(sq) == w * w and w * w == p["C"][0]
        cen = ga(get(p["C"]).D, gk(2, p["t"]))
        return sq == ball(cen, rad(p["C"]))
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C] or sorted(kind(P) for P in q.P) != ["D", "g", "g"]: continue
        W = []; world(q, (0, 0), (0, 0), 0, W, maxdepth=DEP)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        lvl1 = kids[0]
        for x in q.h:
            sq4 = sqs_at(x); own = [[i for i in lvl1 if s in W[i]["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]; rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                Ai = labs[rest[0]]
                if kind(W[Ai]["C"]) != "D": continue
                rec = []
                for Xi, si in ((Bi, a_), (Ci, b_)):
                    s = sq4[si]; cur = Xi; dd = 1
                    while kind(W[cur]["C"]) == "g" and dd < DEP:
                        c = [j for j in kids[cur] if s in W[j]["sq"]]
                        if not c: break
                        cur = c[0]; dd += 1
                    ok = kind(W[cur]["C"]) in "DUF"
                    rec.append((dd if ok else None, kind(W[cur]["C"]), ok and enc_ok(W[cur])))
                st[("witness (depth, kind) for B', C'", tuple(r[:2] for r in rec))] += 1
                good = all(r[0] is not None and r[2] for r in rec)
                st[("W at depth <= %d with encodable footprint" % DEP, good)] += 1
                if not good and len(fails) < 6: fails.append((q.C, x, rec))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
