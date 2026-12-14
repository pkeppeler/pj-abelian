"""R31 (referee R30) sec. 13: exact instances of L33 8091859's group-D wrappers (PlacementT.lean) on the polygonal toys
of sec. 9 (LemmaT triangle; Lemma G Y/P templates and Init graph, Q = [0,2] x [0,4], seam the diagonal y = x).
For each wrapper every hypothesis is checked exactly: hgraph (J n box = graph of f/g, by clipping every segment of J
to the open box), hside / h6 / h7 / h8 (all vertices in the strip, and segments crossing the strip, on the stated
closed side of an affine f), box membership of the start vertex, the region hypotheses (hUC, hUb, hchain), and the
conclusion "meets inside" by ray casting. Run: python3 -I witness_check_sec13.py"""
import importlib.util, os, sys
from fractions import Fraction as Fr
_here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("toy_configs", os.path.join(_here, "toy_configs.py"))
T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
P, inside, report, segs, EU, meets_inside = T.P, T.inside, T.report, T.segs, T.EU, T.meets_inside
okall = True

def clip(a, b, box):
    """Parameter interval [t0, t1] of segment ab inside the closed box, or None."""
    x1, x2, y1, y2 = box
    t0, t1 = Fr(0), Fr(1)
    for p, q in ((-(b[0]-a[0]), a[0]-x1), (b[0]-a[0], x2-a[0]), (-(b[1]-a[1]), a[1]-y1), (b[1]-a[1], y2-a[1])):
        if p == 0:
            if q < 0: return None
        else:
            r = q / p
            if p < 0: t0 = max(t0, r)
            else: t1 = min(t1, r)
    return (t0, t1) if t0 <= t1 else None

def hgraph_ok(J, box, on_graph, graph_seg):
    """J n open box = graph n open box. on_graph(p): p is on the graph. graph_seg: the graph across the box
    (endpoints on the box boundary) must be covered by J's segments lying on the graph."""
    for poly in J:
        for a, b in segs(poly):
            iv = clip(a, b, box)
            if iv is None: continue
            t0, t1 = iv
            for t in (t0, t1, (t0 + t1) / 2):
                p = (a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1]))
                x1, x2, y1, y2 = box
                interior = x1 < p[0] < x2 and y1 < p[1] < y2
                if interior and not on_graph(p): return False
    g0, g1 = graph_seg
    return covered(g0, g1, J)

src_vt = open(os.path.join(_here, "vacuity_toys.py")).read().split("ok_all = True")[0]
ns = {"__file__": os.path.join(_here, "vacuity_toys.py")}; exec(src_vt, ns)
covered = ns["seg_covered"]

def side_ok(polys, in_strip, ok_pt):
    """every point of polys in the strip satisfies ok_pt (affine side, so vertices and strip-boundary crossings suffice)"""
    for poly in polys:
        for a, b in segs(poly):
            for t in [Fr(k, 64) for k in range(65)]:
                p = (a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1]))
                if in_strip(p) and not ok_pt(p): return False
    return True

# ---- hA12_P on the sec. 9 LemmaT triangle: z_ab = 2i, S(a) = -2, S(m) = 0, S(b) = 2; P side = {im >= 0}, f = 0
print("1. hA12_P / hA12_Y (LemmaT triangle; mirror for Y)")
for name, sgn in (("hA12_P", 1), ("hA12_Y", -1)):
    v = [P(0, 2*sgn), P(-1, sgn), P(1, sgn), P(-2, 0), P(0, 0), P(2, 0)]
    src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
    E = [[v[src[i]], v[tgt[i]]] for i in range(9)]
    J = EU(E, range(6))
    box = (-Fr(1, 2), Fr(1, 2), -Fr(1, 2), Fr(1, 2))
    instrip = lambda p: box[0] < p[0] < box[1]
    side = (lambda p: p[1] >= 0) if sgn > 0 else (lambda p: p[1] <= 0)
    ok = hgraph_ok(J, box, lambda p: p[1] == 0, (P(-Fr(1, 2), 0), P(Fr(1, 2), 0)))
    ok &= side_ok(J, instrip, side) and side_ok([E[6], E[7]], instrip, side)
    ok &= box[0] < v[4][0] < box[1] and box[2] < v[4][1] < box[3]
    ok &= meets_inside([E[6]], J) and meets_inside([E[7]], J)
    okall &= report(f"{name}: hgraph at S(m), hside, h6, h7, hs, and conclusion", ok)

