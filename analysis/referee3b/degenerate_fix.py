"""Referee 3b, degenerate-fan audit, part (c): the proposed fix, run.

On each of ystrict_proof.py's real pieces (j < -3 region, curves j = -3..3 with the heptagons on j = -3, -2, -1,
region j >= 4), choose for each container (P, L, R) a fan that passes
  * ystrict's validity test (three-arc winding test, >= 0, closed), and
  * NEW, strict on the real piece (Cert2.positive, with the piece's open edges): every fan-triangle orientation > 0
    and the exterior-wedge orientation > 0.
The strict test makes every fan triangle non-degenerate (no vertex at the centre, no collinear triple, every sector
and the exterior wedge strictly between 0 and 180 deg) at every real node.
Then re-certify yside_hex_proof.py's Lemma Y (ii) containment and (iii) disjointness ON THE REAL PIECES with those
fans (yside_hex certifies them on 16 bands whose boundaries include the real curves j = -3, -2, -1, where its chosen
fan centres coincide with another vertex: see degenerate_fans.log), and report whether the fans equal the ones
ystrict_proof.py used for S1-S4 (if so, its S1-S4 certificates are certificates with non-degenerate fans).
Usage: python degenerate_fix.py <sandbox copy of lines/L11 at b1cd802>    Log: degenerate_fix.log
"""
import os, sys, time
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
SBX = os.path.abspath(sys.argv[1])
LOG = open(os.path.join(HERE, "degenerate_fix.log"), "w")
BAD = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
def rep(ok, msg):
    log(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: BAD.append(msg)
T0 = time.time()
src = open(os.path.join(SBX, "ystrict_proof.py")).read()
ys_log = open(os.path.join(SBX, "ystrict_proof.log")).read()
g = {"__file__": os.path.join(SBX, "ystrict_proof.py"), "__name__": "prefix"}
os.chdir(SBX); sys.path.insert(0, SBX)
exec(compile(src[:src.index("TOT = 0")], "ystrict_prefix", "exec"), g)
log(f"ystrict prefix loaded [{time.time() - T0:.0f}s]")
ACTIVE, DROP, CUR, NAMES, HOM = g["ACTIVE"], g["DROP"], g["CUR"], g["NAMES"], g["HOM"]
verts, fan, tests_valid, splits = g["verts"], g["fan"], g["tests_valid"], g["splits"]
certify_relation, certify_strict, margin = g["certify_relation"], g["certify_strict"], g["margin"]
region_list, cands_region, cands_region_lines = g["region_list"], g["cands_region"], g["cands_region_lines"]
cands_tri, cands_lines, TRI_T = g["cands_tri"], g["cands_lines"], g["TRI_T"]
band_poly, red, NB = g["band_poly"], g["red"], g["NB"]
# ystrict's own choices, from its committed log (read before the prefix exec truncates it)
import re
YS = {}
for m in re.finditer(r"\[(.*?) (\d+)\] ([PLR]): fan from (\S+) valid", ys_log):
    YS[(int(m.group(2)), m.group(3))] = m.group(4)
NREL = 0
for (k, kind) in ACTIVE:
    tb = time.time()
    open_edges = {("s", 0), ("s", 1)}
    if k == 0: open_edges |= {("w", 0), ("w", 1)}
    CUR.clear()
    if k in DROP:
        key_, dv, cv = DROP[k]
        Xd = band_poly(HOM[dv][0] * HOM[cv][2] - HOM[cv][0] * HOM[dv][2], k)
        Yd = band_poly(HOM[dv][1] * HOM[cv][2] - HOM[cv][1] * HOM[dv][2], k)
        rep(red(Xd).is_zero() and red(Yd).is_zero(), f"[{kind}] {dv} = {cv} exactly: container {key_} is a heptagon")
        CUR[key_] = [x for x in NAMES[key_] if x != dv]
    if k == NB - 1: open_edges.add(("w", 1))
    open_edges = frozenset(open_edges)
    fans = {}
    for key in "PLR":
        nv_ = len(verts(key))
        opts = sorted([(margin(tests_valid(*fan(key, c), pair), k), c, pair) for c in range(nv_)
                       for pair in range(len(splits(nv_ - 2)))], reverse=True)
        # try ystrict's own centre first
        own = YS.get((k, key))
        opts.sort(key=lambda o: (verts(key)[o[1]] != own, -o[0]))
        best = None
        for (mg, c, pair) in opts[:16]:
            if certify_relation([tests_valid(*fan(key, c), pair)], k) is None: continue
            v_, Vs_ = fan(key, c)
            strict = [("o", v_, Vs_[i], Vs_[i + 1], 1) for i in range(len(Vs_) - 1)] + [("o", v_, Vs_[-1], Vs_[0], 1)]
            if certify_strict([(strict, [])], k, open_edges) is not None:
                best = c; break
        rep(best is not None, f"[{kind}] {key}: fan from {verts(key)[best] if best is not None else '-'}: three-arc valid, "
            f"every fan triangle and the exterior wedge STRICTLY non-degenerate on the real piece"
            + ("" if best is None else f" ({'same centre as ystrict' if verts(key)[best] == own else 'ystrict used ' + str(own)})"))
        if best is not None: fans[key] = fan(key, best)
    if len(fans) < 3: continue
    nfail0 = len(BAD)
    vP, VsP = fans["P"]; regs = region_list(vP, VsP)
    pieces = {"L": [(fans["L"][0], fans["L"][1][i], fans["L"][1][i + 1]) for i in range(len(fans["L"][1]) - 1)],
              "R": [(fans["R"][0], fans["R"][1][i], fans["R"][1][i + 1]) for i in range(len(fans["R"][1]) - 1)],
              "T": [tuple(TRI_T)]}
    for nm, tris in pieces.items():
        for i, tau in enumerate(tris):
            for j, reg in enumerate(regs):
                res = certify_relation(cands_region(tau, reg), k) or certify_relation(cands_region_lines(tau, reg), k)
                NREL += 1
                if res is None: rep(False, f"[{kind}] {nm} piece {i} vs complement region {j} of U_P")
    for (n1, A1), (n2, A2) in ((("T", pieces["T"]), ("L", pieces["L"])), (("T", pieces["T"]), ("R", pieces["R"])),
                               (("L", pieces["L"]), ("R", pieces["R"]))):
        for i, x in enumerate(A1):
            for j, y in enumerate(A2):
                res = certify_relation(cands_tri(x, y), k) or certify_relation(cands_lines(x, y), k)
                NREL += 1
                if res is None: rep(False, f"[{kind}] {n1}{i} vs {n2}{j} not separated")
    if len(BAD) == nfail0:
        log(f"  ok   [{kind}] Lemma Y (ii) containment and (iii) disjointness re-certified with these fans [{time.time() - tb:.0f}s]")
log(f"{NREL} containment/disjointness relations on the real pieces")
log(f"RESULT: {'ALL CHECKS PASSED' if not BAD else str(len(BAD)) + ' FAILED'} [{time.time() - T0:.0f}s]")
