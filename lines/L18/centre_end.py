"""At the far end of each traced centre-column defect line (data/centre_defects.json): is the line ending because P0/Y0
itself ends (the cells beyond the end, along the line, are no longer of the defect piece's Hessian), or inside the
piece? Checks the exact second differences (dxx, dyy) on cells 2..12 columns beyond the end, on the line row +-1."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "lines", "L1"))
from sandpile.core import load  # noqa
from qpipe import quarter_poisson, qdims  # noqa
from getU import find  # noqa
res = json.load(open(os.path.join(HERE, "data", "centre_defects.json")))
for r in res:
    W = r["W"]; path, H = find(W); Wq, Hq = qdims(W, H); L = W + 1
    U = np.rint(quarter_poisson(load(path, Wq, Hq), W, H)).astype(np.int64)
    for ln in r["lines"]:
        if not ln["end_xi_eta"]: continue
        xe, ye = ln["end_xi_eta"]; c = int(round(xe * L)) - 1; rr = int(round(ye * L)) - 1
        want = (2, 1) if ln["kind"] == "P" else (1, 2)
        hits = []
        for k in range(2, 13):
            cc = c - k
            if cc < 1: break
            for r2 in (rr - 2, rr + 2):
                dxx = U[r2, cc + 1] - 2 * U[r2, cc] + U[r2, cc - 1]; dyy = U[r2 + 1, cc] - 2 * U[r2, cc] + U[r2 - 1, cc]
                hits.append((int(dxx), int(dyy)) == want)
        ln["beyond_end_same_hessian_frac"] = float(np.mean(hits)) if hits else None
        print(W, ln["kind"], "end", [round(v, 4) for v in ln["end_xi_eta"]], "cells beyond end with the piece's (dxx,dyy):", ln["beyond_end_same_hessian_frac"])
json.dump(res, open(os.path.join(HERE, "data", "centre_defects.json"), "w"), indent=0)
