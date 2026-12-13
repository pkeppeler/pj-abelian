"""Aggregate kinks_*.json (kinks.py) into data/kinks_summary.json: endpoint classes by generation and width."""
import os, json, glob
from collections import Counter, defaultdict
work = os.environ.get("L18_WORK", ".")
by_gen = defaultdict(Counter); by_W = defaultdict(Counter); kinds = Counter(); nk = 0; npieces = 0; nsub = Counter()
bad = []
for f in sorted(glob.glob(os.path.join(work, "kinks_*.json"))):
    tag = os.path.basename(f)[6:-5]
    for r in json.load(open(f)):
        npieces += 1; nsub[r["n_sub"]] += 1
        for k in r["kinks"]:
            nk += 1
            ends = tuple(sorted(e[0] for e in k["ends"]))
            kinds[ends] += 1; by_gen[r["gen"]][ends] += 1; by_W[r["W"]][ends] += 1
            if "boundary" in ends: bad.append(dict(tag=tag, gen=r["gen"], bend=r["bend"], length=k["length"], ends=k["ends"]))
out = dict(pieces=npieces, kinks=nk, n_sub_hist=dict(sorted(nsub.items())),
           end_pairs={" + ".join(k): v for k, v in kinds.most_common()},
           by_gen={g: {" + ".join(k): v for k, v in c.most_common()} for g, c in sorted(by_gen.items())},
           by_W={W: {" + ".join(k): v for k, v in c.most_common()} for W, c in sorted(by_W.items())},
           boundary_examples=bad[:40], n_boundary_kinks=len(bad))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "kinks_summary.json"), "w"), indent=0)
print(json.dumps({k: out[k] for k in ("pieces", "kinks", "n_sub_hist", "end_pairs", "by_gen", "n_boundary_kinks")}, indent=0))
