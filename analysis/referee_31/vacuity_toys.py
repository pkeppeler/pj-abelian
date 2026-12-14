"""R31 (referee R30), vacuity audit of L33 at 1c3cb51 (docs/referee_31.md sec. 8).

Exact-rational toy instances for the infinite families and the theta-curve theorems:
  A. a theta-curve (B, C3 strict, theta_faces), with a check of theta_sectors_A/B's face assignment;
  B. the Sierpinski tree: one LemmaT plane graph G_root, children G(b::s) = f_b(G s) with f_L, f_R the
     half-scale homotheties about S(a), S(b). Checks every NodeHyps at the root, hL and hR as exact set
     identities f_L(J_root) = J_am, f_R(J_root) = J_mb, the uniform radius (hball), hseam, and samples
     cover_depth at depth 3;
  C. Lemma G, self-similar: G0 (Init), HY, HP (Step) with GY k = lam^k HY, GP k = mu^k HP. Checks
     every hypothesis of init/step (placements, strip), the matching identities as exact set equalities,
     hQ, and samples the lemmaG cover/disjointness on random points.
Similarities of the plane preserve injectivity, Jordan curves, inside/outside and all the incidence
conditions, so checking k = 0 (resp. the root) and the self-similarity identities covers every k (node).
Run: python3 -I vacuity_toys.py
"""
import importlib.util, os, random, sys
from fractions import Fraction as Fr
from itertools import combinations

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("toy_configs", os.path.join(_here, "toy_configs.py"))
T = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(T)
P, inside, check_graph, meets_inside, report, segs, cycle_area, EU = (
    T.P, T.inside, T.check_graph, T.meets_inside, T.report, T.segs, T.cycle_area, T.EU)

def on_seg(p, a, b):
    cr = (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])
    return cr == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])

def seg_covered(a, b, polys):
    """Is the closed segment ab contained in the union of the segments of polys? (exact)"""
    ivs = []
    for poly in polys:
        for c, d in segs(poly):
            if on_seg(c, a, b) or on_seg(d, a, b) or on_seg(a, c, d) or on_seg(b, c, d):
                # collinear overlap only counts if all four points are collinear
                cr1 = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
                cr2 = (b[0]-a[0])*(d[1]-a[1]) - (b[1]-a[1])*(d[0]-a[0])
                if cr1 != 0 or cr2 != 0: continue
                L = (b[0]-a[0])**2 + (b[1]-a[1])**2
                t = lambda p: ((p[0]-a[0])*(b[0]-a[0]) + (p[1]-a[1])*(b[1]-a[1])) / L
                lo, hi = sorted((t(c), t(d)))
                ivs.append((max(lo, Fr(0)), min(hi, Fr(1))))
    ivs = sorted(i for i in ivs if i[0] <= i[1])
    reach = Fr(0)
    for lo, hi in ivs:
        if lo > reach: return False
        reach = max(reach, hi)
    return reach >= 1

def same_set(A, B):
    return all(seg_covered(a, b, B) for poly in A for a, b in segs(poly)) and \
           all(seg_covered(a, b, A) for poly in B for a, b in segs(poly))

def image(f, polys): return [[f(p) for p in poly] for poly in polys]
def homot(c, r): return lambda p: (c[0] + r*(p[0]-c[0]), c[1] + r*(p[1]-c[1]))

ok_all = True

# ---------------------------------------------------------------- A. theta-curve
print("A. theta-curve (theta_curve_inside_cases, crosscut_split, theta_faces, three_sectors, theta_sectors_A/B)")
a, b = P(-1, 0), P(1, 0)
c1 = [a, P(0, 1), b]; c2 = [a, P(0, -1), b]; c = [a, b]
ok = True
for X, Y in ((c1, c2), (c1, c), (c2, c)):
    for s1 in segs(X):
        for s2 in segs(Y):
            x = T.seg_inter(*s1, *s2)
            if x is not None and (x[0] == 'overlap' or x[1] not in (a, b)): ok = False
ok &= report("three arcs, pairwise meeting exactly in {a, b}", ok)
ok &= report("hin: c meets inside(c1 u c2)", meets_inside([c], [c1, c2]))
# rays at a: c1 along (1,1) (pi/4), c along (1,0) (0), c2 along (1,-1) (-pi/4). Order A with
# (c1, c2, c): beta1 = pi/4, beta2 = 7pi/4, beta = 2pi. The first conclusion of theta_sectors_A:
# directions strictly between c1 and c2 (counterclockwise from pi/4 to 7pi/4) lie in outside(c1 u c2).
t = Fr(1, 100)
ok &= report("theta_sectors_A conclusion 1: direction pi (between c1 and c2) is outside(c1 u c2)",
             not inside((a[0]-t, a[1]), [c1, c2]))
