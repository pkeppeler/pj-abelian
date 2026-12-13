r"""L21 c4z3.py (JC.md sec. 2.41): item 4, the (B) base clauses for the c4 = 0 family, machine-proved with z3 for all
a, b >= 1 (a != b), in the style of L24's fcz3.py (whose block layout is copied, not imported; copied from
lines/L24/fcz3.py at L24 commit 28bcd18).
INPUTS L1-L3 below: [proved] in c4z_derive.py (JC.md sec. 2.42) from L23's Ford frame equivariance (REPORT 11.16,
proved there), for Ford blocks of size >= 3, with STORED [proved by construction, every q >= 3] (c4z_derive header;
R16 referee_17 sec. 14). Size-2 Ford blocks (q1 = q2 = 1, D4-symmetric layout; outside FE) enter only BF/JUN for
T2/T3 blocks, where their orientation is quantified; CEN uses only T1 (size n >= 3), so FE covers it (R22). L1-L3 were
first certified on data (c4z_layout.py, kept as corroboration).

INPUT LAYOUT (canonical frame; [proved] as L1 in c4z_derive.py; data corroboration 108/108 to 600, c4z_layout): X generic with
c4(X) = 0 has parents of denominators n = a + b (slot 1), a (slot 2), b (slot 3) (Farey triple, b or a may be 1 = unit).
Up to a D4 map of the whole tile, with X's centroid at the origin and squares named by lower-left corner:
  T1+ = [-n,0) x [-a,n-a)   T1- = [0,n) x [-b,n-b)   T2+ = [0,a) x [-n,a-n)
  T2- = [-a,0) x [b,n)      T3+ = [0,b) x [a,n)      T3- = [-b,0) x [-n,b-n)
Every block is a Ford (or unit) tile of one line L, and its LINE axis is horizontal in this frame: v(L,C)^2 = w_L c by
Lemma 5.1, so v(L,C) is parallel to sqrt(w_L) for every Ford circle C of L [proved], horizontal here [cert]. So each
Ford block's LINE-FACING sides are its left and right sides.
Inside a Ford block B (denominator q, nonzero parents q1 >= q2): fcz3's layout E1=[0,q1]^2, E2=[q2,q]^2, E3=[q1,q]x[0,q2],
E4=[0,q2]x[q1,q], mapped about B's centre by the transpose (D4 h5) if B's LINE parent sits in B's slot 2, by the
rotation (x,y) -> (-y,x) (D4 h1) if in slot 3 [cert, c4z_layout.py: 216 T1 + 352 T2/T3 blocks to 600]. Same-sign seam
pairs are {E1,E3} and {E4,E2} (fcz3; both maps preserve that partition's labels as checked with signs). Which slot:
T1+-: slot 3 iff a > b [cert 216/216]; T2/T3 of denominator m with partner o (o = b for T2, a for T3): if m > o the
parents are {o, m - o} [proved: a Farey neighbour of smaller denominator is a Farey parent] and the line is in slot 3
iff o < m - o (T2), o > m - o (T3) [cert 208/208; o = m - o only at m = 2, where the layout is D4-symmetric]; if m < o the
parents c + d = m and the slot are left free (quantified).

CLAIMS (z3, all integers a, b >= 1, a != b):
 BF  (B-F) at every k = 3 junction x of X's level-1 web (the 4 squares at x owned by 3 distinct blocks, one block A
     owning 2): A's two squares at x are VERTICALLY stacked, i.e. x lies on a left/right (line-facing) side of A, and
     x is not a corner of A.
 JUN at the same junctions with A Ford: if A = T1+- (slot 1), A's two squares lie in ONE level-2 subtile of A
     (one-owner, word FF); if A = T2+-/T3+- (slots 2/3), they lie in two subtiles forming a same-sign pair.
 CEN at the centre (0,0): T1+ and T1- each own two squares; for each, each square lies in EXACTLY ONE sub-block of its
     fcz3 layout (no E1 n E2 overlap ambiguity; R22 referee_23 10.1, cf. its r23_cen_check.py), and the two sub-blocks
     form a SAME-SIGN pair ({E1,E3} or {E4,E2}): x is a same-sign seam end. JUN uses the same uniqueness.
NON-VACUITY: (i) BF's hypothesis is satisfiable; (ii) without the 3-distinct-blocks hypothesis a horizontal pair occurs;
 (iii) the negated CEN clause (an OPPOSITE-sign pair) is SAT at nearby non-junction seam ends on T1+-'s horizontal sides;
 (iv) CEN with the other orientation is SAT-violated (the orientation rule is used); (v) JUN's hypothesis is
 satisfiable; (vi) JUN with the T2/T3 line-slot rule flipped fails (4 cases), so that rule is used.
Usage: python3 c4z3.py"""
import z3, itertools
a, b, x, y = z3.Ints("a b x y"); n = a + b
BLK = {"T1+": ((-n, 0), (-a, n - a)), "T1-": ((0, n), (-b, n - b)), "T2+": ((0, a), (-n, a - n)),
       "T2-": ((-a, 0), (b, n)), "T3+": ((0, b), (a, n)), "T3-": ((-b, 0), (-n, b - n))}
