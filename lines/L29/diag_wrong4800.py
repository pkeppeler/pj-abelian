"""Where are the pre-peel wrong cells of the pre-registered W = 4800 certified-start run, and what are they?

The least solution theta* of the piece system is unique (Corollary 5), and Kleene iteration from ANY lower bound of
theta* reaches it (Theorem 4). U* (with constants c_v = max_D(U* - F_v)) is such a lower bound (Lemma 2 argument).
So this script rebuilds exactly the idfree.py system (same rule K = 3, delta = 3, block = 32, minpiece = W/3, same
generated catalogue), starts from U*, and reaches the same theta*. CHECK: the wrong-cell count must equal the
pre-registered run's 42,358 (results/idfree_runs.jsonl). This is a DIAGNOSTIC: it reads the identity before the
solve, so it is not an identity-free result.

usage: python diag_wrong4800.py ANNALS_ODO_PY [W]
Writes results/wrong{W}.txt and results/wrong{W}.npz (wrong cells, excess, criterion seeds).
"""
import sys, json, time, os
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from scipy.ndimage import label, distance_transform_edt, binary_dilation
from common29 import qdims, load_identity, find_file, SCR
from cont29 import continuum
import gencat
from exp_cont import build
from prep import segmentation

annals = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 4800
# use the height of the stored verified identity when one exists (7801 is stored at H=11702, not 3W//2)
_f, _Hf = find_file(W); H = _Hf if _f is not None else 3 * W // 2
K, DELTA, BLOCK, MINPIECE = 3.0, 3, 32, W // 3          # = idfree.py's rule
EXPECT = {4800: 42358, 600: 0}.get(W)
t0 = time.time()
Wq, Hq = qdims(W, H)
cont = continuum(W, H); PID = cont["PID"]; pl = cont["plist"]
cnt = np.bincount(PID[PID >= 0].ravel(), minlength=len(pl))
gencat.init(annals, 400)
cat = {}; hess = {}
for pid in np.nonzero(cnt >= MINPIECE)[0]:                 # identical to idfree.py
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
Sy, dom, st = build(W, np.zeros((Hq, Wq), np.int8), H, cont, cat, DELTA, K, MINPIECE, 10 ** 10, BLOCK,
                    disk=os.path.join(SCR, f"F_diag_{W}.i32") if W >= 2000 else None)
print(json.dumps(dict(stage="built", versions=int(Sy.nv), seconds=round(time.time() - t0))), flush=True)

eq, U, H_, src = load_identity(W, H); Uf = U.ravel().astype(np.int64)
k0 = Sy.kmax(Uf)
VG0 = Sy.versions_min(k0)
seeds = ~Sy.R & (VG0 > Uf)                                   # Theorem 3 criterion failures (untouched domain cells)
k, g, it = Sy.solve_c(k0, Uf.copy(), kernel="lsys4")
G = Sy.G(k, g)
ex = G - Uf
wrong = ex != 0
print(json.dumps(dict(stage="solved", wrong=int(wrong.sum()), expect=EXPECT, seeds=int(seeds.sum()), pops=int(it),
                      seconds=round(time.time() - t0))), flush=True)
assert ex.min() >= 0
idx = np.nonzero(wrong)[0]
np.savez_compressed(f"results/wrong{W}.npz", idx=idx.astype(np.int32), excess=ex[idx].astype(np.int8),
                    seeds=np.nonzero(seeds)[0].astype(np.int32))

# ------------------------------------------------------------------ analysis
out = []
def P(*a): out.append(" ".join(str(x) for x in a))
Wm = wrong.reshape(Hq, Wq); Sm = seeds.reshape(Hq, Wq); E = ex.reshape(Hq, Wq); free = Sy.R.reshape(Hq, Wq)
P(f"W = {W}: least solution (from U*, Theorem 4) wrong on {int(Wm.sum())} cells; pre-registered run: {EXPECT}.",
  "MATCH" if EXPECT is None or int(Wm.sum()) == EXPECT else "MISMATCH")