ok &= report("theta_sectors_A conclusion 2: direction between c2 and c (angle -pi/8 ~ (1,-1/3)) is in inside(c2 u c)",
             inside((a[0]+t, a[1]-t/3), [c2, c]))
ok &= report("theta_sectors_A conclusion 3: direction between c and c1 ((1,1/3)) is in inside(c1 u c)",
             inside((a[0]+t, a[1]+t/3), [c1, c]))
print("  (C1Start: each path is piecewise affine with an affine first piece, so extend is C^1 on [0, delta)")
print("   with nonzero derivative: one-sided C^1 holds. Order B is the same toy with c1, c2 swapped.)")
ok_all &= ok

# ---------------------------------------------------------------- B. Sierpinski tree
print("B. Sierpinski tree (LemmaTIter: node, depth_disjoint, cover_depth, cover_limit(_closed), cells_disjoint;")
print("   PatchClosures: patch_jordan, fill_jordan, patch/fill_closures_inter(_subset))")
z = P(Fr(1, 2), -1)          # z_ab; S(a) = 0, S(b) = 1, seam [0, 1] on eta = 0, gap below
Sa, Sb = P(0, 0), P(1, 0)
mid = lambda p, q: ((p[0]+q[0])/2, (p[1]+q[1])/2)
Sm, zam, zmb = mid(Sa, Sb), mid(z, Sa), mid(z, Sb)
v = [z, zam, zmb, Sa, Sm, Sb]
src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
E = [[z, zam], [zam, Sa], [Sa, Sm], [Sm, Sb], [zmb, Sb], [z, zmb], [Sm, zam], [Sm, zmb], [zam, zmb]]
ok = check_graph("Sierpinski root", v, src, tgt, E)
Jab, F, D = EU(E, [0, 1, 2, 3, 4, 5]), EU(E, [8, 5, 0]), EU(E, [7, 6, 0, 5])
ok &= report("hA1", meets_inside([E[6]], Jab))
ok &= report("hA2", meets_inside([E[7]], Jab))
ok &= report("hfillA", not meets_inside([E[6], E[7]], F))
ok &= report("hfillD", any(inside(p, F) and inside(p, D) for p in T.grid(-1, 2, -2, 1, 41)))
fL, fR = homot(Sa, Fr(1, 2)), homot(Sb, Fr(1, 2))
ok &= report("hL (root): f_L(J_root) = J_am = E6 u E2 u E1 as sets", same_set(image(fL, Jab), EU(E, [6, 2, 1])))
ok &= report("hR (root): f_R(J_root) = J_mb = E7 u E3 u E4 as sets", same_set(image(fR, Jab), EU(E, [7, 3, 4])))
print("  G(b::s) := F_s(f_b(G_root)) with F_s the composite similarity; then hL, hR at every node are the")
print("  F_s-images of the root identities, and NodeHyps at every node is the F_s-image of the root's.")
ok &= report("hball: J_root in the closed ball of radius 2 about S(a); so J_s in radius 2 * 2^-d about F_s(S(a))",
             all((p[0]-Sa[0])**2 + (p[1]-Sa[1])**2 <= 4 for poly in Jab for p in poly))
ok &= report("hseam: J_s contains S(a_s), a point of the root seam [0, 1] (F_s maps [0,1] into [0,1])",
             all(0 <= f(Sa)[0] <= 1 and f(Sa)[1] == 0 for f in (fL, fR)) and all(0 <= f(Sb)[0] <= 1 and f(Sb)[1] == 0 for f in (fL, fR)))
# sample cover_depth at d = 3: every random point of inside J_root lies in exactly one depth<3 cell or depth-3 gap
def compose(f, g): return lambda p: f(g(p))
nodes = {(): (lambda p: p)}
for d in range(3):
    for s in [k for k in nodes if len(k) == d]:
        nodes[s + ('L',)] = compose(nodes[s], fL); nodes[s + ('R',)] = compose(nodes[s], fR)
