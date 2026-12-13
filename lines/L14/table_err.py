"""results/errdist_*.json -> results/errdist_table.md ((U_exact - V)/L by region kind)."""
import json, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(HERE, "results", "errdist_*.json"))):
    if "oldwalls" in f: continue
    d = json.load(open(f)); rows.append(d)
rows.sort(key=lambda d: d["W"])
kinds = ["band", "intP", "intY", "fordP", "fordY", "fillP", "fillY", "seamgap", "wall", "wallfill", "wallgap"]
out = ["# (U_exact - V)/L by region (L = W + 1), quarter domain, evaluator params d=6 D=4 WD=4+adaptive(1e-3) NL=12, fills to W/1200 cells", ""]
out.append("| W | coverage | " + " | ".join(kinds) + " |"); out.append("|---" * (len(kinds) + 2) + "|")
for d in rows:
    cells = []
    for k in kinds:
        s = d["kinds"].get(k)
        cells.append("%.3f / %.3f / %.3f (%.3f)" % (s["min"], s["mean"], s["max"], s["frac"]) if s else "-")
    out.append("| %d | %.6f | %s |" % (d["W"], d["coverage"], " | ".join(cells)))
out += ["", "Each cell: min / mean / max of (U - V)/L over the region (area fraction of the quarter in brackets)."]
open(os.path.join(HERE, "results", "errdist_table.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
