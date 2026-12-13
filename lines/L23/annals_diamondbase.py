"""L23 M43: the Diamond base of Lemma 7.3 (T1-T5, Thm 7.4) for ALL k, by the stretching lemma (REPORT 11.15).

Diamond circles D_k (c = 2k(k+1), k >= 2, two chains): parents D_{k-1} and the two unit circles. T6 is NOT claimed
(its hypothesis c1 >= c2 > 1 fails: two unit parents).
Rotated coordinates: a unit square with lower-left corner (x, y) has centre coordinates (U, W) = (x+y+1, x-y); a
lattice vertex (x, y) has (U, W) = (x+y, x-y). Square centres are the points with U - W odd, vertices those with U - W
even. Every object used here (T0, its six pieces, lattice translates, the T3/T4/T5 placements) is a DISCRETE
RECTANGLE: {U0 <= U <= U1, W0 <= W <= W1, U - W odd} (unit squares and L1-balls about vertices are of this form).
Steps (each checked; exit 1 on failure):
  MODEL+VAL  for each chain and every k with D_k at c <= K: each object built from the REAL data (Def. 9.3 tiles,
        stored v_i0, parent tiles placed at the Lemma 7.3 centroids) is exactly a discrete rectangle, and its four
        bounds are affine in k (fitted at k = 2, 3, verified at every k in range).
  K0    all critical U-values (and W-values) are affine forms a k + b. For every pair of same-axis forms with a != 0,
        the difference has |a k + b| >= 6 for k >= ceil((6 + |b|)/|a|); K0 = the max of these (printed with the pair
        attaining it). For k >= K0 the order of the critical values is fixed, every gap is either a constant (a = 0)
        or >= 6, and all parities depend only on k mod 2.
  STRETCH (REPORT 11.15, Lemma S) inserting two lattice lines U = a+1, a+2 into a gap with crit < a-1 < a+1 < crit'
        (gap >= 4) preserves every predicate checked. So each predicate at k is a function of the canonical gap vector
        (g -> g if g < 4, else 4 + (g mod 2)) and the parities, which for k >= K0 depends only on k mod 2.
        Mechanical check: for k = 2..6, for every U-gap and W-gap >= 4, the predicates on the stretched configuration
        equal those on the original: 0 differences expected.
  TABLE  all predicates at k = 2 .. K0 + 1 (this covers every k: k >= K0 reduces to K0 or K0 + 1).
Predicates (EDGE convention, as in annals_fordbase): T1 (T0 disc, |T0| = 2k(k+1); T0 \\ T_i^+- disc EDGE-touching T_i^+-,
i = 1, 2, 3), T3 (T0, T0 + v_i0, T0 - v_j0), T4 (T0, T0 + v_i0, T_i), T5 (T0, T_i, T_j), (i, j, k) rotations; T74 (the
6 neighbours touch T0; translates with coefficients in [-3,3]^2 otherwise vertex-disjoint). T2 (90-degree symmetry of
an L1-ball about a vertex) and the T74 tiling are by hand (REPORT 11.15).
Usage: python3 annals_diamondbase.py K"""
import sys, itertools, math
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import annals_odo as AO
import annals_fordbase as FB

ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))

