"""R23 (referee_24 sec. 11): copy of lines/L29/gen_catalog.py at 1a2f614 with referee tests appended (after the
original code, which is unchanged). Run from lines/L29 (cwd) so its imports resolve.
Original docstring follows.
Pattern catalogue from LPS's construction (L23's annals_odo.py, read-only) instead of from a computed identity.
For every Hessian of a data catalogue (segmentation of a verified identity): map A = (U_XX, U_YY, U_XY) to its circle
(curvature c0 = 1/(a+b-2), c0 * centre = c0 (a-b, 2c)); reduce the vertical period (c -> c - k); build the circle's
odometer with annals_odo (Def. 9.3 + global_check, whose own checks must pass); compare its sandpile Laplacian pattern
(Lap g + 2) on Z^2 / Lambda with the data pattern (Lap of the catalogue's integer function), up to a signed
permutation S of the axes and a translation. The orientation must be common to all Hessians.
usage: python gen_catalog.py W ANNALS_ODO_PY [K]
"""
import sys, os, json, importlib.util, itertools, time
sys.path.insert(0, os.getcwd())
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from common29 import load_identity
from prep import segmentation
from exp_cont import catalogue
from catalog import Canon

W = int(sys.argv[1]); K = int(sys.argv[3]) if len(sys.argv) > 3 else 200
spec = importlib.util.spec_from_file_location("ao", sys.argv[2]); ao = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]; spec.loader.exec_module(ao)
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
cells_by_A = Counter()
for P in pats: cells_by_A[tuple(P.A)] += int((own == P.id).sum())
tot = sum(cells_by_A.values())
cat = {}
for P in sorted(pats, key=lambda P: -len(P.ys)): cat.setdefault(tuple(P.A), P)

t_start = time.time()
quads = ao.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = ao.unit_quad(C)
        return units[C]
    return quads[C]
built = {}
stats = Counter()
def odo(C):
    """(lap dict on T0 vertices + neighbourhood reps, lattice vs) for circle C, building parents first."""
    if C in built: return built[C]
    q = quads[C]
    for Pc in q.P:
        if Pc[0] > 1: odo(Pc)
    ao.build(q, get, stats)
    fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
    lap, g = ao.global_check(q, stats, fd)
    vs, as_ = ao.vi0(q)
    built[C] = (lap, vs)
    return built[C]
keys = {}
for C in quads: keys.setdefault((C[0], C[1][0]), []).append(C)

S8 = [((sx, 0), (0, sy)) for sx in (1, -1) for sy in (1, -1)] + [((0, sx), (sy, 0)) for sx in (1, -1) for sy in (1, -1)]
def data_pattern(P):
    Cn = Canon(P); a, b, d = P.lat
    def e(x, y):   # sandpile Laplacian of F0 at absolute (X, Y)
        X = np.array([x, x + 1, x - 1, x, x]); Y = np.array([y, y, y, y + 1, y - 1])
        v = Cn(X, Y); return int(v[1] + v[2] + v[3] + v[4] - 4 * v[0])
    return e
rows = []; orient_votes = Counter()
for A, P in sorted(cat.items(), key=lambda kv: -cells_by_A[kv[0]]):
    a, b, c = A; r = a + b - 2
    row = dict(A=[str(x) for x in A], cells=cells_by_A[A])
    if r <= 0 or (1 / r).denominator != 1:
        row["kind"] = "band (2,0,0)" if A == (2, 0, 0) else ("tangency point (radius 0)" if r == 0 else "other (not a circle)")
        rows.append(row); continue
    c0 = int(1 / r); w1 = c0 * (a - b); w2 = c0 * 2 * c
    row["curvature"] = c0
    if c0 == 1:
        row["kind"] = "unit circle (integer Hessian)"; rows.append(row); continue   # odometer = quadratic + integer xy
    if c0 > K: row["kind"] = f"circle beyond K={K}"; rows.append(row); continue
    if w1.denominator != 1 or w2.denominator != 1: row["kind"] = "non-integral circle data"; rows.append(row); continue
    cands = [C for C in keys.get((c0, int(w1)), []) if (C[1][1] - int(w2)) % (2 * c0) == 0]
    row["via_transpose"] = False
    if not cands:   # annals enumerates one side (x1 > 0); X <-> Y maps (a, b, c) to (b, a, c), i.e. w1 -> -w1
        cands = [C for C in keys.get((c0, -int(w1)), []) if (C[1][1] - int(w2)) % (2 * c0) == 0]
        row["via_transpose"] = True
    if not cands: row["kind"] = "circle not found in annals enumeration"; rows.append(row); continue
    C = cands[0]; row["circle"] = [C[0], list(C[1])]; row["xy_shift_k"] = (int(w2) - C[1][1]) // (2 * c0)
    try:
        lap, vs = odo(C)
    except ao.Fail as e:
        row["kind"] = "annals check failed: " + str(e.args[0])[:80]; rows.append(row); continue
    det = vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0]
    def key(x):
        a_ = Fr(x[0] * vs[1][1] - x[1] * vs[1][0], det); b_ = Fr(vs[0][0] * x[1] - vs[0][1] * x[0], det)
        return (a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator))
    gpat = {}
    for x, v in lap.items(): gpat[key(x)] = v + 2
    e = data_pattern(P)
    # fundamental domain of data lattice: c0 cells in the HNF box
    la, lb_, ld = P.lat
    pts = [(1 + j, 1 + i) for i in range(la) for j in range(ld)]
    dvals = [e(x, y) for (x, y) in pts]
    found = []
    for si, Sm in enumerate(S8):
        for t in list(lap.keys())[:]:
            ok = True
            for (x, y), dv in zip(pts, dvals):
                X = (Sm[0][0] * x + Sm[0][1] * y + t[0], Sm[1][0] * x + Sm[1][1] * y + t[1])
                if gpat.get(key(X)) != dv: ok = False; break
            if ok: found.append(si); break
    row["kind"] = "circle"; row["match_orientations"] = found
    for si in found: orient_votes[si] += 1
    rows.append(row)
