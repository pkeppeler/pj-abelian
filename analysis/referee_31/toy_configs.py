"""R31 (referee R30): toy polygonal instances of L33's three plane graphs (LemmaT, LemmaGInit,
LemmaGStep) at 499bfb6, in exact rational arithmetic.

Purpose: non-vacuity. Each Lean top theorem takes a PlaneGraph plus "meets inside" placements
(and, for LemmaGStep, the strip). This script builds one polygonal configuration per graph with
the src/tgt incidence copied from the Lean files and checks every hypothesis exactly:
  * arc: each edge is a simple polyline from v(src i) to v(tgt i);
  * v_inj: vertices distinct;
  * meet: for i != j, E i cap E j is contained in the images of the common endpoints;
  * the placements (hA1, hA2, hfillA, hfillD; hband, hseam, hY0, hP0; ha, hb, hc, strip),
    by exhibiting a witness point and testing it with ray-casting parity against the curve.
It also checks that the Lean conclusion (area additivity of the tiling) holds on the toy, and runs
negative controls (mutants) to show the checks can fail.
This is a sanity check of satisfiability, not a proof of anything in Lean.
Run: python3 -I toy_configs.py
"""
from fractions import Fraction as Fr
from itertools import combinations
import sys

def P(x, y): return (Fr(x), Fr(y))

def seg_inter(p, q, r, s):
    """Exact intersection of closed segments pq, rs: None, ('pt', point) or ('overlap',)."""
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    d1, d2, d3, d4 = cross(r, s, p), cross(r, s, q), cross(p, q, r), cross(p, q, s)
    def on(a, b, c):  # c on segment ab, given collinear
        return min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    if d1 == 0 and d2 == 0:  # collinear
        pts = {c for c in (p, q) if on(r, s, c)} | {c for c in (r, s) if on(p, q, c)}
        if not pts: return None
        return ('pt', pts.pop()) if len(pts) == 1 else ('overlap',)
    if (d1 > 0) != (d2 > 0) and (d3 > 0) != (d4 > 0) and d1 != 0 and d2 != 0 and d3 != 0 and d4 != 0:
        t = d3 / (d3 - d4)
        return ('pt', (r[0] + t*(s[0]-r[0]), r[1] + t*(s[1]-r[1])))
    for c, d in ((p, d1), (q, d2)):
        if d == 0 and on(r, s, c): return ('pt', c)
    for c, d in ((r, d3), (s, d4)):
        if d == 0 and on(p, q, c): return ('pt', c)
    return None

def segs(poly): return list(zip(poly[:-1], poly[1:]))

def simple(poly):
    ss = segs(poly)
    for i, j in combinations(range(len(ss)), 2):
        x = seg_inter(*ss[i], *ss[j])
        if x is None: continue
        if j == i + 1 and x == ('pt', ss[i][1]): continue
        return False
    return True

def inside(pt, curve_edges):
    """Ray-casting parity of pt against a closed curve given as a list of polylines."""
    c = 0
    for poly in curve_edges:
        for a, b in segs(poly):
            if (a[1] > pt[1]) != (b[1] > pt[1]):
                xint = a[0] + (pt[1]-a[1])*(b[0]-a[0])/(b[1]-a[1])
                if xint > pt[0]: c += 1
    return c % 2 == 1

def mid(a, b): return ((a[0]+b[0])/2, (a[1]+b[1])/2)

def cycle_area(edges, order):
    """Shoelace area of the closed curve traversed as edges `order` [(i, forward?)]."""
    pts = []
    for i, fwd in order:
        poly = edges[i] if fwd else edges[i][::-1]
        if pts: assert pts[-1] == poly[0], "edges do not chain"
        pts += poly if not pts else poly[1:]
    assert pts[0] == pts[-1], "cycle not closed"
    pts = pts[:-1]
    A = sum(pts[k][0]*pts[(k+1) % len(pts)][1] - pts[(k+1) % len(pts)][0]*pts[k][1] for k in range(len(pts)))
    return abs(A) / 2

