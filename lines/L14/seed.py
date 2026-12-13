"""Continuum-seeded exact identity (line L14).

U0 = floor(V + corr) - margin, with V = W^2 u* on the lattice from ueval (L = W + 1 scaling, LPS fills), except on the
band rows (V == band there, an exact lower bound U* >= x(x - L), so U0 = band with no margin).  Then qidc (checkpointing
copy of L1's qid) stabilises Lap(U0) and runs the burning test.  A PASS proves the result is the identity whatever U0 is.

usage: python seed.py W [--margin M] [--corr R.npy:scale] [--fill F] [--save DIR] [--tag T] [--compare ref.q.2bit.xz]
Writes a JSON line to results/seed_runs.jsonl (timings, toppling counts, margin, error stats when U is known).
"""
import os, sys, json, time, subprocess, argparse, resource
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "L1")); sys.path.insert(0, os.path.join(HERE, "..", ".."))
SCR = os.environ.get("L14_SCRATCH", "/tmp/claude-0/s/550345135559/scratchpad/big")
QIDC = os.environ.get("L14_QIDC", os.path.join(SCR, "..", "qidc"))

BASE = dict(d=6, D=4, WD=4, NL=12, wall_min=1e-3)

def corr_field(spec, W, H):
    """correction in lattice units on the quarter: scale * L * R(xi, eta), R sampled on the resample grid (resamp.py)."""
    path, scale = spec.split(":") if ":" in spec else (spec, "1")
    R = np.load(path); n = 2 * R.shape[1]
    L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    xi = (np.arange(Wq) + 1.0) / L_; eta = (np.arange(Hq) + 1.0) / L_
    from scipy.ndimage import map_coordinates
    jj = np.clip(eta * n - 0.5, 0, R.shape[0] - 1); ii = np.clip(xi * n - 0.5, 0, R.shape[1] - 1)
    out = np.empty((Hq, Wq), np.float32)
    for r0 in range(0, Hq, 1024):
        J, I = np.meshgrid(jj[r0:r0 + 1024], ii, indexing="ij")
        out[r0:r0 + 1024] = map_coordinates(R, [J, I], order=1, mode="nearest")
    return out * (float(scale) * L_)

def make_seed(W, H, margin, corr=None, fill_cells=None, log=print):
    import ueval
    L_ = W + 1
    t0 = time.time()
    dom = ueval.base_cached(**BASE, log=log)
    ueval.add_fills(dom, L_, fill_cells or max(4.0, W / 1200), log=log)
    V, K = ueval.rasterize(dom, W, H, log=log)
    del dom
    unc = ~np.isfinite(V)
    if unc.any():   # uncovered cells (truncated corner levels): use the proved lower bound U* >= x(x - L)
        x = np.arange(V.shape[1]) + 1.0
        V[unc] = np.broadcast_to(x * (x - L_), V.shape)[unc]
        log("uncovered cells set to the band bound: %d" % int(unc.sum()))
    band = K == ueval.KINDS.index("band")
    Vb = V[band].copy()
    if corr is not None:
        V += corr_field(corr, W, H)
    U0 = np.floor(V, out=V); U0 -= margin
    U0[band] = Vb                     # band: V = x(x - L) exactly, a proved lower bound (U* >= band), no margin
    U0 = U0.astype(np.int64)
    log("seed ready %.0fs" % (time.time() - t0))
    return U0, time.time() - t0

def run_qidc(W, H, U0file, prefix, log=print):
    env = dict(os.environ, QID_CKPT=prefix + ".ckpt", QID_CKPT_SEC=os.environ.get("QID_CKPT_SEC", "1200"))
    t = time.time()
    r = subprocess.run([QIDC, str(W), str(H), U0file, prefix + ".raw", prefix + ".U.int64"], capture_output=True, text=True, env=env)
    log(r.stdout.strip()); log(r.stderr.strip()[-2000:])
    if r.returncode not in (0, 2): raise RuntimeError("qidc failed: " + r.stderr)
    return r.returncode == 0, r.stdout.strip(), time.time() - t