P(f"excess histogram: {dict(sorted(Counter(E[Wm].tolist()).items()))}")
P(f"wrong cells in version domains: {int((Wm & ~free).sum())}, in free cells: {int((Wm & free).sum())}")
P(f"criterion seeds (domain cells no version touches at c_v = max_D(U* - F_v)): {int(Sm.sum())}")

# components
lab, ncomp = label(Wm)
sizes = np.bincount(lab.ravel())[1:]
seedc = np.bincount(lab[Sm], minlength=ncomp + 1)[1:]
maxe = np.zeros(ncomp + 1, np.int64); np.maximum.at(maxe, lab[Wm], E[Wm]); maxe = maxe[1:]
order = np.argsort(-sizes)
P(f"\ncomponents (4-connected): {ncomp}; with a seed: {int((seedc > 0).sum())}; seedless: {int((seedc == 0).sum())} "
  f"(cells in seedless comps: {int(sizes[seedc == 0].sum())})")
if ncomp: P("size quantiles (50/90/99/max):", [int(np.percentile(sizes, q)) for q in (50, 90, 99)], int(sizes.max()))
P("largest 15 components: size, max excess, seeds, bbox (y0,y1,x0,x1), dominant continuum pid")
for c in order[:15]:
    ys, xs = np.nonzero(lab == c + 1)
    pc = Counter(PID[ys, xs].tolist()).most_common(1)[0]
    P(f"  {sizes[c]:6d}  +{maxe[c]:2d}  {seedc[c]:5d}  ({ys.min()},{ys.max()},{xs.min()},{xs.max()})  pid {pc[0]} ({pc[1]})")

# continuum classification
def pclass(m):
    pid = PID[m]
    big = (pid >= 0) & (cnt[np.maximum(pid, 0)] >= MINPIECE)
    small = (pid >= 0) & ~big
    return dict(no_piece=int((pid < 0).sum()), small_piece=int(small.sum()), big_piece=int(big.sum()))
P("\ncontinuum piece class (big = >= minpiece, modelled; small = < minpiece, left free):")
P("  wrong:", pclass(Wm)); P("  seeds:", pclass(Sm)); P("  all cells:", pclass(np.ones_like(Wm)))
# distance to a continuum piece boundary
bnd = np.zeros_like(Wm)
bnd[:-1] |= PID[:-1] != PID[1:]; bnd[1:] |= PID[:-1] != PID[1:]
bnd[:, :-1] |= PID[:, :-1] != PID[:, 1:]; bnd[:, 1:] |= PID[:, :-1] != PID[:, 1:]
dist = distance_transform_edt(~bnd)
bins = [0, 1, 2, 4, 8, 16, 32, 64, 1e9]
def dh(m): return np.histogram(dist[m], bins=bins)[0].tolist()
P(f"\ndistance to nearest continuum piece boundary, bins {bins[:-1]}+:")
P("  wrong:", dh(Wm)); P("  seeds:", dh(Sm)); P("  all:  ", dh(np.ones_like(Wm)))
# distance to the version-domain edge: inside a domain (distance to the nearest free cell) / in the free set
din = distance_transform_edt(~free); dout = distance_transform_edt(free)
P("domain cells: distance to the nearest free cell; free cells: distance to the nearest domain cell; bins", bins[:-1])
P("  wrong in domains:", np.histogram(din[Wm & ~free], bins=bins)[0].tolist())
P("  wrong in free:   ", np.histogram(dout[Wm & free], bins=bins)[0].tolist())
P("  seeds:           ", np.histogram(din[Sm], bins=bins)[0].tolist())
P("  all domain cells:", np.histogram(din[~free], bins=bins)[0].tolist())
P("  all free cells:  ", np.histogram(dout[free], bins=bins)[0].tolist())
# junctions: cells near >= 3 distinct pids within radius 4
def njunc(m, r=4):
    ys, xs = np.nonzero(m); res = []
    for y, x in zip(ys, xs):
        w = PID[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1]
        res.append(len(np.unique(w)))
    return Counter(min(v, 4) for v in res)
