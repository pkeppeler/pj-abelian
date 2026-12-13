"""L23 M6d: for the diamond circles, Lemma 4.6's interior formula Lap g_k = (-1)^(x1+x2) - [x1 = 0] on T_k' agrees
with the Lemma 10.3 rule 3 - k - 1[cent] at every point of T_k' on >= 2 subtile boundaries, for the Def. 9.3
decomposition of sec. 9.6/9.7 (pieces T_{k-1}, T_{k-1} + (0,2), four unit squares; Annals' frame, centre (0,k)).
At points on <= 1 boundary the agreement is automatic (restriction). Numerical, k <= KMAX. No translates (no lattice).
Usage: python3 annals_diamond_krule.py KMAX"""
import sys
from collections import Counter
def sqs_T(k, c):   # squares (lower-left) of the diamond D_k centred at c = (0, cy): |a+1/2| + |b+1/2-cy| <= k
    return {(a, b) for a in range(-k - 1, k + 1) for b in range(c[1] - k - 1, c[1] + k + 1) if abs(2 * a + 1) + abs(2 * b + 1 - 2 * c[1]) <= 2 * k}
def bd(S):
    cnt = Counter()
    for (a, b) in S:
        for v in ((a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)): cnt[v] += 1
    return {v for v, n in cnt.items() if n < 4}
K = int(sys.argv[1]); st = Counter(); bad = []
for k in range(2, K + 1):
    T = sqs_T(k, (0, k))
    pieces = [sqs_T(k - 1, (0, k - 1)), sqs_T(k - 1, (0, k + 1)), {(k - 1, k)}, {(-k, k - 1)}, {(k - 1, k - 1)}, {(-k, k)}]
    assert set().union(*pieces) == T, k
    B = [bd(P) for P in pieces]
    for x1 in range(-k, k + 1):
        for x2 in range(0, 2 * k + 1):
            if abs(x1) + abs(x2 - k) > k - 1: continue          # T_k'
            kk = sum(1 for b_ in B if (x1, x2) in b_)
            if kk < 2: continue
            f = (1 if (x1 + x2) % 2 == 0 else -1) - (1 if x1 == 0 else 0)
            rule = 3 - kk - (1 if (x1, x2) == (0, k) else 0)
            st["k=%d" % kk] += 1
            if f != rule: bad.append((k, (x1, x2), kk, f, rule))
for kk in sorted(st): print("  ", kk, st[kk])
print("mismatches:", len(bad), bad[:5])
print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
