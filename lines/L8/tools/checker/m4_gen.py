"""Generate the M4 test-instance files from m4_rec.pkl."""
import sys, pickle, time
from fractions import Fraction as Fr
sys.path.insert(0, __import__("os").environ.get("REPO", "../../../..") + "/lines/L11")
sys.setrecursionlimit(100000)
exec(open("ys_base2.py").read())
import sympy as sp
import lring as R
import lchk as C
gS = sp.symbols('g')
CUBG = gS**3 - gS**2 - 6*gS - 8
def redg(e): return sp.rem(sp.expand(e), CUBG, gS)
def tosig(e): return redg(sp.sympify(e).subs(t, gS/2))
def from_flint_t(P, vars_):
    return sp.Integer(0) + sum(sp.Rational(int(c.p), int(c.q))*sp.Mul(*[v**m[i] for i, v in enumerate(vars_)]) for m, c in zip(P.monoms(), P.coeffs()))
def to_list(e, v2):
    """sympy expr in (s, v2, g) with integer coeffs -> P2 list, trimmed like the Lean literals."""
    Pp = sp.Poly(sp.expand(e), s, v2, gS)
    if Pp.is_zero: return []
    ds = Pp.degree(s); dw = max(Pp.degree(v2), 0); rows = []
    for i in range(ds+1):
        row = []
        for j in range(dw+1):
            c = tuple(int(Pp.coeff_monomial(s**i*v2**j*gS**k)) for k in range(3))
            row.append(c)
        while row and row[-1] == (0, 0, 0): row.pop()
        rows.append(row)
    while rows and rows[-1] == []: rows.pop()
    return rows
def lean_list(P):
    return "[" + ", ".join("[" + ", ".join("⟨%d, %d, %d⟩" % x for x in r) + "]" for r in P) + "]"
PT = pickle.load(open("m4_points.pkl", "rb"))
HL = {nm: [to_list(e, q) for e in PT["HOMS"][nm]] for nm in PT["HOMS"]}
# check: same literal text as YPoints (lean_p2 trimming) -- both trim trailing zeros per row and trailing empty rows
REC = pickle.load(open("m4_rec.pkl", "rb"))
canon = {"Sa": "P 0", "A": "P 1", "ca": "P 2", "Z": "P 3", "cb": "P 4", "B": "P 5", "Sb": "P 6", "Ap": "P 7",
         "AL": "L 1", "caL": "L 2", "ZL": "L 3", "cbL": "L 4", "BL": "L 5", "Sm": "L 6", "ApL": "L 7",
         "AR": "R 1", "caR": "R 2", "ZR": "R 3", "cbR": "R 4", "BR": "R 5", "ApR": "R 7", "cm": "H 3",
         "gLam": "HL 2", "gLmb": "HL 4", "gRam": "HR 2", "gRmb": "HR 4"}
w_ = sp.symbols('w')
pieces = {}
for (k, kind) in REC["ACTIVE"]:
    (a0, a1), (b0, b1) = BOUND[k], BOUND[k+1]
    A0, A1, B0, B1 = [from_flint_t(P, (t, s)) for P in (a0, a1, b0, b1)]
    Qn = -A0*B1*(1-w_) - B0*A1*w_; Qd = A1*B1
    Qn, Qd = tosig(Qn), tosig(Qd)
    kq = sp.ilcm(*[sp.Rational(c).q for e in (Qn, Qd) for c in sp.Poly(e, s, w_, gS).coeffs()])
    Qn, Qd = sp.expand(kq*Qn), sp.expand(kq*Qd)
    ow0 = (k == 0); ow1 = (k == 0) or (k == NB-1)
    pieces[k] = dict(Qn=to_list(Qn, w_), Qd=to_list(Qd, w_), ow0=ow0, ow1=ow1, kind=kind)
def piece_ok(pc):
    Qn, Qd = pc["Qn"], pc["Qd"]
    oe = (True, True, pc["ow0"], pc["ow1"])
    pb = lambda P: C.find_tree(R.toQT(P), oe, 0, 0, 0, 0, True, maxd=0) == 'L'
    return (pb(Qd) and pb(Qn) and pb(R.sub(Qd, Qn))) or (pb(R.neg(Qd)) and pb(R.neg(Qn)) and pb(R.sub(Qn, Qd)))
for k, pc in pieces.items(): print("piece", k, pc["kind"], "pieceOK", piece_ok(pc)); sys.stdout.flush()
pickle.dump(dict(pieces=pieces, HL=HL, canon=canon), open("m4_pieces.pkl", "wb"))
