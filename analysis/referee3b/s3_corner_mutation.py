"""Referee 3b: mutation test at the delicate corner of FII-Y (S3 for g_RR = gRmb in the region j <= -3, s -> 0, where
the margin is exactly of order s^2, L10 12.4). Loads ystrict_proof.py's own objects (prefix up to the main loop) from a
SANDBOX copy, finds the strict certificate it uses for (S3, gRmb, band 0), and then
  (1) re-certifies it with Cert2.positive (must pass);
  (2) subtracts c * s^2 with c = 2 x (min over w of p/s^2 at s -> 0): the mutant is negative near s = 0 (must FAIL);
  (3) subtracts c * s^2 with c = 0.25 x that min (still positive near s = 0) - informational;
  (4) subtracts delta * s (a first-order term, the kind that would appear if the order-1 cancellation were wrong):
      must FAIL.
Usage: python s3_corner_mutation.py <sandbox copy of lines/L11>   Log: s3_corner_mutation.log
"""
import os, sys, time
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
SBX = os.path.abspath(sys.argv[1])
LOG = open(os.path.join(HERE, "s3_corner_mutation.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
src = open(os.path.join(SBX, "ystrict_proof.py")).read()
pre = src[:src.index("TOT = 0")]
g = {"__file__": os.path.join(SBX, "ystrict_proof.py"), "__name__": "prefix"}
os.chdir(SBX); sys.path.insert(0, SBX)
t0 = time.time()
exec(compile(pre, "ystrict_prefix", "exec"), g)
log(f"ystrict prefix loaded [{time.time() - t0:.0f}s]; ACTIVE pieces: {[k for _, k in g['ACTIVE']]}")
import numpy as np
from flint import fmpq
k = 0
open_edges = frozenset({("s", 0), ("s", 1), ("w", 0)})
NV, fan, tests_valid, certify_relation, margin = g["NV"], g["fan"], g["tests_valid"], g["certify_relation"], g["margin"]
opts = sorted([(margin(tests_valid(*fan("P", c), pair), k), c, pair) for c in range(NV) for pair in range(NV - 3)], reverse=True)
best = None
for (mg, c, pair) in opts[:6]:
    if certify_relation([tests_valid(*fan("P", c), pair)], k) is not None: best = c; break
v, Vs = fan("P", best)
log(f"band 0 (j <= -3): fan of U_P from {v}")
cands = g["inside_cands"]("gRmb", v, Vs)
C2 = g["C2"]; bpoly = g["bpoly"]; red = g["red"]; num_eval = g["num_eval"]
chosen = None
for c in cands:
    if all(g["strict_ok"](tst, k, (F(0), F(1), F(0), F(1)), open_edges) for tst in c[0]) and all(g["nonneg_ok"](tst, k, (F(0), F(1), F(0), F(1))) for tst in c[1]):
        chosen = c; break
if chosen is None:
    log("no single-box certificate; the script used a split. Using the candidate with the best margin and splitting.")
    chosen = cands[0]
log("certificate:", chosen[0], "| nonneg side tests:", chosen[1])
s_, w_ = g["s_"], g["w_"]
def certify_split(p, depth=0, box=(F(0), F(1), F(0), F(1))):
    if C2.positive(p, *box, open_edges=open_edges): return True
    if depth >= 6: return False
    s0, s1, w0, w1 = box; ms, mw = (s0 + s1) / 2, (w0 + w1) / 2
    return all(certify_split(p, depth + 1, b) for b in ((s0, ms, w0, mw), (ms, s1, w0, mw), (s0, ms, mw, w1), (ms, s1, mw, w1)))
for tst in chosen[0]:
    p = red(bpoly(tst, k))
    Wg = np.linspace(0, 1, 201)
    q2 = num_eval(p, np.full_like(Wg, 1e-5), Wg) / 1e-10
    q1 = num_eval(p, np.full_like(Wg, 1e-5), Wg) / 1e-5
    order2 = abs(q1).max() < 1e-3 * abs(q2).max()
    log(f"test {tst}: p(s=1e-5, w)/s^2 in [{q2.min():.4g}, {q2.max():.4g}]  ({'exact s^2 order at s = 0' if order2 else 'order <= 1 at s = 0'})")
    log(f"   (1) original: positive = {certify_split(p)}")
    if not order2: continue
    m0 = q2.min()
    c2 = fmpq(*F(2 * m0).limit_denominator(10**8).as_integer_ratio())
    log(f"   (2) p - {float(c2):.4g} s^2 (negative near s = 0): positive = {certify_split(p - c2 * s_**2)}  [expected False]")
    c3 = fmpq(*F(0.25 * m0).limit_denominator(10**8).as_integer_ratio())
    log(f"   (3) p - {float(c3):.4g} s^2 (still positive near s = 0): positive = {certify_split(p - c3 * s_**2)}  [informational]")
    d1 = fmpq(*F(1e-6 * abs(q2).max()).limit_denominator(10**12).as_integer_ratio())
    log(f"   (4) p - {float(d1):.3g} s (first-order defect): positive = {certify_split(p - d1 * s_)}  [expected False]")
log(f"done [{time.time() - t0:.0f}s]")
