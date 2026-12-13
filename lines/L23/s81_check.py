"""L23 M7: Lemma S81 (string concatenation) and string uniqueness, checked on the standard triangular lattice.

After an orientation-preserving linear map, the touching graph of any regular tiling (Thm 7.4 / Lemma 8.2) is Z^2 with
edges +-(1,0), +-(0,1), +-(1,1). Linear maps preserve lattice points, adjacency, half-planes and area ratios, so
S81 and uniqueness are statements about this single graph G.

String (Annals sec. 8): A = P^0, ..., P^n = B, consecutive points G-adjacent; each interior P^m lies in the closed left
half-plane H of the ray AB and is G-adjacent to a point strictly right of the line AB. We consider SIMPLE strings (no
repeated point). Annals' "unique" can only refer to these, since a string may otherwise backtrack.
Checks, for all B - A = (p, q) with max(|p|, |q|) <= N:
  U    exactly one simple string from A to B (exhaustive search inside the strip of admissible points);
  S81  (Annals' form) for every M = A + u + t(B - A) with det(B - A, u) = +1 (M strictly left, triangle area
       det/2) and |t| <= T, A and B not adjacent: string(A,B) = string(A,M) + string(M,B). FALSE in general
       (smallest counterexample A = (0,0), B = (-1,1), M = (0,-1)); reported, not asserted.
  S81c (corrected) the same with the extra hypothesis M in string(A,B): asserted.
  ADJ  the hypothesis is necessary: for adjacent A, B, string(A,B) = (A,B) and the concatenation through the third
       vertex M of the left face is not a string.
Usage: python3 s81_check.py N T
"""
import sys
from math import gcd

E = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
def adj(P, Q): return (Q[0] - P[0], Q[1] - P[1]) in E
def cross(u, v): return u[0] * v[1] - u[1] * v[0]

def strings(A, B, cap=50):
    """all simple strings from A to B"""
    d = (B[0] - A[0], B[1] - A[1])
    def side(P): return cross(d, (P[0] - A[0], P[1] - A[1]))   # > 0 left, < 0 right
    def ok_interior(P):
        if side(P) < 0: return False
        return any(side((P[0] + e[0], P[1] + e[1])) < 0 for e in E)
    out = []
    # bounded search: admissible points within the bounding box of A, B enlarged by 2
    xs = (min(A[0], B[0]) - 2, max(A[0], B[0]) + 2); ys = (min(A[1], B[1]) - 2, max(A[1], B[1]) + 2)
    def rec(path, seen):
        if len(out) > cap: return
        P = path[-1]
        for e in E:
            Q = (P[0] + e[0], P[1] + e[1])
            if Q in seen: continue
            if Q == B: out.append(path + [Q]); continue
            if not (xs[0] <= Q[0] <= xs[1] and ys[0] <= Q[1] <= ys[1]): continue
            if not ok_interior(Q): continue
            rec(path + [Q], seen | {Q})
    if adj(A, B): out.append([A, B])
    rec([A], {A})
    # dedupe
    uniq = []
    for s in out:
        if s not in uniq: uniq.append(s)
    return uniq

def main():
    N = int(sys.argv[1]); T = int(sys.argv[2])
    A = (0, 0)
    nU = nS = nAdj = nC = nF = 0; bad = []; first = None
    for p in range(-N, N + 1):
        for q in range(-N, N + 1):
            if (p, q) == (0, 0): continue
            B = (p, q)
            ss = strings(A, B)
            nU += 1
            if len(ss) != 1: bad.append(("U", B, len(ss), ss[:3])); continue
            S = ss[0]
            g = gcd(abs(p), abs(q))
            if g != 1: continue                   # unimodular triangles need primitive B - A
            # u with det(B - A, u) = 1: extended Euclid
            def egcd(a, b):
                if b == 0: return (a, 1, 0)
                g_, x, y = egcd(b, a % b); return (g_, y, x - (a // b) * y)
            g_, x, y = egcd(p, q)
            # p*x + q*y = +-1 ; we need p*u2 - q*u1 = 1
            sgn_ = g_
            u0 = (-y * sgn_, x * sgn_)
            assert cross((p, q), u0) == 1
            for t in range(-T, T + 1):
                M = (u0[0] + t * p, u0[1] + t * q)
                s1 = strings(A, M); s2 = strings(M, B)
                if len(s1) != 1 or len(s2) != 1: bad.append(("U-sub", B, M)); continue
                cat = s1[0] + s2[0][1:]
                if adj(A, B):
                    nAdj += 1
                    if cat == S: bad.append(("ADJ: concatenation is the string although A, B adjacent", B, M))
                else:
                    nS += 1
                    if M in S:
                        nC += 1
                        if cat != S: bad.append(("S81c", B, M, S, cat))
                    elif cat != S:
                        nF += 1
                        if first is None or max(map(abs, B + M)) < first[0]: first = (max(map(abs, B + M)), B, M)
    print("U: %d directions, unique simple string in all: %s" % (nU, not any(b[0] == "U" for b in bad)))
    print("S81: %d non-adjacent unimodular instances; Annals' form fails in %d (smallest %s); corrected form (M on the"
          " string) holds in all %d; ADJ: %d adjacent instances" % (nS, nF, first, nC, nAdj))
    print("failures:", len(bad), bad[:5])
    print("RESULT", "PASS" if not bad else "FAIL")
    sys.exit(0 if not bad else 1)

if __name__ == "__main__":
    main()
