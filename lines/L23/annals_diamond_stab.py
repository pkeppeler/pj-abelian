"""L23 M7: stability of the diamond signatures of annals_diamond_sym.py, i.e. a proof that the finite list of
signatures enumerated for k <= KSIG is complete for ALL k.

The argument [proved, with the computation below]:
- A signature of a boundary vertex x of T_k (annals_diamond_sym.py) is determined by (i) the parities of x1 and k, and
  (ii) the SIGN VECTOR of a finite list F of affine forms in (x1, x2, k): the forms deciding membership of a point P
  in T_k and T_k' (P1, P2 - k, k +- P1, k +- (P2 - k), (k+1) +- P1 +- (P2 - k), (k-1) +- P1 +- (P2 - k)) and the
  sign of P1, for P = x and for every P = x + d - v (d a unit step, v one of the six generators/inverses, both
  affine in k), and, for the generator choice, the order in which the six candidates are tried (a function of the
  membership bits). The overlap signatures of Lemma 4.5 use the same forms with P = x + v.
- The boundary T_k \\ T_k' is the union of 8 RUNS (s in {0,1} for |x1| + |x2 - k| = k + s, and the quadrant signs),
  parametrised by x1 = sx j, x2 - k = sy (k + s - j), j in [max(1, s), min(k, k + s - 1)], plus 4 axis points
  (0, 0), (0, 2k), (+-k, k) (single points for each k).
- On a run every form of F is an affine function of (j, k). The sign vector is constant on each cell of the
  arrangement of the lines {f = 0} in the (j, k)-plane (together with the run's bounding lines). Every line here has
  the form a j + b k + c = 0 with integer a, b, c and |a| <= 2.
- Let K* be the largest k-coordinate of an intersection of two non-parallel lines of the arrangement (and of a line
  with b != 0, a = 0). For k > K*, the order of the lines along a slice {k = const} is fixed, and the integer points
  of each cell in the slice form an interval whose endpoints are (a' k + b')/2-type affine functions. So the set of
  (sign vector, parity of j, parity of k) occurring at level k depends only on k mod 4 for k > K*.
- Hence every signature that occurs for some k occurs for some k <= K* + 4. If annals_diamond_sym.py enumerates
  k <= KSIG with KSIG >= K* + 4, its list is complete, and its per-signature identities prove Lemma 4.6's boundary
  clause and Lemma 4.5 for ALL k.
This script builds F, computes K* exactly, and checks KSIG >= K* + 4. It also re-checks, numerically for
K* < k <= K* + 12, that the set of observed signatures at k equals the one at k - 4 (the periodicity claim).
Usage: python3 annals_diamond_stab.py KSIG
"""
import sys
from fractions import Fraction as Fr
import annals_diamond_sym as DS

# affine form in (x1, x2, k): (c1, c2, ck, c0)
def F_add(*fs): return tuple(sum(f[i] for f in fs) for i in range(4))
def F_scale(a, f): return tuple(a * c for c in f)
X1 = (1, 0, 0, 0); X2 = (0, 1, 0, 0); KK = (0, 0, 1, 0); ONE = (0, 0, 0, 1)

def gen_forms():
    """generators and inverses as (v1, v2) affine forms in k only"""
    G = [((0, 0, 0, 0), (0, 0, -2, 0)), ((0, 0, 1, 1), (0, 0, 1, 0)), ((0, 0, -1, -1), (0, 0, 1, 0))]
    return G + [(F_scale(-1, a), F_scale(-1, b)) for (a, b) in G]

def membership_forms(p1, p2):
    q = F_add(p2, F_scale(-1, KK))
    out = [p1, q, F_add(KK, F_scale(-1, p1)), F_add(KK, p1), F_add(KK, F_scale(-1, q)), F_add(KK, q)]
    for s1 in (1, -1):
        for s2 in (1, -1):
            out.append(F_add(KK, ONE, F_scale(-s1, p1), F_scale(-s2, q)))       # (k+1) - s1 p1 - s2 q
            out.append(F_add(KK, F_scale(-1, ONE), F_scale(-s1, p1), F_scale(-s2, q)))   # (k-1) - ...
    return out

def all_forms():
    F = membership_forms(X1, X2)
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n1 = F_add(X1, F_scale(d[0], ONE)); n2 = F_add(X2, F_scale(d[1], ONE))
        F += membership_forms(n1, n2)
        for (v1, v2) in gen_forms():
            F += membership_forms(F_add(n1, F_scale(-1, v1)), F_add(n2, F_scale(-1, v2)))
    for (v1, v2) in gen_forms():                      # Lemma 4.5 overlaps: P = x + v
        F += membership_forms(F_add(X1, v1), F_add(X2, v2))
    return list({f for f in F if any(f[:3])})

