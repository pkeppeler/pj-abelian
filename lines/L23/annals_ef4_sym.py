"""L23 M58: (EF-4), tile part, at Ford centre quadruples, for ALL q: a symbolic ratio-cell table (REPORT 11.21).

Setting. A face of G(q) whose source triple is a T4/T5 instance with Ford centre quadruple Q (annals_succ.instance:
X = Q's tile, and either T4: Y = X + R v_i0, Z = parent tile i at (v_i0 + v_0i)/2; or T5: Y = parent tile i at
(v_i0 + v_0i)/2, Z = parent tile j at (v_j0 - v_0j)/2; R a rotation by i^s). Pull back to Q's canonical Ford frame
(REPORT 11.14) by the D4 map of 11.16 / R19 (WLOG map sign eta = -1: sigma is in D4 and every Ford circle has an
eta = -1 map, R19 referee_20 sec. 3.6). There, in either frame type (vsign = +1: v_0i = i v_i0; vsign = -1:
v_0i = -i v_i0), and with R pulled back to some rotation i^s' (s' enumerated over 0..3):
  - X = F = [0,q)^2 with its Def. 9.3 pieces PIECES (LAYOUT, signed: R19 SEQ, [proved]);
  - a translate of Q's tile carries the translated PIECES;
  - a parent tile i is a q_i-square (11.14) placed by the T4/T5 formula (R19 RT, [proved]).
Every coordinate is a homogeneous linear form in (q1, q2). For each combination (vsign, s', kind, i[, j]) the script
  (1) intersects the three closed rectangles; if that is not a single point, the combination is not a touching triple
      and is skipped (recorded). Out of scope: a face's source triple is a touching T4/T5 instance with a unique
      triple point (P3/P4, 11.7), so a combination without one never is a face's source. These are exactly the
      non-rotation T5 pairs (11.14's control: they fail T5);
  (2) reads which of the 4 unit squares at x each member owns (comparisons of forms);
  (3) requires the pattern 2+1+1 (recorded otherwise) and finds U, the two-square member;
  (4) records whether U is a Q copy or a parent tile (CLAIM P: never a parent tile, so no parent's own Farey
      parameters enter);
  (6) [M62, for 11.24] every partner direction e_i is parallel to the line axis, i.e. to v30 = (q, 0) (else FAILS);
  (5) if U is a Q copy whose two squares at x lie in two different PIECES of the same sign (a same-sign split), then
      for each such piece S_i with side r_i, the outside square s_i' edge-adjacent to s_i, e_i = s_i' - s_i: checks
      that the partner S_i + r_i e_i equals the member owning s_i' (if it is a parent tile), or one of its PIECES (if
      it is a Q copy).
All of (1)-(5) are comparisons and equalities of forms, so they are constant on each ratio cell of r = q1/q2 once all
forms (including the partner rectangles) enter the breakpoint set; one integer point per cell is evaluated (method of
REPORT 11.14; unlike T6 (b)/(c) no lattice-point inclusion is used: square ownership at x is a strict comparison of
integer forms). Exact rational arithmetic.
Usage: python3 annals_ef4_sym.py"""
import sys, itertools
from fractions import Fraction as Fr
from collections import Counter
from annals_fordbase import (F_, fadd, fneg, fsc, Q1, Q2, QQ, ZERO, vadd, vneg, vsc, vi, V0, F, CENT, PIECES, SIDE,
                             rect, shift, tile_at, cells)

def rotv(v, s):
    for _ in range(s): v = vi(v)
    return v
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))