def on_any(p, polys): return any(on_seg(p, x, y) for poly in polys for x, y in segs(poly))
random.seed(1); bad = 0; n = 0
for _ in range(1500):
    p = (Fr(random.randint(1, 9999), 10000), -Fr(random.randint(1, 9999), 10000))
    if not inside(p, Jab): continue
    n += 1; hits = 0
    for s, f in nodes.items():
        Es = image(f, E)
        if len(s) < 3:
            hits += inside(p, EU(Es, [8, 5, 0])) + inside(p, EU(Es, [8, 7, 6]))
            hits += sum(on_seg(p, *segs(Es[i])[0]) and p not in (Es[i][0], Es[i][-1]) for i in (6, 7, 8))
        else:
            hits += inside(p, EU(Es, [0, 1, 2, 3, 4, 5]))
    bad += hits != 1
ok &= report(f"cover_depth d=3 + disjointness on {n} random interior points: exactly one piece each", bad == 0)
ok_all &= ok

# ---------------------------------------------------------------- C. Lemma G, self-similar
print("C. Lemma G (init, step, side, lemmaG, lemmaG_Q, nested_cover, nested_disjoint), self-similar")
h, S0 = Fr(3, 5), P(Fr(1, 2), Fr(1, 5))      # seam: the straight segment [0, S0], eta = 2 xi / 5 < h
lam = mu = Fr(1, 2)
O = P(0, 0)
# Y step graph HY (k = 0, n = -1): v0 corner, v1 (w_-1, 0), v2 (w_0, 0) = (1/2, 0), v3 z_{-1,0}, v4 S(0), v5 S(-1), v6 z_{-2,-1}
zY = P(Fr(3, 8), Fr(1, 20))
vY = [O, P(lam/2, 0), P(Fr(1, 2), 0), zY, S0, homot(O, lam)(S0), homot(O, lam)(zY)]
E2Y = [vY[2], P(Fr(9, 20), Fr(1, 50)), zY]
E3Y = [zY, P(Fr(9, 20), Fr(3, 25)), S0]
EY = [[O, vY[1]], [vY[1], vY[2]], E2Y, E3Y, [S0, vY[5]], [vY[5], O],
      [zY, P(Fr(3, 10), Fr(9, 100)), vY[5]],                    # (a)
      [zY, P(Fr(3, 10), Fr(1, 50)), vY[1]],                      # (b)
      image(homot(O, lam), [E3Y])[0][::-1],                      # (c) seam half = lam E3 reversed: S(n) -> z_{n-1,n}
      image(homot(O, lam), [E2Y])[0][::-1]]                      # (c) wall half = lam E2 reversed
srcS = [0, 1, 2, 3, 4, 5, 3, 3, 5, 6]; tgtS = [1, 2, 3, 4, 5, 0, 5, 1, 6, 1]
# P step graph HP: left wall xi = 0, v1 (0, v_-1), v2 (0, h)
zP = P(Fr(1, 8), Fr(2, 5))
vP = [O, P(0, mu*h), P(0, h), zP, S0, homot(O, mu)(S0), homot(O, mu)(zP)]
E2P = [vP[2], P(Fr(1, 20), Fr(11, 20)), zP]
E3P = [zP, P(Fr(7, 20), Fr(3, 10)), S0]
EP = [[O, vP[1]], [vP[1], vP[2]], E2P, E3P, [S0, vP[5]], [vP[5], O],
      [zP, P(Fr(1, 4), Fr(1, 5)), vP[5]],
      [zP, P(Fr(1, 20), Fr(33, 100)), vP[1]],
      image(homot(O, mu), [E3P])[0][::-1],
      image(homot(O, mu), [E2P])[0][::-1]]
def run_step(name, v, E, strip_coord, lo, hi):
    ok = check_graph(name, v, srcS, tgtS, E)
    R = EU(E, range(6))
    ok &= report(f"{name}: ha", meets_inside([E[6]], R))
    ok &= report(f"{name}: hb", meets_inside([E[7]], R))
    ok &= report(f"{name}: hc", meets_inside([E[8], E[9]], R))
    ok &= report(f"{name}: strip, G_W curve in the closed strip", all(lo <= p[strip_coord] <= hi for i in (1, 2, 7) for p in E[i]))
    ok &= report(f"{name}: strip, E9 minus v1 misses it", all(p[strip_coord] < lo for p in E[9][:-1]) and E[9][-1] == v[1])
    f = homot(O, lam if name == "HY" else mu)
    ok &= report(f"{name}: hmatch, f(R_(k+1)) = R_k i.e. f(E0..E5) = E0 u E5 u E8 u E9 as sets",
                 same_set(image(f, EU(E, range(6))), EU(E, [0, 5, 8, 9])))
    return ok
