"""Referee 15, item 3: (DS) re-proved with my own z3 encoding, plus validation of the sec. 4 Diamond model against
R14's Def. 7.1 / Def. 9.3 engine. Nothing from lines/.
Model (Annals sec. 4, Lemma 4.5, as L24 uses it; validated in part V below):
  T_k  = unit squares (a, b) (lower-left corner) with |2a+1| + |2b+1-2k| <= 2k, |2a+1| <= 2k-1, |2b+1-2k| <= 2k-1
         (this "centre form" equals L24's vertex form max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k on all four vertices:
         checked for k = 1..39 when this script runs; area 2k(k+1));
  pieces: D_lo = T_{k-1}, D_hi = T_{k-1} + (0, 2), unit squares (k-1, k), (k-1, k-1), (-k, k), (-k, k-1);
  L_k = <(0, -2k), (k+1, k)>, neighbours +-(0, 2k), +-(k+1, k), +-(k+1, -k).
V  For every Diamond circle of the engine with c <= K: there is a grid symmetry (rotation by a multiple of 90 degrees,
   then a translation) carrying model T_k onto the engine tile, the model pieces onto the engine's Def. 9.3 subtiles
   (as square sets) and L_k onto Lambda_C.
Z  z3, all k >= 2: at a vertex where T_k owns exactly two squares lying in pieces with no common owner,
   D1 each outside square is in a neighbour translate; D2 the two are in different translates.
   (With the tiling T_k + L_k (Lemma 4.5, cited), D1 + D2 = exactly three world tiles.)
   Mutants: (m1) drop the no-common-owner hypothesis -> D2 sat; (m2) lattice vector (k+2, k+1) instead of (k+1, k) -> D1 or D2 sat;
   (m3) unit square (k-1, k) moved to (k, k) -> pieces no longer cover T_k (z3 sat).
Usage: python3 -I r15_ds.py K"""
import sys, io, os, contextlib, z3
from collections import Counter

def cf(k, a, b, A=abs):
    return z3.And(A(2 * a + 1) + A(2 * b + 1 - 2 * k) <= 2 * k, A(2 * a + 1) <= 2 * k - 1, A(2 * b + 1 - 2 * k) <= 2 * k - 1) \
        if not isinstance(k, int) else (A(2 * a + 1) + A(2 * b + 1 - 2 * k) <= 2 * k and A(2 * a + 1) <= 2 * k - 1 and A(2 * b + 1 - 2 * k) <= 2 * k - 1)
def zabs(e): return z3.If(e >= 0, e, -e)
def T(k, s): return cf(k, s[0], s[1], zabs)
UNITS = lambda k: [(k - 1, k), (k - 1, k - 1), (-k, k), (-k, k - 1)]
def pieces(k, units=UNITS):
    return [lambda s: T(k - 1, s), lambda s: T(k - 1, (s[0], s[1] - 2))] + \
           [(lambda u: (lambda s: z3.And(s[0] == u[0], s[1] == u[1])))(u) for u in units(k)]
def around(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]

def zproof():
    ok = True; out = []
    k, x1, x2 = z3.Ints("k x1 x2"); sq = around((x1, x2))
    def nb(k, v2=(0, 0)):
        a = (0, 2 * k); b = (k + 1 + v2[0], k + v2[1]); c = (b[0] - a[0], b[1] - a[1])
        return [a, (-a[0], -a[1]), b, (-b[0], -b[1]), c, (-c[0], -c[1])]
    def inTr(s, l): return T(k, (s[0] - l[0], s[1] - l[1]))
    def run(split_hyp=True, lat=(0, 0)):
        sats = []
        NB = nb(k, lat)
        for ia in range(4):
            ib = (ia + 1) % 4
            oth = [j for j in range(4) if j not in (ia, ib)]
            P = pieces(k)
            base = [k >= 2, T(k, sq[ia]), T(k, sq[ib])] + [z3.Not(T(k, sq[j])) for j in oth]
            if split_hyp: base.append(z3.Not(z3.Or(*[z3.And(p(sq[ia]), p(sq[ib])) for p in P])))
            for j in oth:
                s = z3.Solver(); s.add(*base, z3.Not(z3.Or(*[inTr(sq[j], l) for l in NB])))
                if s.check() != z3.unsat: sats.append(("D1", ia, j))
            for l in NB:
                s = z3.Solver(); s.add(*base, inTr(sq[oth[0]], l), inTr(sq[oth[1]], l))
                if s.check() != z3.unsat: sats.append(("D2", ia, l))
            s = z3.Solver(); s.add(*base)
            out.append(("orientation %d%d realisable" % (ia, ib), s.check()))
        return sats
    s0 = run(); print("Z  D1/D2 counterexamples (expected none):", s0); ok &= not s0
    # completeness of the enumeration: T_k never owns exactly two DIAGONAL squares at a vertex (no pinch points)
    pin = []
    for (ia, ib) in ((0, 2), (1, 3)):
        s = z3.Solver(); oth = [j for j in range(4) if j not in (ia, ib)]
        s.add(k >= 2, T(k, sq[ia]), T(k, sq[ib]), *[z3.Not(T(k, sq[j])) for j in oth]); pin.append(s.check())
    print("Z  two diagonal squares only (pinch point), for some k >= 2:", pin, "(expected unsat, unsat)")
    ok &= all(r == z3.unsat for r in pin)
    for o in out[:4]: print("   ", o)
    s1 = run(split_hyp=False); print("Z  m1 without the no-common-owner hypothesis: sat cases", len(s1), "(expected > 0)"); ok &= len(s1) > 0
    s2 = run(lat=(1, 1)); print("Z  m2 lattice vector (k+2, k+1) instead of (k+1, k): sat cases", len(s2), "(expected > 0)"); ok &= len(s2) > 0
    # cover: every T_k square in some piece, k >= 2; and pieces inside T_k
    s = z3.Solver(); a, b = z3.Ints("a b")
    s.add(k >= 2, T(k, (a, b)), z3.Not(z3.Or(*[p((a, b)) for p in pieces(k)])))
    cov = s.check(); s = z3.Solver(); s.add(k >= 2, z3.Or(*[p((a, b)) for p in pieces(k)]), z3.Not(T(k, (a, b))))
    ins = s.check()
    print("Z  pieces cover T_k: counterexample %s; pieces inside T_k: counterexample %s" % (cov, ins)); ok &= cov == z3.unsat and ins == z3.unsat
    bad_units = lambda k: [(k, k), (k - 1, k - 1), (-k, k), (-k, k - 1)]
    s = z3.Solver(); s.add(k >= 2, T(k, (a, b)), z3.Not(z3.Or(*[p((a, b)) for p in pieces(k, bad_units)])))
    m3 = s.check(); print("Z  m3 unit (k-1, k) moved to (k, k): cover fails: %s (expected sat)" % m3); ok &= m3 == z3.sat
    return ok

