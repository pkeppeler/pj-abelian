"""Tables for tasks 1-2 from the detection outputs (det_*.json, map_*.npz in L18_WORK).
Writes data/detect_summary.json (small) and prints markdown tables."""
import os, sys, json, glob
import numpy as np
from scipy.ndimage import label, distance_transform_edt, binary_dilation
HERE = os.path.dirname(os.path.abspath(__file__))
work = os.environ.get("L18_WORK", ".")
FOUND = 0.5   # piece found: >= half of its predicted patch interior carries its exact formula


def summarise(path):
    r = json.load(open(path))
    W = r["W"]; L = W + 1
    ps = [p for p in r["pieces"] if p["gen"] > 0]
    for p in ps:
        p["found"] = bool(p.get("tested")) and (p.get("frac_pred") or 0) >= FOUND and not np.isnan(p.get("frac_pred") or 0)
        p["rho"] = p["size"] / p["pmax"]
    f = [p for p in ps if p["found"]]
    out = dict(W=W, gap=r["gap"], side=r["side"], region_cells=r["region_cells"], residue_cells=r["residue_cells"],
               residue_frac=r["residue_cells"] / r["region_cells"], n_pieces=len(ps), n_tested=sum(p.get("tested", False) for p in ps),
               n_found=len(f))
    if f:
        out["max_gen_found"] = max(p["gen"] for p in f)
        out["max_bend_found"] = max(p["bend"] for p in f)
        out["min_size_found"] = min(p["size"] for p in f)
        out["min_rho_found"] = min(p["rho"] for p in f)
        out["offset_cells_median"] = float(np.nanmedian([p["offset_cells"] for p in f]))
        out["offset_cells_q90"] = float(np.nanquantile([p["offset_cells"] for p in f], 0.9))
        out["inside_median"] = float(np.nanmedian([p["inside"] for p in f]))
        out["fracpred_median"] = float(np.nanmedian([p["frac_pred"] for p in f]))
    # found fraction by rho bins and by generation
    bins = [0.5, 1, 1.5, 2, 2.5, 3, 4, 6, 10, 1e9]
    out["by_rho"] = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        s = [p for p in ps if p.get("tested") and lo <= p["rho"] < hi]
        if s: out["by_rho"].append([lo, hi, len(s), sum(p["found"] for p in s)])
    out["by_gen"] = []
    for g in range(1, max(p["gen"] for p in ps) + 1):
        s = [p for p in ps if p["gen"] == g]
        out["by_gen"].append([g, len(s), sum(p.get("tested", False) for p in s), sum(p["found"] for p in s)])
    # continuum predictions of the unfilled fraction (patch areas in L^2 units -> cells via L^2)
    AR = r["region_cells"]
    def unfilled(sel): return 1 - sum(p["parea"] for p in ps if sel(p)) / AR
    out["cont_unfilled_size_ge_4cells"] = unfilled(lambda p: p["size"] >= 4)
    for c in (2, 3):
        out[f"cont_unfilled_rho_ge_{c}"] = unfilled(lambda p: p["rho"] >= c)
    out["cont_unfilled_found"] = unfilled(lambda p: p["found"])
    # residue structure from the map
    mp = path.replace("det_", "map_").replace(".json", ".npz")
    if os.path.exists(mp):
        m = np.load(mp); inR = m["inR"]; own = m["owner"]; res = inR & (own < 0)
        lab, n = label(res)
        sizes = np.bincount(lab.ravel())[1:]
        dt = distance_transform_edt(res)
        out["residue_components"] = int(n)
        out["residue_comp_size_q50_q90_max"] = [float(np.quantile(sizes, 0.5)), float(np.quantile(sizes, 0.9)), int(sizes.max())] if n else None
        out["residue_thickness_q50_q90_max"] = [float(np.quantile(dt[res], 0.5)), float(np.quantile(dt[res], 0.9)), float(dt.max())] if n else None
        # residue cells inside predicted outlines of unresolved (not found) pieces: needs outlines -> approximated by
        # the share of residue within 2 cells of a found patch (boundary residue) vs farther away
        cov = own >= 0
        near = binary_dilation(cov, iterations=2)
        out["residue_within2_of_patch_frac"] = float((res & near).sum() / max(res.sum(), 1))
        out["overlap_cells_frac"] = float(((m["nown"] > 1) & inR).sum() / inR.sum())
    return out, ps


def main():
    files = sorted(glob.glob(os.path.join(work, "det_*.json")))
    allout = []
    for fpath in files:
        o, ps = summarise(fpath); allout.append(o)
    allout.sort(key=lambda o: (o["side"], o["gap"], o["W"]))
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    json.dump(allout, open(os.path.join(HERE, "data", "detect_summary.json"), "w"), indent=0)
    print("| gap | W | region cells | residue | cont. unfilled (rho>=2 / >=3 / found) | found/tested | max gen | max bend | min size | min rho | offset med/q90 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for o in allout:
        print(f"| {o['side']}({o['gap'][0]},{o['gap'][1]}) | {o['W']} | {o['region_cells']} | {o['residue_frac']:.4f} | "
              f"{o['cont_unfilled_rho_ge_2']:.4f} / {o['cont_unfilled_rho_ge_3']:.4f} / {o['cont_unfilled_found']:.4f} | {o['n_found']}/{o['n_tested']} | "
              f"{o.get('max_gen_found')} | {o.get('max_bend_found')} | {o.get('min_size_found', 0):.1f} | {o.get('min_rho_found', 0):.2f} | "
              f"{o.get('offset_cells_median', 0):.2f}/{o.get('offset_cells_q90', 0):.2f} |")


if __name__ == "__main__":
    main()
