"""L23 M6c: Annals Lemma 4.5 (consistency of the diamond odometer) and Lemma 4.6's boundary clause
(Lap g_k = 1 on T_k \\ T_k'), by a finite parametrised computation.

g_k(x) = |x1|(|x1|-1)/2 - floor((x1 - x2)^2 / 4) on T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k}, extended by
  G1: g(x + (0,-2k))  = g(x) + (-k, k-1).x - k(k-2)
  G2: g(x + (k+1,k))  = g(x) + (k, 1).x + k(k+1)/2
  G3: g(x + (-k-1,k)) = g(x) + (0, -k).x - k(k+1)/2         (lattice L_k; Lemma 4.5)

Method. Every quantity below is a polynomial in (x1, k) once we fix a SIGNATURE:
- the boundary equation |x1| + |x2 - k| = k + s (s in {0, 1});
- the signs of x1 and of x2 - k;
- the parity classes of x1 and k;
- for each neighbour (or, for 4.5, each point of an overlap), whether it lies in T_k and, if not, which generator
  (or inverse) brings it back;
- the signs and parities of the coordinates of the points where the closed form is evaluated.
On a signature, |.| and floor(t^2/4) = (t^2 - [t odd])/4 are polynomials, so Lap - 1 is a polynomial in (u, w),
x1 = 2u + e, k = 2w + f. We verify with sympy that it vanishes identically. So the identity holds at EVERY point, for
EVERY k, of a verified signature.

Completeness. The signatures are enumerated from all k <= KSIG. A signature records only sign and parity data and the
generator choice, and these are decided by linear inequalities in (x1, x2, k). We record the largest k at which a NEW
signature first appears. If it stays far below KSIG, the set is stable. That last step is [cert]: it is not a proof
that no signature appears for k > KSIG.
Lattice used: L_k = <(0,-2k), (k+1,k)> (Lemma 4.5's), with G3 = -(G1 + G2) up to the constant.
Usage: python3 annals_diamond_sym.py KSIG   (needs sympy)
"""
import sys
import sympy as sp

U, W = sp.symbols('u w', integer=True)

