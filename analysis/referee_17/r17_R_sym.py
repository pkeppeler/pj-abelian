"""R17: (R)'s symbolic step (L23 annals_79.sym, M37) re-implemented WITH the T5 rotation-pair constraint, plus one or
more mutants per tangency order. Uses L23's symbolic engine (annals_96sym linear forms, annals_76sym piece offsets pc).
T5 (l.1475) for the centre quadruple (Y; P1, P2, P3), (i, j, k) a rotation: T_i at (v_i0 + v_0i)/2, T_j at
(v_j0 - v_0j)/2, up to i^s (T2). The centre Y is the youngest of C2, C3, C4. Its clockwise parent order is Q1's
(C4, C2, C3) with X (the third parent) in Y's slot (successor rule, l.847), so the rotation pair is:
  Y = C4: (C2, C3);   Y = C2: (C3, C4);   Y = C3: (C4, C2).
Genealogy (child, parent) per order; reverse vectors by Lemma 5.1(c): v(child, parent) = i v(parent, child).
Mutants per order (each must give NO INSTANCE for at least one triple):
  MG  genealogy of the pair not involving the centre flipped (only the centre's relations are used, so this must NOT
      matter: control, expected unchanged);
  MC  the centre's genealogy with one parent flipped (expected: fails);
  MV  the sign of the inverse-step term flipped in a known vector the centre uses: v(C4,C3) = v13 - i v32 -> v13 + i v32
      (centre C4 or C3), v(C2,C4) = v21 + i v32 -> v21 - i v32 (centre C2) (expected: fails). (Perturbing v(C4,C3)
      at a C2 centre is not a valid mutant: that T5 uses only C2's relations to C3 and C4.)
  MR  rotation pair reversed (expected: fails).
Usage: python3 r17_R_sym.py L23_DIR"""
import sys
sys.path.insert(0, sys.argv[1]); sys.argv = sys.argv[:1]
import annals_96sym as S96, annals_76sym as P2
pc = P2.pc; I = S96.I; H = S96.HALF; sc = S96.vscale; NI = S96.gq(0, -1)
def sub(a, b): return S96.vadd(a, S96.vneg(b))
def rot(s, x):
    for _ in range(s): x = sc(I, x)
    return x
V = S96.v
def known(mv=None):
    k = {(2, 4): S96.vadd(V[(2, 1)], sc(I, V[(3, 2)])), (4, 3): S96.vadd(V[(1, 3)], sc(NI, V[(3, 2)])), (3, 2): V[(3, 2)]}
    if mv == (4, 3): k[(4, 3)] = S96.vadd(V[(1, 3)], sc(I, V[(3, 2)]))      # sign of the inverse-step term flipped
    if mv == (2, 4): k[(2, 4)] = S96.vadd(V[(2, 1)], sc(NI, V[(3, 2)]))
    return k
CASES = {  # name: (child-parent pairs, centre, rotation pair)
    "A c4>c2>c3": ({(4, 2), (4, 3), (2, 3)}, 4, (2, 3)), "A c2>c4>c3": ({(2, 4), (4, 3), (2, 3)}, 2, (3, 4)),
    "A c2>c3>c4": ({(2, 4), (3, 4), (2, 3)}, 2, (3, 4)), "M c4>c3>c2": ({(4, 2), (4, 3), (3, 2)}, 4, (2, 3)),
    "M c3>c4>c2": ({(3, 4), (4, 2), (3, 2)}, 3, (4, 2)), "M c3>c2>c4": ({(3, 4), (2, 4), (3, 2)}, 3, (4, 2))}
def vecs(cp, mv=None):
    v = {}
    for (a, b), w in known(mv).items():
        v[(a, b)] = w; v[(b, a)] = sc(NI, w) if (a, b) in cp else sc(I, w)
    return v
def inst(t, v, centre, pair):
    for (X, Y, Z) in __import__("itertools").permutations(t):
        (cX, oX), (cY, oY), (cZ, oZ) = pc[X], pc[Y], pc[Z]
        if cX != centre or (cY, cZ) != pair: continue
        dY, dZ = sub(oY, oX), sub(oZ, oX); Di, Dj = pair
        for s in range(4):
            if dY == rot(s, sc(H, S96.vadd(v[(Di, centre)], v[(centre, Di)]))) and dZ == rot(s, sc(H, sub(v[(Dj, centre)], v[(centre, Dj)]))):
                return s
    return None
TRIS = (("Q2+", "S3-", "S4+"), ("Q3+", "S2-", "S4+"))
ok = True
for name, (cp, c, pair) in CASES.items():
    base = [inst(t, vecs(cp), c, pair) for t in TRIS]
    good = all(x is not None for x in base); ok &= good
    print("%-11s centre C%d pair %s: %s  %s" % (name, c, pair, ["s=%s" % x for x in base], "PASS" if good else "FAIL"))
    other = [p for p in cp if c not in p][0]
    cpg = (cp - {other}) | {other[::-1]}
    mg = [inst(t, vecs(cpg), c, pair) for t in TRIS]
    cen = [p for p in cp if c in p][0]
    cpc = (cp - {cen}) | {cen[::-1]}
    mc = [inst(t, vecs(cpc), c, pair) for t in TRIS]
    mkey = (2, 4) if c == 2 else (4, 3)      # a known vector the centre's T5 actually uses
    mvv = [inst(t, vecs(cp, mkey), c, pair) for t in TRIS]
    mr = [inst(t, vecs(cp), c, pair[::-1]) for t in TRIS]
    r = (mg == base, any(x is None for x in mc), any(x is None for x in mvv), any(x is None for x in mr))
    ok &= all(r)
    print("    MG (non-centre pair %s flipped) unchanged: %s | MC (%s flipped) caught: %s | MV %s caught: %s | MR caught: %s" % (other, r[0], cen, r[1], mkey, r[2], r[3]))
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