def check_graph(name, v, src, tgt, E):
    ok = True
    if len(set(v)) != len(v): print(f"  [{name}] v_inj FAIL"); ok = False
    for i, poly in enumerate(E):
        if poly[0] != v[src[i]] or poly[-1] != v[tgt[i]]:
            print(f"  [{name}] arc {i}: wrong endpoints"); ok = False
        if not simple(poly): print(f"  [{name}] arc {i}: not simple"); ok = False
    for i, j in combinations(range(len(E)), 2):
        common = {v[k] for k in {src[i], tgt[i]} & {src[j], tgt[j]}}
        for s1 in segs(E[i]):
            for s2 in segs(E[j]):
                x = seg_inter(*s1, *s2)
                if x is None: continue
                if x[0] == 'overlap' or x[1] not in common:
                    print(f"  [{name}] meet FAIL for edges {i},{j}: {x}"); ok = False
    return ok

def EU(E, S): return [E[i] for i in S]

def samples(polys):
    """Points of the edges strictly between polyline vertices (1/4, 1/2, 3/4 of each segment)."""
    out = []
    for poly in polys:
        for a, b in segs(poly):
            for t in (Fr(1, 4), Fr(1, 2), Fr(3, 4)):
                out.append((a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1])))
    return out

def meets_inside(polys, curve):
    return any(inside(p, curve) for p in samples(polys))

def grid(x0, x1, y0, y1, n=97):
    return [(x0 + (x1-x0)*Fr(i, n) + Fr(1, 7919), y0 + (y1-y0)*Fr(j, n) + Fr(1, 7907))
            for i in range(n) for j in range(n)]

def report(label, cond):
    print(f"  {'PASS' if cond else 'FAIL'}  {label}")
    return cond

# ---------------------------------------------------------------- LemmaT (C2)
def lemmaT_config(mutant=None):
    # v: 0 z_ab, 1 z_am, 2 z_mb, 3 S(a), 4 S(m), 5 S(b); seam on eta = 0, P side below.
    v = [P(4, -6), P(2, -3), P(6, -3), P(0, 0), P(4, 0), P(8, 0)]
    src = [0, 1, 3, 4, 2, 0, 4, 4, 1]   # LemmaT.lean:33
    tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]   # LemmaT.lean:35
    E = [
        [v[0], v[1]],                         # 0 alpha_1(a)
        [v[1], P(1, -2), v[3]],               # 1 Gamma_a^(m)
        [v[3], P(2, 0), v[4]],                # 2 S([a,m])
        [v[4], P(6, 0), v[5]],                # 3 S([m,b])
        [v[2], P(7, -2), v[5]],               # 4 Gamma_b^(m)
        [v[0], v[2]],                         # 5 alpha_1(b)
        [v[4], P(3, -1), v[1]],               # 6 A1
        [v[4], P(5, -1), v[2]],               # 7 A2
        [v[1], P(4, Fr(-5, 2)), v[2]],        # 8 A3
    ]
    if mutant == 'A2_outside':   # A2 leaves S(m) upward, around the outside: hA2 must fail
        E[7] = [v[4], P(4, 3), P(10, 3), P(10, -3), v[2]]
    if mutant == 'A1_outside':   # A1 leaves S(m) upward, around the outside: hA1 must fail
        E[6] = [v[4], P(4, 3), P(-2, 3), P(-2, -3), P(1, -4), v[1]]
    return v, src, tgt, E

def run_lemmaT(mutant=None):
    v, src, tgt, E = lemmaT_config(mutant)
    print(f"LemmaT (C2){' mutant ' + mutant if mutant else ''}")
    ok = check_graph('LemmaT', v, src, tgt, E)
    Jab = EU(E, [0, 1, 2, 3, 4, 5]); F = EU(E, [8, 5, 0]); D = EU(E, [7, 6, 0, 5])
    ok &= report("hA1: E6 meets inside J_ab", meets_inside([E[6]], Jab))
    ok &= report("hA2: E7 meets inside J_ab", meets_inside([E[7]], Jab))
    # hfillA: E6, E7 relints are connected and meet F only at graph vertices, so sampled points decide.
    ok &= report("hfillA: inside F misses E6, E7", not meets_inside([E[6], E[7]], F))
    ok &= report("hfillD: inside F meets inside D (grid search)",
                 any(inside(p, F) and inside(p, D) for p in grid(-1, 11, -7, 4)))
    if not mutant:
        aJ = cycle_area(E, [(0, True), (1, True), (2, True), (3, True), (4, False), (5, False)])
        parts = [cycle_area(E, [(6, True), (1, True), (2, True)]),        # J_am
                 cycle_area(E, [(7, True), (4, True), (3, False)]),       # J_mb
                 cycle_area(E, [(0, True), (8, True), (5, False)]),       # F
                 cycle_area(E, [(8, True), (7, False), (6, True)])]       # P
        ok &= report(f"conclusion check: area J_ab = {aJ} = sum of J_am, J_mb, F, P = {sum(parts)}", aJ == sum(parts))
    return ok