circle_rows = [r for r in rows if r.get("kind") == "circle"]
SW = {0: 4, 1: 5, 2: 6, 3: 7, 4: 0, 5: 1, 6: 2, 7: 3}   # S -> S . swap(X <-> Y) (S8 order above)
def norm(r): return [SW[si] if r["via_transpose"] else si for si in r["match_orientations"]]
common = [si for si in range(8) if all(si in norm(r) for r in circle_rows)]
summary = dict(W=W, K=K, catalogue_hessians=len(rows), patch_cells=tot,
               circle_hessians=len(circle_rows), circle_matched=sum(1 for r in circle_rows if r["match_orientations"]),
               common_orientations=[S8[i] for i in common],
               cells_by_kind={k: sum(r["cells"] for r in rows if r.get("kind") == k) for k in sorted({r.get("kind") for r in rows})},
               seconds=round(time.time() - t_start, 1))
print(json.dumps(summary))
print("circle rows:", json.dumps([dict(A=r["A"], c0=r["curvature"], transpose=r["via_transpose"], orient=r["match_orientations"]) for r in circle_rows]))
for r in rows:
    if r.get("kind") != "circle" or not r["match_orientations"]: print(json.dumps(r))


# ============================ referee tests (R23) ============================
import random
rng = random.Random(24)
def match_search(dv_list, gp, key_, lap_keys, orients=range(8)):
    """original search: orientations x translations t in lap_keys; returns list of matching orientation indices."""
    out = []
    for si in orients:
        Sm = S8[si]
        for t in lap_keys:
            ok = True
            for (x, y), dv in zip(pts_g, dv_list):
                X = (Sm[0][0] * x + Sm[0][1] * y + t[0], Sm[1][0] * x + Sm[1][1] * y + t[1])
                if gp.get(key_(X)) != dv: ok = False; break
            if ok: out.append(si); break
    return out
ref = []
for r in circle_rows:
    A = tuple(Fr(x) for x in r["A"]); P = cat[A]; C = tuple([r["circle"][0], tuple(r["circle"][1])])
    lap, vs = built[C]
    det = vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0]
    def key(x, vs=vs, det=det):
        a_ = Fr(x[0] * vs[1][1] - x[1] * vs[1][0], det); b_ = Fr(vs[0][0] * x[1] - vs[0][1] * x[0], det)
        return (a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator))
    gpat = {}
    for x, v in lap.items(): gpat[key(x)] = v + 2
    e = data_pattern(P); la, lb_, ld = P.lat
    pts_g = [(1 + j, 1 + i) for i in range(la) for j in range(ld)]
    dv = [e(x, y) for (x, y) in pts_g]
    keys_l = list(lap.keys())
    o = dict(A=r["A"], c0=r["curvature"], transpose=r["via_transpose"], residues_gen=len(gpat), fd_size=len(pts_g),
             multiset=dict(sorted(Counter(dv).items())))
    # (i) forced: values take two levels with exactly one cell at the minority level -> pattern fixed by the lattice
    cnt = Counter(dv); o["forced_by_lattice"] = len(cnt) <= 2 and min(cnt.values()) == 1
    # (ii) extended check: compare on a 3x3 block of data periods in the found orientation (identity or its transpose)
    si = 4 if r["via_transpose"] else 0
    Sm = S8[si]; tfound = None
    for t in keys_l:
        if all(gpat.get(key((Sm[0][0]*x + Sm[0][1]*y + t[0], Sm[1][0]*x + Sm[1][1]*y + t[1]))) == d for (x, y), d in zip(pts_g, dv)):
            tfound = t; break
    big_ok = tfound is not None
    if tfound is not None:
        for y in range(1, 3 * la * ld + 1):
            for x in range(1, 3 * la * ld + 1):
                X = (Sm[0][0]*x + Sm[0][1]*y + tfound[0], Sm[1][0]*x + Sm[1][1]*y + tfound[1])
                if gpat.get(key(X)) != e(x, y): big_ok = False; break
            if not big_ok: break
    o["window_3periods_ok"] = big_ok
    # (iii) mutants: change one generated residue's value (+1, and -1) -> must not match in any orientation
    mut_fail = 0; mut_tried = 0
    for kk in list(gpat.keys())[:6]:
        for dlt in (1, -1):
            gm = dict(gpat); gm[kk] = gm[kk] + dlt; mut_tried += 1
            if not match_search(dv, gm, key, keys_l): mut_fail += 1
    o["mutants_rejected"] = f"{mut_fail}/{mut_tried}"
    # (iv) null: random permutations of the data values over the fundamental domain (same multiset, same lattice)
    hits = 0; N = 200
    for _ in range(N):
        sh = dv[:]; rng.shuffle(sh)
        if match_search(sh, gpat, key, keys_l): hits += 1
    o["null_shuffle_match_rate"] = round(hits / N, 3)
    ref.append(o)
print("REFEREE:")
for o in ref: print(json.dumps(o))
