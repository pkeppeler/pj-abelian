"""Blind level step (L31's question): fill the corner region cut off by the ladder level k, using ONLY the exact
formulas of the level-k pieces P_k = (2, 1, -k), Y_k = (1, 2, -k) (U* convention) as boundary data.
Corner region C_k = the 4-connected component, containing the top-left corner cell, of the quarter minus the cells of
every P_k and Y_k sub-patch. If C_k does not reach the quarter's symmetry edges and its outer layer consists of P_k / Y_k
cells (or the sink), the least admissible function on C_k with those boundary values equals U* on C_k [proved, L18
item 6 / L15 locality]. So everything deeper (P_{k+1}, Y_{k+1}, ..., the corner) follows from level k by one local
least-action fill. We compute that fill from the proved lower bound (no U* used inside C_k) and compare.
usage: python corner_fill.py W [kmax]
"""
import sys, json, time
import numpy as np
from fractions import Fraction as Fr
from scipy.ndimage import label
from common29 import load_identity
from prep import segmentation
from catalog import Canon
from psys import real_lower_bound
import os, subprocess, tempfile, shutil
from common29 import SCR


def least_fill_c(G, M):
    here = os.path.dirname(os.path.abspath(__file__)); exe = os.path.join(SCR, "fill")
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(os.path.join(here, "fill.c")):
        subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, os.path.join(here, "fill.c")], check=True)
    d = tempfile.mkdtemp(dir=SCR)
    open(os.path.join(d, "meta.txt"), "w").write("%d %d\n" % G.shape)
    G.astype(np.int64).tofile(os.path.join(d, "G.i64")); M.astype(np.uint8).tofile(os.path.join(d, "M.u8"))
    subprocess.run([exe, d], check=True)
    out = np.fromfile(os.path.join(d, "G.out.i64"), np.int64).reshape(G.shape)
    it = int(open(os.path.join(d, "it.txt")).read()); shutil.rmtree(d)
    return out, it

W = int(sys.argv[1]); kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
lb = real_lower_bound(W, H, Hq, Wq).reshape(Hq, Wq)
for k in range(kmax + 1):
    t0 = time.time()
    fam = [P for P in pats if tuple(P.A) in ((Fr(2), Fr(1), Fr(-k)), (Fr(1), Fr(2), Fr(-k)))]
    B = np.zeros((Hq, Wq), bool)
    fval = np.zeros((Hq, Wq), np.int64)
    for P in fam:
        q = (P.ys < Hq) & (P.xs < Wq)
        m = (own == P.id)
        B |= m
        ys, xs = np.nonzero(m)
        fval[ys, xs] = Canon(P)(xs + 1, ys + 1)
    lab, n = label(~B)
    Ck = lab == lab[0, 0]
    if lab[0, 0] == 0:
        print(json.dumps(dict(W=W, k=k, note="corner cell is in a level-k patch"))); continue
    leak = bool(Ck[:, -1].any() or Ck[-1, :].any())
    # outer layer
    P_ = np.pad(Ck, 1)
    nbr = P_[:-2, 1:-1] | P_[2:, 1:-1] | P_[1:-1, :-2] | P_[1:-1, 2:]
    layer = nbr & ~Ck
    layer_ok = bool(B[layer].all())
    res = dict(W=W, k=k, level_subpatches=len(fam), C_cells=int(Ck.sum()), C_frac=round(float(Ck.mean()), 4),
               leaks_to_symmetry_edges=leak, layer_cells=int(layer.sum()), layer_all_level_k=layer_ok)
    if not leak and layer_ok:
        # least fill on C with fixed layer values (formulas only), worklist Kleene from the proved lower bound (fill.c)
        G = np.where(Ck, lb, fval).astype(np.int64)
        G = np.pad(G, 1)   # padding = sink (0); C never reaches the quarter's right/bottom edges (checked above)
        Mk = np.pad(Ck, 1).astype(np.uint8)
        G, it = least_fill_c(G, Mk)
        G = G[1:-1, 1:-1]
        wrong = int((G[Ck] != U[Ck]).sum())
        deeper = [P for P in pats if (own == P.id)[Ck].sum() >= 20]
        res.update(iterations=it, fill_wrong_cells=wrong, subpatches_inside=len(deeper),
                   inside_hessians=sorted({",".join(str(a) for a in P.A) for P in deeper})[:12])
    res["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(res), flush=True)
