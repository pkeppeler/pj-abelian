"""R31 (referee R30), sec. 9: mechanical check of the hand satisfiability witnesses in
lines/L33/STATUS.md at 37067bb ("Satisfiability witnesses"), in exact rational arithmetic.
Curved pieces (the parabola t + i t^2, the semicircles) are replaced by inscribed polylines with
rational vertices on the curve; every checked property (half-plane, pairwise intersections, a point
being inside) is stable under that replacement for these shapes, as noted at each check.
Smoothness (C1Start) is argued in docs/referee_31.md sec. 9, not here.
Run: python3 -I witness_check.py
"""
import importlib.util, os, sys
from fractions import Fraction as Fr

_here = os.path.dirname(os.path.abspath(__file__))
def _load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(_here, n + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T = _load("toy_configs")
P, inside, check_graph, meets_inside, report, segs, EU, seg_inter = (
    T.P, T.inside, T.check_graph, T.meets_inside, T.report, T.segs, T.EU, T.seg_inter)
okall = True
def pair_meet_only(X, Y, allowed):
    for s1 in segs(X):
        for s2 in segs(Y):
            x = seg_inter(*s1, *s2)
            if x is not None and (x[0] == 'overlap' or x[1] not in allowed): return False
    return True
def simple(poly): return T.simple(poly)

# ---------------- theta_cusp / cusp_sectors witness
print("1. theta_cusp witness: a = 0, b = -4, c1 = t + i t^2 (t in [0,1]) then 1+i -> 1+2i -> -4+2i -> -4, c2 = conj c1, c = [0,-4]")
N = 32
par = [P(Fr(k, N), Fr(k, N)**2) for k in range(N + 1)]          # vertices on the parabola
c1 = par + [P(1, 2), P(-4, 2), P(-4, 0)]
c2 = [(x, -y) for (x, y) in c1]
c = [P(0, 0), P(-4, 0)]
a, b = P(0, 0), P(-4, 0)
ok = report("c1, c2, c simple (injective)", simple(c1) and simple(c2) and simple(c))
ok &= report("pairwise intersections exactly {0, -4}", pair_meet_only(c1, c2, (a, b)) and pair_meet_only(c1, c, (a, b)) and pair_meet_only(c2, c, (a, b)))
# s1, s2 with rho = 1/2: every vertex of c1 within 1/2 of 0 other than 0 has Im > 0 (true on the curve: Im = t^2 > 0)
ok &= report("s1/s2 (rho = 1/2): points of c1 (c2) near 0, z != 0, have Im > 0 (< 0)",
             all(p[1] > 0 for p in c1 if p != a and p[0]**2 + p[1]**2 < Fr(1, 4)) and
             all(p[1] < 0 for p in c2 if p != a and p[0]**2 + p[1]**2 < Fr(1, 4)))
J = [c1, c2]
ok &= report("hin: -2 in c is inside c1 u c2", inside(P(-2, 0), J))
t = Fr(1, 100)
ok &= report("conclusion 1: tangent ray beta = 0 (point t) is outside c1 u c2 (the cusp face)", not inside(P(t, 0), J))
ok &= report("conclusion 2: direction pi/2 (point i t) is inside c1 u c", inside(P(0, t), [c1, c]))
ok &= report("conclusion 3: direction 3pi/2 (point -i t) is inside c2 u c", inside(P(0, -t), [c2, c]))
# global half-plane would fail at b: Im(b) = 0, the reason the 9cd76e5 statement was vacuous
ok &= report("control: b = -4 is on both arcs with Im 0 (global s1/s2 impossible)", b in c1 and b in c2 and b[1] == 0)
okall &= ok

# ---------------- theta_sectors witness: semicircles of |z - 1| = 1
print("2. theta_sectors_A/B, three_sectors, theta_curve_inside_cases, crosscut_split witness")
# rational points on |z-1| = 1: 1 + ((1-s^2) + 2s i)/(1+s^2)
def circ(s): d = 1 + s*s; return (1 + (1 - s*s)/d, 2*s/d)
up = [P(0, 0)] + [circ(Fr(k, 8)) for k in range(64, 0, -1)] + [P(2, 0)]   # s large -> near 0, s -> 0 gives 2
up = [p for i, p in enumerate(up) if i == 0 or p != up[i-1]]
lo = [(x, -y) for (x, y) in up]
seg = [P(0, 0), P(2, 0)]
ok = report("arcs simple, pairwise meeting exactly in {0, 2}", simple(up) and simple(lo) and
            pair_meet_only(up, lo, (P(0, 0), P(2, 0))) and pair_meet_only(up, seg, (P(0, 0), P(2, 0))) and pair_meet_only(lo, seg, (P(0, 0), P(2, 0))))
ok &= report("hin: the segment meets the inside of the circle", inside(P(1, 0), [up, lo]))
t = Fr(1, 1000)
# order A with (c1, c2, c) = (up, lo, seg): angles pi/2, 3pi/2, 2pi. Conclusions:
ok &= report("A.1: direction pi (between up and lo, ccw from pi/2) is outside(up u lo)", not inside(P(-t, 0), [up, lo]))
ok &= report("A.2: direction between lo and seg (7pi/4) is inside(lo u seg)", inside(P(t, -t), [lo, seg]))
ok &= report("A.3: direction between seg and up (pi/4) is inside(up u seg)", inside(P(t, t), [up, seg]))
okall &= ok

# ---------------- concat_arc
print("3. concat_arc witness: gamma n = [2^-n, 2^-(n+1)], q = 0")
ok = report("consecutive share exactly the junction, non-consecutive disjoint (n < 12)",
            all(pair_meet_only([P(Fr(1, 2**m), 0), P(Fr(1, 2**(m+1)), 0)], [P(Fr(1, 2**n), 0), P(Fr(1, 2**(n+1)), 0)],
                               (P(Fr(1, 2**(m+1)), 0),) if n == m + 1 else ()) for m in range(12) for n in range(m + 1, 12)))
okall &= ok

# ---------------- local_sides witness (radius-1/2 disc about 1, unit circle): N1 = N n {|z| > 1} is not convex
print("4. local_sides witness: N1 = B(1, 1/2) n {|z| > 1} (STATUS says 'both convex')")
p1, p2 = P(Fr(9, 10), Fr(9, 20)), P(Fr(9, 10), -Fr(9, 20))
inN1 = lambda p: (p[0]-1)**2 + p[1]**2 < Fr(1, 4) and p[0]**2 + p[1]**2 > 1
m = ((p1[0]+p2[0])/2, (p1[1]+p2[1])/2)
report(f"counterexample to convexity of N1: {p1}, {p2} in N1, midpoint {m} not in N1",
       inN1(p1) and inN1(p2) and not inN1(m))
print("  (N1 is still preconnected: it is the union over angles of radial intervals; the witness is valid, the stated reason is not)")

# ---------------- LemmaT witness
print("5. LemmaT.lemmaT witness: z_ab = 2i, z_am = -1+i, z_mb = 1+i, S(a) = -2, S(m) = 0, S(b) = 2, straight edges")
v = [P(0, 2), P(-1, 1), P(1, 1), P(-2, 0), P(0, 0), P(2, 0)]
src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
E = [[v[src[i]], v[tgt[i]]] for i in range(9)]
ok = check_graph("LemmaT witness", v, src, tgt, E)
Jab, F, D = EU(E, [0, 1, 2, 3, 4, 5]), EU(E, [8, 5, 0]), EU(E, [7, 6, 0, 5])
ok &= report("hA1", meets_inside([E[6]], Jab)); ok &= report("hA2", meets_inside([E[7]], Jab))
ok &= report("hfillA", not meets_inside([E[6], E[7]], F))
ok &= report("hfillD", inside(P(0, Fr(3, 2)), F) and inside(P(0, Fr(3, 2)), D))
# self-similar tree: homotheties about S(a), S(b) ratio 1/2
def homot(cn, r): return lambda p: (cn[0] + r*(p[0]-cn[0]), cn[1] + r*(p[1]-cn[1]))
# reuse same_set / image from vacuity_toys.py (helper part only)
src_vt = open(os.path.join(_here, "vacuity_toys.py")).read().split("ok_all = True")[0]
ns = {"__file__": os.path.join(_here, "vacuity_toys.py")}; exec(src_vt, ns)
same_set, image = ns["same_set"], ns["image"]
ok &= report("hL: f_L(J_root) = E6 u E2 u E1", same_set(image(homot(v[3], Fr(1, 2)), Jab), EU(E, [6, 2, 1])))
ok &= report("hR: f_R(J_root) = E7 u E3 u E4", same_set(image(homot(v[5], Fr(1, 2)), Jab), EU(E, [7, 3, 4])))
child_patch = image(homot(v[3], Fr(1, 2)), EU(E, [8, 7, 6]))
ok &= report("STATUS example: root patch and left child's patch share -1/2 + i/2",
             any(p == P(-Fr(1, 2), Fr(1, 2)) for poly in child_patch for p in poly) and
             any(T.seg_inter(*s, P(-Fr(1, 2), Fr(1, 2)), P(-Fr(1, 2), Fr(1, 2))) for poly in EU(E, [8, 7, 6]) for s in segs(poly)))
okall &= ok

# ---------------- Lemma G witness (before scaling, Q = [0,2] x [0,4]; seam the diagonal)
print("6. LemmaG / lemmaG_Q witness (self-similar polygonal model)")
srcS = [0, 1, 2, 3, 4, 5, 3, 3, 5, 6]; tgtS = [1, 2, 3, 4, 5, 0, 5, 1, 6, 1]
def step_graph(w1, w2, zz, S1, S0):
    vv = [P(0, 0), w1, w2, zz, S1, S0, (zz[0]/2, zz[1]/2)]
    return vv, [[vv[srcS[i]], vv[tgtS[i]]] for i in range(10)]
vY, EY = step_graph(P(1, 0), P(2, 0), P(Fr(9, 5), 1), P(2, 2), P(1, 1))
vP, EP = step_graph(P(0, Fr(3, 2)), P(0, 3), P(1, Fr(27, 10)), P(2, 2), P(1, 1))
ok = True
for name, vv, EE, coord, lo_, hi_ in (("Y template", vY, EY, 0, 1, 2), ("P template", vP, EP, 1, Fr(3, 2), 3)):
    ok &= check_graph(name, vv, srcS, tgtS, EE)
    R = EU(EE, range(6))
    ok &= report(f"{name}: ha, hb, hc", meets_inside([EE[6]], R) and meets_inside([EE[7]], R) and meets_inside([EE[8], EE[9]], R))
    ok &= report(f"{name}: strip", all(lo_ <= p[coord] <= hi_ for i in (1, 2, 7) for p in EE[i]) and
                 all(p[coord] < lo_ for p in EE[9][:-1]) and EE[9][-1] == vv[1])
    ok &= report(f"{name}: hmatch (scaling by 1/2)", same_set(image(homot(P(0, 0), Fr(1, 2)), EU(EE, range(6))), EU(EE, [0, 5, 8, 9])))
    ok &= report(f"{name}: ball radius 3 for k = 0", all(p[0]**2 + p[1]**2 <= 9 for p in vv))
vI = [P(0, 0), P(2, 0), P(2, 2), P(2, 3), P(2, 4), P(0, 4), P(0, 3), P(Fr(9, 5), 1), P(1, Fr(27, 10))]
srcI = [0, 1, 2, 3, 4, 5, 6, 6, 0, 2, 7, 2, 8]; tgtI = [1, 2, 3, 4, 5, 6, 0, 3, 2, 7, 1, 8, 6]
EI = [[vI[srcI[i]], vI[tgtI[i]]] for i in range(13)]
ok &= check_graph("Init", vI, srcI, tgtI, EI)
ok &= report("Init: hband, hseam, hY0, hP0", meets_inside([EI[7]], EU(EI, range(7))) and meets_inside([EI[8]], EU(EI, [0, 1, 2, 6, 7]))
             and meets_inside([EI[9], EI[10]], EU(EI, [0, 1, 8])) and meets_inside([EI[11], EI[12]], EU(EI, [2, 6, 7, 8])))
ok &= report("hY0match, hP0match", same_set(EU(EY, range(6)), EU(EI, [0, 8, 9, 10])) and same_set(EU(EP, range(6)), EU(EI, [6, 8, 11, 12])))
sc = lambda p: (p[0]/4, 3*p[1]/16)
Qs = [[P(0, 0), P(Fr(1, 2), 0)], [P(Fr(1, 2), 0), P(Fr(1, 2), Fr(3, 4))], [P(Fr(1, 2), Fr(3, 4)), P(0, Fr(3, 4))], [P(0, Fr(3, 4)), P(0, 0)]]
ok &= report("hQ after (x, y) -> (x/4, 3y/16)", same_set(image(sc, EU(EI, range(7))), Qs))
okall &= ok
print("ALL WITNESSES CHECK" if okall else "SOME WITNESS CHECK FAILED")
sys.exit(0 if okall else 1)
