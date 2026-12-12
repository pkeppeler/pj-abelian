"""Re-run measure() on a kept quarter potential: python remeasure.py W H"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from measure import measure
from qpipe import qdims
from run import SCR
W, H = int(sys.argv[1]), int(sys.argv[2]); Wq, Hq = qdims(W, H)
Uq = np.fromfile(os.path.join(SCR, f"w{W}_h{H}.U.int64"), np.int64).reshape(Hq, Wq)
eq = np.fromfile(os.path.join(SCR, f"w{W}_h{H}.raw"), np.uint8).reshape(Hq, Wq)
m = measure(eq, Uq, W, H)
f = os.path.join(HERE, "results", f"w{W}_h{H}.json")
old = json.load(open(f)) if os.path.exists(f) else {}
for k in ("run", "coarse"):
    if k in old: m[k] = old[k]
json.dump(m, open(f, "w"), indent=1)
print(json.dumps({k: v for k, v in m.items() if k not in ("run", "centre_profile")}, indent=0))
