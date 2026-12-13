"""L24 test 6 (TS): S-adjacent seams are single-chain seams.
For each C0 (1 < c0 <= K) and each pair of level-1 subtiles (A, R) of T0 with T(A) n T(R) != {} and R's circle a
parent of A's circle (the S-adjacent pairs T_a^s / T_b^-s, and the special pairs too, recorded separately):
  TS1: the pieces rho of A's hierarchy that are in R's chain (same circle, G_rho = G_R) cover T(R) n T(A)
       (all common vertices); also recorded: whether ONE such piece suffices;
  TS2: for every common vertex x other than the two ends of the seam path, Nbar(x) lies in T(R) u (those pieces).
Ends of the seam = common vertices with exactly one common neighbour (path ends).
Usage: python3 tsseam.py K"""
import sys, time
from collections import Counter
from l24common import *
from thick import hierarchy, key_of

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        H = hierarchy(q, quads, globs)
        nd = [u for u in q.subs if not u["deg"]]
        for A in nd:
            for R in nd:
                if A is R or R["C"][0] >= A["C"][0]: continue
                if R["C"] not in quads.get(A["C"], AO.Q()).P if A["C"] in quads else True: continue
                VA, VR = verts_of(A["sq"]), verts_of(R["sq"])
                com = VA & VR
                if not com: continue
                kind = "Sadj" if A["lab"][1] != R["lab"][1] else "same"
                kR = key_of(globs, R["C"], R["t"], R["al"], R["b"])
                rhos = [h for h in H if h[6] == A["lab"] and h[0] == R["C"] and key_of(globs, *h[:4]) == kR]
                Vrho = set()
                for h in rhos: Vrho |= verts_of(h[4])
                st[kind + " single piece suffices: %s" % any(com <= verts_of(h[4]) for h in rhos)] += 1
                if not com <= Vrho:
                    st[kind + " TS1 FAIL"] += 1
                    if len(ex) < 6: ex.append((q.C, A["lab"], R["lab"], len(rhos)))
                    continue
                st[kind + " TS1 ok"] += 1
                ends = [x for x in com if sum(1 for d in N4 if ga(x, d) in com) <= 1]
                bad = [x for x in com if x not in ends and not all(ga(x, d) in VR or ga(x, d) in Vrho for d in N4)]
                st[kind + " TS2 " + ("ok" if not bad else "FAIL")] += 1
                st[kind + " ends=%d" % len(ends)] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("TS1 failure", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
