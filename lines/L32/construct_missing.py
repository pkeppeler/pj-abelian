"""L32: construct.py on the internally-tangent family (the 6 'circles missing from annals' at 7801, L29 gencat_7801.txt,
plus the curvature-57/2 Hessians): data pattern in P(A)?  Same construction, same match; PREREG_construct.md lists them
as 'reported, run too'.  Usage: python3 construct_missing.py DATA_DIR [GENCAT]
DATA_DIR = lines/L29/data; GENCAT defaults to DATA_DIR/../results/gencat_7801.txt (lines/L29/results)."""
import sys, os, json, math
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C
DATA = sys.argv[1]
GENCAT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(DATA, "..", "results", "gencat_7801.txt")
miss = [tuple(Fr(x) for x in e["A"]) for e in (json.loads(l) for l in open(GENCAT)) if "A" in e and "circle not in annals" in e.get("status", "")]
miss += [(Fr(1, 19), Fr(113, 57), Fr(-24, 19)), (Fr(20, 19), Fr(56, 57), Fr(-24, 19))]
for W in (7801, 4800, 3001):
    recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
    for r in recs:
        A = tuple(Fr(x) for x in r["A"])
        if A not in miss: continue
        A_, T, Es, div, ok, _ = C.run_one(r)
        print("W=%d A=(%s,%s,%s) det=%d cells=%d phases=%d diverge=%d |P|=%d -> %s" % (W, *[str(z) for z in A], T.det, r["cells_owned"], len(Es) + div, div, len(C.distinct(T, Es)), "CONSTRUCTED" if ok else "NOT in P(A)"))