def inb(B, s):
    (x0, x1), (y0, y1) = BLK[B]; return z3.And(s[0] >= x0, s[0] < x1, s[1] >= y0, s[1] < y1)
BASE = [a >= 1, b >= 1, a != b]
def check(cons, want, what):
    s = z3.Solver(); s.add(*cons); r = s.check(); good = r == want
    print("  %-96s %s %s" % (what, r, "OK" if good else "FAIL")); return good
ok = True
# layout sanity: blocks pairwise disjoint (no T1+- overlap at c4 = 0)
for B1, B2 in itertools.combinations(BLK, 2):
    u, v = z3.Ints("u v")
    ok &= check(BASE + [inb(B1, (u, v)), inb(B2, (u, v))], z3.unsat, "layout: %s and %s disjoint" % (B1, B2))
# BF
sq = [(x, y), (x - 1, y), (x - 1, y - 1), (x, y - 1)]   # NE NW SW SE
top, bot = (0, 1), (2, 3)                                  # horizontal pairs (same row)
names = list(BLK)
nbf = 0
for A in names:
    for pair in (top, bot):
        rest = [i for i in range(4) if i not in pair]
        for Bn, Cn in itertools.permutations([m for m in names if m != A], 2):
            cons = BASE + [inb(A, sq[pair[0]]), inb(A, sq[pair[1]]), inb(Bn, sq[rest[0]]), inb(Cn, sq[rest[1]])]
            s = z3.Solver(); s.add(*cons)
            if s.check() != z3.unsat:
                ok = False; print("  BF FAIL", A, pair, Bn, Cn, s.model())
            nbf += 1
print("  BF: %d cases (two-square block A with a HORIZONTAL pair at a 3-block vertex) all unsat -> A's pair is vertical" % nbf)
# x not a corner of A when A owns a vertical pair at a 3-block vertex: a corner vertex has A owning exactly 1 square,
# so owning 2 squares already excludes corners (Ford blocks are squares) [trivial]
# non-vacuity (i): some 3-block vertex with a vertical two-square block exists, for every a, b (pick a witness per (a,b))
w = []
for A in names:
    for pair in ((0, 3), (1, 2)):   # vertical pairs NE+SE (right column), NW+SW (left column)
        rest = [i for i in range(4) if i not in pair]
        for Bn, Cn in itertools.permutations([m for m in names if m != A], 2):
            w.append(z3.And(inb(A, sq[pair[0]]), inb(A, sq[pair[1]]), inb(Bn, sq[rest[0]]), inb(Cn, sq[rest[1]])))
ok &= check(BASE + [z3.Or(*w)], z3.sat, "non-vacuity (i): a 3-block vertex with a vertical two-square block exists")
# non-vacuity (ii): with only TWO distinct blocks (a k = 2 seam point), a horizontal two-square pair does occur
w2 = []
for A in names:
    for Bn in names:
        if Bn == A: continue
        w2.append(z3.And(inb(A, sq[0]), inb(A, sq[1]), inb(Bn, sq[2]), inb(Bn, sq[3])))
ok &= check(BASE + [z3.Or(*w2)], z3.sat, "non-vacuity (ii): 2-block vertices with a horizontal pair exist (hypothesis needed)")
# CEN
q1 = z3.If(a > b, a, b); q2 = z3.If(a > b, b, a)
def fcz_blocks(q, q1, q2):
    return {"E1": ((0, q1), (0, q1)), "E2": ((q2, q), (q2, q)), "E3": ((q1, q), (0, q2)), "E4": ((0, q2), (q1, q))}
def inbox(bx, s):
    (x0, x1), (y0, y1) = bx; return z3.And(s[0] >= x0, s[0] < x1, s[1] >= y0, s[1] < y1)
def rot90(s, q):   # D4 index 1 about the block centre: (u, v) -> (q-1-v, u) on squares
    return (q - 1 - s[1], s[0])
def sub_of(local_sq, q, coset_B):
    """formula: local square lies in sub-block E? (coset A: fcz3 layout; coset B: layout rotated by 90 degrees,
    i.e. a square s is in rotated block E iff rot90^{-1}(s) is in E)."""
    if coset_B:
        s = (local_sq[1], q - 1 - local_sq[0])        # inverse of D4 h1 (x,y)->(-y,x) about the block centre
    else:
        s = (local_sq[1], local_sq[0])                # inverse of D4 h5 (transpose); labelled match is {5,7}, not {0,2}
    bl = fcz_blocks(q, q1, q2)
    return {k: inbox(v, s) for k, v in bl.items()}
