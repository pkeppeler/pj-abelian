"""R31 (referee R30) sec. 12: exact check of L33 01727ae's hand witness for hfillD_cone_P / hfillD_of_corner /
corner_third / two_arc_third (STATUS 'Satisfiability witnesses'). The parabola t + t^2 i is replaced by an inscribed
polyline with vertices on it. Run: python3 -I witness_check_sec12.py"""
import importlib.util, os, sys
from fractions import Fraction as Fr
_here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("toy_configs", os.path.join(_here, "toy_configs.py"))
T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
P, inside, check_graph, meets_inside, report, EU = T.P, T.inside, T.check_graph, T.meets_inside, T.report, T.EU
v = [P(0, 2), P(0, 0), P(3, 1), P(0, -2), P(2, -2), P(4, -2)]          # z_ab, z_am, z_mb, S(a), S(m), S(b)
src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
N = 32
par = [P(Fr(k, N), Fr(k, N)**2) for k in range(N + 1)]
E = [[v[0], v[1]], [v[1], v[3]], [v[3], v[4]], [v[4], v[5]], [v[2], v[5]], [v[0], v[2]],
     [v[4], P(1, 0), v[1]],                     # E6 = A1 (stored S(m) -> z_am; STATUS lists it from z_am)
     [v[4], v[2]],                              # E7 = A2
     par + [P(3, 1)]]                           # E8 = A3: parabola then 1+i -> 3+i
ok = check_graph("FillD witness", v, src, tgt, E)
Jab, F, D = EU(E, [0, 1, 2, 3, 4, 5]), EU(E, [8, 5, 0]), EU(E, [7, 6, 0, 5])
ok &= report("hA1, hA2 (A1, A2 meet inside J_ab)", meets_inside([E[6]], Jab) and meets_inside([E[7]], Jab))
ok &= report("hfillA (inside F misses A1, A2)", not meets_inside([E[6], E[7]], F))
# tangents at z_am = 0: E6 first piece 0 -> 1 along u = 1; E8 parabola along 1; E0 reversed (0 -> 2i) along i = w; E1 along -i
ok &= report("tangent data at z_am: A1, A3 along u = 1; a's fill arc along w = i; a's chain arc along -w",
             E[6][-2] == P(1, 0) and E[8][1][1] > 0 and E[0][0] == P(0, 2) and E[1][1] == P(0, -2))
ok &= report("hK: the closed fill lies in Cone 0 1 i = closed first quadrant (all boundary vertices)",
             all(p[0] >= 0 and p[1] >= 0 for poly in F for p in poly))
pt = P(Fr(1, 5), Fr(1, 2))
ok &= report("conclusion hfillD: (0.2, 0.5) is in inside F and inside D", inside(pt, F) and inside(pt, D))
ok &= report("E1 relint is outside D (relint_E1_outside_D)", not inside(P(0, -1), D))
ok &= report("convex sector at z_am (direction 1+i) is inside D and inside F",
             inside(P(Fr(1, 100), Fr(1, 100) + Fr(1, 10**6)), D) and inside(P(Fr(1, 100), Fr(1, 50)), F))
print("SEC 12 WITNESS CHECKS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
