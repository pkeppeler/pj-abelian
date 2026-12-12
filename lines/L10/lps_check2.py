"""Helpers (hess_from_circle, tangent_line_intersect). Original purpose, now in lps_check3.py: check the LPS end-tangent rule (Thm 5.5: tangent of parent C0's boundary at its contact with C is at physical angle
arg(centre(C) - centre(C0))/2) via the circle-free recursion (Lemma 6.1: splitting point = centroid of (p1, p2, c),
c = intersection of the end tangents at p1, p2), against the actual gasket piece G of the triple (a, m, b):
the contact of parent a with G must be the centroid of (z_ab, z_am, c_a). G's Hessian = inner Descartes circle; its
linear/constant part solved from gap(G, parent) = 0 for the three parents. Log: lps_check2.log"""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import fsolve
from l10core import Seam, gap, sub
from lps_check import circ, inner, med
import wall
s = Seam(12)
def hess_from_circle(z, rho):
    x, y = z; t = rho + 2
    return ((t + x) / 2, (t - x) / 2, y / 2)
def tangent_line_intersect(p1, th1, p2, th2):
    d1 = np.array([np.cos(th1), np.sin(th1)]); d2 = np.array([np.cos(th2), np.sin(th2)])
    A = np.array([d1, -d2]).T; t = np.linalg.solve(A, p2 - p1)
    return p1 + t[0] * d1
def gasket_piece(pa, pm, pb, guess_pt):
    g = inner(circ(pa), circ(pm), circ(pb)); A, B, C = hess_from_circle(*g)
    def F(v):
        G = (A, B, C, v[0], v[1], v[2])
        return [gap(G, p)[1] for p in (pa, pm, pb)]
    # initial guess: agree with pa to first order at guess_pt
    x, y = guess_pt
    ga = np.array([pa[0] * x + pa[2] * y + pa[3], pa[1] * y + pa[2] * x + pa[4]])
    va = pa[0] * x * x / 2 + pa[1] * y * y / 2 + pa[2] * x * y + pa[3] * x + pa[4] * y + pa[5]
    gx = ga[0] - (A * x + C * y); ge = ga[1] - (B * y + C * x)
    r0 = va - (A * x * x / 2 + B * y * y / 2 + C * x * y + gx * x + ge * y)
    sols = []
    for eps in [0, 1e-3, -1e-3, 1e-2, -1e-2]:
        v, info, ier, msg = fsolve(F, [gx + eps, ge - eps, r0], full_output=True, xtol=1e-14)
        if ier == 1 and max(abs(np.array(F(v)))) < 1e-12:
            sols.append(v)
    return (A, B, C), sols
if __name__ == "__main__":
    print("superseded by lps_check3.py (this file only provides helpers; its old root finder missed roots)")
