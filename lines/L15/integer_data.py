"""Integer data of patches vs the continuum (L10 closed-form pieces scaled by L = W + 1), across widths.

For every patch whose Hessian has a closed-form continuum piece (seam P/Y, top/left wall, band):
  dbeta = beta - L g            (lattice units; beta exact rational, g from the continuum piece)
  shift = A^{-1} dbeta          (cells: F(x) ~ L^2 u((x - shift)/L) + const)
  coset = beta mod M_A, M_A = Z^2 + A Z^2  (must be constant per Hessian: LPS pattern fixes it)
Writes results/integer_data.csv and prints rounding-rule tests:
  R0  beta = the M_A-coset point nearest to L g                       (no free parameter)
  R1  beta = the coset point nearest to L g + c_piece, c_piece fitted per continuum piece over all widths
       (fit = coordinate search on a grid of the coset cell; reported as fraction of (W, piece) reproduced)
Only the largest sub-piece of each (W, piece) is used for R0/R1; all sub-pieces go to the CSV.
"""
import os, sys, csv, collections, itertools
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from continuum import lookup

HERE = os.path.dirname(os.path.abspath(__file__))


def MA_basis(A):
    """reduced basis of M_A = Z^2 + A Z^2 (2x2 Fractions, columns)."""
    a, b, c = A
    gens = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (a, c), (c, b)]
    D = 1
    for x in (a, b, c): D = D * x.denominator // __import__("math").gcd(D, x.denominator)
    # integer lattice D*M_A: HNF via gcd on columns
    V = [(int(g[0] * D), int(g[1] * D)) for g in gens]
    # HNF of the integer lattice spanned by V (rows), simple algorithm
    import math
    def hnf(vecs):
        # returns basis (u1, u2) lower-triangular-ish
        vecs = [list(v) for v in vecs]
        # make first coordinates gcd
        while sum(1 for v in vecs if v[0] != 0) > 1:
            vecs.sort(key=lambda v: abs(v[0]) if v[0] != 0 else 10 ** 18)
            p = vecs[0]
            for v in vecs[1:]:
                if v[0] != 0:
                    q = v[0] // p[0]; v[0] -= q * p[0]; v[1] -= q * p[1]
        vecs.sort(key=lambda v: abs(v[0]), reverse=True)
        p = vecs[0]; rest = [v[1] for v in vecs[1:]]
        g = 0
        for x in rest: g = math.gcd(g, x)
        return p, [0, g]
    p, q = hnf(V)
    return [(Fr(p[0], D), Fr(p[1], D)), (Fr(q[0], D), Fr(q[1], D))]


def coset_nearest(beta_obs, target, B):
    """point of beta_obs + M_A (basis B) nearest to target (Euclidean), brute force in coefficient window."""
    (u1, u2), (w1, w2) = B
    M = np.array([[float(u1), float(w1)], [float(u2), float(w2)]])
    d = np.array(target) - np.array([float(beta_obs[0]), float(beta_obs[1])])
    co = np.linalg.solve(M, d)
    best = None
    for k1 in range(int(np.floor(co[0])) - 2, int(np.floor(co[0])) + 4):
        for k2 in range(int(np.floor(co[1])) - 2, int(np.floor(co[1])) + 4):
            pt = (beta_obs[0] + k1 * u1 + k2 * w1, beta_obs[1] + k1 * u2 + k2 * w2)
            dist = (float(pt[0]) - target[0]) ** 2 + (float(pt[1]) - target[1]) ** 2
            if best is None or dist < best[0]: best = (dist, pt)
    return best[1]


