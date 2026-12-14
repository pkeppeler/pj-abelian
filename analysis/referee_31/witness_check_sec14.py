"""R31 (referee R30) sec. 14: exact check of L33 c83abe7's hand witness for hfillD_cusp_cone / corner_cusp
(STATUS l. 541-559; parabolas as inscribed polylines with vertices on them). Run: python3 -I witness_check_sec14.py"""
import importlib.util, os, sys
from fractions import Fraction as Fr
_here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("toy_configs", os.path.join(_here, "toy_configs.py"))
T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
P, inside, check_graph, meets_inside, report, EU = T.P, T.inside, T.check_graph, T.meets_inside, T.report, T.EU
v = [P(2, 1), P(0, 0), P(0, 2), P(1, -3), P(-1, -3), P(-3, -3)]     # z_ab, z_am, z_mb, S(a), S(m), S(b)
src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
N = 32
parU = [P(Fr(k, N), Fr(k, N)**2) for k in range(N, -1, -1)]          # x + x^2 i from x = 1 down to 0
parD = [P(Fr(k, N), -Fr(k, N)**2) for k in range(N + 1)]             # x - x^2 i from 0 to 1
E = [[v[0]] + parU,                                    # E0: 2+i -> 1+i -> parabola -> 0
     parD + [v[3]],                                    # E1: parabola 0 -> 1-i, then -> 1-3i
     [v[3], v[4]], [v[4], v[5]],                       # seam
     [v[2], P(-3, 2), v[5]],                           # E4: 2i -> -3+2i -> -3-3i
     [v[0], v[2]],                                     # E5: 2+i -> 2i
     [v[4], P(0, -1), v[1]],                           # E6 = A1: -1-3i -> -i -> 0
     [v[4], P(-2, -2), P(-2, 1), v[2]],                # E7 = A2
     [v[1], v[2]]]                                     # E8 = A3: 0 -> 2i
ok = check_graph("cusp witness", v, src, tgt, E)
J, F, D = EU(E, [0, 1, 2, 3, 4, 5]), EU(E, [8, 5, 0]), EU(E, [7, 6, 0, 5])
ok &= report("hA1, hA2", meets_inside([E[6]], J) and meets_inside([E[7]], J))
ok &= report("hfillA", not meets_inside([E[6], E[7]], F))
ok &= report("tangents at 0: E0 and E1 along 1 (cusp), A1 along -i, A3 along i",
             E[0][-2][1] > 0 and E[1][1][1] < 0 and E[6][-2] == P(0, -1) and E[8][1] == P(0, 2))
ok &= report("sE, s2: E0 has im > 0 and E1 im < 0 near 0 (all vertices within 1/2 of 0)",
             all(p[1] > 0 for p in E[0] if p != v[1] and p[0]**2 + p[1]**2 < Fr(1, 4)) and
             all(p[1] < 0 for p in E[1] if p != v[1] and p[0]**2 + p[1]**2 < Fr(1, 4)))
ok &= report("hK: the fill lies in Cone 0 1 i (closed first quadrant)", all(p[0] >= 0 and p[1] >= 0 for poly in F for p in poly))
pt = P(Fr(1, 2), 1)
ok &= report("conclusion hfillD: (1/2, 1) in inside F and inside D", inside(pt, F) and inside(pt, D))
ok &= report("E1 relint outside D; reflex sector inside D near 0 (direction -1+i... (-1/100, 1/100)) and fill corner (1/100, 1/50) inside D",
             not inside(P(Fr(1, 2), -Fr(1, 4)), D) and inside(P(-Fr(1, 100), Fr(1, 100)), D) and inside(P(Fr(1, 100), Fr(1, 50)), D))
print("SEC 14 WITNESS CHECKS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
