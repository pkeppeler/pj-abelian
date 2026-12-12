"""Referee 3b: direct numerical tests (mpmath, 40 digits) of what the certificates conclude, on REAL nodes, with the
independent model (model.py). Not a proof; a search for counterexamples and a measurement of margins.

T1  FII-Y  S1-S4 at every real node to depth D in several unit intervals, plus deep corner paths L^p R^q / R^p L^q
           (r -> 0 and r -> inf with j <= -3 and j >= 4): signed distance of the point to the closed octagon
           container, normalised by dX + dY of the node. Minimum per relation, with where it is attained.
T2  (II)   all Y-side, P-side and wall contacts of a unit interval to depth D are pairwise distinct (min distance
           normalised by the smaller node scale), and Y vs top-wall / P vs left-wall coincide only at z_(n,n+1).
T3  FI-Y   octagons simple; child octagon vertices and hexagon vertices inside the parent octagon (closed).
T4  FII-U / Part 4 cone facts at real q_n, k = 0..60.
Log: check_conclusions.log
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mpmath as mp
os.environ.setdefault("MODEL_DPS", "120")   # deep corner paths: increments shrink like 0.14^q
from model import *
D = int(os.environ.get("DEPTH", "8"))
LOG = open(os.path.join(HERE, "check_conclusions.log"), "w")
BAD = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
def rep(ok, msg):
    log(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: BAD.append(msg)
T0 = time.time()

def jval(nd): return nd.path.count("R") - nd.path.count("L") - (-nd.n - 1)

def strict_facts(nd):
    """signed distances (positive = the fact holds) for S1-S4 at node nd, normalised by dX + dY."""
    L, R = nd.children(); LL, LR = L.children(); RL, RR = R.children()
    UP, UL, UR = nd.octY(), L.octY(), R.octY()
    z, zam, zmb = nd.zY(), L.zY(), R.zY()
    g = {"gLL": LL.zY(), "gLR": LR.zY(), "gRL": RL.zY(), "gRR": RR.zY()}
    sc = nd.dX + nd.dY
    out = {
        "S1 z out U_L": -signed_inside(UL, z), "S1 z out U_R": -signed_inside(UR, z),
        "S2 z_am out U_R": -signed_inside(UR, zam), "S2 z_mb out U_L": -signed_inside(UL, zmb),
    }
    for k, p in g.items():
        out[f"S3 {k} in U"] = signed_inside(UP, p)
    out["S4 gLL out U_R"] = -signed_inside(UR, g["gLL"]); out["S4 gLR out U_R"] = -signed_inside(UR, g["gLR"])
    out["S4 gRL out U_L"] = -signed_inside(UL, g["gRL"]); out["S4 gRR out U_L"] = -signed_inside(UL, g["gRR"])
    return {k: v / sc for k, v in out.items()}

log(f"== T1: S1-S4 at real nodes (depth {D}, units [-1,0], [-2,-1], [-5,-4]) and deep corner paths")
worst = {}
def upd(nd, res):
    for k, v in res.items():
        if k not in worst or v < worst[k][0]:
            worst[k] = (v, nd.n, nd.path, mp.nstr(nd.r, 4), jval(nd))
nodes = 0
for n in (-1, -2, -5):
    for nd in tree(unit_root(n), D):
        upd(nd, strict_facts(nd)); nodes += 1
# deep corner paths: after p left steps r = 1 + p; q right steps then drive r -> 0
corner = 0
for n in (-1, -2, -3):
    for p in range(0, 26, 3):
        for q in range(1, 34, 4):
            for first, second in (("L", "R"), ("R", "L")):
                nd = unit_root(n)
                for ch in first * p + second * q:
                    nd = nd.children()[0 if ch == "L" else 1]
                upd(nd, strict_facts(nd)); corner += 1
log(f"  {nodes} tree nodes + {corner} corner-path nodes [{time.time() - T0:.0f}s]")
for k in sorted(worst):
    v, n, path, r, j = worst[k]
    rep(v > 0, f"{k:18s} min margin/(dX+dY) = {mp.nstr(v, 4):>11s}  at unit {n}, path {path or 'root'} (len {len(path)}), r = {r}, j = {j}")

log("== T1b: S3 along the corners. g_RR, r -> 0 with j <= -3 (L^(q+e) R^q); g_LL, r -> inf with j >= 4 (R^(q+e) L^q)")
log("   (L10 12.4: margin ~ a2 r^2 for g_RR; mirror for g_LL). margin normalised by dX + dY")
for n in (-1, -2):
    for e_ in (3, 6):
        for q in (4, 8, 16, 32, 64):
            for word, key, lab in (("L" * (q + e_) + "R" * q, "S3 gRR in U", "r^2"), ("R" * (q + e_ + 1) + "L" * q, "S3 gLL in U", "r^-2")):
                nd = unit_root(n)
                for ch in word: nd = nd.children()[0 if ch == "L" else 1]
                m = strict_facts(nd)[key]
                scale = nd.r**2 if lab == "r^2" else nd.r**-2
                log(f"  unit {n} {word[0]}^{word.count(word[0])} {word[-1]}^{q}: {key}, j = {jval(nd)}, r = {mp.nstr(nd.r, 4)}, "
                    f"margin = {mp.nstr(m, 4)}, margin/{lab} = {mp.nstr(m / scale, 4)}")
                if m <= 0: rep(False, f"{key} fails at unit {n} {word}")

log(f"== T2: (II) contact distinctness, depth {D}")
def mind(pts):
    pts = sorted(pts, key=lambda x: (x[0][0], x[0][1]))
    best = (mp.inf, None)
    for i in range(len(pts)):
        for jx in range(i + 1, min(i + 40, len(pts))):
            d = mp.norm(pts[i][0] - pts[jx][0]) / min(pts[i][1], pts[jx][1])
            if d < best[0]: best = (d, (pts[i][2], pts[jx][2]))
    return best
for n in (-1, -2, -5):
    T = tree(unit_root(n), D)
    for fam in ("Y", "P"):
        pts = [((nd.zY() if fam == "Y" else nd.zP()), nd.dX + nd.dY, nd.path) for nd in T]
        d, who = mind(pts)
        rep(d > mp.mpf(10)**-20, f"unit {n}, seam-{fam}: {len(pts)} contacts pairwise distinct, min dist/scale = {mp.nstr(d, 4)} ({who})")
    for left in (False, True):
        W = tree(wall_root(n, left), D)
        pts = [(nd.z() if not left else V(nd.z()[1], nd.z()[0]), nd.Dw, nd.path) for nd in W]
        d, who = mind(pts)
        rep(d > mp.mpf(10)**-20, f"unit {n}, {'left' if left else 'top'} wall: {len(pts)} contacts distinct, min dist/scale = {mp.nstr(d, 4)}")
# cross families, all contacts of three consecutive unit intervals
Ys, Ws, Ps, Ls = [], [], [], []
for n in (-1, -2, -3):
    Ys += [(nd.zY(), nd.dX + nd.dY, f"Y{n}{nd.path}") for nd in tree(unit_root(n), D - 1)]
    Ps += [(nd.zP(), nd.dX + nd.dY, f"P{n}{nd.path}") for nd in tree(unit_root(n), D - 1)]
    Ws += [(nd.z(), nd.Dw, f"W{n}{nd.path}") for nd in tree(wall_root(n), D - 1)]
    Ls += [(V(nd.z()[1], nd.z()[0]), nd.Dw, f"L{n}{nd.path}") for nd in tree(wall_root(n, True), D - 1)]
for (A, B, lab) in ((Ys, Ws, "seam-Y vs top wall"), (Ps, Ls, "seam-P vs left wall"), (Ys, Ps, "seam-Y vs seam-P"),
                    (Ws, Ls, "top vs left wall")):
    best = (mp.inf, None); shared = 0
    for a in A:
        for b in B:
            if abs(a[0][0] - b[0][0]) > a[1] + b[1]: continue
            d = mp.norm(a[0] - b[0]) / min(a[1], b[1])
            if d < mp.mpf(10)**-25:
                shared += 1
                if not (a[2][-1].isdigit() and b[2][-1].isdigit()):
                    rep(False, f"{lab}: coincidence away from a root: {a[2]} = {b[2]}")
                continue
            if d < best[0]: best = (d, (a[2], b[2]))
    rep(best[0] > mp.mpf(10)**-20, f"{lab}: {shared} coincidences (all at root contacts z_(n,n+1)), otherwise min dist/scale = {mp.nstr(best[0], 4)} {best[1]}")

log(f"== T3: FI-Y sanity (depth {min(D, 7)}): octagons simple; child octagon / hexagon vertices in the closed parent octagon")
worstc = mp.inf; nsimple = 0; tot = 0
for n in (-1, -2, -5):
    for nd in tree(unit_root(n), min(D, 7)):
        U = nd.octY(); tot += 1
        if not is_simple(U): nsimple += 1
        L, R = nd.children()
        sc = nd.dX + nd.dY
        for p in L.octY() + R.octY() + nd.hexY():
            worstc = min(worstc, signed_inside(U, p) / sc)
rep(nsimple == 0, f"{tot} octagons, {nsimple} not simple")
rep(worstc > -mp.mpf(10)**-25, f"child/hexagon vertices inside the parent octagon: min signed dist/(dX+dY) = {mp.nstr(worstc, 4)}")

log(f"== T3b: FI-Y at polygon level (depth {min(D, 6)}): no proper edge crossings child/parent; Z, U_L, U_R pairwise: no proper")
log("   edge crossings and no vertex strictly inside another piece (=> interiors disjoint for simple polygons)")
PTOL = [mp.mpf(0)]
def proper(a, b, c, d):
    """transversal crossing at an interior point of both segments; orientations below PTOL count as 0
    (collinear shared edges are exact incidences and evaluate to +-1e-110 noise)."""
    o = [orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)]
    o = [0 if abs(x) <= PTOL[0] else x for x in o]
    return o[0] * o[1] < 0 and o[2] * o[3] < 0
def edges(P): return [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]
eps_ = mp.mpf(10)**-60
ncross = ninside = 0; tot = 0
for n in (-1, -2, -5):
    for nd in tree(unit_root(n), min(D, 6)):
        L, R = nd.children(); UP, UL, UR, Zh = nd.octY(), L.octY(), R.octY(), nd.hexY()
        tot += 1; PTOL[0] = mp.mpf(10)**-60 * (nd.dX + nd.dY)**2
        for child in (UL, UR, Zh):
            ncross += sum(1 for e in edges(child) for f in edges(UP) if proper(e[0], e[1], f[0], f[1]))
        for A_, B_ in ((UL, UR), (UL, Zh), (UR, Zh)):
            ncross += sum(1 for e in edges(A_) for f in edges(B_) if proper(e[0], e[1], f[0], f[1]))
            sc = nd.dX + nd.dY
            ninside += sum(1 for p in A_ if signed_inside(B_, p) > eps_ * sc) + sum(1 for p in B_ if signed_inside(A_, p) > eps_ * sc)
rep(ncross == 0, f"{tot} nodes: {ncross} proper crossings (child vs parent, and among Z, U_L, U_R)")
rep(ninside == 0, f"{tot} nodes: {ninside} vertices strictly inside another piece among Z, U_L, U_R")

log("== T4: unit-interval cone facts at real q_n (yside_hex Part 4, yunit_contacts), k = 0..60")
okA = okB = okC = True; mins = [mp.inf] * 3
for k in range(0, 61):
    In = unit_root(-1 - k); In1 = unit_root(-2 - k)
    o = In.Sa; sc = In.dX + In.dY
    # (a) every vertex of U(I_n) in the closed cone at S(-n-1) = o: eta >= o_eta and xi + eta >= o_xi + o_eta
    for p in In.octY():
        mins[0] = min(mins[0], min(p[1] - o[1], (p[0] + p[1]) - (o[0] + o[1])) / sc)
    # (b) U(I_(n+1)) misses the open cone at o: test the polygon edges against the cone by sampling + vertex test
    U1 = In1.octY()
    for i in range(8):
        a, b = U1[i], U1[(i + 1) % 8]
        for tt in [mp.mpf(x) / 50 for x in range(51)]:
            p = a + tt * (b - a)
            m = max(o[1] - p[1], (o[0] + o[1]) - (p[0] + p[1])) / sc   # >= 0 means outside the open cone
            mins[1] = min(mins[1], m)
    # contacts of I_n strictly inside the open cone at S(-n-1) and strictly outside the closed cone at S(-n)
    for z in (In.zY(), In.children()[0].zY(), In.children()[1].zY()):
        inside = min(z[1] - o[1], (z[0] + z[1]) - (o[0] + o[1])) / sc
        Sb = In.Sb
        outside = max(Sb[1] - z[1], (Sb[0] + Sb[1]) - (z[0] + z[1])) / sc
        mins[2] = min(mins[2], inside, outside)
rep(mins[0] >= -mp.mpf(10)**-30, f"(a) U(I_n) vertices in the closed cone at S(-n-1): min {mp.nstr(mins[0], 4)} (0 = vertex S(a))")
rep(mins[1] >= -mp.mpf(10)**-30, f"(b) U(I_(n+1)) edges (51 samples each) outside the open cone at S(-n-1): min {mp.nstr(mins[1], 4)}")
rep(mins[2] > 0, f"root contacts of I_n: strictly inside open cone at S(-n-1), strictly outside closed cone at S(-n): min {mp.nstr(mins[2], 4)}")
log(f"RESULT: {'ALL OK' if not BAD else str(len(BAD)) + ' FAILED'} [{time.time() - T0:.0f}s]")