def gens(k):
    return [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) // 2),
            ((-k - 1, k), (0, -k), -(k * (k + 1) // 2))]

def inT(x, k): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
def inT0(x, k): return abs(x[0]) + abs(x[1] - k) <= k - 1
def sgn(z): return (z > 0) - (z < 0)

def gnum(x):
    return abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4

def sym_g(m, ms, mt):
    """closed form at a symbolic point m = (m1, m2), given sign of m1 (ms) and parity of t = m1 - m2 (mt)"""
    m1, m2 = m
    a1 = m1 if ms >= 0 else -m1
    t = m1 - m2
    return sp.Rational(1, 2) * a1 * (a1 - 1) - (t ** 2 - mt) / 4

def gen_sym(idx, K):
    """generator idx in 0..5 (3..5 inverses) as symbolic (v, a, b)"""
    G = [((0, -2 * K), (-K, K - 1), -K * (K - 2)), ((K + 1, K), (K, 1), K * (K + 1) / 2),
         ((-K - 1, K), (0, -K), -K * (K + 1) / 2)]
    if idx < 3: return G[idx]
    v, a, b = G[idx - 3]
    return ((-v[0], -v[1]), (-a[0], -a[1]), a[0] * v[0] + a[1] * v[1] - b)

def find_gen(n, k):
    """index of a single generator/inverse with n - v in T_k (the rule g(n) = g(n - v) + a.(n - v) + b)"""
    G = gens(k)
    allg = G + [((-v[0], -v[1]), (-a[0], -a[1]), a[0] * v[0] + a[1] * v[1] - b) for (v, a, b) in G]
    for idx, (v, a, b) in enumerate(allg):
        m = (n[0] - v[0], n[1] - v[1])
        if inT(m, k): return idx, m
    return None, None

def main():
    KSIG = int(sys.argv[1])
    sigs = {}; first = {}
    unreached = 0
    for k in range(2, KSIG + 1):
        T = [(a, b) for a in range(-k - 1, k + 2) for b in range(-2, 2 * k + 3) if inT((a, b), k)]
        for x in T:
            if inT0(x, k): continue
            s = abs(x[0]) + abs(x[1] - k) - k
            nb = []
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x[0] + d[0], x[1] + d[1])
                if inT(n, k):
                    nb.append(("in", sgn(n[0]), (n[0] - n[1]) % 2))
                else:
                    idx, m = find_gen(n, k)
                    if idx is None: unreached += 1; nb.append(("none",)); continue
                    nb.append(("gen", idx, sgn(m[0]), (m[0] - m[1]) % 2))
            sig = (s, sgn(x[0]), sgn(x[1] - k), x[0] % 2, k % 2, (x[0] - x[1]) % 2, tuple(nb))
            if sig not in sigs: sigs[sig] = (k, x); first[sig] = k
    print("signatures:", len(sigs), " unreached neighbours:", unreached,
          " largest k at which a new signature appears:", max(first.values()))
    # verify each signature symbolically
    bad = 0
    for sig, (k0, x0) in sigs.items():
        s, s1, s2, e, f, tpar, nb = sig
        K = 2 * W + f; X1 = 2 * U + e
        # x2 from the boundary equation |x1| + |x2 - k| = k + s with the recorded signs
        ax1 = X1 if s1 >= 0 else -X1
        if s2 > 0: X2 = K + (K + s - ax1)
        elif s2 < 0: X2 = K - (K + s - ax1)
        else: X2 = K   # then |x1| = k + s
        x = (X1, X2)
        zeros = []                      # linear constraints from recorded zero signs
        if s1 == 0: zeros.append(X1)
        if s2 == 0: zeros.append(ax1 - (K + s))
        gx = sym_g(x, s1, tpar)
        tot = -4 * gx
        for d, info in zip(((1, 0), (-1, 0), (0, 1), (0, -1)), nb):
            n = (x[0] + d[0], x[1] + d[1])
            if info[0] == "in":
                tot += sym_g(n, info[1], info[2])
                if info[1] == 0: zeros.append(n[0])
            else:
                _, idx, ms, mt = info
                v, a, b = gen_sym(idx, K)
                m = (n[0] - v[0], n[1] - v[1])
                tot += sym_g(m, ms, mt) + a[0] * m[0] + a[1] * m[1] + b
                if ms == 0: zeros.append(m[0])
        # impose the zero constraints (each is linear in u, w); they pin down u (or w) on this signature
        for z in zeros:
            z = sp.expand(z)
            if z == 0: continue
            var = U if z.has(U) else (W if z.has(W) else None)
            if var is None:
                tot = sp.nan; break
            sol = sp.solve(sp.Eq(z, 0), var)
            tot = tot.subs(var, sol[0])
        r = sp.simplify(sp.expand(tot - 1))
        if r != 0:
            bad += 1
            if bad <= 5: print("NOT identically 1:", sig, "first at k =", k0, x0, "residue", r)
    print("Lemma 4.6 boundary clause, per signature:", "all %d verified identically" % len(sigs) if not bad else "%d FAIL" % bad)
    # Lemma 4.5 consistency: for x, x + v both in T_k, g(x + v) = g(x) + a.x + b. Numerically for k <= KSIG, and
    # symbolically per signature (s, signs, parities of x and of y = x + v, generator), as above.
    cbad = 0; csigs = {}; csamp = {}
    for k in range(2, KSIG + 1):
        T = set((a, b) for a in range(-k - 1, k + 2) for b in range(-2, 2 * k + 3) if inT((a, b), k))
        for gi, (v, a, b) in enumerate(gens(k)):
            for x in T:
                y = (x[0] + v[0], x[1] + v[1])
                if y not in T: continue
                if gnum(y) != gnum(x) + a[0] * x[0] + a[1] * x[1] + b: cbad += 1
                s_ = abs(x[0]) + abs(x[1] - k) - k
                sig = (gi, s_, sgn(x[0]), sgn(x[1] - k), x[0] % 2, k % 2, (x[0] - x[1]) % 2, sgn(y[0]), (y[0] - y[1]) % 2)
                csigs.setdefault(sig, k)
                csamp.setdefault(sig, set()).add((k, x[0]))
    print("Lemma 4.5 consistency on T_k n (T_k - v), k <= %d:" % KSIG, "PASS" if not cbad else "%d FAIL" % cbad,
          "; overlap signatures:", len(csigs), "; largest k with a new one:", max(csigs.values()))
    for sig in csigs:
        gi, s_, s1, s2, e, f, tp, ys, yt = sig
        K = 2 * W + f; X1 = 2 * U + e
        ax1 = X1 if s1 >= 0 else -X1
        X2 = K + (K + s_ - ax1) if s2 > 0 else (K - (K + s_ - ax1) if s2 < 0 else K)
        zeros = []
        if s1 == 0: zeros.append(X1)
        if s2 == 0: zeros.append(ax1 - (K + s_))
        v, a, b = gen_sym(gi, K)
        Y = (X1 + v[0], X2 + v[1])
        if ys == 0: zeros.append(Y[0])
        # if, on this signature, x1 is an affine function of k (a finite family per k), impose it (fitted from all
        # samples, and checked to hold at every sample)
        smp = sorted(csamp[sig])
        ks = {kk for kk, _ in smp}
        if len(smp) == len(ks) and len(ks) >= 2:
            (k_a, x_a), (k_b, x_b) = smp[0], smp[-1]
            al = sp.Rational(x_b - x_a, k_b - k_a); be = x_a - al * k_a
            if all(xx == al * kk + be for kk, xx in smp):
                zeros.append(X1 - (al * K + be))
        expr = sym_g(Y, ys, yt) - sym_g((X1, X2), s1, tp) - a[0] * X1 - a[1] * X2 - b
        for z in zeros:
            z = sp.expand(z)
            if z == 0: continue
            var = U if z.has(U) else W
            expr = expr.subs(var, sp.solve(sp.Eq(z, 0), var)[0])
        if sp.simplify(sp.expand(expr)) != 0:
            cbad += 1
            if cbad <= 5: print("4.5 NOT identical:", sig, sp.simplify(expr))
    print("Lemma 4.5 consistency per signature:", "all verified identically" if not cbad else "%d FAIL" % cbad)
    ok = not bad and not cbad and not unreached
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
