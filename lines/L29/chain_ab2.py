"""Hessians with a + b = 2 (degenerate circles: c0 = 1/(a+b-2) infinite) in the continuum map vs the true patches of
U*, over the whole quarter, per width. Needs cached cont_W_*.pkl and seg_W.pkl in $L29_SCRATCH. Prints only."""
import sys, os, glob, pickle
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seg29  # noqa: F401
from common29 import SCR, qdims
for W in [int(x) for x in sys.argv[1:]] or [3001, 4800, 7801]:
    f = sorted(glob.glob(os.path.join(SCR, f"cont_{W}_*.pkl")))[0]; H = int(f.rsplit("_", 1)[1][:-4]); Wq, Hq = qdims(W, H)
    c = pickle.load(open(f, "rb")); PID = c["PID"]; pl = c["plist"]
    cnt = np.bincount(PID[PID >= 0].ravel(), minlength=len(pl))
    sg = pickle.load(open(os.path.join(SCR, f"seg_{W}.pkl"), "rb")); pats = sg["pats"]
    def frac(A): return tuple(Fr(x).limit_denominator(10 ** 4) for x in A)
    cont_ab2 = Counter(); tot_c = 0
    for pid, p in enumerate(pl):
        A = frac(p[:3])
        if A[0] + A[1] == 2 and cnt[pid] > 0:
            cont_ab2[A] += int(cnt[pid])
    own = sg["owner"][:Hq, :Wq]; oc = np.bincount(own[own >= 0].ravel(), minlength=len(pats))
    tr_ab2 = Counter()
    for P in pats:
        A = tuple(P.A)
        if A[0] + A[1] == 2 and oc[P.id] > 0:
            tr_ab2[A] += int(oc[P.id])
    def show(C): return ", ".join(f"({A[0]},{A[1]},{A[2]}):{n}" for A, n in sorted(C.items(), key=lambda kv: -kv[1])[:14])
    print(f"W = {W}: a+b=2 Hessians, cells in the quarter")
    print(f"  continuum: {len(cont_ab2)} Hessians, {sum(cont_ab2.values())} cells. {show(cont_ab2)}")
    print(f"  U* patches: {len(tr_ab2)} Hessians, {sum(tr_ab2.values())} cells. {show(tr_ab2)}")
    nb = sum(n for A, n in tr_ab2.items() if A != (2, 0, 0))
    print(f"  U* cells in a+b=2 patches other than the band (2,0,0): {nb} = {nb / (Hq * Wq):.2%} of the quarter")
    print(f"  in U* but not in the continuum: {show(Counter({A: n for A, n in tr_ab2.items() if A not in cont_ab2}))}")