P("distinct continuum pids within radius 4 (1 = interior, 2 = edge, 3+ = junction):")
P("  wrong:", dict(sorted(njunc(Wm).items())))
P("  seeds:", dict(sorted(njunc(Sm).items())))
rs = np.random.default_rng(0); samp = np.zeros_like(Wm); samp.ravel()[rs.choice(Wm.size, 20000, replace=False)] = True
P("  random 20000 cells:", dict(sorted(njunc(samp).items())))

# top pieces
P("\ntop 12 big continuum pieces by wrong cells: pid, Hessian, piece cells, wrong, seeds, wrong in its domain/free")
pw = Counter(PID[Wm].tolist()); ps = Counter(PID[Sm].tolist())
for pid, n in pw.most_common(12):
    if pid < 0: P(f"  pid -1 (none): {n}"); continue
    A = tuple(Fr(x).limit_denominator(1000) for x in pl[pid][:3])
    m = (PID == pid) & Wm
    P(f"  {pid:5d}  A=({A[0]},{A[1]},{A[2]})  {cnt[pid]:7d}  {n:6d}  {ps.get(pid, 0):5d}  {int((m & ~free).sum())}/{int((m & free).sum())}"
      + ("" if cnt[pid] >= MINPIECE else "  [small]"))

# true segmentation
sg = segmentation(W); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
psz = np.zeros(len(pats) + 1, np.int64)
for P_ in pats: psz[P_.id] = int(((np.asarray(P_.ys) < Hq) & (np.asarray(P_.xs) < Wq)).sum())
modA = set(tuple(Fr(x).limit_denominator(1000) for x in pl[pid][:3]) for pid in np.nonzero(cnt >= MINPIECE)[0])
def tclass(m):
    o = own[m]; c = Counter()
    for v in o.tolist():
        if v < 0: c["web (no true patch)"] += 1; continue
        P_ = pats[v]; s = psz[v]
        c[("patch>=minpiece" if s >= MINPIECE else "patch<minpiece") + (", A modelled" if tuple(P_.A) in modA else ", A NOT modelled")] += 1
    return dict(c)
P("\ntrue segmentation of U* (seg29, L15) at the cells:")
P("  wrong:", tclass(Wm)); P("  seeds:", tclass(Sm)); P("  random:", tclass(samp))
# seeds: does the true owner's Hessian equal the domain piece's Hessian? (domain leak vs missing version)
ys, xs = np.nonzero(Sm); c = Counter()
for y, x in zip(ys, xs):
    o = own[y, x]; pid = PID[y, x]
    if o < 0: c["owner = web"] += 1; continue
    Ad = tuple(Fr(v).limit_denominator(1000) for v in pl[pid][:3]) if pid >= 0 else None
    c["owner A == domain piece A (missing version: K window / split / pattern)" if tuple(pats[o].A) == Ad
      else "owner A != domain piece A (domain leaks into another true patch)"] += 1
P("\nseed diagnosis:", dict(c))
# distance from wrong cells to nearest seed
ds = distance_transform_edt(~Sm)
P("distance of wrong cells to the nearest seed, bins", bins[:-1], ":", np.histogram(ds[Wm], bins=bins)[0].tolist())
P(f"\nseconds {time.time() - t0:.0f}")
txt = "\n".join(out); print(txt)
open(f"results/wrong{W}.txt", "w").write(txt + "\n")
os.remove(os.path.join(SCR, f"F_diag_{W}.i32")) if W >= 2000 and os.path.exists(os.path.join(SCR, f"F_diag_{W}.i32")) else None
