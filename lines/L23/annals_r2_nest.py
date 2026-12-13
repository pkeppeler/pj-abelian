"""L23 M49: (R2) input (b), the even-s T4 nesting lemma, symbolically (REPORT 11.18).

Even-s T4 rows (annals_r2.py) come in six patterns (three per s, swapped by the central symmetry sigma), read off the
data by `annals_r2.py`/this script's docstring table (c <= 300, Annals-order generic Q; mirror Q via phi/kappa):
   s=0: Y = T_Q + v30, Z slot 3, cell at x = T2- - v01      s=2: Y = T_Q - v30, Z slot 3, cell T2+ + v01
   s=0: Y = T_Q + v20, Z slot 2, cell at x = T1- + v01+v02  s=2: Y = T_Q - v20, Z slot 2, cell T1+ - v01-v02
   s=0: Y = T_Q + v10, Z slot 1, cell at x = T3- - v02      s=2: Y = T_Q - v10, Z slot 1, cell T3+ + v02
NESTING: the cell c (an L-cell, i.e. a Q-piece translated by an L vector) lies inside Y. Proof by exact identities of
linear forms in generic (v21, v32) (POLY degree 1), in Q's frame:
  - a C2 or C3 cell equals a double-decomposition piece (Q/S of Y's T1+-, offsets of annals_76sym) of Y, same circle;
  - the C1 cell (straddling) is decomposed into its own Def. 7.1 pieces (C4, C2, C3 tiles at +-OFF, annals_76sym), and
    EACH of them equals a piece of Y (Y's T2+-, T3+-, or a Q/S piece of Y's T1+-), same circle.
Then c is a union of pieces of Y, so c is inside Y. Exit 1 on any unmatched piece.
RESULT (M49): FAIL by design. One-level identities do NOT close the nesting; recorded as a negative (REPORT 11.18).
Usage: python3 annals_r2_nest.py"""
import sys
import annals_96sym as S, annals_76sym as P2
V = S.v; add = S.vadd; neg = S.vneg
PAT = [("s=0", (3, 1), ("T2-", [(0, 1, -1)])), ("s=0", (2, 1), ("T1-", [(0, 1, 1), (0, 2, 1)])),
       ("s=0", (1, 1), ("T3-", [(0, 2, -1)])),
       ("s=2", (3, -1), ("T2+", [(0, 1, 1)])), ("s=2", (2, -1), ("T1+", [(0, 1, -1), (0, 2, -1)])),
       ("s=2", (1, -1), ("T3+", [(0, 2, 1)]))]
# Y's structure: pieces of T_Q (circle, offset from cent T_Q) and the double decomposition of its T1+- (pc)
def ystruct(w):
    out = []
    for nm in ("T2+", "T2-", "T3+", "T3-", "T1+", "T1-"):
        c, o = S.pl[nm][0], S.pl[nm][1]; out.append((nm, c, add(o, w)))
    for nm, (c, o) in P2.pc.items():
        if nm[0] in "QS": out.append((nm, c, add(o, w)))
    return out
def cellpos(nm, mu):
    o = S.pl[nm][1]
    for (zero, k, coef) in mu:
        v = V[(0, k)]
        o = add(o, v if coef > 0 else neg(v))
    return S.pl[nm][0], o
ok = True
for s, (i, sg), (cnm, mu) in PAT:
    w = V[(i, 0)] if sg > 0 else neg(V[(i, 0)])
    Ys = ystruct(w)
    circ, cpos = cellpos(cnm, mu)
    if circ in (2, 3):
        hit = [nm for nm, c, o in Ys if c == circ and o == cpos and nm[0] in "QS"]
        good = bool(hit)
        print("%s Y = T_Q %s v%d0, cell %s (C%d): equals Y's double-decomposition piece %s  %s" % (s, "+" if sg > 0 else "-", i, cnm, circ, hit, "PASS" if good else "FAIL"))
    else:
        # C1 cell: its own pieces (Q1 = (C1; C4, C2, C3) decomposition): circle k at cpos +- OFF[k]
        sub = []
        for k in (4, 2, 3):
            for sgn in (1, -1):
                o = add(cpos, P2.OFF[k] if sgn > 0 else neg(P2.OFF[k]))
                hit = [nm for nm, c, oo in Ys if c == k and oo == o]
                sub.append(("C%d%s" % (k, "+" if sgn > 0 else "-"), hit))
        good = all(h for _, h in sub)
        print("%s Y = T_Q %s v%d0, cell %s (C1, straddling): its pieces -> Y's pieces %s  %s" % (s, "+" if sg > 0 else "-", i, cnm, sub, "PASS" if good else "FAIL"))
    ok &= good
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
