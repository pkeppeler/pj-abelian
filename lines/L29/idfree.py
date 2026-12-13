"""Identity-free run (pre-registered by message to the orchestrator, 2026-12-13 ~23:08 UTC; text in PREREG_idfree.md).
Inputs: W, H; the continuum piece map (cont29 = L14's evaluator, fixed BASE/fill constants); L23's annals_odo (pattern
construction); the rule K = 3, delta = 3, block = 32, minpiece = W/3; the proved start floor(u_R) - 1.
No identity, no segmentation, no V before the solve. Hessian list = continuum pieces' Hessians (rationalized, checked).
After the solve, the verified identity is loaded ONLY to compare.
usage: python idfree.py W ANNALS_ODO_PY
"""
import sys, json, time
from fractions import Fraction as Fr
import numpy as np
from common29 import qdims
from cont29 import continuum
import gencat
from exp_cont import build
from psys import real_lower_bound

W = int(sys.argv[1]); H = 3 * W // 2; annals = sys.argv[2]
START = sys.argv[3] if len(sys.argv) > 3 else "uR"   # "uR" (proved) or "cert" (V repaired to recurrence: proved by Lemma C)
KERNEL = sys.argv[4] if len(sys.argv) > 4 else "lsys3"
DISK = W >= 2000   # stream version values to scratch (memory); does not change the system
K, DELTA, BLOCK, MINPIECE = 3.0, 3, 32, W // 3
t0 = time.time()
Wq, Hq = qdims(W, H)
cont = continuum(W, H)
PID = cont["PID"]; pl = cont["plist"]
cnt = np.bincount(PID[PID >= 0].ravel(), minlength=len(pl))
gencat.init(annals, 400)
cat = {}; hess = {}
for pid in np.nonzero(cnt >= MINPIECE)[0]:
    p = pl[pid]
    A = tuple(Fr(x).limit_denominator(1000) for x in p[:3])
    if max(abs(float(a) - x) for a, x in zip(A, p[:3])) > 1e-9:
        hess[str(A)] = "no exact rational"; continue
    if A in hess: continue
    try:
        P, why = gencat.generate(A)
    except Exception as e:
        P, why = None, "generation failed: " + str(e)[:60]
    hess[A] = why
    if P is not None: cat[tuple(float(x) for x in A)] = P
t_cat = time.time() - t0
dummy = np.zeros((Hq, Wq), np.int8)
import os as _os
from common29 import SCR as _SCR
Sy, dom, st = build(W, dummy, H, cont, cat, DELTA, K, MINPIECE, 10 ** 10, BLOCK, disk=_os.path.join(_SCR, f"F_idfree_{W}.i32") if DISK else None)
print(json.dumps(dict(stage="built", versions=int(Sy.nv), pairs=Sy.npairs, pieces=st["pieces_matched"],
                      max_piece_pairs=st["max_piece_pairs"], pieces_over_1e9_pairs=st["pieces_over_1e9_pairs"],
                      pieces_too_many_pairs=st["pieces_too_many_pairs"], seconds=round(time.time() - t0, 1))), flush=True)
lb = real_lower_bound(W, H, Hq, Wq)
cert_info = None
if START == "cert":
    from certlb import burn
    from psys import System as _S
    Sy0 = _S(W, H, Hq, Wq); Sy0.R[:] = True; Sy0.finalize()
    V = cont["V"].copy(); bad = ~np.isfinite(V)
    for _ in range(10):
        if not bad.any(): break
        Pp = np.pad(np.where(bad, np.inf, V), 1, constant_values=np.inf)
        nbmin = np.minimum.reduce([Pp[:-2, 1:-1], Pp[2:, 1:-1], Pp[1:-1, :-2], Pp[1:-1, 2:]])
        fix = bad & np.isfinite(nbmin); V[fix] = nbmin[fix]; bad = ~np.isfinite(V)
    o = np.where(np.isfinite(V.ravel()), np.floor(np.nan_to_num(V.ravel(), posinf=0, neginf=0)), lb).astype(np.int64)
    tc = time.time()
    un0, _, _, rounds, lowered, o = burn(Sy0, o, repair=True)
    assert burn(Sy0, o)[0] == 0          # recurrent => o <= U* (Lemma C): a proved lower bound
    lb = o
    cert_info = dict(repair_rounds=rounds, repair_lowered=lowered, initially_unburnt=un0, cert_seconds=round(time.time() - tc, 1))
t1 = time.time()
print(json.dumps(dict(stage="start ready", cert=cert_info, seconds=round(time.time() - t0, 1))), flush=True)
k, g, it = Sy.solve_c(Sy.kmax(lb), lb, kernel=KERNEL)
G = Sy.G(k, g)
t_solve = time.time() - t1
G2, prounds, plowered = Sy.peel(G)
# ---- only now: the verified identity, for comparison
from common29 import load_identity
eq, U, H_, src = load_identity(W, H)
Uf = U.ravel()
from collections import Counter
res = dict(W=W, H=H, kernel=KERNEL, wall_seconds=round(time.time() - t0, 1), rule=dict(K=K, delta=DELTA, block=BLOCK, minpiece=MINPIECE), start=("floor(u_R)-1" if START == "uR" else "floor(V) repaired to recurrence (Lemma C)"), cert=cert_info,
           continuum_pieces_ge_minpiece=int((cnt >= MINPIECE).sum()), hessians=len(hess),
           hessian_status=Counter(str(v).split(":")[0] for v in hess.values()),
           pieces_with_domain=st["pieces_matched"], max_piece_pairs=st["max_piece_pairs"],
           pieces_over_1e9_pairs=st["pieces_over_1e9_pairs"], maxpairs_cap=10 ** 10, versions=int(Sy.nv), pairs=Sy.npairs, dom_cells=int(dom.sum()),
           free_frac=round(float(Sy.R.mean()), 4), pops=int(it), solve_seconds=round(t_solve, 1), catalogue_seconds=round(t_cat, 1),
           identity_source=src,
           preppeel_wrong_cells=int((G != Uf).sum()), prepeel_max_excess=int((G - Uf).max()), prepeel_min_excess=int((G - Uf).min()),
           start_gap_mean=round(float((Uf - lb).mean()), 1), start_gap_max=int((Uf - lb).max()),
           peel_rounds=prounds, peel_cells_lowered=plowered, postpeel_wrong_cells=int((G2 != Uf).sum()))
print(json.dumps(res))
open("results/idfree_runs.jsonl", "a").write(json.dumps(res) + "\n")
