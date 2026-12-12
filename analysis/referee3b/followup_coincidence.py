"""Referee 3b follow-up: on real nodes, (i) the coincidences used by the new ystrict heptagon pieces hold exactly on
their curves (j = -3: B_R = S(b); j = -2: B = S(b); j = -1: B_L = S(m)) and fail off them; (ii) every real node lies
in exactly one of ystrict's pieces: region j <= -4 (band 0 interior), curves j = -3..3, region j >= 4.
Log: followup_coincidence.log"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("MODEL_DPS", "60")
from model import *
LOG = open(os.path.join(HERE, "followup_coincidence.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n")
stats = {}
pieces = {}
for n in (-1, -2, -3, -4, -7):
    for nd in tree(unit_root(n), 9):
        j = nd.path.count("R") - nd.path.count("L") - (-n - 1)
        L, R = nd.children(); sc = nd.dX + nd.dY
        d = {"BR=Sb": mp.norm(R.octY()[5] - nd.Sb) / sc, "B=Sb": mp.norm(nd.octY()[5] - nd.Sb) / sc,
             "BL=Sm": mp.norm(L.octY()[5] - L.Sb) / sc}
        for k, v in d.items():
            key = (k, j)
            stats[key] = (min(stats.get(key, (mp.inf, 0))[0], v), max(stats.get(key, (0, 0))[1], v))
        piece = "j<=-4" if j <= -4 else ("j>=4" if j >= 4 else f"curve j={j}")
        pieces[piece] = pieces.get(piece, 0) + 1
want = {"BR=Sb": -3, "B=Sb": -2, "BL=Sm": -1}
ok = True
for k, jj in want.items():
    on = stats[(k, jj)]
    off = min(v[0] for (kk, j), v in stats.items() if kk == k and j != jj)
    log(f"{k}: on j = {jj}: max |diff|/(dX+dY) = {mp.nstr(on[1], 3)};  off that curve: min |diff|/(dX+dY) = {mp.nstr(off, 4)}")
    ok &= on[1] < mp.mpf(10)**-40 and off > mp.mpf(10)**-6
log("real nodes per ystrict piece (5 unit intervals, depth 9):", dict(sorted(pieces.items())))
log("every real node has an integer j, hence lies in exactly one piece: yes (j computed from the path, Q checked in check_objects)")
log("RESULT:", "OK" if ok else "FAIL")