SAME = [("E1", "E3"), ("E4", "E2")]
def uniq(m):
    """the square lies in EXACTLY ONE E-block (excludes the T1+/T1- overlap E1 n E2 = [q2, q1)^2; R22 referee_23 10.1)"""
    return z3.Sum([z3.If(m[e], 1, 0) for e in ("E1", "E2", "E3", "E4")]) == 1
for T, corner in (("T1+", (-n, -a)), ("T1-", (0, -b))):
    own = [s for s in [(0, 0), (-1, 0), (-1, -1), (0, -1)]]
    mine = [s for s in own]
    # which of the 4 centre squares are in T
    inT = [inb(T, s) for s in own]
    ok &= check(BASE + [z3.Not(z3.Or(z3.And(inT[0], inT[3], z3.Not(inT[1]), z3.Not(inT[2])), z3.And(inT[1], inT[2], z3.Not(inT[0]), z3.Not(inT[3]))))],
                z3.unsat, "CEN: %s owns exactly a vertical pair of the four centre squares" % T)
    pair = [(0, 0), (0, -1)] if T == "T1-" else [(-1, 0), (-1, -1)]
    loc = [(s[0] - corner[0], s[1] - corner[1]) for s in pair]
    for coset_B, cond in ((False, a < b), (True, a > b)):
        m0 = sub_of(loc[0], n, coset_B); m1 = sub_of(loc[1], n, coset_B)
        same_sign = z3.And(uniq(m0), uniq(m1), z3.Or(*[z3.Or(z3.And(m0[p], m1[r]), z3.And(m0[r], m1[p])) for p, r in SAME]))
        ok &= check(BASE + [cond, z3.Not(same_sign)], z3.unsat,
                    "CEN: %s at the centre, coset %s (%s): the two squares form a same-sign pair {E1,E3} or {E4,E2}" % (T, "B" if coset_B else "A", "a>b" if coset_B else "a<b"))
        # non-vacuity (iii): the negated clause is SAT at nearby non-junction seam ends of the same block. In fcz3's frame the
        # left/right sides carry opposite-sign ends ({E1,E4}, {E3,E2}) and top/bottom carry same-sign ones; the centre side
        # is a fcz3 top/bottom side, so the opposite-sign ends sit on T's horizontal (bottom/top) sides.
        h = z3.Int("h"); opp_any = []
        for row in (0, n - 1):
            pr = [(h - 1, row), (h, row)]
            n0 = sub_of(pr[0], n, coset_B); n1 = sub_of(pr[1], n, coset_B)
            opp_any.append(z3.Or(*[z3.Or(z3.And(n0[p], n1[r]), z3.And(n0[r], n1[p])) for p, r in (("E1", "E4"), ("E3", "E2"))]))
        ok &= check(BASE + [cond, h >= 1, h <= n - 1, z3.Or(*opp_any)], z3.sat,
                    "non-vacuity (iii): %s coset %s: an opposite-sign seam end exists on a horizontal side" % (T, "B" if coset_B else "A"))
        # non-vacuity (iv): the coset rule is needed: with the other coset's orientation the centre pair is not same-sign
        w0 = sub_of(loc[0], n, not coset_B); w1 = sub_of(loc[1], n, not coset_B)
        ws = z3.Or(*[z3.Or(z3.And(w0[p], w1[r]), z3.And(w0[r], w1[p])) for p, r in SAME])
        ok &= check(BASE + [cond, z3.Not(ws)], z3.sat, "non-vacuity (iv): %s coset %s with the wrong orientation fails" % (T, "B" if coset_B else "A"))

# JUN: Ford A at a k = 3 junction of X's level-1 web (BF's hypothesis, with the vertical pair BF forces).
# Orientation rule [cert, all 568 Ford blocks of the 108 c4 = 0 X to 600]: in the canonical frame a Ford block's
# internal layout is fcz3's mapped by D4 h5 (transpose) if its LINE parent sits in its own slot 2, by h1 (rot 90) if in
# slot 3. That slot is a free bit for T2+-/T3+- (data: both occur for every (label, a<b)), so it is quantified (sB).
# A's Farey parents: for T1 they are (a, b); for a T2/T3 block of denominator m whose partner block has denominator
# o (o = b for T2, a for T3): m > o forces parents {o, m - o} (o is a Farey neighbour of m with smaller denominator, so
# a Farey parent) [proved]; m < o leaves them free: c + d = m, c >= d >= 1 (quantified).
def sub_gen(local_sq, q, Q1, Q2, rot):
    s_ = (local_sq[1], z3.If(rot, q - 1 - local_sq[0], local_sq[0]))
    return {k: inbox(v, s_) for k, v in fcz_blocks(q, Q1, Q2).items()}
