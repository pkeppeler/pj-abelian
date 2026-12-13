"""Compact per-patch table for all segmented widths: results/patches.csv.gz (patches with >= 1000 cells).
Columns: W, id, cells (whole patch, incl. mirrored margin), cells_quarter, class (packing.classify), A (a b c),
lattice HNF (a b d, dy-dx), beta_x, beta_y, gamma (exact), row/col bounding box (0-based quarter coords)."""
import os, sys, gzip, csv, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from packing import classify
from common import SCR
HERE = os.path.dirname(os.path.abspath(__file__))
Ws = sorted(int(re.search(r"patches_(\d+)\.pkl", f).group(1)) for f in glob.glob(os.path.join(SCR, "patches_*.pkl")))
with gzip.open(os.path.join(HERE, "results", "patches.csv.gz"), "wt", newline="") as f:
    w = csv.writer(f)
    w.writerow(["W", "id", "cells", "cells_quarter", "class", "A", "lattice", "beta_x", "beta_y", "gamma", "row0", "row1", "col0", "col1"])
    for W in Ws:
        Z = load(W); Hq, Wq = Z["Hq"], Z["Wq"]
        for P in Z["patches"]:
            if len(P.ys) < 1000: continue
            nq = int(((P.ys < Hq) & (P.xs < Wq)).sum())
            cl = "band" if P.A == (2, 0, 0) else classify(P.A)
            w.writerow([W, P.id, len(P.ys), nq, cl, " ".join(map(str, P.A)), " ".join(map(str, P.lat)), str(P.beta[0]), str(P.beta[1]),
                        str(P.gamma), int(P.ys.min()), int(P.ys.max()), int(P.xs.min()), int(P.xs.max())])
print("widths:", Ws)
