"""L23 M22 (P1): Annals Claim 7.5 (c.outtouch, l.1524) reduced SYMBOLICALLY to Lemma 7.3 T3/T4/T5 instances for the
smaller quadruples Q1 = (C1; C4, C2, C3) and Q2 = (C2; C3, C5, C6), as the proof says ("one can check").

Setting: Annals' normalisation (C3 parent of C2 parent of C1, c1 > c2 > 1), the 18 labelled tiles of Fig. f.righttile
(T_i^+-, R_i^t; offsets from `annals_96sym.py`, Def. 7.1 and e.leftdecomp), adjacency from `fig_tile4_adjacency.txt`.
Claim 7.5: every triple of pairwise adjacent tiles, not all inside T0 (i.e. containing an R), is a touching triple.
Check: each such triple (X, Y, Z), under some ordering and some s in {0..3} (90-degree symmetry T2 of the smaller
tiles), matches EXACTLY one of the patterns, for Q in {Q1, Q2} with centre D0 and parents Di != Dj:
  T3: X, Y, Z tiles of D0, Y - X = i^s v(Di,D0), Z - X = -i^s v(Dj,D0)
  T4: X, Y of D0, Z of Di:  Y - X = i^s v(Di,D0),  Z - X = i^s (v(Di,D0) + v(D0,Di))/2
  T5: X of D0, Y of Di, Z of Dj: Y - X = i^s (v_i0 + v_0i)/2,  Z - X = i^s (v_j0 - v_0j)/2
Known parent vectors: Q1: v(C2,C1), v(C3,C1), v(C4,C1) = -(v21 + v31); Q2: v(C3,C2) only (C5, C6 not in the basis; a
triple needing them is reported).
POLY discipline (R14): every quantity is a polynomial of degree 1 (linear) in the two parameters v21, v32 in Z[i]
(Gaussian-rational coefficients); each match is an identity of such linear forms, hence holds for every circle in
scope. Slopes are not involved (Claim 7.5 is about tiles).
Usage: python3 annals_75sym.py"""
import sys, itertools
import annals_96sym as S
import annals_tiles73 as A7

def sub(x, y): return S.vadd(x, S.vneg(y))
def rot(s, x):
    for _ in range(s): x = S.vscale(S.I, x)
    return x
HALF = S.HALF
V = S.v
QUADS = {"Q1": (1, [2, 3, 4]), "Q2": (2, [3])}

def match(tri):
    out = []
    for (X, Y, Z) in itertools.permutations(tri):
        cX, oX = S.pl[X][0], S.pl[X][1]; cY, oY = S.pl[Y][0], S.pl[Y][1]; cZ, oZ = S.pl[Z][0], S.pl[Z][1]
        dY, dZ = sub(oY, oX), sub(oZ, oX)
        for qn, (D0, Ps) in QUADS.items():
            for s in range(4):
                for Di in Ps:
                    vi0 = V[(Di, D0)]; v0i = V[(D0, Di)]
                    if cX == cY == D0 and cZ == D0:
                        for Dj in Ps:
                            if Dj != Di and dY == rot(s, vi0) and dZ == rot(s, S.vneg(V[(Dj, D0)])): out.append(("T3", qn, X, Y, Z, s, Di, Dj))
                    if cX == cY == D0 and cZ == Di:
                        if dY == rot(s, vi0) and dZ == rot(s, S.vscale(HALF, S.vadd(vi0, v0i))): out.append(("T4", qn, X, Y, Z, s, Di))
                    if cX == D0 and cY == Di:
                        for Dj in Ps:
                            if Dj == Di or cZ != Dj: continue
                            if dY == rot(s, S.vscale(HALF, S.vadd(vi0, v0i))) and dZ == rot(s, S.vscale(HALF, sub(V[(Dj, D0)], V[(D0, Dj)]))):
                                out.append(("T5", qn, X, Y, Z, s, Di, Dj))
    return out

def main():
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    adj = {frozenset(e) for e in E}
    tris = [t for t in itertools.combinations(sorted(names), 3)
            if all(frozenset(p) in adj for p in itertools.combinations(t, 2))]
    scope = [t for t in tris if any(x.startswith("R") for x in t)]
    bad = []
    print("figure: %d tiles, %d adjacent pairs, %d triangles, %d with an R tile (Claim 7.5 scope)" % (len(names), len(E), len(tris), len(scope)))
    for t in scope:
        m = match(t)
        circ = tuple(S.pl[x][0] for x in t)
        print("  ", t, "circles", circ, "->", m[0] if m else "NO MATCH")
        if not m: bad.append(t)
    # mutation: perturb one offset, expect matches to drop
    S.pl["R10"] = (S.pl["R10"][0], S.vadd(S.pl["R10"][1], V[(2, 1)]), S.pl["R10"][2])
    lost = sum(1 for t in scope if "R10" in t and not match(t))
    print("mutation (R10 shifted by v21): %d of %d triples containing R10 lose their match" % (lost, sum(1 for t in scope if "R10" in t)))
    print("unmatched:", bad)
    print("RESULT", "PASS" if not bad else "FAIL (%d)" % len(bad)); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
