"""Referee 15, item 5: L25 Lemma U (c_i = 1) with the translation-invariant unit diagonal of R14 sec. 14, tested in TWO
translation classes (nothing from lines/; R14's engine r14_96.py, exec'd with its base data shifted).

Class m = 0: R14's engine as written (base quadruple (1,1); (1,1+2i), the two lines).
Class m = 1: the same construction translated by z -> z + i (circle (c, w) -> (c, w + 2ci); lines fixed). Base
  (1,1+2i); (1,1+4i), lines. The base a-data change by J v (J z = i conj z): (a21, a32, a13) = (1+2i, -1, -2i), which
  is what e.lattice.matrix (2 v a = w + w') gives; the engine's own asserts check it.
Every project script (and R14's sec. 14 check) enumerates only class 0, where the parity rule and the invariant rule
agree. Class 1 is where they differ.

For every generic C0 <= K with a unit parent C_i, both directions u = +-v_i0 (T0' = T0 + u, slope + a):
  RULES  invariant: delta = v(U, C_i), U the other unit circle bounding C0's gap. In each class the upper unit circle
         of the gap is the semi-proper parent of the lower one, so v(U, C_i) = -1-i (C_i below C0) or
         i(-1-i) = 1-i (C_i above C0). Parity (L27's withdrawn corner_tower.unit_diag): 1+i iff Im(w_i)/2 is even.
  TRUTH  for each delta in {1+i, 1-i}: the string R^- -> R^+ (edges +-1, +-i, +-delta, R14's DFS) is unique and every
         interior tile is a unit piece of C_i in T0's Def. 9.3 hierarchy.
  LEMMA U (with the invariant delta):
    (W0)  every unit square bordering pi = T0 n T0' (one side of a pi-edge) is an interior tile of R (T0 side) or of
          S (T0' side, the string of T0' from R^+ to R^-);
    (PA1) every interior tile of R and S is a unit piece of C_i (of T0, resp. T0');
    (L*)  consecutive tiles of R and of S, endpoints included, are L* with lam = the step;
    (E)   the R^- placement from T0 (S-placement s = 3) equals the one from T0' (s = 2), centroid and slope;
    so all bordering pieces are in one L*-class (checked directly as well: each is L* to the first).
Usage: python3 -I r15_unitU.py K"""
import sys, io, os, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "300"
HERE = os.path.dirname(os.path.abspath(__file__)); R14D = os.path.join(HERE, "..", "referee_14")
SRC = open(os.path.join(R14D, "r14_96.py")).read()
OLD_BIG = "BIG0, BIG1, L1, L2 = (1, (1, 0)), (1, (1, 2)), (0, (1, 0)), (0, (-1, 0))"
OLD_A = "BASE_A = ((1, 1), (-1, 0), (0, -1))"
assert OLD_BIG in SRC and OLD_A in SRC

def engine(m):
    src = SRC.replace(OLD_BIG, "BIG0, BIG1, L1, L2 = (1, (1, %d)), (1, (1, %d)), (0, (1, 0)), (0, (-1, 0))" % (2 * m, 2 * m + 2))
    src = src.replace(OLD_A, "BASE_A = ((1, %d), (-1, 0), (0, %d))" % (1 + m, -1 - m))
    sys.argv = ["r14_96.py", K]; G = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, "r14_96_class%d.py" % m, "exec"), G)
    s2 = open(os.path.join(R14D, "r14_strings.py")).read()
    seg = s2[s2.index("def strings(A, B, N, cap=3):"):s2.index("stats = defaultdict(int); fails = []")]
    SG = {}
    exec("from collections import defaultdict\n" + "\n".join(l for l in s2.splitlines() if l.startswith(("def add", "def sub", "def cross", "def dot"))) + "\n" + seg, SG)
    return G, SG["strings"]