ok = run_step("HY", vY, EY, 0, lam/2, Fr(1, 2))
ok &= run_step("HP", vP, EP, 1, mu*h, h)
# Init G0
vI = [O, P(Fr(1, 2), 0), S0, P(Fr(1, 2), h), P(Fr(1, 2), Fr(3, 4)), P(0, Fr(3, 4)), P(0, h), zY, zP]
srcI = [0, 1, 2, 3, 4, 5, 6, 6, 0, 2, 7, 2, 8]; tgtI = [1, 2, 3, 4, 5, 6, 0, 3, 2, 7, 1, 8, 6]
EI = [[vI[0], vI[1]], [vI[1], vI[2]], [vI[2], vI[3]], [vI[3], vI[4]], [vI[4], vI[5]], [vI[5], vI[6]], [vI[6], vI[0]],
      [vI[6], vI[3]], [O, S0], E3Y[::-1], E2Y[::-1], E3P[::-1], E2P[::-1]]
ok &= check_graph("G0", vI, srcI, tgtI, EI)
ok &= report("G0: hband", meets_inside([EI[7]], EU(EI, range(7))))
ok &= report("G0: hseam", meets_inside([EI[8]], EU(EI, [0, 1, 2, 6, 7])))
ok &= report("G0: hY0", meets_inside([EI[9], EI[10]], EU(EI, [0, 1, 8])))
ok &= report("G0: hP0", meets_inside([EI[11], EI[12]], EU(EI, [2, 6, 7, 8])))
ok &= report("hY0match: R curve of GY 0 = G0.EU {0,8,9,10}", same_set(EU(EY, range(6)), EU(EI, [0, 8, 9, 10])))
ok &= report("hP0match: R curve of GP 0 = G0.EU {6,8,11,12}", same_set(EU(EP, range(6)), EU(EI, [6, 8, 11, 12])))
ok &= report("hYO, hPO: vertex 0 is the corner 0 (fixed by the scalings)", vY[0] == vP[0] == vI[0] == O)
ok &= report("hYball/hPball: R_k = lam^k R_0 lies in the closed ball of radius lam^k about 0",
             all(p[0]**2 + p[1]**2 <= 1 for p in vY + vP))
Qside = [[P(0, 0), P(Fr(1, 2), 0)], [P(Fr(1, 2), 0), P(Fr(1, 2), Fr(3, 4))], [P(Fr(1, 2), Fr(3, 4)), P(0, Fr(3, 4))], [P(0, Fr(3, 4)), P(0, 0)]]
ok &= report("hQ: G0.EU {0..6} = frontier Q, Q = [0,1/2] x [0,3/4]", same_set(EU(EI, range(7)), Qside))
# sample lemmaG: random points of int Q not on any curve lie in exactly one piece inside (k <= K) or in R_(K+1)
K = 6
pieces = [EU(EI, [3, 4, 5, 7]), EU(EI, [1, 9, 10]), EU(EI, [2, 7, 11, 12])]
for H, r in ((EY, lam), (EP, mu)):
    for k in range(K + 1):
        Ek = image(homot(O, r**k), H)
        pieces += [EU(Ek, [3, 4, 6]), EU(Ek, [1, 2, 7]), EU(Ek, [6, 7, 8, 9])]
tails = [EU(image(homot(O, r**(K + 1)), H), range(6)) for H, r in ((EY, lam), (EP, mu))]
random.seed(2); bad = 0; n = 0
for _ in range(1500):
    p = (Fr(random.randint(1, 4999), 10000), Fr(random.randint(1, 7499), 10000))
    n += 1
    hits = sum(inside(p, pc) for pc in pieces) + sum(inside(p, tl) for tl in tails)
    allc = [poly for pc in pieces + tails for poly in pc]
    if on_any(p, allc): continue
    bad += hits != 1
ok &= report(f"lemmaG cover + disjointness on {n} random points of int Q (off curves): exactly one piece or tail", bad == 0)
ok_all &= ok

print("Negative controls (each must FAIL):")
neg = [same_set(image(fL, Jab), EU(E, [7, 3, 4])),               # f_L(J_root) is not J_mb
       same_set(image(homot(O, lam), EU(EY, range(6))), EU(EY, [0, 5, 8])),   # drop E9: not equal
       same_set(EU(EI, range(6)), Qside),                         # missing E6: not the frontier
       meets_inside([[Sm, P(Fr(1, 2), 1), P(3, 1), P(3, 0), Sb]], Jab)]   # an arc outside J_ab
for i, x in enumerate(neg): report(f"control {i} returns False", not x)
ok_all &= not any(neg)
print("ALL VACUITY TOYS PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
