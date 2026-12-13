"""Residual freedom after rule R2: the admissible candidates of a sub-patch form an arithmetic progression n0 + t*s
(t integer). For each ambiguous sub-patch (R = 32): the step s (in the M_A basis), the contact shifts dz_i, dz_j per step
(cells), and dbeta per step. Writes data/twocusp_step.json as [W, gen, bend, step, shifts] rows."""
import os, sys, json, glob
from fractions import Fraction as Fr
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from twocusp import contact  # noqa
from twocusp_rule import MA_basis  # noqa
work = os.environ.get("L18_WORK", ".")
summ = json.load(open(os.path.join(work, "twocusp_summary_full.json")))   # written by twocusp_rule.py
det = {(d["W"], tuple(d["gap"]), d["side"], d["G"], tuple(d["beta"])): d for d in summ["results"]["R2_R32"]["detail"]}
from twocusp_rule import load_tc2  # noqa
recs = load_tc2()
out = []
for r in recs:
    key = (r["W"], tuple(r["gap"]), r["side"], r["G"], tuple(r["beta"]))
    d = det.get(key)
    if not d or d["kind"] != "ambiguous" or len(d["adm"]) < 2 or not r["cusps"]: continue
    A = np.array(d["adm"]); dif = A[1:] - A[0]
    g = 0
    for v in dif: g = gcd(g, gcd(abs(int(v[0])), abs(int(v[1]))))
    v = dif[np.abs(dif).sum(1).argmax()]; v = (v // max(gcd(abs(int(v[0])), abs(int(v[1]))), 1)) * g // g
    # primitive step along the line, scaled to the common gcd of differences
    prim = dif[0] // gcd(abs(int(dif[0][0])), abs(int(dif[0][1])))
    steps = [int(np.round(np.dot(x, prim) / np.dot(prim, prim))) for x in dif]
    sg = 0
    for t in steps: sg = gcd(sg, abs(t))
    s = prim * sg
    H = tuple(Fr(x) for x in r["hess"]); b1, b2 = MA_basis(H); bS = (Fr(r["beta"][0]), Fr(r["beta"][1]))
    db = (int(s[0]) * b1[0] + int(s[1]) * b2[0], int(s[0]) * b1[1] + int(s[1]) * b2[1])
    shifts = []
    cs = [c for c in r["cusps"] if c.get("cands")]
    for c in cs[:3]:
        Hi = tuple(Fr(x) for x in c["parent_hess"]); cd = c["cands"][0]
        bi = (Fr(cd["parent_beta"][0]), Fr(cd["parent_beta"][1])); gi = Fr(cd["parent_gamma"])
        z0, _ = contact(H, bS, Fr(0), Hi, bi, gi); z1, _ = contact(H, (bS[0] + db[0], bS[1] + db[1]), Fr(0), Hi, bi, gi)
        shifts.append([float(z1[0] - z0[0]), float(z1[1] - z0[1])])
    out.append(dict(W=r["W"], gap=r["gap"], side=r["side"], G=r["G"], gen=r["gen"], bend=r["bend"], step=[int(s[0]), int(s[1])],
                    dbeta=[str(db[0]), str(db[1])], contact_shift_per_step=shifts))
json.dump([[o["W"], o["gen"], o["bend"], o["step"], o["contact_shift_per_step"]] for o in out],
          open(os.path.join(HERE, "data", "twocusp_step.json"), "w"), separators=(",", ":"))
L = [max(abs(x) for sh in o["contact_shift_per_step"] for x in sh) for o in out]
print(len(out), "ambiguous sub-patches; max contact shift per step (cells): q10/q50/q90", np.quantile(L, [.1, .5, .9]).round(2).tolist())
for o in out[:6]: print(o["gen"], o["bend"], "step", o["step"], "dbeta", o["dbeta"], "shifts", np.round(o["contact_shift_per_step"], 2).tolist())
