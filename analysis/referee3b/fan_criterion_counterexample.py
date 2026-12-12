"""Referee 3b: the fan-validity criterion of yside_hex_proof.py / ystrict_proof.py (tests_valid: 6 fan triangles with
orientation >= 0, exterior wedge orientation >= 0, ONE consecutive pair of fan angles <= 180 deg) does not imply
winding number 1 for an 8-vertex polygon. Explicit witness with exact rational coordinates; the same orientation tests
as tests_valid (pair = 0) all pass, the winding number about v is 2. For a hexagon (4 fan triangles, yside_proof.py)
the same criterion does force winding 1 up to fully degenerate cases (k = 2 needs all five angles exactly 180 deg).
Log: fan_criterion_counterexample.log"""
import os
from fractions import Fraction as F
import math
HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "fan_criterion_counterexample.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
def pt(deg, rad=1):
    # rational point close to rad*(cos, sin): exact rationals, orientation tests are exact
    return (F(round(rad * math.cos(math.radians(deg)) * 10**6), 10**6), F(round(rad * math.sin(math.radians(deg)) * 10**6), 10**6))
def orient(p, q, x): return (q[0] - p[0]) * (x[1] - p[1]) - (q[1] - p[1]) * (x[0] - p[0])
v = (F(0), F(0))
angles = [0, 60, 120, 290, 100, 270, 315]          # cumulative 0, 60, 120, 290, 460, 630, 675 (+45 exterior = 720)
Vs = [pt(a) for a in angles]
tests = [orient(v, Vs[i], Vs[i + 1]) for i in range(6)] + [orient(v, Vs[-1], Vs[0])] + [orient(v, Vs[0], Vs[2])]
log("fan triangle orientations:", [float(x) for x in tests[:6]])
log("exterior wedge orientation:", float(tests[6]), "  pair (0,1) test orient(v, V0, V2):", float(tests[7]))
log("all tests_valid conditions >= 0:", all(x >= 0 for x in tests))
P = [v] + Vs
w = sum(math.atan2(float(orient(v, P[i], P[(i + 1) % 8])), float((P[i][0]) * (P[(i + 1) % 8][0]) + (P[i][1]) * (P[(i + 1) % 8][1])))
        for i in range(1, 7)) + math.atan2(float(orient(v, Vs[-1], Vs[0])), float(Vs[-1][0] * Vs[0][0] + Vs[-1][1] * Vs[0][1]))
log("total turning of the rays V0..V6 plus the exterior wedge, in turns:", round(w / (2 * math.pi), 6), "(winding 2: not a simple star polygon)")
