"""R21: independent recomputation and mutants for L23's annals_unit_vac.py (REPORT 11.20, Claim 7.5's all-unit exception).
(I)  Independent: parse fig_tile4_adjacency.txt directly (no L23 code), list all triangles of the 18-tile figure, keep
     those with an R tile (Claim 7.5's "not all T's"), read each tile's circle from its name (T_i, R_i^t: circle i), and
     list the triangles all of whose members lie in a given set U of unit circles, for every U.
     Also the 12 face source triples (copied from annals_rho.FACES at run time) with Q_i/S_i pieces as circle i,
     for U = {3} and U = {3, 4} (c4 = 1 happens: Q1 Diamond).
(II) Mutants of the committed script, run unchanged under monkeypatching (must print FAIL / exit 1):
     M1  the circle of R10, R23, T1- set to 3 in annals_96sym.pl (a real figure triangle becomes all-circle-3);
     M2  the figure gets three extra edges T3+-R30, R30-R31, R31-T3+ (a new all-circle-3 triangle with R tiles);
     M3  a face source triple replaced by (Q3+, S3-, T3+).
Usage: python3 r21_unit_vac.py L23_DIR"""
import sys, os, io, itertools, runpy, contextlib
L23 = os.path.abspath(sys.argv[1]); sys.path.insert(0, L23)
fig = os.path.join(L23, "fig_tile4_adjacency.txt")
names, E = [], set()
for ln in open(fig):
    p = ln.split()
    if not p or p[0].startswith("#"): continue
    if p[0] == "TILE": names.append(p[1])
    elif p[0] == "EDGE": E.add(frozenset(p[1:3]))
tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(x) in E for x in itertools.combinations(t, 2))]
scope = [t for t in tris if any(x[0] == "R" for x in t)]
print("(I) figure: %d tiles, %d edges, %d triangles, %d with an R tile" % (len(names), len(E), len(tris), len(scope)))
circ = lambda n: int(n[1])
for k in (1, 2, 3):
    for U in itertools.combinations((1, 2, 3), k):
        hit = [t for t in scope if all(circ(x) in U for x in t)]
        print("   unit circles %s: Claim 7.5 triangles with all members unit: %d %s" % (set(U), len(hit), hit))
import annals_rho as R
for U in ({3}, {3, 4}):
    hit = [src for f, src in R.FACES if all(circ(x) in U for x in src)]
    print("   unit circles %s: face source triples with all members unit: %d %s" % (U, len(hit), hit))
ok_I = all(not [t for t in scope if all(circ(x) == 3 for x in t)] for _ in [0]) and \
       not [src for f, src in R.FACES if all(circ(x) in (3, 4) for x in src)]

def run_script():
    buf = io.StringIO(); code = 0
    with contextlib.redirect_stdout(buf):
        try: runpy.run_path(os.path.join(L23, "annals_unit_vac.py"), run_name="__main__")
        except SystemExit as e: code = e.code
    return code, buf.getvalue().strip().splitlines()[-1]
import annals_96sym as S, annals_tiles73 as A7
base = run_script(); print("(II) unmutated: exit", base)
res = {}
sv = dict(S.pl)
for n in ("R10", "R23", "T1-"): S.pl[n] = (3,) + tuple(S.pl[n][1:])
res["M1"] = run_script(); S.pl.clear(); S.pl.update(sv)
orig = A7.fig_from_txt
def fake(path=A7.FIG_TXT):
    nm, e, x = orig(path); return nm, list(e) + [("T3+", "R30"), ("R30", "R31"), ("R31", "T3+")], x
A7.fig_from_txt = fake; res["M2"] = run_script(); A7.fig_from_txt = orig
F0 = list(R.FACES); R.FACES[0] = (R.FACES[0][0], ("Q3+", "S3-", "T3+")); res["M3"] = run_script(); R.FACES[:] = F0
for k, v in res.items(): print("   mutant %s: exit %s, %s" % (k, v[0], v[1]))
ok = ok_I and base[0] == 0 and all(v[0] == 1 for v in res.values())
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