def uw_of_square(s): return (s[0] + s[1] + 1, s[0] - s[1])
def square_of_uw(U, W): return ((U - 1 + W) // 2, (U - 1 - W) // 2)

def as_rect(S):
    """discrete-rectangle bounds (U0, U1, W0, W1) if the square set S is exactly a discrete rectangle, else None"""
    P = [uw_of_square(s) for s in S]
    U0 = min(p[0] for p in P); U1 = max(p[0] for p in P); W0 = min(p[1] for p in P); W1 = max(p[1] for p in P)
    full = {(U, W) for U in range(U0, U1 + 1) for W in range(W0, W1 + 1) if (U - W) % 2}
    return (U0, U1, W0, W1) if full == set(P) else None

def rect_squares(b):
    U0, U1, W0, W1 = b
    return {square_of_uw(U, W) for U in range(U0, U1 + 1) for W in range(W0, W1 + 1) if (U - W) % 2}

def objects_real(q, quads, units):
    """name -> square set, from the real data of one Diamond circle"""
    def tile(C):
        if C[0] == 1:
            return {(0, 0)}, (1, 1)          # unit tile: one square, doubled centroid (1, 1)
        Q_ = quads[C]; return set(Q_.sq), Q_.D
    def placed(C, D2):                       # tile of C with doubled centroid D2
        S, D = tile(C)
        dx, dy = (D2[0] - D[0]), (D2[1] - D[1])
        assert dx % 2 == 0 and dy % 2 == 0, (C, D2, D)
        return {(x + dx // 2, y + dy // 2) for (x, y) in S}
    O = {}
    T0 = set(q.sq); O["T0"] = T0
    vs, _ = AO.vi0(q); v0 = {m + 1: vs[m] for m in range(3)}; v0i = {m: (-v0[m][1], v0[m][0]) for m in v0}
    for u in q.subs:
        i = q.P.index(u["C"]) + 1 if u["C"] in q.P else None
        O["T%d%s" % (u["lab"][0], u["lab"][1])] = {(x + u["t"][0], y + u["t"][1]) for (x, y) in u["P"].sq}
    for (i, j, k) in ROT:
        O["T0+v%d0" % i] = {(x + v0[i][0], y + v0[i][1]) for (x, y) in T0}
        O["T0-v%d0" % j] = {(x - v0[j][0], y - v0[j][1]) for (x, y) in T0}
    for i in (1, 2, 3):
        C = q.P[i - 1]
        O["T4tile%d" % i] = placed(C, (q.D[0] + v0[i][0] + v0i[i][0], q.D[1] + v0[i][1] + v0i[i][1]))
        O["T5b%d" % i] = placed(C, (q.D[0] + v0[i][0] - v0i[i][0], q.D[1] + v0[i][1] - v0i[i][1]))
    for a in range(-3, 4):
        for b in range(-3, 4):
            if (a, b) != (0, 0):
                lam = (a * v0[1][0] + b * v0[2][0], a * v0[1][1] + b * v0[2][1])
                O["T0+lam(%d,%d)" % (a, b)] = {(x + lam[0], y + lam[1]) for (x, y) in T0}
    return O

def preds(R):
    """R: name -> square set. Same predicates as annals_fordbase (EDGE convention)."""
    C = {n: (S, set()) for n, S in R.items()}
    T0 = C["T0"]; res = {}
    k_ = None
    res["T1 T0 disc"] = FB.is_disc(T0[0])
    for i in (1, 2, 3):
        for sg in "+-":
            T = C["T%d%s" % (i, sg)]; Rm = FB.minus(T0, T)
            res["T1 T0 \\ T%d%s disc touching T%d%s" % (i, sg, i, sg)] = FB.is_disc(Rm[0]) and FB.touchE(Rm, T)
    for (i, j, k) in ROT:
        res["T3 (T0, T0+v%d0, T0-v%d0)" % (i, j)] = FB.tripleE(T0, C["T0+v%d0" % i], C["T0-v%d0" % j])
        res["T4 (T0, T0+v%d0, T%d)" % (i, i)] = FB.tripleE(T0, C["T0+v%d0" % i], C["T4tile%d" % i])
        res["T5 (T0, T%d, T%d)" % (i, j)] = FB.tripleE(T0, C["T4tile%d" % i], C["T5b%d" % j])
    nbr = {"(1,0)", "(-1,0)", "(0,1)", "(0,-1)", "(1,1)", "(-1,-1)"}     # v10, v20, v30 = -(v10 + v20)
    okn = okf = True
    for n in C:
        if not n.startswith("T0+lam"): continue
        if n[6:] in nbr: okn &= FB.touchE(T0, C[n])
        else: okf &= not (FB.foot(T0)[0] & FB.foot(C[n])[0])
    res["T74 6 neighbours touch T0"] = okn
    res["T74 other translates vertex-disjoint"] = okf
    return res

def main():
    K = int(sys.argv[1])
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    diam = [q for q in quads.values() if sum(1 for p in q.P if p[0] == 1) >= 2 and not any(p[0] == 0 for p in q.P)]
    chains = defaultdict(dict)
    for q in diam:
        k = int(round((-1 + math.sqrt(1 + 2 * q.C[0])) / 2)); assert 2 * k * (k + 1) == q.C[0]
        vs, _ = AO.vi0(q); key = "chain x" if vs[0][1] == 0 else "chain y"
        chains[key][k] = q
    bad = []; allok = True
    for key in sorted(chains):
        ch = chains[key]; ks = sorted(ch)
        print("== %s: k = %d..%d (%d circles)" % (key, ks[0], ks[-1], len(ks)))
        real = {k: objects_real(ch[k], quads, units) for k in ks}
        names = sorted(real[ks[0]])
        # MODEL + VAL: each object a discrete rectangle with bounds affine in k
        forms = {}
        for n in names:
            b = {k: as_rect(real[k][n]) for k in ks}
            if any(v is None for v in b.values()): bad.append((key, n, "not a discrete rectangle")); continue
            fs = []
            for c in range(4):
                y2, y3 = b[ks[0]][c], b[ks[1]][c]; a_ = Fr(y3 - y2, ks[1] - ks[0]); b_ = y2 - a_ * ks[0]
                assert a_.denominator == 1 and b_.denominator == 1
                fs.append((int(a_), int(b_)))
                if any(b[k][c] != a_ * k + b_ for k in ks): bad.append((key, n, "bound %d not affine" % c))
            forms[n] = fs
        print("VAL: %d objects, each a discrete rectangle with affine bounds at all %d k: %s" % (len(names), len(ks), "PASS" if not bad else bad[:3]))
        if bad: allok = False; continue
        def model(k): return {n: rect_squares(tuple(f[0] * k + f[1] for f in forms[n])) for n in names}
        assert all(model(k) == real[k] for k in ks)
        # K0
        crit = {"U": set(), "W": set()}
        for n in names:
            crit["U"] |= {forms[n][0], (forms[n][1][0], forms[n][1][1] + 1)}     # a gap is between U1 and the next U0: use U1+1
            crit["W"] |= {forms[n][2], (forms[n][3][0], forms[n][3][1] + 1)}
        K0 = 2; arg = None
        for ax in ("U", "W"):
            for (a1, b1), (a2, b2) in itertools.combinations(sorted(crit[ax]), 2):
                a, b = a1 - a2, b1 - b2
                if a != 0:
                    kk = math.ceil((6 + abs(b)) / abs(a))
                    if kk > K0: K0, arg = kk, (ax, (a1, b1), (a2, b2))
        print("K0 = %d (from |a k + b| >= 6 for every same-axis pair of the %d U- and %d W-critical forms; attained by %s)" % (K0, len(crit["U"]), len(crit["W"]), arg))
        # STRETCH mechanical check
        diffs = tested = 0
        for k in range(2, 7):
            base = preds(model(k))
            for ax, ci in (("U", (0, 1)), ("W", (2, 3))):
                vals = sorted({f[0] * k + f[1] for n in names for f in (forms[n][ci[0]], (forms[n][ci[1]][0], forms[n][ci[1]][1] + 1))})
                for c1, c2 in zip(vals, vals[1:]):
                    if c2 - c1 < 4: continue
                    a = c1 + 1      # c1 < a-1? need crit < a-1: take a = c1 + 2, then a+1 < c2 needs c2 - c1 >= 4
                    a = c1 + 2
                    def st(bb):
                        bb = list(bb)
                        for c in ci:
                            hi = bb[c] + (1 if c == ci[1] else 0)
                            if hi > a: bb[c] += 2
                        return tuple(bb)
                    M = {n: rect_squares(st(tuple(f[0] * k + f[1] for f in forms[n]))) for n in names}
                    tested += 1
                    if preds(M) != base: diffs += 1
        print("STRETCH check: %d stretched configurations (k = 2..6, every U- and W-gap >= 4), predicate differences: %d" % (tested, diffs))
        allok &= diffs == 0 and tested > 0
        # TABLE
        tab = Counter(); fails = []
        for k in range(2, K0 + 2):
            r = preds(model(k))
            for p, v in r.items():
                tab[(p, v)] += 1
                if not v: fails.append((k, p))
        for p in sorted(tab, key=str): print("#", key, p, tab[p])
        print("TABLE k = 2..%d: %s" % (K0 + 1, "ALL PASS" if not fails else "FAIL %s" % fails[:5]))
        allok &= not fails
    print("# VAL failures:", bad[:5])
    allok &= not bad
    print("# RESULT", "PASS" if allok else "FAIL"); sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
