"""L23 M7: diamond k-rule for ALL k. At every x in T_k' on >= 2 of the six piece boundaries, Lemma 4.6's
(-1)^(x1+x2) - [x1 = 0] equals 3 - k(x) - 1[x = (0,k)].

Argument [proved, with the computation below]:
- Both sides depend only on the COMBO (set of piece boundaries containing x, [x1 = 0], [x = (0,k)], parity of x1 + x2).
- The combo is a function of the parity of (x1, x2, k) and of the sign vector of a finite list F of affine forms in
  (x1, x2, k): for each piece (D_{k-1} centred (0,k-1) or (0,k+1), and the four unit squares) and each of the 4
  squares at x, the forms deciding whether that square is in the piece; the forms of T_k'; x1; x2 - k.
- In each slice {k = const} the combinatorics of the line arrangement {f = 0} changes only at critical k. Those are
  the k-coordinates of triple intersections of the planes {f = 0}, and the k at which two lines with parallel
  (x1, x2)-parts coincide. Let K* be their maximum.
- For k > K* the slice arrangements are combinatorially equal. The integer points of each cell have parity patterns
  depending on k mod 4 (all coefficients are 0, +-1, +-2). So the combos occurring at level k > K* are those at k - 4.
- Checking every k <= K* + 8 numerically therefore lists all combos that ever occur, and the identity is checked on
  each of them.
Usage: python3 annals_diamond_krule2.py"""
import sys
from fractions import Fraction as Fr
from itertools import combinations

def pieces(k):   # (kind, data): diamonds (m, cy) with m = k - 1; unit squares by lower-left corner
    return [("D", (k - 1, k - 1)), ("D", (k - 1, k + 1)), ("U", (k - 1, k)), ("U", (-k, k - 1)), ("U", (k - 1, k - 1)), ("U", (-k, k))]

def sq_in(piece, s):
    kind, d = piece
    if kind == "U": return s == d
    m, cy = d
    return abs(2 * s[0] + 1) + abs(2 * s[1] + 1 - 2 * cy) <= 2 * m

def combo(x, k):
    P = pieces(k); B = []
    for i, pc in enumerate(P):
        ins = [sq_in(pc, (x[0] + o1, x[1] + o2)) for o1 in (0, -1) for o2 in (0, -1)]
        if any(ins) and not all(ins): B.append(i)
    return (tuple(B), x[0] == 0, x == (0, k), (x[0] + x[1]) % 2)

def forms():
    """affine forms (c1, c2, ck, c0) in (x1, x2, k)"""
    F = set()
    for o1 in (0, -1):
        for o2 in (0, -1):
            # diamonds: +-(2(x1+o1)+1) +-(2(x2+o2)+1-2cy) - 2m, cy = k -+ 1, m = k - 1
            for cyo in (-1, 1):
                for s1 in (1, -1):
                    for s2 in (1, -1):
                        # s1(2x1 + 2o1 + 1) + s2(2x2 + 2o2 + 1 - 2k - 2cyo) - 2k + 2
                        F.add((2 * s1, 2 * s2, -2 * s2 - 2, s1 * (2 * o1 + 1) + s2 * (2 * o2 + 1 - 2 * cyo) + 2))
                F.add((2, 0, 0, 2 * o1 + 1)); F.add((0, 2, -2, 2 * o2 + 1 - 2 * cyo))
            # unit squares: x + o == corner
            for (ak, a0, bk, b0) in ((1, -1, 1, 0), (-1, 0, 1, -1), (1, -1, 1, -1), (-1, 0, 1, 0)):
                F.add((1, 0, -ak, o1 - a0)); F.add((0, 1, -bk, o2 - b0))
    for s1 in (1, -1):
        for s2 in (1, -1):
            F.add((s1, s2, -s2 - 1, 1))   # T_k': s1 x1 + s2 (x2 - k) <= k - 1
    F.add((1, 0, 0, 0)); F.add((0, 1, -1, 0))
    return [f for f in F if any(f[:3])]

def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))

def main():
    F = forms(); crit = [Fr(2)]
    for f, g, h in combinations(F, 3):
        A = [f[:3], g[:3], h[:3]]; D = det3(*A)
        if D == 0: continue
        rhs = [-f[3], -g[3], -h[3]]
        Ak = [[A[i][0], A[i][1], rhs[i]] for i in range(3)]
        crit.append(Fr(det3(*Ak), D))
    for f, g in combinations(F, 2):
        if f[0] * g[1] - f[1] * g[0] == 0:          # parallel (x1, x2)-parts
            if (f[0], f[1]) == (0, 0): continue
            lam = Fr(g[0], f[0]) if f[0] else Fr(g[1], f[1])
            if (g[0], g[1]) != (lam * f[0], lam * f[1]): continue
            # g - lam f depends on k only: (g2 - lam f2) k + (g3 - lam f3) = 0
            ck = g[2] - lam * f[2]; c0 = g[3] - lam * f[3]
            if ck != 0: crit.append(Fr(-c0) / ck)
    Kst = max(crit)
    print("forms:", len(F), " K* =", Kst)
    seen = {}; bad = []
    for k in range(2, int(Kst) + 9):
        for x1 in range(-k, k + 1):
            for x2 in range(0, 2 * k + 1):
                if abs(x1) + abs(x2 - k) > k - 1: continue
                cb = combo((x1, x2), k)
                if len(cb[0]) < 2: continue
                seen.setdefault(cb, k)
                f = (1 if cb[3] == 0 else -1) - (1 if cb[1] else 0)
                rule = 3 - len(cb[0]) - (1 if cb[2] else 0)
                if f != rule: bad.append((k, (x1, x2), cb))
    print("combos with >= 2 boundaries occurring for k <= K* + 8 = %d:" % (int(Kst) + 8))
    for cb, k0 in sorted(seen.items(), key=lambda t: t[1]): print("   ", cb, "first at k =", k0)
    print("formula != rule:", len(bad), bad[:3])
    ok = not bad
    print("RESULT", "PASS: Lemma 4.6's formula equals the 10.3 rule at every >= 2-boundary point, all k" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
