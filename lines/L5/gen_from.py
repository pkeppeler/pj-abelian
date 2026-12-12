"""Verified identities W x H from an arbitrary coarse identity (any size; bilinear density guess).
usage: python lines/L5/gen_from.py COARSE Wc Hc OUTDIR WxH [WxH ...]   (writes to a temp name, renames on success)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from sandpile.core import load
from sandpile.identity import from_coarse
f, Wc, Hc, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
M0 = float(os.environ.get("MARGIN0", "8"))
ec = load(f, Wc, Hc)
for spec in sys.argv[5:]:
    W, H = map(int, spec.split("x"))
    dst = f"{out}/w{W}_h{H}.raw"
    if os.path.exists(dst): continue
    tmp = f"{out}/tmp_w{W}_h{H}.raw"
    a, info = from_coarse(ec, W, H, tmp, margin=M0, verbose=False)
    os.rename(tmp, dst)
    print(f"{W}x{H} done {info}", flush=True)
