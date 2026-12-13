"""Referee 13, item (viii): overlap levels in the towers used by Prop. SG-CH (COMPARE sec. 9.2, step 5) and by LAP 8.8.
For every generic C (1 < c <= K), canonical tile T, x in dT with an exit y (y in N(x) \\ T), every subtile S owning a
square of T at x, follow every branch of S's tower at x (Q_{l+1} a subtile of Q_l owning >= 1 of Q_l's squares at x)
down to units. At each step classify Q_l's squares at x:
  'overlap-all'  : every square of Q_l at x lies in two subtiles of Q_l (T_1^+ and T_1^-);
  'overlap-mixed': some but not all lie in two subtiles;
  'none'.
For the mixed case record whether Q_{l+1} owns all of Q_l's squares at x (so the one-owner clause applies) or not
(then neither the one-owner clause nor a clean two-subtile split describes the step), and the step value
G_{Q_l}(y) - G_{Q_{l+1}}(y). Uses l24common.py for the construction only.
Usage: python3 r13_overlap.py K"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L24"))
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    kind = {C: (("Ford" if any(p[0] == 0 for p in q.P) else "Diamond") if fd[C] else "generic") for C, q in quads.items()}
    st = Counter(); ex = []
    def kids_of(qq, T, AL, B):
        if qq.kind != "gen": return []
        out = []
        for u in qq.subs:
            if u["deg"]: continue
            t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
            out.append((u["P"], t, al, b, frozenset(ga(s, T) for s in u["sq"])))
        return out
    def G(p, x): return globs[p[0].C](gs(x, p[1])) + dot(p[2], x) + p[3]
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        root = (q, (0, 0), (0, 0), 0, frozenset(q.sq))
        inn0, bd0 = interior_boundary(q.sq)
        Vt = verts_of(q.sq)
        for x in bd0:
            exits = [ga(x, d) for d in N4 if ga(x, d) not in Vt]
            if not exits: continue
            for y in exits:
                stack = [root]
                while stack:
                    Ql = stack.pop()
                    msq = [s for s in sqs_at(x) if s in Ql[4]]
                    ch = [c for c in kids_of(*Ql[:4]) if any(s in c[4] for s in msq)]
                    if not ch: continue
                    mult = [sum(1 for c in ch if s in c[4]) for s in msq]
                    cls = "overlap-all" if all(m >= 2 for m in mult) else ("overlap-mixed" if any(m >= 2 for m in mult) else "none")
                    kd = kind.get(Ql[0].C, "unit")
                    for c in ch:
                        allown = all(s in c[4] for s in msq)
                        val = G(Ql, y) - G(c, y)
                        if Ql is not root and cls != "none":
                            key = "%s step, %s, child owns %s, value %d" % (kd, cls, "all" if allown else "part", val)
                            st[key] += 1
                            if cls == "overlap-mixed" and not allown and len(ex) < 5: ex.append((q.C, x, y, len(msq), mult))
                        if Ql is root and cls != "none": st["top level (T itself) %s" % cls] += 1
                        stack.append(c)
    for k_ in sorted(st): print("  ", k_, st[k_])
    for e_ in ex: print("  example mixed/part:", e_)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
