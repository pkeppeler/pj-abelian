"""Write the L14 continuum seed U0 for width W (H = 3W/2) to a file, without running the solver.

usage: python mkseed.py W out.int64 [--margin M] [--corr FILE:SCALE | --no-corr]
Default is the production recipe of the 24000 to 33600 runs: margin round(0.02 W), correction 0.6 x env5.
Needs numpy, scipy, scikit-image and the L14 seed builder; set L14_SCRATCH to a writable directory outside the
repository (the builder caches its base solution there). Memory is about 10 bytes per quarter cell.
Then: qid34 W H out.int64 out.raw out.U
"""
import os, sys, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
L14 = os.path.join(HERE, "..", "L14")
sys.path.insert(0, L14)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", type=int); ap.add_argument("out")
    ap.add_argument("--margin", type=float); ap.add_argument("--corr"); ap.add_argument("--no-corr", action="store_true")
    a = ap.parse_args()
    if "L14_SCRATCH" not in os.environ:
        sys.exit("set L14_SCRATCH to a scratch directory outside the repository")
    os.makedirs(os.environ["L14_SCRATCH"], exist_ok=True)
    import seed
    W, H = a.W, 3 * a.W // 2
    margin = float(round(0.02 * W)) if a.margin is None else a.margin
    corr = None if a.no_corr else (a.corr or os.path.join(L14, "results", "env5.npy") + ":0.6")
    U0, t = seed.make_seed(W, H, margin, corr)
    U0.tofile(a.out)
    print("W %d H %d margin %g corr %s quarter %s seed %.0fs -> %s" % (W, H, margin, corr, U0.shape, t, a.out), flush=True)

if __name__ == "__main__":
    main()
