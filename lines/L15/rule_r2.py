"""Rounding rule with a first-order corrector (leave-one-width-out).

Model [conjecture under test]:  beta(patch) = point of the coset beta_0(A) + M_A nearest to
    L g_piece + c_piece + eps_W * grad psi(xi_c),    psi = -eta * u_eta (vertical rescaling mode of the continuum u),
xi_c = patch centroid / L, g_piece the continuum linear part. c_piece (2-vector) is W-independent, eps_W one scalar
per width. Fit: eps_W either from the cap, eps_W = s (cap - h L) + t, with s, t fitted on the other widths, or
'oracle' (least squares on this width's own patches). c_piece is fitted on the OTHER widths (median of
dbeta - eps_W' grad psi). Scored on every sub-piece with >= smin quarter cells, against R0 (no corrector) and R1'
(c_piece only, leave-one-out).
"""
import os, sys, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../L1"))
from integer_data import collect, MA_basis, coset_nearest
from common import load_q
from measure import cap_rows_q

H_LIM = 0.6813970699330243


def gradpsi(r):
    a, b, c = (float(x) for x in r["A"])
    gx, ge = r["g"]; xi, eta = r["xi"], r["eta"]
    u_eta = b * eta + c * xi + ge
    # psi = -eta u_eta ; d/dxi = -eta c ; d/deta = -u_eta - eta b
    return np.array([-eta * c, -u_eta - eta * b])


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]; smin = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rows = [r for r in collect(Ws, smin) if r["piece"] != "band"]
    caps = {}
    for W in Ws:
        eq, _, _ = load_q(W); caps[W] = cap_rows_q(eq) - H_LIM * (W + 1)
    bases = {}
    for r in rows:
        if r["A"] not in bases: bases[r["A"]] = MA_basis(r["A"])
        r["gp"] = gradpsi(r); r["db"] = np.array([r["dbx"], r["dby"]])
    # oracle eps_W: least squares over pieces of (db - c_piece) ~ eps gp, alternating with c_piece
    pieces = sorted({r["piece"] for r in rows})
    eps = {W: 0.0 for W in Ws}
    for it in range(30):
        c = {p: np.median([r["db"] - eps[r["W"]] * r["gp"] for r in rows if r["piece"] == p], axis=0) for p in pieces}
        for W in Ws:
            rs = [r for r in rows if r["W"] == W]
            num = sum((r["db"] - c[r["piece"]]) @ r["gp"] for r in rs); den = sum(r["gp"] @ r["gp"] for r in rs)
            eps[W] = num / den
    E = np.array([eps[W] for W in Ws]); O = np.array([caps[W] for W in Ws])
    print("oracle eps_W vs cap offset: corr %.3f" % np.corrcoef(E, O)[0, 1])
    for W in Ws: print("   W %5d  eps %.3f  cap-hL %.3f" % (W, eps[W], caps[W]))
    score = collections.Counter(); cells = collections.Counter()
    for W in Ws:
        others = [w for w in Ws if w != W]
        # eps from cap, fitted on other widths
        s, t = np.polyfit([caps[w] for w in others], [eps[w] for w in others], 1)
        eps_cap = s * caps[W] + t
        for r in [r for r in rows if r["W"] == W]:
            oth = [q for q in rows if q["piece"] == r["piece"] and q["W"] != W]
            if not oth: score["no other width"] += 1; continue
            c1 = np.median([q["db"] for q in oth], axis=0)
            c2 = np.median([q["db"] - eps[q["W"]] * q["gp"] for q in oth], axis=0)
            # local: nearest other-width sub-piece of the same piece in xi (distance in continuum units)
            near = min(oth, key=lambda q: (q["xi"] - r["xi"]) ** 2 + (q["eta"] - r["eta"]) ** 2)
            c3 = near["db"] - eps[near["W"]] * near["gp"]
            # local, weighted by cap-derived eps of that width too
            Lg = np.array([r["L"] * r["g"][0], r["L"] * r["g"][1]])
            B = bases[r["A"]]; obs = tuple(r["beta"])
            preds = {"R0": Lg, "R1 (c_piece, LOO)": Lg + c1,
                     "R2 (c_piece + eps from cap, LOO)": Lg + c2 + eps_cap * r["gp"],
                     "R2-oracle (eps fitted on this W)": Lg + c2 + eps[W] * r["gp"],
                     "R3 (nearest sub-piece in xi + eps from cap)": Lg + c3 + eps_cap * r["gp"],
                     "R3' (nearest sub-piece in xi, raw dbeta)": Lg + near["db"]}
            for k, tgt in preds.items():
                ok = coset_nearest(r["beta"], tuple(tgt), B) == obs
                score[k] += ok; cells[k] += r["n"] * ok
            score["total"] += 1; cells["total"] += r["n"]
    print("sub-pieces scored:", score["total"], " (quarter cells %d)" % cells["total"])
    for k in score:
        if k != "total": print("  %-36s beta exact for %4d sub-pieces (%.3f), cell-weighted %.3f" % (k, score[k], score[k] / score["total"], cells[k] / cells["total"]))


if __name__ == "__main__":
    main()
