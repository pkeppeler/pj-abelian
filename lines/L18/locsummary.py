"""Collect locality runs (loc_*.json in L18_WORK) into data/locality_summary.json and print a table."""
import os, json, glob
work = os.environ.get("L18_WORK", ".")
rows = []
for f in sorted(glob.glob(os.path.join(work, "loc_*.json"))):
    r = json.load(open(f))
    if "formula_e_wrong_frac" not in r: continue
    rows.append({k: r.get(k) for k in ["W", "gap", "side", "path", "erode", "cells", "layer", "size_cells",
                                         "exact_e_wrong", "formula_layer_mismatch", "formula_e_wrong_frac",
                                         "formula_e_wrong_within10", "contaffine_e_wrong_frac", "continuum_e_wrong_frac",
                                         "contaffine_layer_mismatch", "continuum_layer_mismatch"]})
    rows[-1]["erode"] = rows[-1]["erode"] or 0
rows.sort(key=lambda r: (r["side"], r["gap"], r["path"], r["W"], r["erode"]))
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "locality_summary.json"), "w"), indent=0)
print("| region | W | layer offset | cells | layer mismatches (formula) | e wrong: formula | per-piece affine continuum | continuum + 1 const | exact |")
print("|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r['side']}({r['gap'][0]},{r['gap'][1]}) {r['path'] or 'root'} | {r['W']} | {-r['erode']} | {r['cells']} | {r['formula_layer_mismatch']} | "
          f"{r['formula_e_wrong_frac']:.4f} | {r['contaffine_e_wrong_frac']:.3f} | {r['continuum_e_wrong_frac']:.3f} | {r['exact_e_wrong']} |")