# ---------------------------------------------------------------- LemmaGInit (C4 Steps 0, 1)
def init_config(mutant=None):
    h, beta = Fr(3, 5), Fr(1, 5)
    v = [P(0, 0), P(Fr(1, 2), 0), P(Fr(1, 2), beta), P(Fr(1, 2), h), P(Fr(1, 2), Fr(3, 4)),
         P(0, Fr(3, 4)), P(0, h), P(Fr(3, 10), Fr(1, 20)), P(Fr(3, 10), Fr(2, 5))]
    src = [0, 1, 2, 3, 4, 5, 6, 6, 0, 2, 7, 2, 8]   # LemmaGInit.lean:37
    tgt = [1, 2, 3, 4, 5, 6, 0, 3, 2, 7, 1, 8, 6]   # LemmaGInit.lean:39
    E = [[v[0], v[1]], [v[1], v[2]], [v[2], v[3]], [v[3], v[4]], [v[4], v[5]], [v[5], v[6]], [v[6], v[0]],
         [v[6], v[3]],                                       # 7 line eta = h
         [v[0], P(Fr(1, 4), Fr(3, 20)), v[2]],               # 8 seam
         [v[2], P(Fr(2, 5), Fr(3, 25)), v[7]],               # 9 Gamma^S_{Y_0}(-1)
         [v[7], P(Fr(2, 5), Fr(1, 100)), v[1]],              # 10 Gamma^W_{Y_0}(-1)
         [v[2], P(Fr(2, 5), Fr(3, 10)), v[8]],               # 11 Gamma^S_{P_0}(-1)
         [v[8], P(Fr(1, 10), Fr(11, 20)), v[6]]]             # 12 Gamma^L_{P_0}(-1)
    if mutant == 'Y0_on_P_side':  # Y_0's seam chain crosses to the P side: meet with the seam fails
        E[9] = [v[2], P(Fr(2, 5), Fr(1, 4)), v[7]]
    return v, src, tgt, E

def run_init(mutant=None):
    v, src, tgt, E = init_config(mutant)
    print(f"LemmaGInit (C4 Steps 0-1){' mutant ' + mutant if mutant else ''}")
    ok = check_graph('Init', v, src, tgt, E)
    dQ = EU(E, range(7)); C = EU(E, [0, 1, 2, 6, 7]); CY = EU(E, [0, 1, 8]); CP = EU(E, [2, 6, 7, 8])
    ok &= report("hband", meets_inside([E[7]], dQ))
    ok &= report("hseam", meets_inside([E[8]], C))
    ok &= report("hY0", meets_inside([E[9], E[10]], CY))
    ok &= report("hP0", meets_inside([E[11], E[12]], CP))
    if not mutant:
        aQ = cycle_area(E, [(i, True) for i in range(7)])
        parts = [cycle_area(E, [(3, True), (4, True), (5, True), (7, True)]),
                 cycle_area(E, [(1, True), (9, True), (10, True)]),
                 cycle_area(E, [(2, True), (7, False), (12, False), (11, False)]),
                 cycle_area(E, [(0, True), (10, False), (9, False), (8, False)]),
                 cycle_area(E, [(8, True), (11, True), (12, True), (6, True)])]
        ok &= report(f"conclusion check: area Q = {aQ} = sum of B, Y_0, P_0, R^Y_0, R^P_0 = {sum(parts)}", aQ == sum(parts))
    return ok

