"""R-generated versions (L31's local laws R1'/R2', lines/L31/rgen.py) in place of the K window, for the wall Farey
pieces at W = 600.
Children: side wall (2, 1/4, -1/2) with parents P0 = (2,1,0) and P1 = (2,1,-1); (2, 1/9, -1/3) with parents P0 and
(2, 1/4, -1/2); top wall (1/4, 2, -1/2) with parents Y0 = (1,2,0) and Y1 = (1,2,-1); (1/4, 2, -3/2) with Y1 and
Y2 = (1,2,-2).
Parent versions = every version of the parent Hessian in data/w600_pieces.json, i.e. the least solution's own output
(no identity data). For every pair of parent versions, rgen gives all rational (beta, gamma) solutions (up to 4). No
branch rule is applied: minimality chooses. The child's version set becomes {generated betas} with free constants,
replacing the (2K+1)^2 x curvature window. Then Theorem 3's criterion and the sub-patch score are evaluated as in
crit_stream (U* is used for scoring only).
usage: python rgen_mode.py RGEN_PY   (lines/L31/rgen.py from the orchestrator branch; needs sympy)
"""
import sys, json, importlib.util, itertools, time
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity
from prep import segmentation
from cont29 import continuum
from exp_cont import catalogue, match
from catalog import Canon

spec = importlib.util.spec_from_file_location("rgen", sys.argv[1]); rg = importlib.util.module_from_spec(spec); spec.loader.exec_module(rg)
W = 600; delta = 3; K = 2.0; L_ = W + 1
eq, U, H, src = load_identity(W); Hq, Wq = U.shape; Uf = U.ravel()
sg = segmentation(W); pats = sg["pats"]; cat = catalogue(pats)
c = continuum(W, H); PID = c["PID"]; pl = c["plist"]
recs = json.load(open("data/w600_pieces.json"))["pieces"]
F = lambda s: tuple(Fr(x) for x in s.split(","))
fam = {F("2,1/4,-1/2"): (F("2,1,0"), F("2,1,-1"), "side"), F("2,1/9,-1/3"): (F("2,1,0"), F("2,1/4,-1/2"), "side"),
       F("1/4,2,-1/2"): (F("1,2,0"), F("1,2,-1"), "top"), F("1/4,2,-3/2"): (F("1,2,-1"), F("1,2,-2"), "top")}
def vers(A):
    return [dict(A=r["A"], beta=r["beta"], gamma=r["gamma"], o=min(Fr(v) for v in r["p"].values())) for r in recs if tuple(Fr(x) for x in r["A"]) == A]
truth = {}
for P in pats:
    q = (P.ys < Hq) & (P.xs < Wq)
    if q.sum() >= 20: truth.setdefault(tuple(P.A), []).append((tuple(P.beta), P.ys[q].astype(np.int64) * Wq + P.xs[q]))
out = []
for child, (pA, pB, wall) in fam.items():
    t0 = time.time()
    Pc = match(cat, tuple(float(x) for x in child))
    if Pc is None: out.append(dict(child=[str(x) for x in child], note="no pattern")); continue
    child_o = min(Pc.p.values())
    gen = set(); ncalls = 0
    for v1, v2 in itertools.product(vers(pA), vers(pB)):
        try:
            cs = rg.generate_versions(tuple(str(x) for x in child), [v1, v2], child_o=child_o, walls=(wall,)); ncalls += 1
        except Exception as e:
            continue
        for cnd in cs: gen.add(cnd["beta"])
    # domain(s): continuum pieces with this Hessian, eroded
    pids = [i for i, p in enumerate(pl) if max(abs(p[0] - float(child[0])), abs(p[1] - float(child[1])), abs(p[2] - float(child[2]))) < 1e-9]
    Cn = Canon(Pc)
    row = dict(child=[str(x) for x in child], parent_pairs=ncalls, generated_betas=len(gen), true_betas=[[str(b) for b in tb] for tb, _ in truth.get(child, [])])
    row["true_in_generated"] = [tb in gen for tb, _ in truth.get(child, [])]
    for pid in pids:
        m = binary_erosion(PID == pid, iterations=delta)
        if m.sum() < 20: continue
        ys, xs = np.nonzero(m); cells = ys * Wq + xs; Ud = Uf[cells]
        p = pl[pid]; bc = (Fr(L_ * p[3]).limit_denominator(10 ** 6), Fr(L_ * p[4]).limit_denominator(10 ** 6))
        win = Cn.versions([bc], K)
        gv = [t for t in Cn.versions(sorted(gen), 0) if (t[4], t[5]) in gen]
        for nm, vl in (("window", win), ("generated", gv)):
            Emin = np.full(len(cells), np.int64(1) << 60); det = set()
            for (tx, ty, mx, my, bx, by) in vl:
                Fv = Cn.eval_version(xs + 1, ys + 1, tx, ty, mx, my); cv = np.max(Ud - Fv); val = Fv + cv
                Emin = np.minimum(Emin, val)
                for tb, tc in truth.get(child, []):
                    if (bx, by) == tb and np.intersect1d(cells[val == Ud], tc).size: det.add(tb)
            row[f"{nm}:versions"] = len(vl); row[f"{nm}:criterion_fail_cells"] = int((Emin != Ud).sum())
            row[f"{nm}:subpatches_determined"] = len(det)
        row["domain_cells"] = int(m.sum())
    row["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(row), flush=True); out.append(row)