def parse(line):
    import re
    g = lambda pat: re.search(pat, line)
    return dict(topplings=int(g(r"(\d+) topplings").group(1)), odo_mean=float(g(r"mean ([\d.]+)").group(1)),
                odo_max=int(g(r"max (\d+);").group(1)), odo_min=int(g(r"odometer min (-?\d+)").group(1)), peels=int(g(r"(\d+) peel passes").group(1)) if "peel passes" in line else 0,
                cpu=float(g(r"cpu ([\d.]+)s").group(1)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("--margin", type=float, default=50)
    ap.add_argument("--corr"); ap.add_argument("--fill", type=float); ap.add_argument("--save")
    ap.add_argument("--tag", default=""); ap.add_argument("--compare"); ap.add_argument("--resume", action="store_true")
    ap.add_argument("--keepU", action="store_true")
    ap.add_argument("--lean", action="store_true", help="measure with measure_lean.py (needed at W >= 28800 on 15 GB)")
    a = ap.parse_args()
    W = a.W; H = 3 * W // 2; L_ = W + 1; Wq, Hq = (W + 1) // 2, (H + 1) // 2
    os.makedirs(SCR, exist_ok=True); os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    prefix = os.path.join(SCR, "s%d%s" % (W, a.tag))
    logf = open(os.path.join(HERE, "results", "seed_w%d%s.log" % (W, a.tag)), "a")
    def log(s):
        print(s, flush=True); logf.write(s + "\n"); logf.flush()
    log("=== seed.py W=%d margin=%g corr=%s fill=%s tag=%s %s" % (W, a.margin, a.corr, a.fill, a.tag, time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime())))
    U0f = prefix + ".U0.int64"
    if a.resume and os.path.exists(U0f) and os.path.exists(prefix + ".ckpt"):
        tseed = 0.0; log("resuming from existing U0 + checkpoint")
    else:
        U0, tseed = make_seed(W, H, a.margin, a.corr, a.fill, log)
        U0.tofile(U0f); del U0
        if os.path.exists(prefix + ".ckpt"): os.unlink(prefix + ".ckpt")
    ok, line, tq = run_qidc(W, H, U0f, prefix, log)
    rec = dict(W=W, H=H, margin=a.margin, corr=a.corr, tag=a.tag, verified=ok, seed_seconds=tseed, qidc_wall=tq, **parse(line))
    if ok:
        from sandpile.core import save_2bit_xz
        eq = np.fromfile(prefix + ".raw", np.uint8).reshape(Hq, Wq)
        Uq = np.memmap(prefix + ".U.int64", np.int64, mode="r", shape=(Hq, Wq))
        U0 = np.memmap(U0f, np.int64, mode="r", shape=(Hq, Wq))
        mx, mn, sm = -np.inf, np.inf, 0.0
        for r0 in range(0, Hq, 1024):   # seed error relative to the exact potential (<= 0 is required), in row blocks
            err = U0[r0:r0 + 1024] - Uq[r0:r0 + 1024]
            mx, mn, sm = max(mx, int(err.max())), min(mn, int(err.min())), sm + float(err.sum())
        rec.update(seed_minus_U=dict(max=mx, mean=sm / (Hq * Wq), min=mn))
        del U0, err
        if a.compare:
            from sandpile.core import load
            ref = load(a.compare, Wq, Hq); rec["matches_reference"] = bool(np.array_equal(ref, eq)); log("cell-for-cell vs %s: %s" % (a.compare, rec["matches_reference"]))
        if a.lean: from measure_lean import measure
        else: from measure import measure
        m = measure(eq, Uq, W, H)
        rec["measure_script"] = "measure_lean.py" if a.lean else "L1/measure.py"
        rec["measure"] = {k: v for k, v in m.items() if k not in ("pieces", "centre_profile")}
        if a.save:
            os.makedirs(a.save, exist_ok=True)
            save_2bit_xz(eq, os.path.join(a.save, "w%d_h%d.q.2bit.xz" % (W, H)))
        if not a.keepU: os.unlink(prefix + ".U.int64")
    rec["maxrss_self_MB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    rec["maxrss_children_MB"] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024
    log(json.dumps(rec))
    with open(os.path.join(HERE, "results", "seed_runs.jsonl"), "a") as f: f.write(json.dumps(rec) + "\n")
    if ok: os.unlink(U0f)
    return 0 if ok else 2

if __name__ == "__main__":
    sys.exit(main())