# ---------------------------------------------------------------- LemmaGStep (C4 Step 2)
def step_config(mutant=None):
    v = [P(0, 0), P(Fr(1, 5), 0), P(Fr(1, 2), 0), P(Fr(3, 10), Fr(1, 10)), P(Fr(1, 2), Fr(3, 10)),
         P(Fr(1, 5), Fr(1, 5)), P(Fr(3, 25), Fr(3, 50))]
    src = [0, 1, 2, 3, 4, 5, 3, 3, 5, 6]   # LemmaGStep.lean:34
    tgt = [1, 2, 3, 4, 5, 0, 5, 1, 6, 1]   # LemmaGStep.lean:36
    E = [[v[0], v[1]], [v[1], v[2]],
         [v[2], P(Fr(2, 5), Fr(1, 20)), v[3]],               # 2 Gamma^W_{Y_{n+1}}(n)
         [v[3], P(Fr(9, 20), Fr(1, 5)), v[4]],               # 3 Gamma^S_{Y_{n+1}}(n)
         [v[4], v[5]],                                       # 4 seam S([n, n+1])
         [v[5], v[0]],                                       # 5 seam S(n) -> corner
         [v[3], P(Fr(11, 50), Fr(3, 20)), v[5]],             # 6 cut (a)
         [v[3], P(Fr(21, 100), Fr(3, 100)), v[1]],           # 7 cut (b)
         [v[5], P(Fr(3, 20), Fr(3, 25)), v[6]],              # 8 cut (c), seam chain
         [v[6], P(Fr(19, 100), Fr(1, 50)), v[1]]]            # 9 cut (c), wall chain
    if mutant == 'wall_chain_in_strip':  # (c)'s wall chain enters the strip of G_W: strip must fail
        E[9] = [v[6], P(Fr(1, 10), Fr(1, 100)), P(Fr(1, 4), Fr(1, 100)), v[1]]
    return v, src, tgt, E

def run_step(mutant=None):
    v, src, tgt, E = step_config(mutant)
    print(f"LemmaGStep (C4 Step 2){' mutant ' + mutant if mutant else ''}")
    ok = check_graph('Step', v, src, tgt, E)
    R = EU(E, range(6))
    ok &= report("ha", meets_inside([E[6]], R))
    ok &= report("hb", meets_inside([E[7]], R))
    ok &= report("hc", meets_inside([E[8], E[9]], R))
    lo, hi = v[1][0], v[2][0]   # Sg = closed strip w_n <= xi <= w_{n+1} (closed, convex)
    inS = lambda p: lo <= p[0] <= hi
    gw = all(inS(p) for i in (1, 2, 7) for p in E[i])   # polylines: vertices in strip => segments in strip
    # E9 minus v1 misses Sg: every segment of E9 other than the endpoint v1 has xi < w_n
    e9 = all(p[0] < lo for p in E[9][:-1]) and E[9][-1] == v[1]
    ok &= report("strip: G_W curve in Sg", gw)
    ok &= report("strip: E9 minus (w_n,0) misses Sg", e9)
    if not mutant:
        aR = cycle_area(E, [(i, True) for i in range(6)])
        parts = [cycle_area(E, [(6, True), (4, False), (3, False)]),
                 cycle_area(E, [(7, True), (1, True), (2, True)]),
                 cycle_area(E, [(6, True), (8, True), (9, True), (7, False)]),
                 cycle_area(E, [(0, True), (9, False), (8, False), (5, True)])]
        ok &= report(f"conclusion check: area R_(n+1) = {aR} = sum of G^Y, G_W, Y_n, R_n = {sum(parts)}", aR == sum(parts))
    return ok

if __name__ == '__main__':
    good = run_lemmaT() & run_init() & run_step()
    print("ALL TOY HYPOTHESES SATISFIED" if good else "SOME CHECK FAILED")
    print("\nNegative controls (each must report at least one FAIL):")
    mut = {'A2_outside': run_lemmaT, 'A1_outside': run_lemmaT}
    caught = []
    for m, f in mut.items(): caught.append(not f(m))
    caught.append(not run_init('Y0_on_P_side'))
    caught.append(not run_step('wall_chain_in_strip'))
    print(f"mutants caught: {sum(caught)}/{len(caught)}")
    sys.exit(0 if good and all(caught) else 1)