cc, dd = z3.Ints("c d"); sB = z3.Bool("sB")
FLIP = False
def params(A):
    """(q, Q1, Q2, rot, extra constraints) for Ford block A."""
    if A in ("T1+", "T1-"): return n, q1, q2, a > b, []
    m, o = (a, b) if A[1] == "2" else (b, a)
    # orientation rule for m > o [cert 2 x 2 x 54 blocks to 600]: T2 rotated iff o < m - o, T3 rotated iff o > m - o
    # (o = m - o only at m = 2, where q1 = q2 = 1 and the layout is D4-symmetric, so sB stays free there)
    rule = (o < m - o) if A[1] == "2" else (o > m - o)
    if FLIP: rule = z3.Not(rule)
    big = [m > o, cc == z3.If(o > m - o, o, m - o), dd == z3.If(o > m - o, m - o, o), z3.Or(o == m - o, sB == rule)]
    small = [m < o, cc + dd == m, cc >= dd, dd >= 1]
    return m, cc, dd, sB, [m >= 2, z3.Or(z3.And(*big), z3.And(*small))]
def run_jun():
    global ok
    njun = 0; nfail = 0; hyp_any = []
    for A in names:
        q_, Q1, Q2, rot, extra = params(A)
        (x0, _), (y0, _) = BLK[A]
        for pair in ((0, 3), (1, 2)):
            rest = [i for i in range(4) if i not in pair]
            loc = [(sq[i][0] - x0, sq[i][1] - y0) for i in pair]
            m0 = sub_gen(loc[0], q_, Q1, Q2, rot); m1 = sub_gen(loc[1], q_, Q1, Q2, rot)
            same = z3.Or(*[z3.Or(z3.And(m0[p], m1[r]), z3.And(m0[r], m1[p])) for p, r in SAME])
            one = z3.Or(*[z3.And(m0[e], m1[e]) for e in ("E1", "E2", "E3", "E4")])
            want = z3.And(uniq(m0), uniq(m1), one if A in ("T1+", "T1-") else same)
            for Bn, Cn in itertools.permutations([m_ for m_ in names if m_ != A], 2):
                hyp = [inb(A, sq[pair[0]]), inb(A, sq[pair[1]]), inb(Bn, sq[rest[0]]), inb(Cn, sq[rest[1]])]
                S = z3.Solver(); S.add(*(BASE + extra + hyp + [z3.Not(want)])); r = S.check(); njun += 1
                if r != z3.unsat: nfail += 1; ok = False; print("  JUN FAIL", A, pair, Bn, Cn, r, S.model() if r == z3.sat else "")
                hyp_any.append(z3.And(*(extra + hyp)))
    print("  JUN: %d cases (A Ford, vertical pair at a 3-block vertex): T1+- one-owner, T2+-/T3+- same-sign split; %d fail" % (njun, nfail))
    if not FLIP:
        print("  GATE case counts: JUN %d (want 240): %s" % (njun, "PASS" if njun == 240 else "FAIL")); ok &= (njun == 240)
    ok &= check(BASE + [z3.Or(*hyp_any)], z3.sat, "non-vacuity (v): JUN's hypothesis is satisfiable")
    return nfail
FLIP = False
run_jun()
FLIP = True; ok_save = ok
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): nf = run_jun()
ok = ok_save
print("  %-96s %s" % ("non-vacuity (vi): with the T2/T3 orientation rule flipped, JUN fails in %d cases" % nf, "OK" if nf > 0 else "FAIL"))
ok &= nf > 0
# non-vacuity (vii): the uniqueness condition is not vacuous: the T1+/T1- overlap E1 n E2 of a Ford block is nonempty
uu, vv = z3.Ints("uu vv"); bl = fcz_blocks(n, q1, q2)
ok &= check(BASE + [inbox(bl["E1"], (uu, vv)), inbox(bl["E2"], (uu, vv))], z3.sat, "non-vacuity (vii): E1 n E2 nonempty (uniqueness is a real condition)")
# gate: the case enumerations ran in full (6 blocks x 2 pairs x 20 ordered (B, C) = 240 each)
gate_counts = (nbf == 240)
print("  GATE case counts: BF %d (want 240): %s" % (nbf, "PASS" if gate_counts else "FAIL"))
ok &= gate_counts
print("RESULT", "PASS" if ok else "FAIL")
import sys; sys.exit(0 if ok else 1)