def combos():
    """yield (name, members); a member is (kind, rect, pieces) with kind 'Q' (a Q copy) or 'P1'/'P2' (parent tile)"""
    Fp = [(n, U[0]) for n, U in PIECES.items() if U[0][0] == "R"]
    def qcopy(v): return ("Q", shift(F, v), [(n, shift(o, v)) for n, o in Fp])
    def ptile(k, c): return ("P%d" % k, tile_at(k, c)[0], [])
    for vsign in (1, -1):
        V0i = {k: (vi(v) if vsign > 0 else vneg(vi(v))) for k, v in V0.items()}
        for s in range(4):
            R = lambda v: rotv(v, s)
            X = qcopy((ZERO, ZERO))
            for i in (1, 2):
                Y = qcopy(R(V0[i])); Z = ptile(i, vadd(CENT, R(vsc(Fr(1, 2), vadd(V0[i], V0i[i])))))
                yield ("vsign %+d s %d T4 i=%d" % (vsign, s, i), (X, Y, Z))
            for i, j in ((1, 2), (2, 1)):
                Y = ptile(i, vadd(CENT, R(vsc(Fr(1, 2), vadd(V0[i], V0i[i])))))
                Z = ptile(j, vadd(CENT, R(vsc(Fr(1, 2), vadd(V0[j], vneg(V0i[j]))))))
                yield ("vsign %+d s %d T5 i=%d j=%d" % (vsign, s, i, j), (X, Y, Z))

def all_forms():
    xs, ys = set(), set()
    def add(o):
        xs.update((o[1], o[2])); ys.update((o[3], o[4]))
    for _, mem in combos():
        for kind, r, pcs in mem:
            add(r)
            for _, o in pcs:
                add(o)
                for k, sd in ((n, None) for n in ()): pass
                side = fadd(o[2], fneg(o[1]))
                for e in DIRS:
                    add(shift(o, (fsc(e[0], side), fsc(e[1], side))))
    return xs, ys

def cells_gate(bps, reps, xs=None, ys=None):
    """non-vacuity gate (orchestrator, M58 review): the cells are non-empty (each has an integer witness point
    (q1, q2), q1 > q2 >= 1, with q1/q2 in the cell) and cover r = q1/q2 in (1, oo) with no gap: (1, b1), b1, (b1, b2),
    ..., bk, (bk, oo) in this order. Returns a list of problems (empty = pass)."""
    bad = []; bps = sorted(bps); pts = [Fr(1)] + list(bps)
    # M65 (R21 referee_22 sec. 2.3, FIX): breakpoint completeness, recomputed independently of cells(): every root
    # r > 1 of a pairwise difference of two forms of one axis must be a breakpoint (else a cell could hide a change
    # of order type and the one-point-per-cell evaluation would not certify constancy).
    if xs is not None:
        for S_ in (xs, ys):
            S_ = sorted(set(S_))
            for i_ in range(len(S_)):
                for j_ in range(i_ + 1, len(S_)):
                    d0 = S_[i_][0] - S_[j_][0]; d1 = S_[i_][1] - S_[j_][1]
                    if d0 != 0 and -d1 / d0 > 1 and -d1 / d0 not in bps:
                        bad.append("breakpoint %s missing" % (-d1 / d0)); break
    exp = []
    for k, b in enumerate(bps): exp += [("pt", b), ("iv", pts[k], b)]
    exp.append(("iv", pts[-1], None))
    if len(exp) != len(reps): return ["cell count %d != expected %d" % (len(reps), len(exp))]
    got = sorted(reps, key=lambda t: (t[1], 0 if t[0].startswith("r =") else 1))
    seen = set()
    for (name, r, a, b) in reps:
        if not (a > b >= 1 and Fr(a, b) == r): bad.append("bad witness %s: (%s, %s)" % (name, a, b))
    for e in exp:
        if e[0] == "pt": ok = any(r == e[1] and name.startswith("r =") for name, r, a, b in reps)
        elif e[2] is None: ok = any(r > e[1] and name.startswith("r >") for name, r, a, b in reps)
        else: ok = any(e[1] < r < e[2] and "<" in name for name, r, a, b in reps)
        if not ok: bad.append("no witness for cell %s" % (e,))
    return bad

def ev(f, q1, q2): return f[0] * q1 + f[1] * q2
def conc(o, q1, q2): return tuple(ev(o[k], q1, q2) for k in (1, 2, 3, 4))
def owns(r, sq):        # unit square with lower-left corner sq inside half-open rectangle r = (x0, x1, y0, y1)
    return r[0] <= sq[0] and sq[0] + 1 <= r[1] and r[2] <= sq[1] and sq[1] + 1 <= r[3]