def validate(K):
    R14 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_14", "r14_96.py")
    sys.argv = ["r14_96.py", str(K)]; G = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(open(R14).read(), "r14_96.py", "exec"), G)
    AQ, TILE, place, subs, PV, kind = G["AQ"], G["TILE"], G["place"], G["subs"], G["PV"], G["kind"]
    ok = True; st = Counter()
    for kk in range(1, 40):   # centre form = L24's vertex form
        def inV(p): return max(abs(p[0]), abs(p[1] - kk), abs(p[0]) + abs(p[1] - kk) - 1) <= kk
        A = {(a, b) for a in range(-kk - 2, kk + 3) for b in range(-3, 2 * kk + 4)
             if all(inV((a + dx, b + dy)) for dx in (0, 1) for dy in (0, 1))}
        B = {(a, b) for a in range(-kk - 2, kk + 3) for b in range(-3, 2 * kk + 4) if cf(kk, a, b)}
        ok &= A == B and len(A) == 2 * kk * (kk + 1)
    print("V  centre form = vertex form, area 2k(k+1), k = 1..39:", ok)
    rots = [lambda p: p, lambda p: (-p[1], p[0]), lambda p: (-p[0], -p[1]), lambda p: (p[1], -p[0])]
    for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
        if kind(q) != "diamond" or C0 not in TILE: continue
        c = C0[0]; kk = [k for k in range(1, 60) if 2 * k * (k + 1) == c]
        if not kk: st["diamond with c != 2k(k+1)"] += 1; ok = False; continue
        kk = kk[0]
        h0 = place(C0, TILE[C0][1], (0, 0))
        E = {((s[0] - 1) // 2, (s[1] - 1) // 2) for s in h0["sq"]}            # lower-left corners
        Ep = set(frozenset(((s[0] - 1) // 2, (s[1] - 1) // 2) for s in k_["sq"]) for (k_, _) in subs(h0))
        M = {(a, b) for a in range(-kk, kk) for b in range(0, 2 * kk) if cf(kk, a, b)}
        Mp = [{s for s in M if cf(kk - 1, *s)}, {s for s in M if cf(kk - 1, s[0], s[1] - 2)}] + [{u} for u in UNITS(kk)]
        found = False
        for R in rots:
            Mr = {R(s) for s in M}
            # a rotated unit square (a, b) has lower-left corner shifted; normalise by min corner of the image square
            def img(s):
                cs = [R((s[0] + dx, s[1] + dy)) for dx in (0, 1) for dy in (0, 1)]
                return (min(c_[0] for c_ in cs), min(c_[1] for c_ in cs))
            Mr = {img(s) for s in M}
            t = (min(e[0] for e in E) - min(m[0] for m in Mr), min(e[1] for e in E) - min(m[1] for m in Mr))
            if {(m[0] + t[0], m[1] + t[1]) for m in Mr} != E: continue
            Mpr = set(frozenset((img(s)[0] + t[0], img(s)[1] + t[1]) for s in P_) for P_ in Mp)
            if Mpr != Ep: continue
            # lattice: span of R(0, -2k), R(k+1, k) vs span of the engine's v_i0 (undoubled)
            l1, l2 = R((0, -2 * kk)), R((kk + 1, kk))
            e1, e2 = PV[C0][0], PV[C0][1]
            def inspan(u, a1, a2):
                D = a1[0] * a2[1] - a1[1] * a2[0]
                return (u[0] * a2[1] - u[1] * a2[0]) % D == 0 and (a1[0] * u[1] - a1[1] * u[0]) % D == 0
            if inspan(l1, e1, e2) and inspan(l2, e1, e2) and inspan(e1, l1, l2) and inspan(e2, l1, l2):
                found = True; break
        st[("model matches engine (tile, pieces, lattice)", found)] += 1
        ok &= found
    for k_ in sorted(st, key=str): print("V ", k_, st[k_])
    return ok

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    ok = zproof()
    ok &= validate(K)
    print("RESULT", "PASS" if ok else "FAIL")
