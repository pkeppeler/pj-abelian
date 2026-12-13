"""Coupling radius through a shared cusp (reopened task 3).
Interstices I = path + "0" = (G, i, j) and J = path + "2" = (G, i, k) of the same parent interstice share the cusp z_Gi
(corner 0 of both outlines). Steps:
 1. solve J with the bounding pieces' exact formulas as boundary data (mode 'formula');
 2. solve I four ways: formula only; formula + U* on layer cells within rc of the shared cusp (fexact); formula + J's
    solution there (fsib, cells covered by J's region or layer); exact.
 3. report e-wrong counts and how far from the shared cusp the fsib-vs-fexact differences reach.
Usage: python3 coupling.py W a b side parentpath rc"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from locality import run  # noqa


def lapdiff(d):
    P = np.pad(d, 1); return (P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * P[1:-1, 1:-1]) != 0


def main():
    W = int(sys.argv[1]); a, b, side, pp, rc = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6])
    pp = "" if pp == "R" else pp
    work = os.environ.get("L18_WORK", ".")
    rJ, mJ = run(W, a, b, side, pp + "2", work, modes=("formula",))
    sib = (mJ["formula_V"], rJ["r0"], rJ["c0"], mJ["mask"] | mJ["layer"])
    modes = ("exact", "formula", f"fexact_{rc}", f"fsib_{rc}")
    rI, mI = run(W, a, b, side, pp + "0", work, modes=modes, cusp_idx=0, sib=sib)
    mask = mI["mask"]; cu = mI["corners"][0]
    rr, cc = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]; dcu = np.sqrt((rr - cu[0]) ** 2 + (cc - cu[1]) ** 2)
    out = dict(W=W, gap=[a, b], side=side, parent_path=pp, rc=rc, cells_I=rI["cells"], cells_J=rJ["cells"],
               J_formula_e_wrong=rJ["formula_e_wrong"])
    for m in modes:
        out[m + "_e_wrong"] = rI[m + "_e_wrong"]; out[m + "_layer_mismatch"] = rI.get(m + "_layer_mismatch")
        ew = mI[m + "_ewrong"]
        if ew.any(): out[m + "_e_wrong_cuspdist_q50_max"] = [float(np.median(dcu[ew])), float(dcu[ew].max())]
    for k in ("cells_from_sibling", "cells_near"):
        out["fsib_" + k] = rI.get(f"fsib_{rc}_{k}")
    dd = lapdiff(np.where(mask, mI[f"fsib_{rc}_V"] - mI[f"fexact_{rc}_V"], 0)) & mask
    out["fsib_vs_fexact_e_diff"] = int(dd.sum())
    if dd.any(): out["fsib_vs_fexact_cuspdist_q50_q90_max"] = [float(np.median(dcu[dd])), float(np.quantile(dcu[dd], .9)), float(dcu[dd].max())]
    out["diam_I"] = float(np.ptp(np.argwhere(mask), 0).max())
    print(json.dumps(out), flush=True)
    tag = f"coup_{side}{a}_{b}_{pp or 'root'}_W{W}_rc{rc}".replace("/", "o")
    json.dump(out, open(os.path.join(work, tag + ".json"), "w"))


if __name__ == "__main__":
    main()
