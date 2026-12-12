import sys, json
from wallexact import build
from wallfamily import Yq
D = int(sys.argv[1]); out = []
for n in (-1, -2):
    for delta in (0.0, 1e-6, -1e-6, 1e-7, -1e-7, 1e-5, -1e-5):
        fa, fb = dict(Yq(n)), dict(Yq(n + 1)); fa["r"] += delta; fb["r"] += delta
        rec = []; ok = build(fa, fb, 0, D, rec)
        bad = [r for r in rec if r["n"] == 0]
        print("[%d,%d] delta=%+.0e depth %d: consistent=%s nodes %d first-dead %s" % (n, n + 1, delta, D, ok, len(rec), bad[:1] and (bad[0]["c"], "%.1e" % bad[0]["minabs"])), flush=True)
        out.append(dict(n=n, delta=delta, D=D, ok=ok, nodes=len(rec)))
json.dump(out, open("wallwindow_D%d.json" % D, "w"), indent=1)
