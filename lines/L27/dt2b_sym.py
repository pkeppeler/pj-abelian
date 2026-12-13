"""L27 W2.md 10.16: DT2(b), the successor-face label automaton, as a table of identities of linear forms.
Work in a generic quadruple Q = (C0; C1, C2, C3) in Annals' normalisation, symbolically: every centroid is a vector of
Gaussian-rational coefficients in the basis (v21, v32) (L23 annals_96sym.py: Lemma 5.1 only).  Pieces of Q's figure:
T_i^+-, R_i^t (annals_96sym.pl), and the Def. 9.3 pieces Q_i^+-, S_i^+- of T1^+- via Q1 = (C1; C4, C2, C3) with the
inverse-forest-step vectors u21 = v21 + i v32, u32 = v32, u13 = v13 - i v32 (as in L23 annals_76sym.py, VAL there).
For every Lemma 7.3 instance type of Q,
   T4 (s, i):    X = T_Q, Y = T_Q at i^s v_i0, Z = C_i at i^s (v_i0 + i v_i0)/2,
   T5 (s, i, j): X = T_Q, Y = C_i at i^s (v_i0 + i v_i0)/2, Z = C_j at i^s (v_j0 - i v_j0)/2,
search all 12 faces f of G(Q) (L23 annals_rho.FACES, source triples) for a translation lambda = A v01 + B v02 with
integer constants A, B and a one-to-one nesting of f's source members in X, Y, Z, each member either EQUAL to its
target (same circle, same centroid) or a Def. 9.3 piece of it (target T_Q-copy: its T_i^+-; target a C1 tile: its
Q1 pieces).  Every equation is an identity of linear forms in (v21, v32), so a match holds for every generic Q.
By L23 11.18 Proposition A the successor face is unique, so a symbolic match IS the successor face.
Sign gate (R21 C5) added; --mutant M1 | M2 reproduces R21's two sign-swapping mutations and must FAIL.
Usage: python3 dt2b_sym.py [--mutant M1|M2]"""
import sys, os, itertools
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
MUT = sys.argv[sys.argv.index("--mutant") + 1] if "--mutant" in sys.argv else None
sys.argv = [sys.argv[0]]
import annals_96sym as S
import annals_rho as R
from fractions import Fraction as Fr

V = S.v; I = S.I; HALF = S.HALF
add, neg, sc = S.vadd, S.vneg, S.vscale
def sub(x, y): return add(x, neg(y))
def rot(s, x):
    for _ in range(s): x = sc(I if MUT != "M2" else (Fr(0), Fr(-1)), x)    # M2 (R21): rotation by -i
    return x
u = {"21": add(V[(2, 1)], sc(I, V[(3, 2)])), "32": V[(3, 2)], "13": sub(V[(1, 3)], sc(I, V[(3, 2)]))}
def d71(w): return sc(HALF, sub(w, sc(I, w)))
OFF = {4: d71(u["32"]), 2: d71(u["13"]), 3: d71(u["21"])}
pc = {}
for nm, (c, o, _) in S.pl.items(): pc[nm] = (c, o)
for i in (2, 3, 4):
    pc["Q%d+" % i] = (i, add(S.pl["T1+"][1], OFF[i])); pc["Q%d-" % i] = (i, sub(S.pl["T1+"][1], OFF[i]))
    pc["S%d+" % i] = (i, add(S.pl["T1-"][1], OFF[i])); pc["S%d-" % i] = (i, sub(S.pl["T1-"][1], OFF[i]))

