"""L27: independent check of (U), (F), (S81c) and the S81 counterexample on the triangular lattice graph G
(Z^2, edges +-(1,0), +-(0,1), +-(1,1)). Written from scratch; does not import L23 code. Exact integers only.

Definitions (see STRINGS.md). For A != B, d = B - A, D(P) = cross(d, P - A) (> 0: strictly left).
A string from A to B: a G-path A = P^0..P^n = B whose interior points have D >= 0 and a G-neighbour with D < 0.
Only simple strings.

Checks, for every d = (p, q) with max(|p|, |q|) <= N, A = (0, 0):
  U    Exhaustive DFS for simple strings whose interior points are admissible points of a window extending
       2 max(|p|,|q|) + 5 columns behind A and beyond B (see window_points; the strip of admissible points has
       bounded width, so the search space is finite). Exactly one simple string is found. Also: the admissible points in W induce
       a path graph (all degrees <= 2, connected), which is the structural lemma of STRINGS.md, sec. 2.
  F    For non-adjacent A, B: interior of the string == fringe set defined by segment crossings (exact sign tests),
       candidates M ranging over a box containing all points within distance 2 of the segment.
  S81c For primitive d, non-adjacent: EVERY M on the string with cross(d, M) = 1 (this enumerates all instances of
       the hypothesis), string(A,B) == string(A,M) + string(M,B)[1:]. Exhaustive per direction.
  S81-Annals (informational): M = u0 + t d, |t| <= T, cross(d, u0) = 1, M not on the string: count failures.
  REMARK  M (height 1) lies on string(A,B) iff 0 < cross(M, e*) < cross(B, e*), e* the edge vector maximising
       cross(d, e) (STRINGS.md, sec. 5 remark); checked on all instances above.
  CE   the counterexample A = (0,0), B = (-1,1), M = (0,-1), and all failures of the Annals form with every
       coordinate of B, M in {-1, 0, 1}.
Usage: python3 strings_check.py N T
"""
import sys
from math import gcd

E = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
ESET = set(E)


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(P, Q):
    return (P[0] - Q[0], P[1] - Q[1])


def add(P, Q):
    return (P[0] + Q[0], P[1] + Q[1])


def adjacent(P, Q):
    return sub(Q, P) in ESET


def admissible(A, B, P):
    d = sub(B, A)
    if cross(d, sub(P, A)) < 0:
        return False
    return any(cross(d, sub(add(P, e), A)) < 0 for e in E)


def window_points(A, B, W=None):
    """all admissible points of the window. Let c be the dominant coordinate of d (x if |p| >= |q|, else y).
    The window is the set of P whose c-coordinate lies within W of the closed range spanned by A_c and B_c
    (W = 2 max(|p|,|q|) + 5). Completeness: an admissible P has 0 <= D(P) <= m - 1 with m = max_e cross(d, e)
    <= 2 max(|p|,|q|), because D(P + e) = D(P) + cross(d, e) >= D(P) - m. For fixed c-coordinate this bounds the
    other coordinate to an interval of length <= m / |d_c| <= 2; we scan that interval with margin 2 and then test
    admissibility with the definition."""
    d = sub(B, A)
    p, q = d
    big = max(abs(p), abs(q))
    if W is None:
        W = 2 * big + 5
    m = max(cross(d, e) for e in E)
    pts = set()
    swap = abs(p) < abs(q)
    dc, do = (q, p) if swap else (p, q)        # dominant / other component of d
    ac, ao = (A[1], A[0]) if swap else (A[0], A[1])
    bc = B[1] if swap else B[0]
    for c in range(min(ac, bc) - W, max(ac, bc) + W + 1):
        # D = p*(y-A1) - q*(x-A0); in (c, o) coordinates D = +-(dc*(o-ao) - do*(c-ac)); bound |o - o0| from |D| <= m
        o0 = ao + (do * (c - ac)) // dc
        r = m // abs(dc) + 2
        for o in range(o0 - r, o0 + r + 1):
            P = (o, c) if swap else (c, o)
            if admissible(A, B, P):
                pts.add(P)
    return pts, W


def simple_strings(A, B, pts):
    """all simple G-paths A -> B with interior in pts (DFS)"""
    out = []

    def rec(path, seen):
        P = path[-1]
        for e in E:
            Q = add(P, e)
            if Q == B:
                out.append(path + [B])
                continue
            if Q in seen or Q not in pts:
                continue
            seen.add(Q)
            path.append(Q)
            rec(path, seen)
            path.pop()
            seen.discard(Q)
        if len(out) > 5:
            raise RuntimeError("too many strings")

    rec([A], {A})
    return out


def is_path_graph(pts):
    deg_ok = True
    for P in pts:
        if sum(add(P, e) in pts for e in E) > 2:
            deg_ok = False
    # connected
    start = next(iter(pts))
    seen = {start}
    stack = [start]
    while stack:
        P = stack.pop()
        for e in E:
            Q = add(P, e)
            if Q in pts and Q not in seen:
                seen.add(Q)
                stack.append(Q)
    return deg_ok and len(seen) == len(pts)


def string_of(A, B, cache={}):
    key = (A, B)
    if key not in cache:
        pts, _ = window_points(A, B)
        ss = simple_strings(A, B, pts)
        cache[key] = (ss, pts)
    return cache[key]


def proper_cross(P, Q, R, S):
    """open segments PQ and RS cross in a single interior point (strict sign test)"""
    d1 = cross(sub(Q, P), sub(R, P))
    d2 = cross(sub(Q, P), sub(S, P))
    e1 = cross(sub(S, R), sub(P, R))
    e2 = cross(sub(S, R), sub(Q, R))
    return d1 * d2 < 0 and e1 * e2 < 0


