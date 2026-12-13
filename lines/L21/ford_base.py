"""L21 ford_base.py (JC.md sec. 2.40): item 4 data, the (B) base clauses for Ford A and for the c4 = 0 centre.
L27/L24 builders read-only. For every generic C0 <= K, every k = 3 junction x of T0 and the c4 = 0 centre, and A the
level-1 subtile owning exactly two of the four squares at x:
  Ford A: k = the neighbour index of A's own world owning the other two squares (unique?), and whether that direction's
          parent q_A.P[k // 2] is the LINE (c = 0); A's slot label; X's parents' types; whether A's two squares lie in
          one level-1 subtile of A (one-owner, word FF) or split (same-sign / opposite-sign labels).
  centre: type of A; split at A with same-sign labels?; X's parents' types (Ford/unit/generic).
Usage: python3 ford_base.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        cands = [("junction", x) for x in verts_of(q.sq)]
        if c4 == 0 and q.D[0] % 2 == 0 and q.D[1] % 2 == 0: cands.append(("centre", (q.D[0] // 2, q.D[1] // 2)))
        ptypes = "".join(sorted(ctype(p) for p in q.P))
        for kind, x in cands:
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if kind == "junction" and len(set(ids)) != 3: continue
            for Ai in set(ids):
                if ids.count(Ai) != 2: continue
                A = W[Ai]; tA = ctype(A["C"])
                if kind == "junction" and tA != "F": continue
                qA = quads[A["C"]] if A["C"] in quads else None
                sqA = [gs(s, A["t"]) for s in sq4 if owners[s][0] == Ai]
                xA = gs(x, A["t"])
                # one-owner or split at A, with labels
                WA = full_world(qA, (0, 0), (0, 0), 0)
                k1 = [i for i, p in enumerate(WA) if p["pid"] == 0]
                own = [[i for i in k1 if s in WA[i]["sq"]] for s in sqA]
                if set(own[0]) & set(own[1]): split = "one-owner"
                else:
                    sg = sorted(WA[o[0]]["lab"][1] for o in own)
                    split = "split same-sign" if sg[0] == sg[1] else "split opposite-sign"
                # position of x on A's square block, in units of A's Farey parents
                import math
                qq = math.isqrt(A["C"][0]); fp = sorted([math.isqrt(c[0]) for c in qA.P if c[0] > 0], reverse=True)
                xs = [s_[0] for s_ in qA.sq]; ys = [s_[1] for s_ in qA.sq]; x0, y0 = min(xs), min(ys)
                rel = (xA[0] - x0, xA[1] - y0)
                def nm(t):
                    for lab, val in (("0", 0), ("q", qq), ("q1", fp[0] if fp else -1), ("q2", fp[1] if len(fp) > 1 else -1)):
                        if t == val: return lab
                    return "other"
                pos = (nm(rel[0]), nm(rel[1]))
                if kind == "junction":
                    roots = [i for i, p in enumerate(WA) if p["depth"] == 0]
                    other = [gs(s, A["t"]) for s in sq4 if owners[s][0] != Ai]
                    ks = sorted({roots.index(r) - 1 for s in other for r in roots if s in WA[r]["sq"]})
                    if len(ks) != 1: st[("junction, Ford A", "world direction not unique", len(ks))] += 1; continue
                    linedir = qA.P[ks[0] // 2][0] == 0
                    st[("junction, Ford A", "world direction is the LINE direction", linedir, "A at x", split, "A slot", A["lab"])] += 1
                    st[("junction, Ford A", "A slot index", A["lab"][0], "c4(X) = 0", c4 == 0, "X parents", ptypes)] += 1
                    st[("junction, Ford A", "c4=0" if c4 == 0 else "c4>0", "slot", A["lab"][0], "x - corner(A) in (q, q1, q2)", pos)] += 1
                    if not linedir and len(ex) < 6: ex.append((q.C, x, A["C"], qA.P, ks))
                else:
                    st[("centre", "A type", tA, "A at x", split, "X parents", ptypes)] += 1
                    st[("centre", "x - corner(A) in (q, q1, q2)", pos)] += 1
    out = ["ford_base.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)] + ["  not-line example: %s" % (e,) for e in ex]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "ford_base_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