def check(q1, q2, st, detail):
    for name, mem in combos():
        M = [(k, conc(r, q1, q2), [(n, conc(o, q1, q2)) for n, o in p]) for k, r, p in mem]
        lo_x = max(m[1][0] for m in M); hi_x = min(m[1][1] for m in M)
        lo_y = max(m[1][2] for m in M); hi_y = min(m[1][3] for m in M)
        if not (lo_x == hi_x and lo_y == hi_y):
            st["skip: closed triple intersection is not a single point"] += 1; detail[name].add("not a point"); continue
        x = (lo_x, lo_y); sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        cnt = [sum(owns(m[1], s) for s in sqs) for m in M]
        cover = all(sum(owns(m[1], s) for m in M) == 1 for s in sqs)
        if sorted(cnt) != [1, 1, 2] or not cover:
            st["skip: squares at x not 2+1+1 by the three members"] += 1; detail[name].add("not 2+1+1 %s" % cnt); continue
        u = cnt.index(2); U = M[u]
        st["CLAIM P: two-square member U is a %s" % ("Q copy" if U[0] == "Q" else "PARENT TILE (!)")] += 1
        if U[0] != "Q": detail[name].add("U parent"); continue
        s_two = [s for s in sqs if owns(U[1], s)]
        pc = {s: [(n, o) for n, o in U[2] if owns(o, s)] for s in s_two}
        assert all(len(v) == 1 for v in pc.values()), "PIECES do not partition U"
        (na, oa), (nb, ob) = pc[s_two[0]][0], pc[s_two[1]][0]
        if na == nb: st["no split (one piece owns both squares)"] += 1; detail[name].add("no split"); continue
        if na[-1] != nb[-1]: st["opposite-sign split (not (EF-4)'s case)"] += 1; detail[name].add("opposite-sign split"); continue
        res = []
        for s in s_two:
            n, o = pc[s][0]
            sp = [t for t in sqs if not owns(U[1], t) and abs(t[0] - s[0]) + abs(t[1] - s[1]) == 1]
            assert len(sp) == 1
            sp = sp[0]; e = (sp[0] - s[0], sp[1] - s[1]); r = o[1] - o[0]
            part = (o[0] + r * e[0], o[1] + r * e[0], o[2] + r * e[1], o[3] + r * e[1])
            own = [m for m in M if owns(m[1], sp)][0]
            if e[1] != 0: res.append("%s: e NOT parallel to the line axis (!) FAILS" % n)   # M62: e || v30 = (q, 0)
            if own[0] != "Q" and own[1] == part: res.append("%s: partner = owner %s itself" % (n, own[0]))
            elif own[0] == "Q" and any(o2 == part for _, o2 in own[2]):
                res.append("%s: partner = Q-copy piece %s" % (n, [n2 for n2, o2 in own[2] if o2 == part][0]))
            else: res.append("%s: PARTNER FAILS (owner %s)" % (n, own[0]))
        key = "same-sign split: " + "; ".join(sorted(res))
        st[key] += 1; detail[name].add(key)

def main():
    xs, ys = all_forms()
    bps, reps = cells(xs, ys)
    print("# breakpoints r = q1/q2:", sorted(bps))
    print("# x-forms %d, y-forms %d, cells %d" % (len(xs), len(ys), len(reps)))
    gb = cells_gate(bps, reps, xs, ys)
    print("# GATE (cells non-empty with integer witnesses, covering r in (1, oo) without gaps; every pairwise root a breakpoint):", "PASS" if not gb else "FAIL %s" % gb)
    print("# witnesses:", [(n, a, b) for n, r, a, b in reps])
    tot = Counter(); bycell = {}
    for name, r, q1, q2 in reps:
        st = Counter(); detail = {n: set() for n, _ in combos()}
        check(q1, q2, st, detail)
        bycell[name] = detail
        for k, v in st.items(): tot[k] += v
        print("# cell %s (q1, q2) = (%s, %s): %s" % (name, q1, q2, dict(sorted(st.items()))))
    print("# per combination, union over cells:")
    names = [n for n, _ in combos()]
    for n in names:
        print("  %s: %s" % (n, sorted(set().union(*[bycell[c][n] for c in bycell]))))
    for k, v in sorted(tot.items()): print("# TOTAL", k, v)
    bad = sum(v for k, v in tot.items() if "FAILS" in k or "(!)" in k) + len(gb)
    print("# RESULT", "PASS" if not bad else "FAIL")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
