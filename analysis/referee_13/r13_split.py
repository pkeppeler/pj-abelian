"""Referee 13, second pass (b): the telescope of LAP 8.8 from A down to the SPLIT CHILD P_i only.
Variant of r13_tower.py: the walk stops at the first child that owns only part of its parent's squares at x
(the split child P_i of JC.md sec. 2.1). Reports which SG clauses the A -> P_i telescope uses, the kind of the split
level A', dev(P_i), and dev(A) - dev(P_i).
Original description follows.
Referee 13, items 2, 4, 5: the tower identity at the points of U, step by step.
For each generic C0 (c <= K), each x in U (junctions k = 3, and the c4 = 0 centre) and the one-exit seam end there
(A = the subtile of T0 owning two adjacent squares at x, y = the exit), follow EVERY branch of A's tower at x
(A = A^0 > A^1 > ... > unit, A^{m+1} a subtile of A^m owning >= 1 of A^m's squares at x) and classify each step:
  circle type of A^m (generic / Ford / Diamond), clause (one-owner, with the number of exits of A^m at x; or split),
  and the change dev(A^{m+1}) - dev(A^m), dev = G(y) - g(y).
Checks: generic steps never change dev (SG transported); FD one-owner steps never change dev; FD split steps change
dev by -eps with eps from Theorem FD-SG; dev(A) = dev(unit) + #(eps = 1 steps) on every branch; dev(A) = 1 - Lap g(x).
Reports how often each clause is USED, in particular the clauses that are not proved (generic corner, generic split,
Diamond corner). Uses l24common.py for the construction only.
Usage: python3 r13_split.py K"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L24"))
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    kind = {}
    for q in quads.values():
        kind[q.C] = ("Ford" if any(p[0] == 0 for p in q.P) else "Diamond") if fd[q.C] else "generic"
    st = Counter(); bad = []
    for q0 in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q0.C]: continue
        g = globs[q0.C]
        def kids_of(qq, T, AL, B):
            out = []
            if qq.kind != "gen": return out
            for u in qq.subs:
                if u["deg"]: continue
                t = ga(T, u["t"]); al = ga(u["al"], AL); b = B + u["b"] - dot(u["al"], T)
                out.append((u["P"], t, al, b, frozenset(ga(s, T) for s in u["sq"]), u["lab"]))
            return out
        def G(p, x):
            return globs[p[0].C](gs(x, p[1])) + dot(p[2], x) + p[3]
        subs1 = kids_of(q0, (0, 0), (0, 0), 0)
        V1 = [verts_of(p[4]) for p in subs1]
        inn0, bd0 = interior_boundary(q0.sq)
        def kk(x): return sum(1 for p, V in zip(subs1, V1) if x in V and any(s not in p[4] for s in sqs_at(x)))
        D0 = q0.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        U = [x for x in inn0 if kk(x) >= 3]
        if cent is not None and cent in inn0 and kk(cent) >= 2: U.append(cent)
        E = {frozenset((0, 1)): (0, 1), frozenset((1, 2)): (-1, 0), frozenset((2, 3)): (0, -1), frozenset((3, 0)): (1, 0)}
        for x in U:
            sq4 = sqs_at(x)
            for A in subs1:
                mine = [i for i in range(4) if sq4[i] in A[4]]
                if len(mine) != 2 or (mine[1] - mine[0]) % 4 not in (1, 3): continue
                rest = frozenset(i for i in range(4) if i not in mine)
                y = ga(x, E[rest])
                if y in verts_of(A[4]): continue
                d0 = G(A, y) - g(y); lx = lap_at(g, x)
                st["U tuples"] += 1
                if d0 != 1 - lx: bad.append(("F0", q0.C, x))
                # DFS over branches
                stack = [(A, d0, 0)]
                while stack:
                    P, dv, nplus = stack.pop()
                    if P[0].kind != "gen":   # unit (reached without a split: should not happen)
                        st["UNIT REACHED WITHOUT SPLIT"] += 1; bad.append(("no split", q0.C, x)); continue
                        st["branches"] += 1
                        if dv + nplus != d0: bad.append(("tower sum", q0.C, x))
                        st["bottom: dev(unit)=%d, #eps1=%d, dev(A)=%d" % (dv, nplus, d0)] += 1
                        continue
                    kd = kind[P[0].C]
                    msq = [s for s in sq4 if s in P[4]]
                    nex = sum(1 for d in N4 if ga(x, d) not in verts_of(P[4]))
                    ch = [c for c in kids_of(P[0], P[1], P[2], P[3]) if any(s in c[4] for s in msq)]
                    for c in ch:
                        allown = all(s in c[4] for s in msq)
                        clause = "one-owner, %d exit(s)" % nex if allown else "split"
                        dc = G(c, y) - g(y)
                        ch_ = dc - dv
                        st["step %s %s: change %d" % (kd, clause, ch_)] += 1
                        if kd == "generic" and ch_ != 0: bad.append(("generic step changes dev", q0.C, x, clause))
                        if kd != "generic" and allown and ch_ != 0: bad.append(("FD one-owner changes dev", q0.C, x))
                        if not allown:
                            st["split level A' = %s; dev(P_i) = %d; dev(A) - dev(P_i) = %d" % (kd, dc, d0 - dc)] += 1
                            st["split-child branches"] += 1
                            continue
                        stack.append((c, dc, nplus + (1 if ch_ == -1 else 0)))
                        if ch_ not in (0, -1): bad.append(("change not in {0,-1}", q0.C, x, kd, clause, ch_))
    for k_ in sorted(st): print("  ", k_, st[k_])
    for b_ in bad[:10]: print("  BAD", b_)
    print("K =", K, "bad:", len(bad), "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
