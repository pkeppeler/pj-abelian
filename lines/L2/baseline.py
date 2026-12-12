"""Baseline (shoot.py) interval-shape model, isolated. tau const; theta, variance, sigma(r)."""
import numpy as np
from scipy.optimize import brentq
from baseline_recur import split_eqs, th
def _resid(r, tau, s):
    sig = brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
    return split_eqs(r, tau, sig, tau, tau, s)[1]
TAU = brentq(lambda T: _resid(1.0, T, 1), 1.5, 1.72, xtol=1e-15)
def theta(r, s, tau=TAU): return th(r, tau, s)[0]
def var(r, s, tau=TAU):
    t, q = th(r, tau, s); return q - t*t
def sigma(r, s, tau=TAU): return brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
def t_from_theta(r, th_, s):   # invert theta(r,t,s)
    return r*th_/(1-th_) if s > 0 else (1-th_)/(r*th_)
if __name__ == "__main__":
    print("TAU", repr(TAU))
    for r in (1/4, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, 4):
        print(f"r={r:.3f} thX {theta(r,1):.5f} thY {theta(r,-1):.5f} sigX {sigma(r,1):.5f} sigY {sigma(r,-1):.5f} 2ndmom-resid X {_resid(r,TAU,1):+.1e} Y {_resid(r,TAU,-1):+.1e}")