def run_lines(F, s, sx, sy):
    """restrict each form to the run: x1 = sx j, x2 = k + sy (k + s - j); return lines a j + b k + c (integers)"""
    L = set()
    for (c1, c2, ck, c0) in F:
        a = c1 * sx - c2 * sy
        b = c2 + c2 * sy + ck
        c = c2 * sy * s + c0
        if a == 0 and b == 0: continue
        L.add((a, b, c))
    # run bounds: j = max(1, s), j = min(k, k + s - 1)
    L.add((1, 0, -max(1, s)))
    L.add((1, -1, 0) if s == 1 else (1, -1, 1))
    return L

def kstar(L):
    ks = []
    Ls = list(L)
    for i in range(len(Ls)):
        a1, b1, c1 = Ls[i]
        if a1 == 0: ks.append(Fr(-c1, b1))
        for j in range(i + 1, len(Ls)):
            a2, b2, c2 = Ls[j]
            det = a1 * b2 - a2 * b1
            if det == 0: continue
            k = Fr(-(a1 * c2 - a2 * c1), det) if False else Fr(a2 * c1 - a1 * c2, det)
            # solve a1 j + b1 k + c1 = 0, a2 j + b2 k + c2 = 0  ->  k = (a2 c1 - a1 c2) / (a1 b2 - a2 b1)
            ks.append(k)
    return max(ks)

def observed(k):
    """signatures (as in annals_diamond_sym) observed at level k: boundary and overlap"""
    sig_b = set(); sig_o = set()
    T = [(a, b) for a in range(-k - 1, k + 2) for b in range(-2, 2 * k + 3) if DS.inT((a, b), k)]
    Ts = set(T)
    for x in T:
        if DS.inT0(x, k): continue
        s = abs(x[0]) + abs(x[1] - k) - k
        nb = []
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x[0] + d[0], x[1] + d[1])
            if DS.inT(n, k): nb.append(("in", DS.sgn(n[0]), (n[0] - n[1]) % 2))
            else:
                idx, m = DS.find_gen(n, k); nb.append(("gen", idx, DS.sgn(m[0]), (m[0] - m[1]) % 2))
        sig_b.add((s, DS.sgn(x[0]), DS.sgn(x[1] - k), x[0] % 2, k % 2, (x[0] - x[1]) % 2, tuple(nb)))
    for gi, (v, a, b) in enumerate(DS.gens(k)):
        for x in T:
            y = (x[0] + v[0], x[1] + v[1])
            if y in Ts:
                s_ = abs(x[0]) + abs(x[1] - k) - k
                sig_o.add((gi, s_, DS.sgn(x[0]), DS.sgn(x[1] - k), x[0] % 2, k % 2, (x[0] - x[1]) % 2, DS.sgn(y[0]), (y[0] - y[1]) % 2))
    return sig_b, sig_o

def main():
    KSIG = int(sys.argv[1])
    F = all_forms()
    Ks = []
    for s in (0, 1):
        for sx in (1, -1):
            for sy in (1, -1):
                Ks.append(kstar(run_lines(F, s, sx, sy)))
    # the four axis points (0, 0), (0, 2k), (k, k), (-k, k): each form is affine in k alone; its root bounds K* too
    for (e1, e2) in (((0, 0), (0, 0)), ((0, 0), (2, 0)), ((1, 0), (1, 0)), ((-1, 0), (1, 0))):
        for (c1, c2, ck, c0) in F:
            b = c1 * e1[0] + c2 * e2[0] + ck; c = c1 * e1[1] + c2 * e2[1] + c0
            if b != 0: Ks.append(Fr(-c, b))
    Kst = max(Ks)
    print("forms:", len(F), " K* (largest k of an arrangement vertex over the 8 runs):", Kst)
    ok = KSIG >= Kst + 4
    print("KSIG = %d >= K* + 4 = %s: %s" % (KSIG, Kst + 4, ok))
    K0 = int(Kst) + 1
    per = True
    for k in range(K0 + 4, K0 + 13):
        a = observed(k); b = observed(k - 4)
        if a != b: per = False; print("periodicity check fails at k =", k)
    print("signature sets at k and k - 4 agree for %d <= k <= %d: %s" % (K0 + 4, K0 + 12, per))
    print("RESULT", "PASS: the signature lists of annals_diamond_sym.py %d are complete for all k" % KSIG if ok and per else "FAIL")
    sys.exit(0 if ok and per else 1)

if __name__ == "__main__":
    main()