def fringe(A, B):
    d = sub(B, A)
    n2 = d[0] * d[0] + d[1] * d[1]
    out = set()
    for x in range(min(A[0], B[0]) - 3, max(A[0], B[0]) + 4):
        for y in range(min(A[1], B[1]) - 3, max(A[1], B[1]) + 4):
            M = (x, y)
            if M in (A, B):
                continue
            h = cross(d, sub(M, A))
            if h < 0:
                continue
            t = d[0] * (x - A[0]) + d[1] * (y - A[1])
            on_open_seg = h == 0 and 0 < t < n2
            if on_open_seg or any(cross(d, sub(add(M, e), A)) < 0 and proper_cross(A, B, M, add(M, e)) for e in E):
                out.add(M)
    return out


def edge_star(d):
    m = max(cross(d, e) for e in E)
    es = [e for e in E if cross(d, e) == m]
    return es


def unimodular_u0(p, q):
    """u with cross((p,q), u) = 1, p*u1 - q*u0 = 1"""
    def egcd(a, b):
        if b == 0:
            return (a, 1, 0)
        g, x, y = egcd(b, a % b)
        return (g, y, x - (a // b) * y)
    g, x, y = egcd(p, q)  # p x + q y = g = +-1
    u = (-y * g, x * g)
    assert cross((p, q), u) == 1
    return u


def main():
    N = int(sys.argv[1])
    T = int(sys.argv[2])
    A = (0, 0)
    fails = []
    nU = nF = nPath = nS = nAnn = nAnnFail = nRem = 0
    for p in range(-N, N + 1):
        for q in range(-N, N + 1):
            if (p, q) == (0, 0):
                continue
            B = (p, q)
            ss, pts = string_of(A, B)
            nU += 1
            if len(ss) != 1:
                fails.append(("U", B, len(ss)))
                continue
            if not is_path_graph(pts):
                fails.append(("path-graph", B))
            else:
                nPath += 1
            S = ss[0]
            if adjacent(A, B):
                if S != [A, B]:
                    fails.append(("U-adj", B, S))
                continue
            nF += 1
            if set(S[1:-1]) != fringe(A, B):
                fails.append(("F", B, S, sorted(fringe(A, B))))
            if gcd(abs(p), abs(q)) != 1:
                continue
            es = edge_star(B)
            if len(es) != 1:
                fails.append(("e* not unique", B, es))
                continue
            es = es[0]
            # S81c: all M on the string with height 1
            for M in S[1:-1]:
                if cross(B, M) != 1:
                    continue
                nS += 1
                s1 = string_of(A, M)[0]
                s2 = string_of(M, B)[0]
                if len(s1) != 1 or len(s2) != 1 or s1[0] + s2[0][1:] != S:
                    fails.append(("S81c", B, M))
            # Annals form, informational, and the remark
            u0 = unimodular_u0(p, q)
            for t in range(-T, T + 1):
                M = (u0[0] + t * p, u0[1] + t * q)
                on = M in S
                rem = 0 < cross(M, es) < cross(B, es)
                nRem += 1
                if on != rem:
                    fails.append(("REMARK", B, M))
                if on:
                    continue
                nAnn += 1
                s1 = string_of(A, M)[0]
                s2 = string_of(M, B)[0]
                if not (len(s1) == 1 and len(s2) == 1 and s1[0] + s2[0][1:] == S):
                    nAnnFail += 1
    print("U: %d directions, exactly one simple string in each (window search): %s"
          % (nU, not any(f[0].startswith("U") for f in fails)))
    print("path-graph lemma (admissible points in window induce one path): %d of %d" % (nPath, nU))
    print("F: %d non-adjacent directions checked" % nF)
    print("S81c: %d instances (all height-1 points on the string, all primitive directions)" % nS)
    print("Annals form (M off the string, |t| <= %d): %d instances, %d fail; remark checked on %d"
          % (T, nAnn, nAnnFail, nRem))
    # counterexample
    Bc, Mc = (-1, 1), (0, -1)
    S = string_of(A, Bc)[0][0]
    cat = string_of(A, Mc)[0][0] + string_of(Mc, Bc)[0][0][1:]
    print("CE: A=(0,0) B=(-1,1) M=(0,-1): det=%d, adjacent=%s, string=%s, concatenation=%s, M on string=%s"
          % (cross(Bc, Mc), adjacent(A, Bc), S, cat, Mc in S))
    bad_inner = [P for P in cat[1:-1] if not admissible(A, Bc, P)]
    print("CE: concatenation interior points not admissible for AB:", bad_inner)
    if not (cross(Bc, Mc) == 1 and S != cat and Mc not in S):
        fails.append(("CE",))
    small = []
    for b0 in (-1, 0, 1):
        for b1 in (-1, 0, 1):
            Bs = (b0, b1)
            if Bs == A or adjacent(A, Bs):
                continue
            for m0 in (-1, 0, 1):
                for m1 in (-1, 0, 1):
                    Ms = (m0, m1)
                    if cross(Bs, Ms) != 1:
                        continue
                    S = string_of(A, Bs)[0][0]
                    cat = string_of(A, Ms)[0][0] + string_of(Ms, Bs)[0][0][1:]
                    if cat != S:
                        small.append((Bs, Ms))
    print("CE: all Annals-form failures with coordinates in {-1,0,1} (non-adjacent B):", small)
    print("failures:", len(fails), fails[:5])
    print("RESULT", "PASS" if not fails else "FAIL")
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