# ---- stepHyps_Y / stepHyps_P on the sec. 9 Lemma G templates
print("2. stepHyps_Y / stepHyps_P (Lemma G templates, seam y = x)")
srcS = [0, 1, 2, 3, 4, 5, 3, 3, 5, 6]; tgtS = [1, 2, 3, 4, 5, 0, 5, 1, 6, 1]
def step(w1, w2, zz):
    vv = [P(0, 0), w1, w2, zz, P(2, 2), P(1, 1), (zz[0]/2, zz[1]/2)]
    return vv, [[vv[srcS[i]], vv[tgtS[i]]] for i in range(10)]
vY, EY = step(P(1, 0), P(2, 0), P(Fr(9, 5), 1))
R = EU(EY, range(6))
b1 = (Fr(9, 10), Fr(11, 10), Fr(7, 10), Fr(13, 10)); st1 = lambda p: b1[0] < p[0] < b1[1]
b2 = (Fr(9, 10), Fr(11, 10), -Fr(1, 5), Fr(1, 5)); st2 = lambda p: b2[0] < p[0] < b2[1]
ok = hgraph_ok(R, b1, lambda p: p[1] == p[0], (P(Fr(9, 10), Fr(9, 10)), P(Fr(11, 10), Fr(11, 10))))
ok &= side_ok(R, st1, lambda p: p[1] <= p[0]) and side_ok([EY[6], EY[8]], st1, lambda p: p[1] <= p[0])
ok &= hgraph_ok(R, b2, lambda p: p[1] == 0, (P(Fr(9, 10), 0), P(Fr(11, 10), 0)))
ok &= side_ok(R, st2, lambda p: p[1] >= 0) and side_ok([EY[7]], st2, lambda p: p[1] >= 0)
ok &= meets_inside([EY[6]], R) and meets_inside([EY[7]], R) and meets_inside([EY[8], EY[9]], R)
okall &= report("stepHyps_Y: box 1 at S(n) = 1+i (graph y = x, Y side y <= x), box 2 at (w_n, 0) = 1 (wall y = 0); conclusion", ok)
vP, EP = step(P(0, Fr(3, 2)), P(0, 3), P(1, Fr(27, 10)))
R = EU(EP, range(6))
b2 = (-Fr(1, 5), Fr(1, 5), Fr(7, 5), Fr(8, 5)); st2 = lambda p: b2[2] < p[1] < b2[3]
ok = hgraph_ok(R, b1, lambda p: p[1] == p[0], (P(Fr(9, 10), Fr(9, 10)), P(Fr(11, 10), Fr(11, 10))))
ok &= side_ok(R, st1, lambda p: p[0] <= p[1]) and side_ok([EP[6], EP[8]], st1, lambda p: p[0] <= p[1])
ok &= hgraph_ok(R, b2, lambda p: p[0] == 0, (P(0, Fr(7, 5)), P(0, Fr(8, 5))))
ok &= side_ok(R, st2, lambda p: p[0] >= 0) and side_ok([EP[7]], st2, lambda p: p[0] >= 0)
ok &= meets_inside([EP[6]], R) and meets_inside([EP[7]], R) and meets_inside([EP[8], EP[9]], R)
okall &= report("stepHyps_P: box 1 at S(n) (P side y >= x), box 2 at v1 = 1.5i on the wall x = 0; conclusion", ok)

