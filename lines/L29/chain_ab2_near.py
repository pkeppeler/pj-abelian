"""Distance from the criterion seeds and wrong cells (results/wrong{W}.npz, from diag_wrong4800.py W) to the nearest cell of a true
U* patch with a + b = 2 (excluding the band (2,0,0)), against all big-piece domain cells. Prints only.
usage: python chain_ab2_near.py [W]   (default 4800)"""
import sys, os, pickle
import numpy as np
from scipy.ndimage import distance_transform_edt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seg29  # noqa: F401
import glob
from common29 import SCR, qdims
W = int(sys.argv[1]) if len(sys.argv) > 1 else 4800
cf = sorted(glob.glob(os.path.join(SCR, f"cont_{W}_*.pkl")))[0]; H = int(cf.rsplit("_", 1)[1][:-4]); Wq, Hq = qdims(W, H)
sg = pickle.load(open(os.path.join(SCR, f"seg_{W}.pkl"), "rb")); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
ab2 = np.zeros(len(pats), bool)
for P in pats: ab2[P.id] = (P.A[0] + P.A[1] == 2) and tuple(P.A) != (2, 0, 0)
M = (own >= 0) & ab2[np.maximum(own, 0)]
d = distance_transform_edt(~M)
z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"wrong{W}.npz"))
c = pickle.load(open(cf, "rb")); PID = c["PID"]
cnt = np.bincount(PID[PID >= 0].ravel()); big = (PID >= 0) & (cnt[np.maximum(PID, 0)] >= W // 3)
bins = [0, 1, 8, 16, 32, 64, 128, 1e9]
def h(v): x = np.histogram(v, bins=bins)[0]; return (x / x.sum()).round(3).tolist()
print(f"W = {W}: distance to nearest true a+b=2 patch (non-band); fractions per bin", bins[:-1])
print("  seeds:           ", h(d.ravel()[z["seeds"]]))
print("  wrong cells:     ", h(d.ravel()[z["idx"]]))
print("  big-piece cells: ", h(d[big]))
print("  a+b=2 patch cells in the quarter:", int(M.sum()))