def pieces(target):
    """Def. 9.3 pieces of a placed tile (circle, centroid) that are known symbolically."""
    c, o = target
    if c == 0: return [(S.pl[n][0], add(o, S.pl[n][1])) for n in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")]
    if c == 1: return [(i, add(o, sg(OFF[i]))) for i in (2, 3, 4) for sg in (lambda x: x, neg)]
    return []

# lattice test: lambda = A v01 + B v02 with A, B rational integers (solve over Q(i) by Cramer)
def gm(x, y): return S.gmul(x, y)
def gsub(x, y): return (x[0] - y[0], x[1] - y[1])
def gdiv(x, y):
    n = y[0] * y[0] + y[1] * y[1]; c = gm(x, (y[0], -y[1])); return (c[0] / n, c[1] / n)
def in_L(lam):
    a, b = V[(0, 1)], V[(0, 2)]          # columns
    det = gsub(gm(a[0], b[1]), gm(a[1], b[0]))
    A = gdiv(gsub(gm(lam[0], b[1]), gm(lam[1], b[0])), det)
    B = gdiv(gsub(gm(a[0], lam[1]), gm(a[1], lam[0])), det)
    ok = A[1] == 0 and B[1] == 0 and A[0].denominator == 1 and B[0].denominator == 1
    return ok, (A[0], B[0])

def instance_types():
    out = []
    vi = {i: V[(i, 0)] for i in (1, 2, 3)}
    for s in range(4):
        for i in (1, 2, 3):
            zT4 = sub(vi[i], sc(I, vi[i])) if MUT == "M1" else add(vi[i], sc(I, vi[i]))   # M1 (R21): T4 Z at i^s (v - iv)/2
            out.append((("T4", s, i), [(0, S.ZERO), (0, rot(s, vi[i])), (i, rot(s, sc(HALF, zT4)))]))
            for j in (1, 2, 3):
                if j != i:
                    out.append((("T5", s, i, j), [(0, S.ZERO), (i, rot(s, sc(HALF, add(vi[i], sc(I, vi[i]))))),
                                                  (j, rot(s, sc(HALF, sub(vi[j], sc(I, vi[j])))))]))
    return out

def successors(targets):
    found = []
    for face, src in R.FACES:
        mem = [pc[n] for n in src]
        for perm in itertools.permutations(range(3)):
            opts = []
            for mi, ti in zip(range(3), perm):
                cm, om = mem[mi]; T = targets[ti]; o = []
                if T[0] == cm: o.append(("=", sub(T[1], om)))
                for (pc_, po) in pieces(T):
                    if pc_ == cm: o.append(("sub", sub(po, om)))
                opts.append(o)
            for choice in itertools.product(*opts):
                lams = [l for _, l in choice]
                if all(l == lams[0] for l in lams):
                    ok, AB = in_L(lams[0])
                    if ok: found.append((face, tuple(src[m] + "->" + "XYZ"[t] + c[0] for m, t, c in zip(range(3), perm, choice)), AB))
    return found

T5_FACES = {"T1+@0 T2+@(1,1) T3+@(0,1)", "T1-@0 T2-@(-1,-1) T3-@(0,-1)"}

def main():
    rows = []
    for typ, targets in instance_types():
        f = successors(targets)
        faces = sorted({x[0] for x in f})
        rows.append((typ, faces, f))
        print("TYPE", typ, "->", faces if faces else "no symbolic match", "|", [(x[1], tuple(int(c) for c in x[2])) for x in f])
    # the instance types the chains use: every T4 instance with s odd (any parent slot i: the slot of C3 in Q2 need not
    # be fixed), and every T5 instance with s even and (i, j) a Lemma 7.3 T5 pair, i.e. j = i + 1 cyclically (the other
    # order is not a touching triple; cf. dt1_z3 Z1). P1/P2: junction faces are T4 with s odd, T5 faces T5 with s even.
    need = [t for t, _, _ in rows if (t[0] == "T4" and t[1] % 2 == 1) or (t[0] == "T5" and t[1] % 2 == 0 and t[3] == t[2] % 3 + 1)]
    ok = True
    for typ, faces, f in rows:
        if typ in need:
            good = len(faces) == 1 and faces[0] in T5_FACES
            ok &= good
            print("NEEDED", typ, "->", faces, "OK" if good else "FAIL")
    # sign gate (R21 C5): T4 s = 3 and T5 s = 0 -> plus T5 face; T4 s = 1 and T5 s = 2 -> minus T5 face
    PLUS, MINUS = "T1+@0 T2+@(1,1) T3+@(0,1)", "T1-@0 T2-@(-1,-1) T3-@(0,-1)"
    oksign = True
    for typ, faces, f in rows:
        if typ in need:
            want = PLUS if (typ[0] == "T4" and typ[1] == 3) or (typ[0] == "T5" and typ[1] == 0) else MINUS
            good = faces == [want]
            oksign &= good
            if not good: print("SIGN MISMATCH", typ, faces, "expected", want)
    print("sign table (same / opposite sign automaton):", "PASS" if oksign else "FAIL")
    ok = ok and oksign
    print("RESULT", "PASS: every needed instance type has a unique symbolic successor face, the T5 face of the predicted sign" if ok else "FAIL")

if __name__ == "__main__":
    main()
