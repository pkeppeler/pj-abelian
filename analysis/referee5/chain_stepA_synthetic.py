"""Referee 5: Step A of the chain induction as a purely combinatorial statement.
A chain = k copies T_j = j(s,s) + [0,m]^2 (0 <= j < k) of a square tile with the Lemma 4.1 piece layout for parents of
denominators (m - s, s): E1 = [0,m-s]^2, E2 = (s,s) + [0,m-s]^2, E3 = (m-s,0) + [0,s]^2, E4 = (0,m-s) + [0,s]^2.
Z = union of int T_j. Sub-pieces: all E_i of all T_j. Web = Z minus union of sub-piece interiors. Lap on the web is
taken from Annals Lemma 4.2 alone: a point of int T_j lying on c boundaries of T_j's pieces has Lap = 1, 0, -2 for
c = 2, 3, 4 (consistency between different j is asserted; c <= 1 for a web point is reported).
Step A: with Z^c burnt and sub-piece interiors frozen, Dhar burning (burn x iff #unburnt nbrs <= Lap(x) + 2) burns
the whole web. Checked for all 1 <= s < m <= M, gcd(m, s) = 1, 1 <= k <= kmax(m, s).
Usage: python3 chain_stepA_synthetic.py M
"""
import sys
from math import gcd
M = int(sys.argv[1]) if len(sys.argv) > 1 else 40
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def bd(a, b, sz, x):  # x on the boundary of the square (a,b)+[0,sz]^2 (Annals: distance < 2 to the complement)
    u, v = x[0] - a, x[1] - b
    return 0 <= u <= sz and 0 <= v <= sz and (u in (0, sz) or v in (0, sz))
def inside_int(a, b, sz, x):
    u, v = x[0] - a, x[1] - b
    return 0 < u < sz and 0 < v < sz
fails = []; nchk = 0
for m in range(2, M + 1):
    for s in range(1, m):
        if gcd(m, s) != 1: continue
        kmax = (m + s - 1) // s + 2
        for k in range(1, kmax + 1):
            nchk += 1
            copies = [(j * s, j * s) for j in range(k)]
            pcs = []
            for (a, b) in copies:
                for P in ((a, b, m - s), (a + s, b + s, m - s), (a + m - s, b, s), (a, b + m - s, s)):
                    if P not in pcs: pcs.append(P)
            Z = {(a + u, b + v) for (a, b) in copies for u in range(1, m) for v in range(1, m)}
            sub = {x for x in Z if any(inside_int(*P, x) for P in pcs)}
            web = Z - sub
            lap = {}
            bad = False
            for x in web:
                vals = set()
                for (a, b) in copies:
                    if inside_int(a, b, m, x):
                        mine = [P for P in ((a, b, m - s), (a + s, b + s, m - s), (a + m - s, b, s), (a, b + m - s, s))]
                        c = sum(bd(*P, x) for P in mine)
                        vals.add({2: 1, 3: 0, 4: -2}.get(c, None))
                if len(vals) != 1 or None in vals: bad = True; fails.append((m, s, k, "rule", x, vals)); break
                lap[x] = vals.pop()
            if bad: continue
            unb = set(Z); changed = True
            while changed:
                changed = False
                for x in list(unb):
                    if x in sub: continue
                    if sum((x[0] + d[0], x[1] + d[1]) in unb for d in N4) <= lap[x] + 2: unb.discard(x); changed = True
            if unb != sub: fails.append((m, s, k, "Step A", len(unb - sub)))
print(f"synthetic chains: {nchk} (m, s, k) with 1 <= s < m <= {M}, gcd 1; failures {len(fails)}")
for f in fails[:15]: print("  ", f)
print("RESULT:", "PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
