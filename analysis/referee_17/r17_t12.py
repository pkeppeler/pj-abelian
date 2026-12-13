"""R17 (task 1): independent checks around L23's T1/T2 closures (REPORT 5.3, annals_t12.py).
  (C5) "any 5 of the 6 tilde tiles induce a connected subgraph with connected complement" (Annals' T1 proof, which
       L23's closure invokes): on the L-periodic lift of Claim 7.7's G (built from L23's figure edge list and
       annals_77graph.place), for each 5-subset K of the cluster and for the full cluster: K is connected, G - K has
       no finite component (window search), and the left-out tile has a G-edge to K.
  (MUT) mutants of annals_t12: SYM with v_0j replaced by v_0k in R_i^1/R_i^3 (must FAIL), RING with a spurious
        edge T1+ - T3-@(2,0) added (must FAIL), RING with one R placement shifted (must FAIL).
Usage: python3 r17_t12.py L23_DIR"""
import sys, itertools, io, contextlib
sys.path.insert(0, sys.argv[1])
import annals_tiles73 as A7
import annals_77graph as G
import annals_t12 as T12

names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
qe = set()
for (x, y) in E:
    (a, la), (b, lb) = G.place[x], G.place[y]; d = G.add(lb, G.neg(la))
    qe.add((a, b, d)); qe.add((b, a, G.neg(d)))
V = sorted({G.place[n][0] for n in names})
R = 8
def nb(v):
    a, (m, n) = v
    for (x, b, d) in qe:
        if x == a: yield (b, (m + d[0], n + d[1]))
inwin = lambda v: abs(v[1][0]) <= R and abs(v[1][1]) <= R
ok = True
for K in list(itertools.combinations(V, 5)) + [tuple(V)]:
    Ks = {(a, (0, 0)) for a in K}
    seen = {next(iter(Ks))}; st = list(seen)
    while st:
        v = st.pop()
        for w in nb(v):
            if w in Ks and w not in seen: seen.add(w); st.append(w)
    conn = seen == Ks
    outer = [(a, (m, n)) for a in V for m in range(-R, R + 1) for n in range(-R, R + 1) if max(abs(m), abs(n)) == R]
    seen = set(outer); st = list(outer)
    while st:
        v = st.pop()
        for w in nb(v):
            if inwin(w) and w not in Ks and w not in seen: seen.add(w); st.append(w)
    allv = {(a, (m, n)) for a in V for m in range(-R, R + 1) for n in range(-R, R + 1)} - Ks
    coconn = seen == allv
    left = [a for a in V if a not in K]
    touch = all(any(w in Ks for w in nb((a, (0, 0)))) for a in left)
    good = conn and coconn and touch
    ok &= good
    print("C5 K = %-40s connected %s, complement connected %s, left-out tile adjacent %s  %s" % (" ".join(K), conn, coconn, touch, "PASS" if good else "FAIL"))
# mutants
def quiet(f):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): r = f()
    return r
src = open(T12.__file__).read()
msrc = src.replace("offs = [w + v0[k], w - v0[j], -w - v0[k], -w + v0[j]]", "offs = [w + v0[k], w - v0[k], -w - v0[k], -w + v0[k]]")
assert msrc != src
ns = {"__name__": "mut"}; sys.argv = [sys.argv[0]]; exec(compile(msrc, "mut", "exec"), ns)
m1 = quiet(ns["sym"]); print("MUT SYM (v_0j -> v_0k in R^1, R^3) accepted: %s (expected False)" % m1); ok &= not m1
# (deleting figure edges is NOT a valid mutant: each quotient edge is drawn several times in the figure, via R-R
#  translates; e.g. deleting both R20 - T edges leaves the quotient edge set unchanged and RING still passes.)
E0 = list(E); A7_fig = A7.fig_from_txt
G.place["XX"] = ("T3-", (2, 0))
A7.fig_from_txt = lambda p: (names + ["XX"], E0 + [("T1+", "XX")], None)
m2 = quiet(T12.ring); print("MUT RING (spurious edge T1+ - T3-@(2,0) added) accepted: %s (expected False)" % m2); ok &= not m2
del G.place["XX"]; A7.fig_from_txt = A7_fig
A7.fig_from_txt = A7_fig
old = G.place["R10"]; G.place["R10"] = (old[0], G.add(old[1], (1, 0)))
m3 = quiet(T12.ring); print("MUT RING (R10 placement shifted by v_01) accepted: %s (expected False)" % m3); ok &= not m3
G.place["R10"] = old
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
