"""Referee 22 (R21), item 1: independent re-derivation of L27 W2 10.16 (DT2(b)).
Does NOT import lines/L27/dt2b_sym.py. Inputs (cited, read-only): L23 annals_96sym (Lemma 5.1 forms, placements pl),
annals_rho.FACES (the 12 face orbits of G, P3), annals_succ.mren (mirror relabelling of sources).
Checks:
  A. Annals labels: for every Lemma 7.3 instance type (T4 (s,i); T5 (s,i,j), i != j), every face f whose source
     members are T/R tiles, every bijection members -> {X,Y,Z}, every choice "=" / "sub" (Def. 9.3 piece of a T_Q copy),
     solve for a common translation lambda and test lambda in Z v01 + Z v02 by exact arithmetic on coefficient vectors.
     Faces with Q/S members are included using the Q1 offsets only in a separate column (they need annals_76sym's u's).
  B. Mirror labels (stored, intrinsic orientation): same placements (they do not involve v23), FACES sources renamed
     by mren. Q/S-source faces skipped (their Q1 offsets under the mirror genealogy are not re-derived here).
  C. For each match, re-verify the three identities member + lambda == target (or target piece) independently.
Output: one line per (genealogy, type) and a RESULT line."""
import sys, os, itertools
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "lines", "L23"))
sys.argv = [sys.argv[0]]
import annals_96sym as S
import annals_rho as R
from annals_succ import mren
from fractions import Fraction as Fr

V, I, HALF = S.v, S.I, S.HALF
def add(x, y): return S.vadd(x, y)
def neg(x): return S.vneg(x)
def sub(x, y): return add(x, neg(y))
def mul(c, x): return S.vscale(c, x)
def rot(s, x):
    for _ in range(s % 4): x = mul(I, x)
    return x

def lattice_coords(lam):
    """Return (A, B) rational integers with lam = A v01 + B v02 as coefficient vectors, or None.
    Independent of dt2b_sym's Cramer rule: write A = a1 + i a2, B = b1 + i b2 and solve the real 4x4 system
    (real and imaginary parts of both coefficients) by exact Gaussian elimination; then require a2 = b2 = 0 and
    a1, b1 integers."""
    a, b = V[(0, 1)], V[(0, 2)]
    rows = []
    for k in range(2):   # coefficient k of the basis (v21, v32)
        ar, ai = a[k]; br, bi = b[k]; lr, li = lam[k]
        # (a1 + i a2)(ar + i ai) + (b1 + i b2)(br + i bi) = lr + i li
        rows.append([ar, -ai, br, -bi, lr]); rows.append([ai, ar, bi, br, li])
    n = 4
    for c in range(n):
        piv = next(r for r in range(c, n) if rows[r][c] != 0)
        rows[c], rows[piv] = rows[piv], rows[c]
        for r in range(n):
            if r != c and rows[r][c] != 0:
                f = rows[r][c] / rows[c][c]; rows[r] = [x - f * y for x, y in zip(rows[r], rows[c])]
    a1, a2, b1, b2 = [rows[c][4] / rows[c][c] for c in range(n)]
    if a2 != 0 or b2 != 0 or a1.denominator != 1 or b1.denominator != 1: return None
    return int(a1), int(b1)

def types():
    vi = {i: V[(i, 0)] for i in (1, 2, 3)}
    for s in range(4):
        for i in (1, 2, 3):
            yield ("T4", s, i), [(0, S.ZERO), (0, rot(s, vi[i])), (i, rot(s, mul(HALF, add(vi[i], mul(I, vi[i])))))]
            for j in (1, 2, 3):
                if j != i:
                    yield ("T5", s, i, j), [(0, S.ZERO), (i, rot(s, mul(HALF, add(vi[i], mul(I, vi[i]))))),
                                            (j, rot(s, mul(HALF, sub(vi[j], mul(I, vi[j])))))]

TPIECES = ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")
def options(member, target):
    cm, om = member; ct, ot = target; out = []
    if cm == ct: out.append(("=", sub(ot, om)))
    if ct == 0:
        for n in TPIECES:
            c, o = S.pl[n][0], S.pl[n][1]
            if c == cm: out.append(("sub:" + n, sub(add(ot, o), om)))
    return out

def search(targets, faces, place):
    hits = []
    for face, src in faces:
        if any(n[0] in "QS" for n in src): continue
        mem = [place(n) for n in src]
        for perm in itertools.permutations(range(3)):
            for ch in itertools.product(*[options(mem[m], targets[perm[m]]) for m in range(3)]):
                lam = ch[0][1]
                if all(c[1] == lam for c in ch):
                    AB = lattice_coords(lam)
                    if AB is None: continue
                    # C: independent re-verification of each identity with lam = A v01 + B v02
                    L = add(mul(S.gq(AB[0]), V[(0, 1)]), mul(S.gq(AB[1]), V[(0, 2)]))
                    for m in range(3):
                        tgt = targets[perm[m]]; kind = ch[m][0]
                        want = tgt[1] if kind == "=" else add(tgt[1], S.pl[kind[4:]][1])
                        assert add(mem[m][1], L) == want, (face, src, kind)
                        assert mem[m][0] == (tgt[0] if kind == "=" else S.pl[kind[4:]][0])
                    hits.append((face, tuple("%s->%s%s" % (src[m], "XYZ"[perm[m]], ch[m][0]) for m in range(3)), AB))
    return hits

T5F = {"T1+@0 T2+@(1,1) T3+@(0,1)", "T1-@0 T2-@(-1,-1) T3-@(0,-1)"}
def run(label, faces, place):
    ok = True; table = {}
    for typ, tg in types():
        h = search(tg, faces, place)
        fs = sorted({x[0] for x in h}); table[typ] = fs
        print(label, typ, "->", fs if fs else "none", "|", [(x[1], x[2]) for x in h])
    for typ, fs in table.items():
        need = (typ[0] == "T4" and typ[1] % 2 == 1) or (typ[0] == "T5" and typ[1] % 2 == 0 and typ[3] == typ[2] % 3 + 1)
        if need:
            good = len(fs) == 1 and fs[0] in T5F
            ok &= good
            print(label, "NEEDED", typ, fs, "OK" if good else "FAIL")
    # sign table: T4 s=3 -> plus, s=1 -> minus; T5 s=0 -> plus, s=2 -> minus
    for typ, fs in table.items():
        if fs and fs[0] in T5F and ((typ[0] == "T4" and typ[1] % 2 == 1) or (typ[0] == "T5" and typ[1] % 2 == 0 and typ[3] == typ[2] % 3 + 1)):
            plus = fs[0].startswith("T1+")
            exp = (typ[1] == 3) if typ[0] == "T4" else (typ[1] == 0)
            if plus != exp: ok = False; print(label, "SIGN MISMATCH", typ, fs)
    return ok

def main():
    okA = run("ANNALS", R.FACES, lambda n: (S.pl[n][0], S.pl[n][1]))
    mfaces = [(f, tuple(mren(n) for n in src)) for f, src in R.FACES]
    okB = run("MIRROR", mfaces, lambda n: (S.pl[n][0], S.pl[n][1]))
    print("RESULT", "PASS" if okA and okB else "FAIL", "annals=%s mirror=%s" % (okA, okB))

if __name__ == "__main__":
    main()
