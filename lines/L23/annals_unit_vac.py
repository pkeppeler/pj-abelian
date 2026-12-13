"""L23 M56: Claim 7.5's exception ("not all three tiles unit squares") is vacuous at one-unit-parent Q (REPORT 11.20).
With c1, c2 >= 4 the only unit tiles are the circle-3 pieces (T3+-, R3t). Checks, on the finite tables: no face orbit of
G (annals_rho.FACES) and no Claim 7.5 triangle (figure triangles containing an R tile) has all three members of
circle 3. Exit 1 otherwise.
Usage: python3 annals_unit_vac.py"""
import sys, itertools
import annals_rho as R, annals_96sym as S, annals_tiles73 as A7
f3 = [f for f, src in R.FACES if all(S.pl[n][0] == 3 if n in S.pl else n[1] == "3" for n in src)]
names, E, _ = A7.fig_from_txt(A7.FIG_TXT); adj = {frozenset(e) for e in E}
tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(p) in adj for p in itertools.combinations(t, 2)) and any(x.startswith("R") for x in t)]
t3 = [t for t in tris if all(S.pl[x][0] == 3 for x in t)]
print("face orbits:", len(R.FACES), "; with all members of circle 3:", f3)
print("Claim 7.5 triangles:", len(tris), "; with all members of circle 3:", t3)
ok = not f3 and not t3
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
