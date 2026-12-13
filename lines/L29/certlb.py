"""Certified lower bounds (Lemma C, grid form): a candidate o with o <= 0 on the sink is <= U* if it is recurrent,
i.e. Dhar burning on Lap o burns every cell (burncheck.c). Candidates: o_m = floor(V) - m (V = L14's continuum potential;
non-finite cells get floor(u_R) - 1), m = 0, 1, 2, ... No identity is used for the certificate. The identity is loaded
afterwards only to report the gap U* - o.
usage: python certlb.py W [m ...]"""
import sys, os, json, subprocess, tempfile, shutil, time
import numpy as np
from common29 import qdims, SCR
from cont29 import continuum
from psys import System, real_lower_bound

def burn(Sy, G, repair=False):
    here = os.path.dirname(os.path.abspath(__file__)); exe = os.path.join(SCR, "burncheck")
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(os.path.join(here, "burncheck.c")):
        subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, os.path.join(here, "burncheck.c")], check=True)
    d = tempfile.mkdtemp(dir=SCR)
    open(os.path.join(d, "meta.txt"), "w").write(f"{Sy.n}\n")
    Sy.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32")); np.asarray(G, np.int64).tofile(os.path.join(d, "G.i64"))
    subprocess.run([exe, d] + (["repair"] if repair else []), check=True)
    un, mn, mx, rounds, lowered = map(int, open(os.path.join(d, "burn.txt")).read().split())
    Gout = np.fromfile(os.path.join(d, "G.out.i64"), np.int64) if repair else None
    shutil.rmtree(d)
    return un, mn, mx, rounds, lowered, Gout

if __name__ == "__main__":
    W = int(sys.argv[1]); ms = [int(x) for x in sys.argv[2:]] or [0, 1, 2, 4, 8]
    H = 3 * W // 2; Wq, Hq = qdims(W, H)
    Sy = System(W, H, Hq, Wq); Sy.R[:] = True; Sy.finalize()
    V = continuum(W, H)["V"]; uR = real_lower_bound(W, H, Hq, Wq)
    # non-finite V cells (a few uncovered corner cells): fill with the min of finite neighbours (the certificate checks
    # the result anyway; no proof is needed for the candidate itself)
    Vq = V.copy()
    bad = ~np.isfinite(Vq)
    for _ in range(10):
        if not bad.any(): break
        P = np.pad(np.where(bad, np.inf, Vq), 1, constant_values=np.inf)
        nbmin = np.minimum.reduce([P[:-2, 1:-1], P[2:, 1:-1], P[1:-1, :-2], P[1:-1, 2:]])
        fix = bad & np.isfinite(nbmin); Vq[fix] = nbmin[fix]; bad = ~np.isfinite(Vq)
    Vf = np.where(np.isfinite(Vq.ravel()), np.floor(np.nan_to_num(Vq.ravel(), posinf=0, neginf=0)), uR).astype(np.int64)
    from common29 import load_identity
    U = None
    for m in ms:
        o = Vf - m
        t = time.time(); un, mn, mx, _, _, _ = burn(Sy, o)
        un2, _, _, rounds, lowered, o2 = burn(Sy, o, repair=True)
        assert burn(Sy, o2)[0] == 0
        res = dict(W=W, candidate=f"floor(V) - {m}", recurrent=(un == 0), unburnt=un, lap_min=mn, lap_max=mx,
                   repair_rounds=rounds, repair_lowered=lowered, seconds=round(time.time() - t, 1))
        o = o2
        np.save(os.path.join(SCR, f"certlb_{W}_m{m}.npy"), o)
        if U is None: U = load_identity(W, H)[1].ravel()          # only for reporting the gap
        res.update(gap_max=int((U - o).max()), gap_mean=round(float((U - o).mean()), 1), o_above_Ustar_cells=int((o > U).sum()))
        print(json.dumps(res), flush=True)
