"""L32: the pre-registered test T/W "on every patch of the class". construct.py tests the largest patch per Hessian;
this runs every record (patch) of the tangency / twin / other kinds, reusing construct.run_one (P(A) cached per A).
Usage: python3 construct_allpatches.py DATA_DIR W [W ...]"""
import sys, os, json
from fractions import Fraction as Fr
from collections import Counter
DATA = sys.argv[1]; WS = [int(w) for w in sys.argv[2:]]
sys.argv = [sys.argv[0], DATA, "1"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C
for W in WS:
    recs = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))["pieces"]
    tot = sum(r["cells_owned"] for r in recs); st = Counter(); cells = Counter(); multi = Counter()
    byA = Counter(tuple(r["A"]) for r in recs)
    for r in sorted(recs, key=lambda r: -r["cells_owned"]):
        A = tuple(Fr(x) for x in r["A"]); k = C.kind_of(A)
        if k not in ("tangency", "twin", "other"): continue
        _, T, Es, div, ok, _ = C.run_one(r)
        st[(k, ok)] += 1; cells[(k, ok)] += r["cells_owned"]
        if byA[tuple(r["A"])] > 1: multi[(k, ok)] += 1
        if not ok or byA[tuple(r["A"])] > 1:
            print("W=%d %-8s id=%d A=(%s,%s,%s) cells=%d patches_of_A=%d -> %s" % (W, k, r["id"], *map(str, A), r["cells_owned"], byA[tuple(r["A"])], "match" if ok else "NOT in P(A)"))
    for k in ("tangency", "twin", "other"):
        n_ok, n_bad = st[(k, True)], st[(k, False)]
        if n_ok + n_bad == 0: continue
        print("W=%d %s: patches %d/%d in P(A); cells %d/%d (%.3f%% / %.3f%% of owned cells); patches of multi-patch Hessians: %d ok, %d not" % (
            W, k, n_ok, n_ok + n_bad, cells[(k, True)], cells[(k, True)] + cells[(k, False)], 100 * cells[(k, True)] / tot,
            100 * (cells[(k, True)] + cells[(k, False)]) / tot, multi[(k, True)], multi[(k, False)]))
print("# done")
