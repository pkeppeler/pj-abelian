"""Least admissible fill of a region with fixed outside values (C kernel fill.c)."""
import numpy as np
import os, subprocess, tempfile, shutil
from common29 import SCR


def least_fill_c(G, M):
    here = os.path.dirname(os.path.abspath(__file__)); exe = os.path.join(SCR, "fill")
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(os.path.join(here, "fill.c")):
        subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, os.path.join(here, "fill.c")], check=True)
    d = tempfile.mkdtemp(dir=SCR)
    open(os.path.join(d, "meta.txt"), "w").write("%d %d\n" % G.shape)
    G.astype(np.int64).tofile(os.path.join(d, "G.i64")); M.astype(np.uint8).tofile(os.path.join(d, "M.u8"))
    subprocess.run([exe, d], check=True)
    out = np.fromfile(os.path.join(d, "G.out.i64"), np.int64).reshape(G.shape)
    it = int(open(os.path.join(d, "it.txt")).read()); shutil.rmtree(d)
    return out, it

