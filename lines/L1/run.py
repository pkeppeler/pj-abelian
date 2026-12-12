"""Compute a verified H x W identity on the quarter domain from a coarser identity, then measure it.

python lines/L1/run.py W H COARSE Wc Hc [--margin M] [--compare FULL_ID] [--save]
  COARSE: full identity (.raw, .2bit.xz) or a quarter identity written by this script (*.q.2bit.xz).
Writes lines/L1/results/w{W}_h{H}.json and, with --save, lines/L1/data/w{W}_h{H}.q.2bit.xz (quarter identity).
Large intermediates go to $L1_SCRATCH (default: the session scratchpad).
"""
import json
import os
import resource
import sys
import time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from qpipe import qdims, full_from_quarter, quarter_poisson, coarse_density_quarter, solve
from measure import measure
from sandpile.core import load, save_2bit_xz

SCR = os.environ.get("L1_SCRATCH", "/tmp/claude-0/s/854481060143/scratchpad/big")


def load_any(path, W, H):
    if path.endswith(".q.2bit.xz"):
        Wq, Hq = qdims(W, H)
        return full_from_quarter(load(path, Wq, Hq), W, H)
    if path.endswith(".q.raw"):
        Wq, Hq = qdims(W, H)
        return full_from_quarter(np.fromfile(path, np.uint8).reshape(Hq, Wq), W, H)
    return load(path, W, H)


def main():
    a = sys.argv[1:]
    W, H, coarse, Wc, Hc = int(a[0]), int(a[1]), a[2], int(a[3]), int(a[4])
    opt = a[5:]
    margin = float(opt[opt.index("--margin") + 1]) if "--margin" in opt else 0.30 * W
    os.makedirs(SCR, exist_ok=True)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    logf = open(os.path.join(HERE, "results", f"w{W}_h{H}.log"), "a")

    def log(s):
        print(s, flush=True); logf.write(s + "\n"); logf.flush()

    t0 = time.time()
    ec = load_any(coarse, Wc, Hc)
    rho = coarse_density_quarter(ec, W, H)
    del ec
    G = quarter_poisson(rho, W, H).astype(np.float32)  # float32 halves memory; abs error ~ |G| * 6e-8 << margin
    del rho
    tg = time.time() - t0
    log(f"guess for {W}x{H} from {Wc}x{Hc} ready in {tg:.0f}s")
    prefix = os.path.join(SCR, f"w{W}_h{H}")
    eq, Uq, info = solve(W, H, G, prefix, margin, log=log)
    mx, mn, sm = -np.inf, np.inf, 0.0
    for r0 in range(0, G.shape[0], 512):
        d = G[r0:r0 + 512].astype(np.float64) - Uq[r0:r0 + 512]
        mx, mn, sm = max(mx, d.max()), min(mn, d.min()), sm + d.sum()
    info.update(guess_seconds=tg, guess_err_max=float(mx), guess_err_mean=float(sm / G.size), guess_err_min=float(mn))
    del d, G
    if "--compare" in opt:
        f = opt[opt.index("--compare") + 1]
        ref = load(f, W, H)
        same = bool(np.array_equal(full_from_quarter(eq, W, H), ref))
        info["matches_reference"] = same
        log(f"cell-for-cell vs {f}: {'IDENTICAL' if same else 'DIFFERENT'}")
    if "--save" in opt:
        os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
        save_2bit_xz(eq, os.path.join(HERE, "data", f"w{W}_h{H}.q.2bit.xz"))
    tm = time.time()
    m = measure(eq, Uq, W, H)
    info["measure_seconds"] = time.time() - tm
    info["total_seconds"] = time.time() - t0
    info["maxrss_self_MB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    info["maxrss_children_MB"] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024
    m["run"] = info
    m["coarse"] = [Wc, Hc]
    json.dump(m, open(os.path.join(HERE, "results", f"w{W}_h{H}.json"), "w"), indent=1)
    log(json.dumps({k: v for k, v in m.items() if k != "pieces"}))
    if os.path.exists(prefix + ".U.int64") and "--keepU" not in opt:
        os.unlink(prefix + ".U.int64")


if __name__ == "__main__":
    main()
