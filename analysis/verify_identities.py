"""Verify every stored identity (burning test in C + integer potential) and tabulate caps / centre blocks.
usage: python analysis/verify_identities.py <dir-with-raw-or-2bit-files> [...]   -> prints a markdown table"""
import glob, os, re, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sandpile.core import SOLVER, load, exact_U, cap_rows, centre_block

rows = []
files = []
for d in sys.argv[1:]:
    files += glob.glob(os.path.join(d, "w*_h*.raw")) + glob.glob(os.path.join(d, "w*_h*.2bit.xz"))
for f in sorted(files, key=lambda s: tuple(map(int, re.findall(r"w(\d+)_h(\d+)", s)[0]))):
    W, H = map(int, re.findall(r"w(\d+)_h(\d+)", f)[0])
    a = load(f, W, H)
    tmp = tempfile.NamedTemporaryFile(suffix=".raw", delete=False).name
    a.tofile(tmp)
    r = subprocess.run([os.path.join(SOLVER, "verify"), str(W), str(H), tmp], capture_output=True, text=True)
    os.unlink(tmp)
    burn = r.returncode == 0
    try:
        exact_U(a); pot = True
    except ValueError:
        pot = False
    kind, bw, bh = centre_block(a)
    cap = cap_rows(a)
    rows.append((W, H, H / W, burn and pot, kind, bw, bh, cap))
    print(f"| {W} | {H} | {H/W:.4f} | {'yes' if burn and pot else 'NO'} | {kind} | {bw} | {bh} | {'' if cap is None else cap} |", flush=True)