def collect(Ws, smin):
    rows = []
    for W in Ws:
        Z = load(W); Hq, Wq = Z["Hq"], Z["Wq"]; L = W + 1
        for P in Z["patches"]:
            nq = int(((P.ys < Hq) & (P.xs < Wq)).sum())
            if nq < smin: continue
            for name, pc in lookup(P.A):
                a, b, cc, gx, ge, r0 = pc
                db = (float(P.beta[0]) - L * gx, float(P.beta[1]) - L * ge)
                Am = np.array([[float(P.A[0]), float(P.A[2])], [float(P.A[2]), float(P.A[1])]])
                sh = np.linalg.solve(Am, db) if abs(np.linalg.det(Am)) > 1e-12 else (np.nan, np.nan)
                rows.append(dict(W=W, piece=name, id=P.id, n=nq, A=P.A, beta=P.beta, gamma=P.gamma, L=L, g=(gx, ge), r0=r0,
                                 dbx=db[0], dby=db[1], shx=sh[0], shy=sh[1],
                                 xi=(P.xs.mean() + 1) / L, eta=(P.ys.mean() + 1) / L))
    return rows


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]; smin = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rows = collect(Ws, smin)
    import gzip
    with gzip.open(os.path.join(HERE, "results", "integer_data.csv.gz"), "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["W", "piece", "patch_id", "cells_quarter", "A", "beta_x", "beta_y", "gamma", "dbeta_x", "dbeta_y", "shift_x", "shift_y", "xi", "eta"])
        for r in rows:
            w.writerow([r["W"], r["piece"], r["id"], r["n"], " ".join(map(str, r["A"])), str(r["beta"][0]), str(r["beta"][1]), str(r["gamma"]),
                        "%.4f" % r["dbx"], "%.4f" % r["dby"], "%.4f" % r["shx"], "%.4f" % r["shy"], "%.4f" % r["xi"], "%.4f" % r["eta"]])
    # coset invariance per Hessian
    cos = collections.defaultdict(set)
    bases = {}
    for r in rows:
        A = r["A"]
        if A not in bases: bases[A] = MA_basis(A)
        (u1, u2), (w1, w2) = bases[A]
        # reduce beta mod M_A: coordinates in basis, fractional parts
        M = [[u1, w1], [u2, w2]]; det = u1 * w2 - w1 * u2
        c1 = (r["beta"][0] * w2 - w1 * r["beta"][1]) / det; c2 = (u1 * r["beta"][1] - u2 * r["beta"][0]) / det
        cos[A].add((c1 - (c1.numerator // c1.denominator), c2 - (c2.numerator // c2.denominator)))
    print("Hessians:", len(cos), " with >1 coset of beta mod M_A:", sum(1 for v in cos.values() if len(v) > 1))
    # main sub-piece per (W, piece)
    main_ = {}
    for r in rows:
        k = (r["W"], r["piece"])
        if k not in main_ or r["n"] > main_[k]["n"]: main_[k] = r
    nsub = collections.Counter((r["W"], r["piece"]) for r in rows)
    print("(W, piece) pairs:", len(main_), " mean sub-pieces per pair: %.2f" % np.mean(list(nsub.values())))
    # R0
    ok0 = 0
    for k, r in main_.items():
        pt = coset_nearest(r["beta"], (r["L"] * r["g"][0], r["L"] * r["g"][1]), bases[r["A"]])
        ok0 += pt == tuple(r["beta"])
    print("R0 (nearest coset point to L g), main sub-piece: %d / %d" % (ok0, len(main_)))
    # R1: per-piece offset fitted
    bypiece = collections.defaultdict(list)
    for k, r in main_.items(): bypiece[r["piece"]].append(r)
    tot = 0; ok1 = 0; multiW = 0; ok1m = 0
    for name, rs in bypiece.items():
        if len(rs) < 2: continue
        multiW += len(rs)
        B = bases[rs[0]["A"]]
        best = 0
        grid = np.linspace(-2.5, 2.5, 41)
        for cx in grid:
            for cy in grid:
                n = sum(coset_nearest(r["beta"], (r["L"] * r["g"][0] + cx, r["L"] * r["g"][1] + cy), B) == tuple(r["beta"]) for r in rs)
                best = max(best, n)
        ok1m += best
    print("R1 (nearest to L g + c_piece, c fitted per piece on a 0.125 grid in [-2.5, 2.5]^2), pieces seen at >= 2 widths: %d / %d" % (ok1m, multiW))
    # spread of dbeta per piece across widths
    print("piece: widths, dbeta of main sub-piece (min..max per coordinate), shift range")
    for name, rs in sorted(bypiece.items(), key=lambda kv: -max(r["n"] for r in kv[1]))[:25]:
        dx = [r["dbx"] for r in rs]; dy = [r["dby"] for r in rs]
        print("  %-12s %2d  dbx %.3f..%.3f  dby %.3f..%.3f" % (name, len(rs), min(dx), max(dx), min(dy), max(dy)))


if __name__ == "__main__":
    main()
