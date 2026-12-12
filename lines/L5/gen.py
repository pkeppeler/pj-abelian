"""Generate verified identities W x H from the nearest-aspect coarse identity of width W/2 found in dirs.
usage: python lines/L5/gen.py OUTDIR W H1 H2 ... [--dirs d1,d2]"""
import sys, os, glob, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from sandpile.core import load
from sandpile.identity import from_coarse

args = sys.argv[1:]
dirs = args[args.index("--dirs") + 1].split(",") if "--dirs" in args else []
if "--dirs" in args:
    i = args.index("--dirs"); args = args[:i] + args[i + 2:]
out, W, Hs = args[0], int(args[1]), [int(h) for h in args[2:]]
dirs = dirs + [out]
for H in Hs:
    dst = f"{out}/w{W}_h{H}.raw"
    if os.path.exists(dst): continue
    Wc = W // 2
    cands = []
    for d in dirs:
        for f in glob.glob(f"{d}/w{Wc}_h*.raw"):
            Hc = int(re.search(r"_h(\d+)\.raw", f).group(1))
            cands.append((abs(Hc / Wc - H / W), f, Hc))
    _, f, Hc = min(cands)
    corr = None
    df = f[:-4] + ".d.npy"
    if os.path.exists(df): corr = np.load(df)
    print(f"{W}x{H} from {f}", flush=True)
    a, info = from_coarse(load(f, Wc, Hc), W, H, dst, corr=corr, verbose=False)
    print(f"{W}x{H} done {info}", flush=True)