def run(m, st, bad):
    G, strings = engine(m)
    AQ, TILE, place, subs, rel_L = G["AQ"], G["TILE"], G["place"], G["subs"], G["rel_L"]
    add, sub, mi, mmi, sc, vi0, ai0, neg = G["add"], G["sub"], G["mi"], G["mmi"], G["sc"], G["vi0"], G["ai0"], G["neg"]
    def units(h, out):
        if h["C"][0] == 1:
            for s in h["sq"]: out.setdefault(s, []).append(h)
            return
        for k, _ in subs(h): units(k, out)
    for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
        P = q[1]
        if any(p[0] == 0 for p in P) or sum(p[0] == 1 for p in P) >= 2 or C0 not in TILE: continue
        V = vi0(*q[2]); Aa = ai0(*q[3])
        h0 = place(C0, TILE[C0][1], (0, 0))
        for s in range(3):
            Ci = P[s]
            if Ci[0] != 1: continue
            below = C0[1][1] * 1 > Ci[1][1] * C0[0]          # Im(z0) > Im(z_i)  (unit circle: w = centre scale 1)
            inv = "1+i" if below else "1-i"
            par = "1+i" if (Ci[1][1] // 2) % 2 == 0 else "1-i"
            for sgn in (1, -1):
                v, a = sc(sgn, V[s]), sc(sgn, Aa[s])
                h1 = place(C0, add(h0["X"], sc(2, v)), add(h0["S"], sc(2, a)))
                up0, up1 = {}, {}; units(h0, up0); units(h1, up1)
                Rm = (add(h0["X"], sub(v, mi(v))), add(h0["S"], add(a, mi(a))))     # R^-: doubled centroid, slope
                Rp = (add(h0["X"], add(v, mi(v))), add(h0["S"], sub(a, mi(a))))     # R^+
                # (E): R^- from T0' is its S-placement s = 2: X' + i^2 (v + iv), slope S' + (-i)^2 (a - ia)
                Rm1 = (add(h1["X"], neg(add(v, mi(v)))), add(h1["S"], neg(sub(a, mi(a)))))
                if Rm1 != Rm: bad.append((m, "(E) fails", C0, s, sgn))
                else: st[(m, "(E) endpoint identity")] += 1
                truth = {}
                for dname, dl in (("1+i", (2, 2)), ("1-i", (2, -2))):
                    N = {(2, 0), (-2, 0), (0, 2), (0, -2), dl, neg(dl)}
                    sAB, _ = strings(Rm[0], Rp[0], N)
                    truth[dname] = len(sAB) == 1 and all(any(u["C"] == Ci for u in up0.get(t, [])) for t in sAB[0][1:-1])
                good = [d for d in truth if truth[d]]
                st[(m, "C_i %s C0" % ("below" if below else "above"), "diagonal(s) with all string tiles pieces", tuple(good))] += 1
                st[(m, "invariant rule correct", inv in good and len(good) == 1)] += 1
                st[(m, "parity rule correct", par in good and len(good) == 1)] += 1
                if not (inv in good and len(good) == 1): bad.append((m, "invariant rule wrong", C0, Ci, good))
                # Lemma U with the invariant delta
                dl = (2, 2) if inv == "1+i" else (2, -2)
                N = {(2, 0), (-2, 0), (0, 2), (0, -2), dl, neg(dl)}
                R_, _ = strings(Rm[0], Rp[0], N); S_, _ = strings(Rp[0], Rm[0], N)
                if len(R_) != 1 or len(S_) != 1: bad.append((m, "string not unique", C0, s, sgn)); continue
                R_, S_ = R_[0], S_[0]
                T0sq, T1sq = h0["sq"], h1["sq"]
                # bordering squares: squares of T0 / T0' sharing an edge with a square of the other tile
                bord0 = {t for t in T0sq for e in ((2, 0), (-2, 0), (0, 2), (0, -2)) if add(t, e) in T1sq}
                bord1 = {t for t in T1sq for e in ((2, 0), (-2, 0), (0, 2), (0, -2)) if add(t, e) in T0sq}
                w0 = bord0 <= set(R_[1:-1]) and bord1 <= set(S_[1:-1])
                st[(m, "(W0) bordering squares are interior string tiles", w0)] += 1
                if not w0: bad.append((m, "W0", C0, s, sgn))
                pa = all(any(u["C"] == Ci for u in up0.get(t, [])) for t in R_[1:-1]) and \
                     all(any(u["C"] == Ci for u in up1.get(t, [])) for t in S_[1:-1])
                st[(m, "(PA1) interior tiles are unit pieces of C_i", pa)] += 1
                if not pa: bad.append((m, "PA1", C0, s, sgn)); continue
                def piece(t, up):
                    return [u for u in up[t] if u["C"] == Ci][0]
                Rmp = {"C": Ci, "X": Rm[0], "S": Rm[1]}; Rpp = {"C": Ci, "X": Rp[0], "S": Rp[1]}
                chain_R = [Rmp] + [piece(t, up0) for t in R_[1:-1]] + [Rpp]
                chain_S = [Rpp] + [piece(t, up1) for t in S_[1:-1]] + [Rmp]
                lst = all(rel_L(chain[j], chain[j + 1]) for chain in (chain_R, chain_S) for j in range(len(chain) - 1))
                st[(m, "(L*) consecutive string tiles, endpoints included", lst)] += 1
                if not lst: bad.append((m, "L* step", C0, s, sgn))
                allp = [piece(t, up0) for t in bord0] + [piece(t, up1) for t in bord1]
                one = all(p is allp[0] or rel_L(allp[0], p) for p in allp)
                st[(m, "all bordering pieces in one L*-class (direct)", one)] += 1
                if not one: bad.append((m, "class", C0, s, sgn))

st = Counter(); bad = []
for m in (0, 1): run(m, st, bad)
print("K =", K)
for k_ in sorted(st, key=str): print("  ", k_, st[k_])
print("violations:", len(bad))
for b in bad[:10]: print("   ", b)
print("RESULT", "PASS" if not bad else "FAIL")
