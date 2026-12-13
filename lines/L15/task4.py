"""Task 4 tables: cells described / predicted exactly, as a function of W and the patch-size threshold s.

E (exact given integer data) [certified]: quarter cells lying in patches with >= s quarter cells (union; cells on
  a line shared by two patches are counted once). By construction every
  such cell equals F_patch exactly; F_patch is fixed by the Hessian (packing), the LPS pattern and 3 integers' worth of
  data (beta in its coset, gamma).
E+D: E plus the defect strips between adjacent same-Hessian patches of size >= s (exact by the local least fill;
  read from results/defect_fill_W.json when available).
P (predicted from the continuum, R3 rule): cells of patches whose beta is reproduced by R3 (leave-one-width-out).
  gamma is not predicted by any rule found, so the number of cells predicted exactly from the continuum alone is 0.
Usage: python task4.py W1,W2,...  -> results/task4.csv and stdout table.
"""
import os, sys, json, csv, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
import rule_r2

HERE = os.path.dirname(os.path.abspath(__file__))
SS = [100, 1000, 10000, 100000]


def r3_hits(Ws):
    """{(W, patch id): bool} for the R3 rule (sub-pieces >= 100 quarter cells)."""
    import io, contextlib
    hits = {}
    rows = [r for r in rule_r2.collect(Ws, 100) if r["piece"] != "band"]
    from integer_data import MA_basis, coset_nearest
    from common import load_q
    sys.path.insert(0, os.path.join(HERE, "../L1"))
    from measure import cap_rows_q
    caps = {W: cap_rows_q(load_q(W)[0]) - rule_r2.H_LIM * (W + 1) for W in Ws}
    for r in rows:
        r["gp"] = rule_r2.gradpsi(r); r["db"] = np.array([r["dbx"], r["dby"]])
    pieces = sorted({r["piece"] for r in rows}); eps = {W: 0.0 for W in Ws}
    big = [r for r in rows if r["n"] >= 2000]
    for it in range(30):
        c = {p: np.median([r["db"] - eps[r["W"]] * r["gp"] for r in big if r["piece"] == p] or [np.zeros(2)], axis=0) for p in pieces}
        for W in Ws:
            rs = [r for r in big if r["W"] == W]
            eps[W] = sum((r["db"] - c[r["piece"]]) @ r["gp"] for r in rs) / sum(r["gp"] @ r["gp"] for r in rs)
    bases = {}
    for W in Ws:
        others = [w for w in Ws if w != W]
        s, t = np.polyfit([caps[w] for w in others], [eps[w] for w in others], 1)
        e = s * caps[W] + t
        for r in [r for r in rows if r["W"] == W]:
            oth = [q for q in rows if q["piece"] == r["piece"] and q["W"] != W]
            key = (W, r["id"])
            if not oth: hits[key] = hits.get(key, False); continue
            near = min(oth, key=lambda q: (q["xi"] - r["xi"]) ** 2 + (q["eta"] - r["eta"]) ** 2)
            tgt = np.array([r["L"] * r["g"][0], r["L"] * r["g"][1]]) + near["db"] - eps[near["W"]] * near["gp"] + e * r["gp"]
            if r["A"] not in bases: bases[r["A"]] = MA_basis(r["A"])
            hits[key] = hits.get(key, False) or (coset_nearest(r["beta"], tuple(tgt), bases[r["A"]]) == tuple(r["beta"]))
    return hits


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    hits = r3_hits(Ws)
    out = []
    print("W      s      | E: in patches>=s | E+D (defect strips) | R3: beta right (share of E) | patches>=s")
    for W in Ws:
        Z = load(W); Hq, Wq = Z["Hq"], Z["Wq"]; tot = Hq * Wq
        nq = {P.id: int(((P.ys < Hq) & (P.xs < Wq)).sum()) for P in Z["patches"]}
        dpath = os.path.join(HERE, "results", f"defect_fill_{W}.json")
        dfl = json.load(open(dpath)) if os.path.exists(dpath) else None
        for s in SS:
            ids = [i for i, n in nq.items() if n >= s]
            cov = np.zeros((Hq, Wq), bool)
            for i in ids:
                P = Z["patches"][i]; q = (P.ys < Hq) & (P.xs < Wq); cov[P.ys[q], P.xs[q]] = True
            E = int(cov.sum())
            D = None
            if dfl is not None:
                ok = set(ids)
                # strip cells outside both patches (crease cells and unowned strip cells), quarter not separated: use defect counts
                D = sum(d["defect"] for d in dfl if d["i"] in ok and d["j"] in ok)
            cr = np.zeros((Hq, Wq), bool)
            for i in ids:
                P = Z["patches"][i]
                if P.A == (2, 0, 0) or hits.get((W, i), False):
                    q = (P.ys < Hq) & (P.xs < Wq); cr[P.ys[q], P.xs[q]] = True
            r3 = int(cr.sum()); band = 0
            row = dict(W=W, s=s, quarter_cells=tot, E=E / tot, ED=None if D is None else (E + D) / tot,
                       R3_beta_right=(r3 + band) / tot, patches=len(ids))
            out.append(row)
            print("%5d %6d | %.4f           | %s              | %.4f (%.3f)          | %d" % (
                W, s, row["E"], "  n/a " if D is None else "%.4f" % row["ED"], row["R3_beta_right"], row["R3_beta_right"] / row["E"], len(ids)))
    with open(os.path.join(HERE, "results", "task4.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main()
