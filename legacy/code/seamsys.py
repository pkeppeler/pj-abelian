import numpy as np
from fractions import Fraction as Fr
J = np.array([[0., 1.], [1., 0.]])
def H(t): return np.array([[1., t], [t, 1.]])
def piece(side, t, q, S, w, rho):
    A = H(t).copy(); g = w.copy(); r = rho
    k = 0 if side == "P" else 1
    A[k, k] += 1/q**2; g[k] -= S[k]/q**2; r += 0.5*S[k]**2/q**2
    return A, g, r
def gap(p1, p2):
    A = p1[0]-p2[0]; g = p1[1]-p2[1]; r = p1[2]-p2[2]
    x = np.linalg.solve(A, -g); return r + 0.5*g@x
def wall(side, p):
    A, g, r = p
    k = 1 if side == "P" else 0          # P touches xi=0: restriction in eta; Y touches eta=0: restriction in xi
    return r - 0.5*g[k]**2/A[k, k]