# ---- init wrappers on the sec. 9 Init graph (Q = [0,2] x [0,4], h -> 3, S(0) = 2+2i)
print("3. hband_of_wall, hseam_of_axis, hY0_of_region, hP0_of_region (Init graph)")
vI = [P(0, 0), P(2, 0), P(2, 2), P(2, 3), P(2, 4), P(0, 4), P(0, 3), P(Fr(9, 5), 1), P(1, Fr(27, 10))]
srcI = [0, 1, 2, 3, 4, 5, 6, 6, 0, 2, 7, 2, 8]; tgtI = [1, 2, 3, 4, 5, 6, 0, 3, 2, 7, 1, 8, 6]
EI = [[vI[srcI[i]], vI[tgtI[i]]] for i in range(13)]
dQ = EU(EI, range(7)); C = EU(EI, [0, 1, 2, 6, 7]); CY = EU(EI, [0, 1, 8]); CP = EU(EI, [2, 6, 7, 8])
b = (-Fr(1, 5), Fr(1, 5), Fr(14, 5), Fr(16, 5)); st = lambda p: b[2] < p[1] < b[3]
ok = hgraph_ok(dQ, b, lambda p: p[0] == 0, (P(0, Fr(14, 5)), P(0, Fr(16, 5))))
ok &= side_ok(dQ, st, lambda p: p[0] >= 0) and side_ok([EI[7]], st, lambda p: p[0] >= 0) and meets_inside([EI[7]], dQ)
okall &= report("hband_of_wall: box at (0, h) = 3i, wall x = 0, dQ and the line in x >= 0; conclusion", ok)
b = (Fr(9, 5), Fr(11, 5), Fr(9, 5), Fr(11, 5)); st = lambda p: b[2] < p[1] < b[3]
ok = hgraph_ok(C, b, lambda p: p[0] == 2, (P(2, Fr(9, 5)), P(2, Fr(11, 5))))
ok &= side_ok(C, st, lambda p: p[0] <= 2) and side_ok([EI[8]], st, lambda p: p[0] <= 2) and meets_inside([EI[8]], C)
okall &= report("hseam_of_axis: box at S(0) = 2+2i, axis x = 2, C and the seam in x <= 2; conclusion", ok)
# hY0: U = between 0 2 (l = 0) (u = x): {0 < x < 2, 0 < y < x}; box at the seam point 1+i
inU = lambda p: 0 < p[0] < 2 and 0 < p[1] < p[0]
ok = hgraph_ok(CY, b1, lambda p: p[1] == p[0], (P(Fr(9, 10), Fr(9, 10)), P(Fr(11, 10), Fr(11, 10))))
ok &= side_ok(CY, st1, lambda p: p[1] <= p[0])
ok &= all(not inU(p) for poly in CY for a, c in segs(poly) for t in [Fr(k, 64) for k in range(65)]
          for p in [(a[0] + t*(c[0]-a[0]), a[1] + t*(c[1]-a[1]))])                     # hUC (sampled; exact for these lines)
ok &= inU(P(1, Fr(9, 10))) and P(1, Fr(9, 10))[1] < 1                                 # hUb
ok &= inU(EI[9][1]) or inU(((EI[9][0][0]+EI[9][1][0])/2, (EI[9][0][1]+EI[9][1][1])/2))  # hchain
ok &= meets_inside([EI[9], EI[10]], CY)
okall &= report("hY0_of_region: U = {0 < x < 2, 0 < y < x}; hUC, hUb at 1+0.9i, hchain; conclusion", ok)
inU = lambda p: 0 < p[0] < 2 and p[0] < p[1] < 3
ok = hgraph_ok(CP, b1, lambda p: p[1] == p[0], (P(Fr(9, 10), Fr(9, 10)), P(Fr(11, 10), Fr(11, 10))))
ok &= side_ok(CP, st1, lambda p: p[0] <= p[1])
ok &= all(not inU(p) for poly in CP for a, c in segs(poly) for t in [Fr(k, 64) for k in range(65)]
          for p in [(a[0] + t*(c[0]-a[0]), a[1] + t*(c[1]-a[1]))])
ok &= inU(P(1, Fr(11, 10))) and inU(((EI[11][0][0]+EI[11][1][0])/2, (EI[11][0][1]+EI[11][1][1])/2))
ok &= meets_inside([EI[11], EI[12]], CP)
okall &= report("hP0_of_region: U = {0 < x < 2, x < y < 3}; hUC, hUb at 1+1.1i, hchain; conclusion", ok)
# negative control: at S(a) = -2 the Gamma E1 (-1+i -> -2) enters every box, so hgraph must fail there
v = [P(0, 2), P(-1, 1), P(1, 1), P(-2, 0), P(0, 0), P(2, 0)]
src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
E = [[v[src[i]], v[tgt[i]]] for i in range(9)]
ctrl = hgraph_ok(EU(E, range(6)), (-Fr(5, 2), -Fr(3, 2), -Fr(1, 2), Fr(1, 2)), lambda p: p[1] == 0, (P(-Fr(5, 2), 0), P(-Fr(3, 2), 0)))
okall &= report("control: hgraph at S(a) (a Gamma reaches the seam there) returns False", not ctrl)
print("ALL SEC 13 WRAPPER INSTANCES CHECK" if okall else "SOME CHECK FAILED")
sys.exit(0 if okall else 1)
