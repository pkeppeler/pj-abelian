"""L29 shared helpers: load a verified identity (quarter) and its exact potential U*.

Conventions as lines/L1 and lines/L15: quarter = rows 0..Hq-1, cols 0..Wq-1 of the W x H grid (top-left), the grid is
symmetric under both reflections; sink at row/col -1 and W/H. Lap U = e, Lap U(x) = sum_nbrs U - 4 U(x), U = 0 on the
sink, U <= 0. U* is the least integer function with Lap U <= 3.

Sources: brute force (solver/brute, small W, computed here and cached in the scratch dir), lines/L1/data,
lines/L14/data (verified 2-bit quarter files).
"""
import os, sys, subprocess
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "lines/L1"))
sys.path.insert(0, os.path.join(ROOT, "lines/L15"))
from sandpile.core import load  # noqa: E402
from qpipe import qdims, quarter_poisson, lap_quarter  # noqa: E402

SCR = os.environ.get("L29_SCRATCH", "/tmp/l29_scratch")
os.makedirs(SCR, exist_ok=True)


def find_file(W):
    for d in ("lines/L1/data", "lines/L14/data"):
        dd = os.path.join(ROOT, d)
        for f in os.listdir(dd):
            if f.startswith(f"w{W}_h") and f.endswith(".q.2bit.xz"):
                return os.path.join(dd, f), int(f.split("_h")[1].split(".")[0])
    return None, None


def brute_full(W, H):
    """verified identity by brute force (solver/brute: idempotence + burning test), cached."""
    out = os.path.join(SCR, f"brute_{W}_{H}.raw")
    if not os.path.exists(out):
        exe = os.path.join(ROOT, "solver", "brute")
        if not os.path.exists(exe):
            subprocess.run(["make", "-C", os.path.join(ROOT, "solver")], check=True, capture_output=True)
        r = subprocess.run([exe, str(W), str(H), out + ".tmp"], capture_output=True, text=True)
        print(r.stdout.strip(), flush=True)
        if r.returncode != 0:
            raise RuntimeError("brute force failed")
        os.rename(out + ".tmp", out)
    return np.fromfile(out, np.uint8).reshape(H, W)


def load_identity(W, H=None):
    """(eq, Uq, H, source): quarter identity and its exact potential (checked: lap_quarter(Uq) == eq)."""
    f, Hf = find_file(W)
    if f is not None and (H is None or H == Hf):
        H = Hf
        Wq, Hq = qdims(W, H)
        eq = load(f, Wq, Hq)
        src = os.path.relpath(f, ROOT)
    else:
        if H is None:
            H = (3 * W) // 2
        e = brute_full(W, H)
        assert (e == e[::-1]).all() and (e == e[:, ::-1]).all()
        Wq, Hq = qdims(W, H)
        eq = e[:Hq, :Wq].copy()
        src = "brute"
    U = np.rint(quarter_poisson(eq.astype(np.float64), W, H)).astype(np.int64)
    if not np.array_equal(lap_quarter(U, W, H), eq.astype(np.int64)):
        raise ValueError("rounded Poisson solution is not exact")
    return eq, U, H, src
