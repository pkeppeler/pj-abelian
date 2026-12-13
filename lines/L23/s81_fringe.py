"""L23 M8: (F) the left-fringe characterisation of Annals strings, on the standard triangular lattice (edges +-(1,0),
+-(0,1), +-(1,1); the normal form of every touching graph). For A, B not adjacent: the interior points of the unique
simple string from A to B are exactly the lattice points M != A, B in the closed left half-plane such that either
M lies on the open segment AB, or some neighbour N of M is strictly right and the open segments MN and AB cross.
Checked for all B - A with max(|p|, |q|) <= N.  Usage: python3 s81_fringe.py N"""
import sys
from collections import Counter
import s81_check as S
def cr(u, v): return u[0] * v[1] - u[1] * v[0]
def segcross(P, Q, R, T):
    d1 = cr((Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])); d2 = cr((Q[0] - P[0], Q[1] - P[1]), (T[0] - P[0], T[1] - P[1]))
    e1 = cr((T[0] - R[0], T[1] - R[1]), (P[0] - R[0], P[1] - R[1])); e2 = cr((T[0] - R[0], T[1] - R[1]), (Q[0] - R[0], Q[1] - R[1]))
    return d1 * d2 < 0 and e1 * e2 < 0
N = int(sys.argv[1]); st = Counter(); bad = []; A = (0, 0)
for p in range(-N, N + 1):
    for q in range(-N, N + 1):
        B = (p, q)
        if B == A or S.adj(A, B): continue
        ss = S.strings(A, B)
        if len(ss) != 1: bad.append(("not unique", B)); continue
        inner = set(ss[0][1:-1]); fr = set()
        for x in range(min(0, p) - 2, max(0, p) + 3):
            for y in range(min(0, q) - 2, max(0, q) + 3):
                M = (x, y)
                if M in (A, B) or cr(B, M) < 0: continue
                on_seg = cr(B, M) == 0 and 0 < M[0] * p + M[1] * q < p * p + q * q
                if on_seg or any(cr(B, (x + e[0], y + e[1])) < 0 and segcross(A, B, M, (x + e[0], y + e[1])) for e in S.E):
                    fr.add(M)
        st["directions"] += 1
        if fr != inner: bad.append((B, sorted(inner), sorted(fr)))
print(dict(st), "failures:", len(bad), bad[:3]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
